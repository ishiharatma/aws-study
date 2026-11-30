"""Generate SVG figures for backup-overview / backup-advanced articles.

使い方（リポジトリのルートで実行）:
    python tools/gen_backup_basics_svgs.py images

images/backup-overview/ と images/backup-advanced/ に SVG を出力する。
PNG への書き出しは tools/gen_backup_retention_svgs.py の説明と同じ手順（Edge のヘッドレスモード）で、
サイズは FIGS の (幅, 高さ) を使う。
"""
import os
import sys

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
PURPLE = "#7c3aed"
PURPLE_L = "#ede9fe"
GRAY_L = "#f3f4f6"


def svg(w, h, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" font-family="{FONT}">\n'
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
        '<defs>'
        f'<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker>'
        f'<marker id="arrInk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>'
        f'<marker id="arrBlue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{BLUE}"/></marker>'
        f'<marker id="arrPurple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{PURPLE}"/></marker>'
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


def path(d, stroke=LINE, sw=1.5, marker=None, dash=None):
    m = f' marker-end="url(#{marker})"' if marker else ""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}"{m}{da}/>'


def circle(x, y, r, fill, stroke="none", sw=2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def bracket(x1, x2, y, color, up=True):
    t = -8 if up else 8
    return path(f"M{x1},{y - t} L{x1},{y} L{x2},{y} L{x2},{y - t}", color, 2)


# ---------------------------------------------------------------- overview 1
def fig_components():
    W, H = 1000, 420
    b = [text(40, 44, "AWS Backup の構成要素", 20, weight="bold")]
    # resources
    b.append(rect(40, 100, 150, 250, GRAY_L, LINE, 8))
    b.append(text(115, 128, "保護対象のリソース", 13, INK, "middle", "bold"))
    for i, r in enumerate(["EC2 / EBS", "RDS / Aurora", "S3", "DynamoDB", "EFS など"]):
        b.append(rect(58, 145 + i * 40, 114, 30, "#ffffff", LINE, 4, 1))
        b.append(text(115, 165 + i * 40, r, 12, INK, "middle"))
    # plan
    b.append(rect(240, 90, 250, 270, BLUE_L, BLUE, 8))
    b.append(text(365, 118, "バックアッププラン", 15, BLUE, "middle", "bold"))
    b.append(rect(258, 132, 214, 128, "#ffffff", BLUE, 6, 1))
    b.append(text(272, 154, "ルール", 13, BLUE, "start", "bold"))
    for i, s in enumerate(["スケジュール・バックアップウィンドウ", "保持期間（日数）", "ライフサイクル", "コピー先"]):
        b.append(text(272, 178 + i * 22, "・" + s, 12))
    b.append(rect(258, 272, 214, 72, "#ffffff", BLUE, 6, 1))
    b.append(text(272, 294, "リソースの割り当て", 13, BLUE, "start", "bold"))
    b.append(text(272, 318, "・リソースタイプ、ID、タグ", 12))
    b.append(path("M258,308 L190,308", BLUE, 1.5, "arrBlue", "5 4"))
    b.append(text(224, 300, "選択", 11, BLUE, "middle"))
    # vault
    vx = 560
    b.append(rect(vx, 90, 200, 270, GREEN_L, GREEN, 8))
    b.append(text(vx + 100, 118, "バックアップボールト", 15, GREEN, "middle", "bold"))
    b.append(text(vx + 100, 138, "KMS で暗号化", 12, SUB, "middle"))
    for i in range(3):
        b.append(rect(vx + 24, 154 + i * 34, 152, 26, "#ffffff", GREEN, 4, 1))
        b.append(text(vx + 100, 172 + i * 34, "復旧ポイント", 12, INK, "middle"))
    b.append(text(vx + 100, 274, "ライフサイクル", 12, SUB, "middle"))
    b.append(rect(vx + 18, 284, 70, 30, ORANGE_L, ORANGE, 4, 1))
    b.append(text(vx + 53, 304, "ウォーム", 12, INK, "middle"))
    b.append(rect(vx + 112, 284, 70, 30, BLUE_L, BLUE, 4, 1))
    b.append(text(vx + 147, 304, "コールド", 12, INK, "middle"))
    b.append(line(vx + 90, 299, vx + 110, 299, INK, 1.2, marker="arrInk"))
    b.append(text(vx + 100, 340, "期限が来たら自動で削除", 12, SUB, "middle"))
    b.append(line(490, 200, vx - 4, 200, INK, 2, marker="arrInk"))
    b.append(text(525, 190, "取得", 12, INK, "middle"))
    # copy
    cx = 820
    b.append(rect(cx, 130, 150, 190, GREEN_L, GREEN, 8, 1.5, "6 4"))
    b.append(text(cx + 75, 162, "コピー先の", 13, GREEN, "middle", "bold"))
    b.append(text(cx + 75, 182, "ボールト", 13, GREEN, "middle", "bold"))
    b.append(text(cx + 75, 206, "別リージョン", 12, SUB, "middle"))
    b.append(text(cx + 75, 224, "（別アカウントも可）", 12, SUB, "middle"))
    b.append(rect(cx + 18, 244, 114, 26, "#ffffff", GREEN, 4, 1))
    b.append(text(cx + 75, 262, "復旧ポイント", 12, INK, "middle"))
    b.append(line(760, 225, cx - 4, 225, INK, 2, marker="arrInk"))
    b.append(text(790, 215, "コピー", 12, INK, "middle"))
    b.append(text(40, H - 22, "※ 復元は既存のリソースを上書きせず、復旧ポイントから新しいリソースを作成する", 12, SUB))
    return svg(W, H, "\n".join(b))


# ---------------------------------------------------------------- overview 2
def fig_pitr_copy():
    W, H = 980, 360
    b = [text(40, 44, "PITR をコピーすると、コピー先で戻せる時点はスナップショットのみ", 20, weight="bold")]
    X0, X1 = 230, 920
    days = 7
    sc = (X1 - X0) / days
    target = X0 + 4.6 * sc
    ya, yb = 140, 260
    b.append(text(40, ya + 5, "コピー元（東京）", 15, weight="bold"))
    b.append(text(40, ya + 25, "継続的バックアップ", 12, SUB))
    b.append(line(X0, ya, X1, ya, LINE, 2))
    b.append(rect(X0, ya - 9, X1 - X0, 18, BLUE_L, BLUE, 4, 1.5))
    b.append(text(X0 + 2 * sc, ya - 22, "保持期間内の任意の時点に 1 秒単位で戻せる", 13, BLUE, "middle", "bold"))
    b.append(text(40, yb + 5, "コピー先（大阪など）", 15, weight="bold"))
    b.append(text(40, yb + 25, "コピーされたスナップショット", 12, SUB))
    b.append(line(X0, yb, X1, yb, LINE, 2))
    for d in range(days + 1):
        b.append(circle(X0 + d * sc, yb, 8, BLUE, "#ffffff", 2))
    b.append(text(X0 + 0.5 * sc, yb + 34, "スナップショットの取得時点だけ", 12, BLUE, "middle"))
    # target
    b.append(line(target, 80, target, yb + 50, RED, 2, "6 4"))
    b.append(text(target, 76, "戻したい時点", 13, RED, "middle", "bold", halo=True))
    b.append(circle(target, ya, 7, "#ffffff", RED, 2.5))
    b.append(text(target + 12, ya + 28, "そのまま戻せる", 12, GREEN, "start", "bold", halo=True))
    prev = X0 + 4 * sc
    b.append(circle(prev, yb, 10, "#ffffff", GREEN, 3))
    b.append(bracket(prev, target, yb - 22, RED))
    b.append(text(target + 10, yb - 28, "失われる差分", 12, RED, "start", "bold", halo=True))
    b.append(text(prev, yb + 34, "直前の点に戻す", 12, GREEN, "middle", "bold", halo=True))
    b.append(text(40, H - 18, "※ コピー先の RPO はスナップショットの取得間隔で決まる", 12, SUB))
    return svg(W, H, "\n".join(b))


# ---------------------------------------------------------------- overview 3
def fig_rpo_rto():
    W, H = 900, 280
    b = [text(40, 44, "RPO と RTO", 20, weight="bold")]
    y = 160
    xb, xf, xr = 180, 430, 760
    b.append(line(60, y, 860, y, INK, 1.5, marker="arrInk"))
    b.append(text(860, y + 26, "時間", 12, SUB, "end"))
    b.append(rect(xb, y - 70, xf - xb, 30, RED_L, rx=4))
    b.append(text((xb + xf) / 2, y - 50, "RPO：失われるデータの範囲", 14, RED, "middle", "bold"))
    b.append(rect(xf, y - 70, xr - xf, 30, ORANGE_L, rx=4))
    b.append(text((xf + xr) / 2, y - 50, "RTO：業務が止まっている時間", 14, ORANGE, "middle", "bold"))
    b.append(bracket(xb, xf, y - 30, RED))
    b.append(bracket(xf, xr, y - 30, ORANGE))
    b.append(circle(xb, y, 9, BLUE, "#ffffff", 2))
    b.append(text(xb, y + 32, "最後のバックアップ", 13, BLUE, "middle", "bold"))
    b.append(circle(xf, y, 9, RED, "#ffffff", 2))
    b.append(text(xf, y + 32, "障害の発生", 13, RED, "middle", "bold"))
    b.append(circle(xr, y, 9, GREEN, "#ffffff", 2))
    b.append(text(xr, y + 32, "業務の再開", 13, GREEN, "middle", "bold"))
    b.append(text(40, H - 22, "※ バックアップの間隔を短くすると RPO が、復旧の手順を自動化すると RTO が短くなる", 12, SUB))
    return svg(W, H, "\n".join(b))


# ---------------------------------------------------------------- advanced 1
def fig_multi_account():
    W, H = 1090, 560
    b = [text(40, 44, "複数アカウントでのバックアップ構成", 20, weight="bold")]
    # org frame
    b.append(rect(20, 70, 790, 460, "none", LINE, 10, 1.5, "8 5"))
    b.append(text(36, 94, "AWS Organizations", 13, SUB, "start", "bold"))
    # mgmt
    b.append(rect(80, 110, 300, 80, PURPLE_L, PURPLE, 8))
    b.append(text(230, 140, "管理アカウント / 委任管理者", 14, PURPLE, "middle", "bold"))
    b.append(text(230, 166, "バックアップポリシー（JSON）", 13, INK, "middle"))
    # trunk
    b.append(path("M80,150 L56,150 L56,445 L76,445", PURPLE, 1.8, "arrPurple"))
    b.append(path("M56,305 L76,305", PURPLE, 1.8, "arrPurple"))
    b.append(text(92, 220, "ポリシーでプランを配布（ID が orgs/ で始まる）", 12, PURPLE, "start", "bold"))
    b.append(text(92, 238, "ボールトは CloudFormation などで事前に配布", 12, SUB))
    # members
    for i, (nm, y) in enumerate([("メンバーアカウント A", 255), ("メンバーアカウント B", 395)]):
        b.append(rect(80, y, 300, 110, GRAY_L, LINE, 8))
        b.append(text(96, y + 24, nm, 13, INK, "start", "bold"))
        b.append(rect(96, y + 40, 120, 52, BLUE_L, BLUE, 6, 1))
        b.append(text(156, y + 62, "プラン", 12, BLUE, "middle", "bold"))
        b.append(text(156, y + 80, "変更不可", 11, SUB, "middle"))
        b.append(rect(240, y + 40, 124, 52, GREEN_L, GREEN, 6, 1))
        b.append(text(302, y + 62, "ボールト", 12, GREEN, "middle", "bold"))
        b.append(text(302, y + 80, "復旧ポイント", 11, SUB, "middle"))
    # backup account
    bx = 520
    b.append(rect(bx, 200, 260, 300, GRAY_L, LINE, 8))
    b.append(text(bx + 16, 226, "バックアップ用アカウント", 13, INK, "start", "bold"))
    b.append(rect(bx + 16, 244, 228, 80, GREEN_L, GREEN, 6, 1))
    b.append(text(bx + 130, 270, "コピー先ボールト", 13, GREEN, "middle", "bold"))
    b.append(text(bx + 130, 292, "アクセスポリシーで", 11, SUB, "middle"))
    b.append(text(bx + 130, 308, "コピー元からの書き込みを許可", 11, SUB, "middle"))
    b.append(rect(bx + 16, 370, 228, 110, RED_L, RED, 6, 1.5))
    b.append(text(bx + 130, 396, "論理エアギャップボールト", 13, RED, "middle", "bold"))
    b.append(text(bx + 130, 420, "コンプライアンスモードの", 11, SUB, "middle"))
    b.append(text(bx + 130, 436, "Vault Lock が自動で適用", 11, SUB, "middle"))
    b.append(text(bx + 130, 460, "最小保持 7 日", 11, SUB, "middle"))
    # copy arrows
    b.append(path(f"M364,321 C440,321 440,284 {bx + 12},284", INK, 2, "arrInk"))
    b.append(path(f"M364,461 C440,461 440,425 {bx + 12},425", INK, 2, "arrInk"))
    b.append(text(448, 270, "クロスアカウント", 12, INK, "middle", "bold", halo=True))
    b.append(text(448, 286, "コピー", 12, INK, "middle", "bold", halo=True))
    b.append(text(448, 410, "コピー", 12, INK, "middle", "bold", halo=True))
    # recovery
    rx = 880
    b.append(rect(rx, 360, 190, 130, GRAY_L, LINE, 8))
    b.append(text(rx + 95, 388, "復旧用アカウント", 13, INK, "middle", "bold"))
    b.append(text(rx + 95, 414, "閲覧と復元ができる", 12, INK, "middle"))
    b.append(text(rx + 95, 434, "コピーはできない", 12, INK, "middle"))
    b.append(text(rx + 95, 466, "別の Organization も可", 11, SUB, "middle"))
    b.append(line(bx + 244, 425, rx - 4, 425, RED, 2, "6 4", "arrInk"))
    b.append(text((bx + 244 + rx) / 2, 395, "AWS RAM", 12, RED, "middle", "bold", halo=True))
    b.append(text((bx + 244 + rx) / 2, 413, "で共有", 12, RED, "middle", "bold", halo=True))
    return svg(W, H, "\n".join(b))


# ---------------------------------------------------------------- advanced 2
def fig_vault_lock():
    W, H = 980, 345
    b = [text(40, 44, "Vault Lock の 2 つのモード", 20, weight="bold")]
    X0, X1 = 200, 930
    xs = X0
    xg = X0 + 220
    ya, yb = 130, 240
    b.append(line(X0, 80, X0, yb + 40, INK, 1.5))
    b.append(text(X0, 74, "Vault Lock を設定", 13, INK, "middle", "bold"))
    # governance
    b.append(text(40, ya + 5, "ガバナンス", 15, weight="bold"))
    b.append(rect(xs, ya - 18, X1 - xs, 36, ORANGE_L, ORANGE, 4))
    b.append(text((xs + X1) / 2, ya + 5, "十分な IAM 権限があれば、いつでも解除・変更できる", 13, INK, "middle", "bold"))
    # compliance
    b.append(text(40, yb + 5, "コンプライアンス", 15, weight="bold"))
    b.append(rect(xs, yb - 18, xg - xs, 36, ORANGE_L, ORANGE, 4))
    b.append(text((xs + xg) / 2, yb + 5, "猶予期間（最小 3 日）", 13, INK, "middle", "bold"))
    b.append(rect(xg, yb - 18, X1 - xg, 36, RED_L, RED, 4))
    b.append(text((xg + X1) / 2, yb + 5, "AWS を含め誰も解除・変更できない（元に戻せない）", 13, RED, "middle", "bold"))
    b.append(line(xg, yb - 40, xg, yb + 40, RED, 2.5))
    b.append(text(xg, yb - 46, "ロック確定", 13, RED, "middle", "bold"))
    b.append(text((xs + xg) / 2, yb + 40, "この間は解除・変更できる", 12, SUB, "middle"))
    b.append(text(40, H - 18, "※ ロックが有効な間は、ボールト内の復旧ポイントを保持期間が終わるまで削除できない", 12, SUB))
    return svg(W, H, "\n".join(b))


FIGS = [
    ("backup-overview", "components", fig_components, (1000, 420)),
    ("backup-overview", "pitr-copy", fig_pitr_copy, (980, 360)),
    ("backup-overview", "rpo-rto", fig_rpo_rto, (900, 280)),
    ("backup-advanced", "multi-account", fig_multi_account, (1090, 560)),
    ("backup-advanced", "vault-lock-modes", fig_vault_lock, (980, 345)),
]

if __name__ == "__main__":
    out = sys.argv[1]
    for d, name, fn, _ in FIGS:
        os.makedirs(os.path.join(out, d), exist_ok=True)
        with open(os.path.join(out, d, name + ".svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(fn())
        print(f"{d}/{name}")
