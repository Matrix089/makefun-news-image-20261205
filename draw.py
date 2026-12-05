# Draws the 5 December 2026 world-news image (1024x1024 PNG).
# Original PIL drawing code: a navy header with the date, six cards in
# a 2x3 grid (one pictogram, one headline, facts and a source line each),
# and a footer with the source summary. No photos, no borrowed art.
from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1024, 1024
PAPER = (247, 245, 239)      # warm off-white page
NAVY = (20, 38, 74)          # header band
INK = (26, 26, 30)           # headline text
BODY = (64, 64, 70)          # body text
MUTED = (120, 116, 108)      # source lines
CARD = (255, 255, 255)       # card face
BORDER = (216, 210, 196)     # card outline
WHITE = (255, 255, 255)

BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


def font(path, size):
    return ImageFont.truetype(path, size, index=0)


F_TITLE = font(BOLD, 46)
F_SUB = font(REG, 20)
F_HEAD = font(BOLD, 27)
F_BODY = font(REG, 21)
F_SRC = font(REG, 16)
F_FOOT = font(REG, 16)

# (accent, headline, body, source line)
STORIES = [
    ("#0E7C7B", "新马领导人峰会签多项协议",
     "黄循财与安华在怡保举行第13届领导人峰会，交换更新1995年柔佛海峡"
     "边界坐标的补充协议，并签署核安全与青年体育合作文件。",
     "来源：Business Times、CNA、PMO Singapore"),
    ("#B3372F", "巴基斯坦矿场遇袭人质被劫",
     "武装分子周六凌晨袭击俾路支省雷科迪克铜金矿营地，劫持多名人质，"
     "包括外籍人员；安全部队正在行动，俾路支解放阵线宣称负责。",
     "来源：Reuters、Straits Times、Geo、Arab News"),
    ("#B97D10", "普京访印：对印供油不间断",
     "普京在新德里与莫迪会谈，承诺对印供油“不间断”；两国同意至2030年"
     "经济合作计划，2024–25年双边贸易额687亿美元。",
     "来源：Financial Express、AFP"),
    ("#3D5A80", "俄导弹夜袭基辅 2死12伤",
     "俄军导弹与无人机夜袭基辅，第聂伯区六栋住宅楼被击中，至少2人死亡、"
     "12人受伤；凌晨时分又传出爆炸声。",
     "来源：Kyiv Independent、APA"),
    ("#6A4C93", "斐济海域6.4级深层地震",
     "斐济海域发生6.4级地震，震源深575公里；当地时间周六上午11时15分，"
     "震感轻微，美国地质调查局定为绿色预警，无海啸威胁。",
     "来源：USGS、Volcano Discovery"),
    ("#2E7D32", "英伟达CEO听证笔录公开",
     "美国议员公开英伟达CEO黄仁勋的听证笔录，内容涉及AI芯片如何流入"
     "中国；黄仁勋12月10日还将出席众议院情报委员会闭门听证。",
     "来源：Reuters、Straits Times"),
]


def wrap(draw, text, fnt, width):
    """Greedy wrap by pixel width; returns a list of lines.
    Never leaves a line starting with punctuation: a leading
    ，、。；：！？）”’ is pulled back onto the previous line."""
    lead = set("，。、；：！？）”’")
    lines, cur = [], ""
    for ch in text:
        if draw.textlength(cur + ch, font=fnt) <= width:
            cur += ch
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    fixed = [lines[0]] if lines else []
    for ln in lines[1:]:
        while ln and ln[0] in lead and fixed:
            fixed[-1] += ln[0]
            ln = ln[1:]
        fixed.append(ln)
    return fixed


