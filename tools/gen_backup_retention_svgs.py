"""Generate SVG figures for backup-retention-design article.

使い方（リポジトリのルートで実行）:
    python tools/gen_backup_retention_svgs.py images/backup-retention

PNG への書き出し（Git Bash、Edge のヘッドレスモード。図ごとにサイズを指定）:
    E="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    for spec in retention-axes:960:330 dwell-time:980:430 weekly-offset:1000:490 retention-breakdown:960:340; do
      IFS=: read n w h <<< "$spec"
      "$E" --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
        --window-size=$w,$h \
        --screenshot="$(cygpath -w $PWD/images/backup-retention/$n.png)" \
        "file:///$(cygpath -m $PWD/images/backup-retention/$n.svg)"
    done
"""
import os
import sys

OUT = sys.argv[1]
FONT = "'Yu Gothic UI','Meiryo','Hiragino Sans','Noto Sans JP',sans-serif"

INK = "#1f2937"
SUB = "#6b7280"
LINE = "#9ca3af"
BLUE = "#2563eb"
BLUE_L = "#dbeafe"
RED = "#dc2626"
RED_L = "#fee2e2"
GREEN = "#059669"
GREEN_L = "#d1fae5"
ORANGE = "#d97706"
ORANGE_L = "#fef3c7"
GRAY_L = "#f3f4f6"


def svg(w, h, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" font-family="{FONT}">\n'
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
        '<defs>'
        f'<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker>'
        f'<marker id="arrInk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>'
        '</defs>\n'
        + body + "\n</svg>\n"
    )


def text(x, y, s, size=14, fill=INK, anchor="start", weight="normal", halo=False):
    h = ' stroke="#ffffff" stroke-width="4" paint-order="stroke" stroke-linejoin="round"' if halo else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}"{h}>{s}</text>')


