"""Generate SVG figures for aurora-backup-cost article.

使い方（リポジトリのルートで実行）:
    python tools/gen_aurora_backup_cost_svgs.py images/aurora-backup-cost

PNG への書き出し（Git Bash、Edge のヘッドレスモード。図ごとにサイズを指定）:
    E="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    for spec in pitr-billing:960:360 snapshot-free-range:960:470 billed-by-retention:960:500 change-rate-breakeven:960:500; do
      IFS=: read n w h <<< "$spec"
      "$E" --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
        --window-size=$w,$h \
        --screenshot="$(cygpath -w $PWD/images/aurora-backup-cost/$n.png)" \
        "file:///$(cygpath -m $PWD/images/aurora-backup-cost/$n.svg)"
    done

simulator.png は aws-backup-retention-simulator の画面を撮影したもので、このスクリプトでは生成しない。
"""
import os
import sys

OUT = sys.argv[1]
FONT = "'Yu Gothic UI','Meiryo','Hiragino Sans','Noto Sans JP',sans-serif"

INK = "#1f2937"
SUB = "#6b7280"
GRID = "#e5e7eb"
AXIS = "#9ca3af"
# 系列色は図をまたいで固定する
PITR = "#00b894"    # 自動バックアップの変更記録
DAILY = "#257de0"   # 日次スナップショット
WEEKLY = "#f47230"  # 週次スナップショット
R14 = "#6a4ce2"     # 保持 14 日の線
R35 = "#008a17"     # 保持 35 日の線
FREE_BG = "#f3f4f6"

# 記事「3.1. 前提」と同じ値
VOL = 300
DAILY_AGES = range(0, 14)
WEEKLY_AGES = range(0, 91, 7)
PRICE = 0.023


def billed(retention, rate=0.01):
    """課金容量（GB）を (自動バックアップ, 日次, 週次) で返す。"""
    return (
        VOL * rate * retention,
        VOL * sum(a >= retention for a in DAILY_AGES),
        VOL * sum(a >= retention for a in WEEKLY_AGES),
    )


def svg(w, h, title, parts):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" font-family="{FONT}">\n'
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
        + "\n".join([text(40, 44, title, 20, weight="bold")] + parts) + "\n</svg>\n"
    )


def text(x, y, s, size=13, fill=INK, anchor="start", weight="normal"):
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{s}</text>')


