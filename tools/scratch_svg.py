"""SVG 造型工具：畫圖小幫手，以及讓 Scratch 造型編輯器和舞台顯示一致的轉換。

重點：Scratch 造型編輯器不支援 <rect rx>（圓角）與 <text>（文字置中、paint-order）。
所有造型在打包前都要經過 editor_safe()；文字一律用 text_svg() 轉成路徑。
"""
import math, re, glob

K = "#2A1B3D"   # 預設外框顏色


def svg(inner, w, h):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>\n'


def inner_of(svg_text):
    """取出 <svg> 裡面的內容（用來把背景疊進別的造型）。"""
    return svg_text[svg_text.index(">", svg_text.index("<svg")) + 1:svg_text.rindex("</svg>")]


def st(w=3, col=K):
    return f' stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def star_path(cx, cy, r1, r2, n=5, rot=-90):
    pts = []
    for k in range(n * 2):
        r = r1 if k % 2 == 0 else r2
        a = math.radians(rot + k * 180 / n)
        pts.append(f"{cx + r*math.cos(a):.1f} {cy + r*math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


def face(cx, cy, s=1.0, angry=True):
    """可愛小臉：兩個眼睛＋嘴巴；angry=True 會加生氣眉毛。"""
    out = (f'<circle cx="{cx-6*s:.1f}" cy="{cy}" r="{3.6*s:.1f}" fill="{K}"/><circle cx="{cx+6*s:.1f}" cy="{cy}" r="{3.6*s:.1f}" fill="{K}"/>'
           f'<circle cx="{cx-5*s:.1f}" cy="{cy-1.3*s:.1f}" r="{1.3*s:.1f}" fill="#fff"/><circle cx="{cx+7*s:.1f}" cy="{cy-1.3*s:.1f}" r="{1.3*s:.1f}" fill="#fff"/>')
    if angry:
        out += f'<path d="M{cx-12*s:.1f} {cy-9*s:.1f} L{cx-3*s:.1f} {cy-5*s:.1f} M{cx+12*s:.1f} {cy-9*s:.1f} L{cx+3*s:.1f} {cy-5*s:.1f}" fill="none"{st(3*s)}/>'
        out += f'<path d="M{cx-5*s:.1f} {cy+9*s:.1f} Q{cx} {cy+5*s:.1f} {cx+5*s:.1f} {cy+9*s:.1f}" fill="none"{st(2.4*s)}/>'
    else:
        out += f'<path d="M{cx-5*s:.1f} {cy+6*s:.1f} Q{cx} {cy+11*s:.1f} {cx+5*s:.1f} {cy+6*s:.1f}" fill="none"{st(2.4*s)}/>'
    return out


def burst(c1="#FFB33B", c2="#FFF3A6", c3="#FFFFFF"):
    """64x64 爆炸造型。"""
    return svg(f'<path d="{star_path(32, 32, 30, 13, 8, -90)}" fill="{c1}"/>'
               f'<path d="{star_path(32, 32, 18, 8, 8, -67)}" fill="{c2}"/><circle cx="32" cy="32" r="5" fill="{c3}"/>', 64, 64)


# ---------- 圓角長方形 → 路徑 ----------
def _round_rect_path(m):
    attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(0)))
    rx = float(attrs.get("rx", 0) or 0)
    if rx <= 0:
        return m.group(0)
    x, y = float(attrs.get("x", 0)), float(attrs.get("y", 0))
    w, h = float(attrs["width"]), float(attrs["height"])
    r = min(rx, w / 2, h / 2)
    k = r * 0.4477
    d = (f"M{x+r:.2f} {y:.2f} H{x+w-r:.2f} C{x+w-k:.2f} {y:.2f} {x+w:.2f} {y+k:.2f} {x+w:.2f} {y+r:.2f} "
         f"V{y+h-r:.2f} C{x+w:.2f} {y+h-k:.2f} {x+w-k:.2f} {y+h:.2f} {x+w-r:.2f} {y+h:.2f} "
         f"H{x+r:.2f} C{x+k:.2f} {y+h:.2f} {x:.2f} {y+h-k:.2f} {x:.2f} {y+h-r:.2f} "
         f"V{y+r:.2f} C{x:.2f} {y+k:.2f} {x+k:.2f} {y:.2f} {x+r:.2f} {y:.2f} Z")
    rest = " ".join(f'{a}="{v}"' for a, v in attrs.items() if a not in ("x", "y", "width", "height", "rx", "ry"))
    return f'<path d="{d}" {rest}/>'


def editor_safe(data):
    """打包前一定要呼叫：把圓角長方形轉成路徑。回傳 bytes。"""
    txt = data.decode() if isinstance(data, bytes) else data
    assert "<text" not in txt, "造型裡有 <text>，請改用 text_svg() 轉成路徑"
    return re.sub(r"<rect\b[^>]*/>", _round_rect_path, txt).encode()


# ---------- 文字 → 路徑 ----------
_FONTS = {}


def _font(weight):
    """weight: 'black' 粗體標題 / 'regular' 內文。使用系統的 Noto Sans CJK（繁中）。"""
    if weight in _FONTS:
        return _FONTS[weight]
    from fontTools.ttLib import TTCollection
    name = "Black" if weight == "black" else "Regular"
    cands = glob.glob(f"/usr/share/fonts/**/NotoSansCJK-{name}.ttc", recursive=True)
    assert cands, f"找不到 NotoSansCJK-{name}.ttc，請安裝 Noto CJK 字型"
    coll = TTCollection(cands[0])
    font = next((f for f in coll.fonts if any("TC" in str(n) for n in f["name"].names if n.nameID in (1, 4))), coll.fonts[0])
    _FONTS[weight] = font
    return font


def text_d(text, size, cx, baseline, weight="black"):
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    font = _font(weight)
    cmap, gs, hmtx = font.getBestCmap(), font.getGlyphSet(), font["hmtx"]
    scale = size / font["head"].unitsPerEm
    names = [cmap.get(ord(ch), ".notdef") for ch in text]
    x = cx - sum(hmtx[n][0] for n in names) * scale / 2
    d = ""
    for n in names:
        pen = SVGPathPen(gs)
        gs[n].draw(TransformPen(pen, (scale, 0, 0, -scale, x, baseline)))
        d += pen.getCommands()
        x += hmtx[n][0] * scale
    return d


def text_svg(text, size, cx, baseline, fill, outline=0, weight="black"):
    """置中文字（已轉成路徑）。outline>0 時先畫黑色粗外框再疊上填色。"""
    d = text_d(text, size, cx, baseline, weight)
    out = f'<path d="{d}" fill="{K}" stroke="{K}" stroke-width="{outline}" stroke-linejoin="round"/>' if outline else ""
    return out + f'<path d="{d}" fill="{fill}"/>'