def pictogram(draw, kind, x, y, s, accent):
    """A plain geometric pictogram in white on the accent square."""
    if kind == 0:  # two overlapping flags
        draw.rectangle([x + 8, y + 14, x + s - 14, y + s - 12], fill=WHITE)
        draw.rectangle([x + 8, y + 14, x + s - 14, y + 26], fill=(178, 52, 48))
        draw.rectangle([x + 16, y + 30, x + s - 8, y + s - 8], fill=(255, 255, 255),
                       outline=(20, 38, 74), width=2)
        draw.rectangle([x + 16, y + 30, x + s - 8, y + 40], fill=(20, 38, 74))
    elif kind == 1:  # warning triangle
        cx, cy = x + s // 2, y + s // 2
        draw.polygon([(cx, y + 8), (x + s - 8, y + s - 10), (x + 8, y + s - 10)],
                     fill=WHITE)
        draw.rectangle([cx - 3, cy - 12, cx + 3, cy + 8], fill=accent)
        draw.ellipse([cx - 3, cy + 14, cx + 3, cy + 20], fill=accent)
    elif kind == 2:  # oil drop
        cx = x + s // 2
        draw.polygon([(cx, y + 8), (x + s - 12, y + s // 2 + 4),
                      (x + 12, y + s // 2 + 4)], fill=WHITE)
        draw.ellipse([x + 12, y + s // 2 - 4, x + s - 12, y + s - 10], fill=WHITE)
    elif kind == 3:  # blast starburst over rooftops
        cx, cy = x + s // 2, y + s // 2 - 6
        pts = []
        for i in range(16):
            ang = 3.14159 * i / 8
            r = 24 if i % 2 == 0 else 11
            pts.append((cx + r * math.cos(ang),
                        cy + r * math.sin(ang)))
        draw.polygon(pts, fill=WHITE)
        draw.rectangle([x + 8, y + s - 18, x + 24, y + s - 8], fill=WHITE)
        draw.rectangle([x + 28, y + s - 22, x + 44, y + s - 8], fill=WHITE)
        draw.rectangle([x + 48, y + s - 16, x + s - 8, y + s - 8], fill=WHITE)
    elif kind == 4:  # seismograph zigzag
        pts = [(x + 6, y + s // 2), (x + 16, y + s // 2),
               (x + 22, y + 12), (x + 28, y + s - 12), (x + 34, y + 18),
               (x + 40, y + s - 16), (x + 46, y + s // 2), (x + s - 6, y + s // 2)]
        draw.line(pts, fill=WHITE, width=4, joint="curve")
    else:  # microchip
        draw.rectangle([x + 14, y + 14, x + s - 14, y + s - 14],
                       outline=WHITE, width=3)
        draw.rectangle([x + 24, y + 24, x + s - 24, y + s - 24], fill=WHITE)
        for t in (22, 32, 42):
            draw.line([x + t, y + 6, x + t, y + 14], fill=WHITE, width=3)
            draw.line([x + t, y + s - 14, x + t, y + s - 6], fill=WHITE, width=3)
            draw.line([x + 6, y + t, x + 14, y + t], fill=WHITE, width=3)
            draw.line([x + s - 14, y + t, x + s - 6, y + t], fill=WHITE, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- header ---
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=(201, 162, 39))
    d.text((28, 16), "2026年12月5日 星期六", font=F_TITLE, fill=WHITE)
    d.text((28, 76), "SATURDAY 5 DECEMBER 2026  ·  WORLD NEWS IN ONE IMAGE",
           font=F_SUB, fill=(205, 212, 228))

    # --- cards: 2 columns x 3 rows ---
    margin, gutter = 28, 20
    top, bottom = 140, 940
    cw = (W - margin * 2 - gutter) // 2
    ch = (bottom - top - gutter * 2) // 3
    for i, (accent, head, body, src) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (cw + gutter)
        y0 = top + row * (ch + gutter)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=10,
                            fill=CARD, outline=BORDER, width=2)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + 8], radius=4, fill=accent)
        # icon square
        ix, iy, s = x0 + 18, y0 + 22, 64
        d.rounded_rectangle([ix, iy, ix + s, iy + s], radius=8, fill=accent)
        pictogram(d, i, ix, iy, s, accent)
        # headline, wrapped to the right of the icon
        hx = ix + s + 14
        hw = x0 + cw - 18 - hx
        lines = wrap(d, head, F_HEAD, hw)
        ty = iy + 2
        for ln in lines:
            d.text((hx, ty), ln, font=F_HEAD, fill=INK)
            ty += 32
        # body text, full card width
        bx, bw = x0 + 18, cw - 36
        by = y0 + 100
        for ln in wrap(d, body, F_BODY, bw):
            d.text((bx, by), ln, font=F_BODY, fill=BODY)
            by += 28
        # source line pinned near the card bottom
        d.text((bx, y0 + ch - 30), src, font=F_SRC, fill=MUTED)

    # --- footer ---
    d.text((28, 956),
           "六条新闻均经至少两个独立信源核实 · 图片由 PIL 原创绘制",
           font=F_FOOT, fill=BODY)
    d.text((28, 982),
           "Sources: Business Times · CNA · Reuters · Straits Times · Geo · Arab News · "
           "Financial Express · AFP · Kyiv Independent · APA · USGS",
           font=F_FOOT, fill=MUTED)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