def rect(x, y, w, h, fill, stroke="none", rx=6, sw=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def line(x1, y1, x2, y2, stroke=LINE, sw=1.5, dash=None, marker=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if marker else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{sw}"{d}{m}/>')


def circle(x, y, r, fill, stroke="none", sw=2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


# ---------------------------------------------------------------- fig1
def fig_axes():
    W, H = 960, 330
    b = []
    b.append(text(40, 44, "保持期間を決める 3 つの材料", 20, weight="bold"))
    # axis
    ax_y = 200
    x0, x1 = 60, 900
    lo, hi = 330, 640
    b.append(rect(x0, ax_y - 34, lo - x0, 68, RED_L, rx=0))
    b.append(rect(lo, ax_y - 34, hi - lo, 68, GREEN_L, rx=0))
    b.append(rect(hi, ax_y - 34, x1 - hi, 68, ORANGE_L, rx=0))
    b.append(text((x0 + lo) / 2, ax_y - 6, "短すぎる", 15, RED, "middle", "bold"))
    b.append(text((x0 + lo) / 2, ax_y + 16, "攻撃前の時点に戻せない", 13, RED, "middle"))
    b.append(text((lo + hi) / 2, ax_y - 6, "設計できる範囲", 15, GREEN, "middle", "bold"))
    b.append(text((lo + hi) / 2, ax_y + 16, "この中で日数を決める", 13, GREEN, "middle"))
    b.append(text((hi + x1) / 2, ax_y - 6, "長すぎる", 15, ORANGE, "middle", "bold"))
    b.append(text((hi + x1) / 2, ax_y + 16, "削除要件に反する・コスト増", 13, ORANGE, "middle"))
    b.append(line(x0, ax_y + 50, x1 + 20, ax_y + 50, INK, 1.5, marker="arrInk"))
    b.append(text(x0, ax_y + 72, "短い", 13, SUB))
    b.append(text(x1 + 20, ax_y + 72, "長い", 13, SUB, "end"))
    b.append(text((x0 + x1) / 2, ax_y + 72, "バックアップの保持期間", 13, SUB, "middle"))
    # lower bound
    b.append(line(lo, 92, lo, ax_y + 34, BLUE, 2.5))
    b.append(rect(lo - 170, 66, 300, 58, BLUE_L, BLUE, 8))
    b.append(text(lo - 20, 89, "下限", 14, BLUE, "middle", "bold"))
    b.append(text(lo - 20, 111, "① 法令・契約　② 潜伏期間 + 調査期間", 13, INK, "middle"))
    # upper bound
    b.append(line(hi, 92, hi, ax_y + 34, ORANGE, 2.5))
    b.append(rect(hi - 110, 66, 260, 58, ORANGE_L, ORANGE, 8))
    b.append(text(hi + 20, 89, "上限", 14, ORANGE, "middle", "bold"))
    b.append(text(hi + 20, 111, "③ 個人情報の削除要件・コスト", 13, INK, "middle"))
    b.append(text(40, H - 18, "※ 3〜10 年の法定保存はバックアップではなく保管（書き出したデータ）で満たし、下限から外す", 12, SUB))
    return svg(W, H, "\n".join(b))


# ---------------------------------------------------------------- fig2
def fig_dwell():
    W, H = 980, 430
    b = []
    b.append(text(40, 44, "戻すべきなのは「最初の侵入より前」", 20, weight="bold"))
    X0, X1 = 200, 920

    def timeline(y, label, sub):
        b.append(text(40, y + 5, label, 15, weight="bold"))
        b.append(text(40, y + 25, sub, 12, SUB))
        b.append(line(X0, y, X1, y, LINE, 2, marker="arr"))

    def event(x, y, name, color, above=True):
        b.append(circle(x, y, 8, color))
        ty = y - 18 if above else y + 30
        b.append(text(x, ty, name, 13, color, "middle", "bold"))

    # row A
    ya = 130
    timeline(ya, "ランサムウェア単独", "侵入から暗号化まで短い")
    a_in, a_enc = 640, 860
    b.append(rect(X0, ya - 52, a_in - X0 - 12, 26, GREEN_L, rx=4))
    b.append(text((X0 + a_in) / 2, ya - 34, "ここに戻せば足りる", 12, GREEN, "middle", "bold"))
    event(a_in, ya, "侵入", RED, above=False)
    event(a_enc, ya, "暗号化・検知", ORANGE, above=False)
    b.append(line(a_in + 10, ya - 14, a_enc - 10, ya - 14, SUB, 1, marker="arr"))
    b.append(text((a_in + a_enc) / 2, ya - 20, "中央値 5 日（M-Trends 2024）", 12, SUB, "middle"))

    # row B
    yb = 300
    timeline(yb, "過去の侵害を足場にする", "初期侵入経路の 30 %（M-Trends 2026）")
    b_in, b_dep, b_enc = 330, 700, 860
    b.append(rect(X0, yb - 52, b_in - X0 - 12, 26, GREEN_L, rx=4))
    b.append(text((X0 + b_in) / 2, yb - 34, "ここに戻す", 12, GREEN, "middle", "bold"))
    b.append(rect(b_in + 12, yb - 52, b_dep - b_in - 24, 26, RED_L, rx=4))
    b.append(text((b_in + b_dep) / 2, yb - 34, "足場が残る（ここに戻しても再び侵害される）", 12, RED, "middle", "bold"))
    # foothold band
    b.append(line(b_in, yb, b_dep, yb, RED, 5))
    event(b_in, yb, "初期侵入（別の攻撃者）", RED, above=False)
    event(b_dep, yb, "ランサムウェア展開", RED, above=False)
    event(b_enc, yb, "暗号化・検知", ORANGE, above=False)
    b.append(text((b_in + b_dep) / 2, yb + 50, "足場の維持・売買（数週間〜数か月になり得る）", 12, SUB, "middle"))
    b.append(text(40, H - 18, "※ 時間軸は模式的なもので、間隔は実際の日数に比例していない", 12, SUB))
    return svg(W, H, "\n".join(b))


# ---------------------------------------------------------------- fig3
def fig_weekly():
    W, H = 1000, 490
    b = []
    b.append(text(40, 44, "週次 13 世代（保持 91 日）で戻せる潜伏期間", 20, weight="bold"))
    DAYS = 96
    X0, X1 = 110, 950
    sc = (X1 - X0) / DAYS

    def X(ago):
        return X1 - ago * sc

    L = 83
    R = 91
    top, bot = 110, 380
    # window L+1..L+7
    b.append(rect(X(L + 7) - 4, top, (7 - 1) * sc + 8, bot - top, BLUE_L, rx=4))
    b.append(text((X(L + 7) + X(L + 1)) / 2, top - 12, "L+1〜L+7 日前に必ず 1 つある", 12, BLUE, "middle", "bold"))
    # contaminated area
    b.append(rect(X(L), top, X(0) - X(L) + 6, bot - top, RED_L, rx=4))
    b.append(text((X(L) + X(0)) / 2, top + 26, "侵入後に取得した復旧ポイント（汚染の可能性）", 13, RED, "middle", "bold"))
    # intrusion line
    b.append(line(X(L), top - 6, X(L), bot + 6, RED, 2.5))
    b.append(text(X(L) + 6, bot + 24, f"侵入日（{L} 日前）", 13, RED, "start", "bold"))
    # retention boundary
    b.append(line(X(R), top - 6, X(R), bot + 6, INK, 2, dash="6 4"))
    b.append(text(X(R) - 6, bot + 24, f"保持の境界（{R} 日前）", 13, INK, "end", "bold"))
    b.append(text(X(R) - 6, bot + 42, "これより古い点は削除済み", 12, SUB, "end"))
    # detection
    b.append(line(X(0), top - 6, X(0), bot + 6, ORANGE, 2.5))
    b.append(text(X(0), top - 12, "検知日", 13, ORANGE, "middle", "bold"))

    rows = [(0, 170, "ずれ 0 日", "検知日にちょうど取得"), (6, 270, "ずれ 6 日", "直近の取得が 6 日前")]
    for off, y, lab, sub in rows:
        b.append(text(20, y + 2, lab, 14, weight="bold"))
        b.append(text(20, y + 20, sub, 11, SUB))
        b.append(line(X0, y, X1, y, LINE, 1.5))
        k = 0
        while off + 7 * k < R:
            ago = off + 7 * k
            x = X(ago)
            if ago <= L:
                b.append(circle(x, y, 7, "#ffffff", RED, 2))
            else:
                b.append(circle(x, y, 9, BLUE, "#ffffff", 2))
                b.append(text(x, y - 16, f"{ago} 日前", 12, BLUE, "middle", "bold", halo=True))
            k += 1
    # axis ticks
    ay = bot + 70
    b.append(line(X0, ay, X1, ay, INK, 1.2))
    for d in range(0, DAYS + 1, 7):
        b.append(line(X(d), ay - 4, X(d), ay + 4, INK, 1.2))
        b.append(text(X(d), ay + 20, str(d), 11, SUB, "middle"))
    b.append(text(X1 + 10, ay + 4, "日前", 11, SUB))
    # legend
    lx, ly = 470, 70
    b.append(circle(lx, ly - 5, 7, BLUE, "#ffffff", 2))
    b.append(text(lx + 14, ly, "戻せる復旧ポイント", 12))
    b.append(circle(lx + 160, ly - 5, 6, "#ffffff", RED, 2))
    b.append(text(lx + 174, ly, "侵入後の復旧ポイント", 12))
    b.append(text(lx + 330, ly, "L = 潜伏期間（83 日）", 12, SUB))
    return svg(W, H, "\n".join(b))


# ---------------------------------------------------------------- fig4
def fig_breakdown():
    W, H = 960, 340
    b = []
    b.append(text(40, 44, "91 日の内訳", 20, weight="bold"))
    LX, X0, sc = 40, 150, 7.0

    def X(d):
        return X0 + d * sc

    need = 83
    top, bot = 80, 300
    # stacked need bar
    y, h = 95, 44
    b.append(text(LX, y + 28, "必要な日数", 14, weight="bold"))
    cur = 0
    for d, lab, fill, st in [(60, "潜伏期間 60 日", BLUE_L, BLUE), (15, "調査 15 日", ORANGE_L, ORANGE), (8, "ずれ 8", GRAY_L, SUB)]:
        b.append(rect(X(cur), y, d * sc, h, fill, st, 0, 1.5))
        b.append(text(X(cur) + d * sc / 2, y + 28, lab, 13, INK, "middle", "bold"))
        cur += d
    # generations
    rows = [(10, 70, RED_L, RED, "不足"), (12, 84, ORANGE_L, ORANGE, "余裕 1 日"), (13, 91, GREEN_L, GREEN, "余裕 8 日（採用）")]
    for i, (g, days, fill, st, note) in enumerate(rows):
        yy = 170 + i * 42
        b.append(text(LX, yy + 21, f"週次 {g} 世代", 14, weight="bold"))
        b.append(rect(X(0), yy, days * sc, 30, fill, st, 0, 1.5))
        b.append(text(X(0) + 12, yy + 21, f"保持 {days} 日", 13, INK, "start", "bold"))
        b.append(text(X(days) + 10, yy + 21, note, 13, st, "start", "bold"))
    b.append(line(X(need), top, X(need), bot, RED, 2, dash="6 4"))
    b.append(text(X(need), bot + 18, "必要 83 日", 12, RED, "middle", "bold"))
    return svg(W, H, "\n".join(b))


for name, fn in [("retention-axes", fig_axes), ("dwell-time", fig_dwell),
                 ("weekly-offset", fig_weekly), ("retention-breakdown", fig_breakdown)]:
    with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(fn())
    print(name)