def rect(x, y, w, h, fill, stroke="none", rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"{d}/>')


def line(x1, y1, x2, y2, stroke=AXIS, sw=1.0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{stroke}" '
            f'stroke-width="{sw}"{d}/>')


def circle(x, y, r, fill, stroke="#ffffff", sw=2):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


# ---------------------------------------------------------------- 2.1
def fig_pitr():
    X0, vol_w, chg_w, h = 220, 440, 170, 44
    b = []

    def row(y, label, sub):
        b.append(text(40, y + 20, label, 14, weight="bold"))
        b.append(text(40, y + 38, sub, 12, SUB))

    y1, y2, y3 = 84, 164, 244
    row(y1, "復元に必要な容量", "保持期間の分を保存")
    b.append(rect(X0, y1, vol_w, h, FREE_BG, AXIS))
    b.append(text(X0 + vol_w / 2, y1 + 28, "保持期間開始前のボリュームサイズ", 13, INK, "middle"))
    b.append(rect(X0 + vol_w + 2, y1, chg_w, h, PITR))
    b.append(text(X0 + vol_w + 2 + chg_w / 2, y1 + 28, "保持期間中の変更記録", 13, INK, "middle", "bold"))

    row(y2, "無料枠", "差し引かれる分")
    b.append(rect(X0, y2, vol_w, h, "#ffffff", AXIS))
    b.append(text(X0 + vol_w / 2, y2 + 28, "最新のボリュームサイズ（VolumeBytesUsed）", 13, INK, "middle"))

    row(y3, "課金容量", "差し引いた残り")
    b.append(rect(X0 + vol_w + 2, y3, chg_w, h, PITR))
    b.append(text(X0 + vol_w + 2 + chg_w / 2, y3 + 28, "変更記録の分だけ", 13, INK, "middle", "bold"))
    for ya, yb in [(y1 + h + 4, y2 - 4), (y2 + h + 4, y3 + h)]:
        b.append(line(X0 + vol_w + 1, ya, X0 + vol_w + 1, yb, SUB, 1.5, "6 4"))
    b.append(text(40, 336, "※ ボリュームサイズが一定の場合の模式図。保持期間が 1 日のときは課金されない", 12, SUB))
    return svg(960, 360, "自動バックアップで課金されるのは変更記録の分", b)


# ---------------------------------------------------------------- 2.2
def fig_free_range():
    X0, X1, days = 190, 920, 88
    b = []

    def X(ago):
        return X1 - ago * (X1 - X0) / days

    # legend
    b.append(circle(46, 72, 6, SUB))
    b.append(text(58, 77, "課金される（全量）", 12))
    b.append(circle(196, 72, 5, "#ffffff", SUB))
    b.append(text(208, 77, "無料（保持期間内）", 12))
    b.append(rect(336, 64, 22, 16, "#e0f2ea"))
    b.append(text(366, 77, "自動バックアップの保持期間", 12))

    for top, ret in [(104, 7), (262, 35)]:
        n_d = sum(a >= ret for a in DAILY_AGES)
        n_w = sum(a >= ret for a in WEEKLY_AGES)
        # 保持期間ちょうどの世代は課金側に入るため、境界は ret - 0.5 日の位置に引く
        edge = X(ret - 0.5)
        b.append(rect(edge, top, X1 + 12 - edge, 124, "#e0f2ea"))
        b.append(line(edge, top, edge, top + 124, SUB, 1.5, "6 4"))
        b.append(text(40, top + 18, f"保持期間 {ret} 日", 15, weight="bold"))
        for dy, name, ages, color, n in [(54, "日次", DAILY_AGES, DAILY, n_d),
                                         (98, "週次", WEEKLY_AGES, WEEKLY, n_w)]:
            y = top + dy
            b.append(text(40, y + 5, name, 13, weight="bold"))
            b.append(text(78, y + 5, f"課金 {n} 世代", 13))
            b.append(line(X0, y, X1, y, GRID, 1))
            for a in ages:
                if a >= ret:
                    b.append(circle(X(a), y, 3.5 if ages is DAILY_AGES else 5, color, color, 0))
                else:
                    b.append(circle(X(a), y, 2.8 if ages is DAILY_AGES else 4.2, "#ffffff", color, 1.5))

    ay = 408
    b.append(line(X0, ay, X1, ay, AXIS))
    for d in range(0, 85, 7):
        b.append(line(X(d), ay, X(d), ay + 5, AXIS))
        b.append(text(X(d), ay + 21, "今日" if d == 0 else str(d), 12, SUB, "middle"))
    b.append(text(X0 - 14, ay + 21, "取得からの経過日数", 12, SUB, "end"))
    b.append(text(40, 454, "※ 日次 14 世代、週次 13 世代の場合", 12, SUB))
    return svg(960, 470, "保持期間を延ばすと、無料になるスナップショットが増える", b)


# ---------------------------------------------------------------- 3.2
def fig_billed():
    # 1 マス = スナップショット 1 世代（300 GB）。総数を固定し、課金から無料に変わる分を見せる
    X0, cell = 40, 32
    sc = cell / VOL
    n_daily, n_weekly = len(DAILY_AGES), len(WEEKLY_AGES)
    b = []
    for lx, name, color in [(40, "自動バックアップ", PITR), (172, "日次", DAILY), (232, "週次", WEEKLY)]:
        b.append(rect(lx, 66, 12, 12, color, rx=2))
        b.append(text(lx + 18, 77, name, 12))
    b.append(text(292, 77, "塗りつぶし＝課金、点線の枠＝無料（保持期間内）。1 マス＝スナップショット 1 世代（300 GB）", 12))

    rets = [7, 14, 35]
    for i, ret in enumerate(rets):
        y = 108 + i * 130
        pitr, daily, weekly = billed(ret)
        nd, nw = round(daily / VOL), round(weekly / VOL)
        fd, fw = n_daily - nd, n_weekly - nw
        total = pitr + daily + weekly
        b.append(text(X0, y + 10, f"保持 {ret} 日", 15, weight="bold"))
        b.append(text(X0 + 90, y + 10, f"課金 {total:,.0f} GB", 15, weight="bold"))
        b.append(text(X0 + 214, y + 10, f"${total * PRICE:,.2f}/月", 13, SUB))
        by = y + 22
        b.append(rect(X0, by, pitr * sc, 28, PITR))
        x = X0 + pitr * sc
        for n, color, free in [(nd, DAILY, False), (nw, WEEKLY, False), (fd, DAILY, True), (fw, WEEKLY, True)]:
            if not n:
                continue
            for k in range(n):
                cx = x + k * cell
                if free:
                    b.append(rect(cx + 3, by + 1, cell - 4, 26, "#ffffff", color, dash="3 3"))
                else:
                    b.append(rect(cx + 2, by, cell - 2, 28, color))
            name = "日次" if color == DAILY else "週次"
            label = f"{name} {n} 世代" if n > 1 else f"{name} {n}"
            b.append(text(x + n * cell / 2, by + 46, label + (" 無料" if free and n > 1 else ""), 12,
                          SUB if free else INK, "middle"))
            x += n * cell
        if i + 1 < len(rets):
            p2, d2, w2 = billed(rets[i + 1])
            dd, dw = round((daily - d2) / VOL), round((weekly - w2) / VOL)
            moved = "と".join(f"{nm} {n} 世代" for nm, n in [("日次", dd), ("週次", dw)] if n)
            b.append(text(X0 + 8, by + 78, f"↓ {moved}が無料に変わり −{(dd + dw) * VOL:,} GB、"
                          f"自動バックアップは ＋{p2 - pitr:,.0f} GB", 13, weight="bold"))
    b.append(text(40, 482, "※ 1 日の変更量が 1 %（3 GB）の場合。スナップショットの総数はどの保持期間でも 27 世代", 12, SUB))
    return svg(960, 500, "保持期間を延ばすと、課金対象だったスナップショットが無料に変わる", b)


# ---------------------------------------------------------------- 3.3
def fig_breakeven():
    X0, X1, Y0, Y1 = 100, 790, 410, 90
    vmax, rmax = 7000, 20
    b = []

    def X(r):
        return X0 + r * (X1 - X0) / rmax

    def Y(v):
        return Y0 - v * (Y0 - Y1) / vmax

    for v in range(0, vmax + 1, 1000):
        b.append(line(X0, Y(v), X1, Y(v), AXIS if v == 0 else GRID))
        b.append(text(X0 - 10, Y(v) + 4, f"{v:,}", 12, SUB, "end"))
    for r in range(0, rmax + 1, 5):
        b.append(text(X(r), Y0 + 22, f"{r} %", 12, SUB, "middle"))
    b.append(text((X0 + X1) / 2, Y0 + 48, "1 日の変更量（ボリュームサイズに対する割合）", 13, SUB, "middle"))
    b.append(text(40, 76, "課金容量（GB）", 12, SUB))

    # 損益分岐点: 14 日と 35 日の線が交わる変更量
    p14, p35 = billed(14, 0), billed(35, 0)
    be = (sum(p14) - sum(p35)) / (VOL * (35 - 14)) * 100
    ybe = sum(billed(14, be / 100))
    b.append(line(X(be), Y(ybe), X(be), Y0, SUB, 1.5, "6 4"))

    for ret, color in [(7, SUB), (14, R14), (35, R35)]:
        v0, v1 = sum(billed(ret, 0)), sum(billed(ret, rmax / 100))
        b.append(f'<line x1="{X(0):g}" y1="{Y(v0):g}" x2="{X(rmax):g}" y2="{Y(v1):g}" '
                 f'stroke="{color}" stroke-width="2.5" stroke-linecap="round"/>')
        b.append(circle(X(rmax), Y(v1), 5, color))
        b.append(text(X1 + 14, Y(v1) + 5, f"保持 {ret} 日", 14, weight="bold"))
    b.append(circle(X(be), Y(ybe), 6, INK))
    b.append(text(X(be), Y(ybe) - 34, f"約 {be:.0f} % で逆転", 14, INK, "middle", "bold"))
    b.append(text(X(be) - 12, Y(420), "35 日が最も安い", 13, INK, "end"))
    b.append(text(X(be) + 12, Y(420), "14 日が最も安い", 13, INK))
    return svg(960, 500, "変更量が約 14 % を超えるまでは、保持 35 日が最も安い", b)


os.makedirs(OUT, exist_ok=True)
for name, fn in [("pitr-billing", fig_pitr), ("snapshot-free-range", fig_free_range),
                 ("billed-by-retention", fig_billed), ("change-rate-breakeven", fig_breakeven)]:
    with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(fn())
    print(name)
for r in (7, 14, 35):
    print(r, [round(sum(billed(r, p / 100))) for p in (1, 5, 10, 14, 15, 20)])
