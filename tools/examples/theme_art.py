"""範例：太空、海底兩種主題的原創造型（主角朝右畫，260x220、中心 130,110；其他 64x64）。

用法：from examples.theme_art import SPACE, OCEAN
每個主題是一個 dict：player（兩個造型）、enemies（兩個）、burst、bullet（24x42，中心 12,14）、
items（兩個）、backdrop（480x360），以及各造型的名稱。
換主題時「角色名稱、造型順序、+5/+3、爆炸」都不要改，教學網頁才能共用。
"""
import math, random, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scratch_svg import svg, st, face, star_path, burst, K

# =================================================================
# 太空
# =================================================================
def space_player(f):
    flame = ("M82 96 Q40 92 14 110 Q40 128 82 124 Z" if f == 0 else "M82 100 Q52 98 34 110 Q52 122 82 120 Z")
    inner = ("M82 102 Q56 100 38 110 Q56 120 82 118 Z" if f == 0 else "M82 104 Q64 103 52 110 Q64 117 82 116 Z")
    return svg(
        f'<path d="{flame}" fill="#FF9A1F"/><path d="{inner}" fill="#FFE36B"/>'
        f'<path d="M98 76 L78 44 Q96 44 124 74 Z" fill="#E8413A"{st()}/>'
        f'<path d="M98 144 L78 176 Q96 176 124 146 Z" fill="#E8413A"{st()}/>'
        f'<path d="M70 92 L86 92 L86 128 L70 128 Z" fill="#8E93B8"{st()}/>'
        f'<path d="M84 82 Q84 70 98 70 L168 70 Q212 74 226 110 Q212 146 168 150 L98 150 Q84 150 84 138 Z" fill="#F4F6FF"{st()}/>'
        f'<path d="M176 71 Q212 76 226 110 Q212 144 176 149 Q192 110 176 71 Z" fill="#E8413A"{st()}/>'
        f'<path d="M104 72 L104 148" fill="none"{st(6, "#7FD3FF")}/>'
        f'<circle cx="142" cy="110" r="23" fill="#7FD3FF"{st()}/>'
        f'<circle cx="142" cy="113" r="13" fill="#B8F27A"{st(2.5)}/>'
        '<circle cx="137" cy="111" r="2.4" fill="#2A1B3D"/><circle cx="147" cy="111" r="2.4" fill="#2A1B3D"/>'
        f'<path d="M138 117 Q142 120 146 117" fill="none"{st(2)}/>'
        f'<path d="M142 100 L142 94" fill="none"{st(2)}/><circle cx="142" cy="92" r="2.5" fill="#FF8FB1"/>'
        '<path d="M126 98 Q132 92 140 92" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>', 260, 220)


SPACE = {
    "player": [space_player(0), space_player(1)],
    "player_names": ["太空船1", "太空船2"],
    "enemies": [
        svg(f'<ellipse cx="32" cy="40" rx="29" ry="11" fill="#9B8CFF"{st()}/>'
            f'<path d="M16 36 Q16 12 32 12 Q48 12 48 36 Z" fill="#B8F0FF" fill-opacity="0.9"{st()}/>'
            f'<circle cx="32" cy="28" r="10" fill="#7CE07A"{st(2)}/>' + face(32, 28, 0.6)
            + '<circle cx="14" cy="42" r="3" fill="#FFE36B"/><circle cx="32" cy="46" r="3" fill="#FFE36B"/><circle cx="50" cy="42" r="3" fill="#FFE36B"/>', 64, 64),
        svg('<path d="M20 22 Q14 6 22 0 Q28 10 32 16 Q36 4 44 2 Q46 14 44 22 Z" fill="#FF9A1F"/>'
            f'<path d="M10 34 L18 16 L36 12 L52 20 L56 38 L46 54 L26 56 L12 48 Z" fill="#9C8577"{st()}/>'
            '<circle cx="20" cy="44" r="4" fill="#7E6A5E"/><circle cx="46" cy="30" r="3" fill="#7E6A5E"/>' + face(32, 36, 0.9), 64, 64)],
    "enemy_names": ["外星飛碟", "憤怒隕石"],
    "burst": burst("#9B8CFF", "#7FD3FF"),
    "bullet": svg(f'<path d="M7 6 Q12 -1 17 6 L17 30 Q12 36 7 30 Z" fill="#7FF6FF"{st(2, "#1C8BB8")}/>'
                  '<path d="M10 6 Q12 3 14 6 L14 28 Q12 31 10 28 Z" fill="#FFFFFF"/>'
                  '<path d="M9 34 L15 34 L12 42 Z" fill="#7FF6FF" fill-opacity="0.6"/>', 24, 42),
    "items": [
        svg(f'<path d="{star_path(32, 34, 28, 13)}" fill="#FFD23A"{st()}/>' + face(32, 36, 0.8, angry=False), 64, 64),
        svg(f'<path d="M32 4 L52 22 L32 60 L12 22 Z" fill="#7FD3FF"{st()}/>'
            f'<path d="M12 22 L52 22 M24 22 L32 60 L40 22 M24 22 L32 4 L40 22" fill="none"{st(2)}/>'
            '<path d="M18 20 L28 10" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>', 64, 64)],
    "item_names": ["幸運星", "能量水晶"],
}


def space_backdrop():
    random.seed(3)
    s = []
    for i, c in enumerate(["#0B1030", "#121845", "#1A1F55", "#232766", "#2C2E77"]):
        s.append(f'<rect x="0" y="{i*72}" width="480" height="73" fill="{c}"/>')
    s.append('<ellipse cx="120" cy="140" rx="150" ry="70" fill="#9B5CFF" fill-opacity="0.18"/>')
    s.append('<ellipse cx="360" cy="230" rx="160" ry="60" fill="#3CC8FF" fill-opacity="0.12"/>')
    for _ in range(90):
        x, y = random.uniform(0, 480), random.uniform(0, 320)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([0.8, 1.1, 1.5, 2])}" fill="#FFFFFF" fill-opacity="{random.uniform(.5, 1):.2f}"/>')
    for x, y in [(60, 40), (300, 70), (430, 170), (180, 210)]:
        s.append(f'<path d="{star_path(x, y, 7, 2, 4, -90)}" fill="#FFF6C8"/>')
    s += ['<ellipse cx="390" cy="78" rx="62" ry="16" fill="none" stroke="#FFD3A0" stroke-width="7" transform="rotate(-15 390 78)"/>',
          '<circle cx="390" cy="78" r="38" fill="#FF9F6B"/>',
          '<path d="M356 70 Q390 60 424 70 M354 86 Q390 96 426 86" fill="none" stroke="#E8784A" stroke-width="5" stroke-linecap="round"/>',
          '<path d="M330 92 A62 16 0 0 0 452 64" fill="none" stroke="#FFD3A0" stroke-width="7" transform="rotate(-15 390 78)"/>',
          '<circle cx="70" cy="120" r="18" fill="#7CE0B0"/><circle cx="64" cy="114" r="5" fill="#5CC096"/>',
          '<path d="M0 330 Q60 318 120 326 Q200 336 260 324 Q340 312 400 324 Q450 332 480 326 L480 360 L0 360 Z" fill="#8E93B8"/>',
          '<ellipse cx="70" cy="342" rx="22" ry="6" fill="#7479A0"/><ellipse cx="250" cy="346" rx="30" ry="7" fill="#7479A0"/>'
          '<ellipse cx="400" cy="340" rx="18" ry="5" fill="#7479A0"/>']
    return svg("".join(s), 480, 360)


SPACE["backdrop"] = space_backdrop()
SPACE["backdrop_name"] = "外太空"


# =================================================================
# 海底
# =================================================================
def sub_player(f):
    prop = ('<ellipse cx="52" cy="110" rx="6" ry="24" fill="#FF9A1F" stroke="#2A1B3D" stroke-width="3"/>' if f == 0 else
            '<ellipse cx="52" cy="110" rx="6" ry="9" fill="#FF9A1F" stroke="#2A1B3D" stroke-width="3"/>')
    bubbles = ([(36, 84, 6), (24, 70, 4), (30, 132, 5)] if f == 0 else [(34, 92, 4), (20, 78, 6), (26, 140, 4)])
    return svg(
        "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" fill-opacity="0.8" stroke="#7FD3FF" stroke-width="2"/>' for x, y, r in bubbles)
        + f'<path d="M58 110 L72 110" fill="none"{st(5)}/>' + prop
        + f'<path d="M118 72 L118 54 Q118 46 128 46 L158 46 Q166 46 166 56 L166 72 Z" fill="#FFC93C"{st()}/>'
        + f'<path d="M150 46 L150 30 L170 30" fill="none"{st(5)}/><path d="M150 46 L150 30 L170 30" fill="none"{st(2, "#B8BCD0")}/>'
        + f'<ellipse cx="142" cy="112" rx="72" ry="42" fill="#FFD23A"{st()}/>'
        + '<path d="M84 132 Q142 158 200 132" fill="none" stroke="#E0A800" stroke-width="5" stroke-linecap="round"/>'
        + "".join(f'<circle cx="{x}" cy="108" r="12" fill="#7FD3FF"{st(3)}/><path d="M{x-6} 104 Q{x-2} 99 {x+2} 100" stroke="#FFFFFF" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
                  for x in (118, 150))
        + f'<circle cx="186" cy="108" r="14" fill="#7FD3FF"{st(3)}/>' + face(186, 108, 0.7, angry=False), 260, 220)


OCEAN = {
    "player": [sub_player(0), sub_player(1)],
    "player_names": ["小潛艇1", "小潛艇2"],
    "enemies": [
        svg("".join(f'<path d="M{32+24*math.cos(math.radians(a)):.1f} {34+24*math.sin(math.radians(a)):.1f} L{32+31*math.cos(math.radians(a)):.1f} {34+31*math.sin(math.radians(a)):.1f}" fill="none"{st(3)}/>' for a in range(0, 360, 30))
            + f'<circle cx="32" cy="34" r="24" fill="#FFB84A"{st()}/>'
            + '<path d="M14 42 Q32 58 50 42 Q46 54 32 56 Q18 54 14 42 Z" fill="#FFE6B0"/>' + face(32, 32, 1.0), 64, 64),
        svg("".join(f'<path d="M{x} 36 Q{x+5} 46 {x} 54 Q{x-5} 60 {x} 64" fill="none"{st(3, "#E86AB0")}/>' for x in (18, 28, 38, 48))
            + f'<path d="M6 38 Q6 6 32 6 Q58 6 58 38 Q52 34 46 38 Q40 34 32 38 Q24 34 18 38 Q12 34 6 38 Z" fill="#FF9EDB" fill-opacity="0.95"{st()}/>'
            + face(32, 24, 0.9), 64, 64)],
    "enemy_names": ["生氣河豚", "暴躁水母"],
    "burst": svg("".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E6FBFF" stroke="#7FD3FF" stroke-width="3"/>'
                         for x, y, r in [(32, 32, 14), (14, 18, 7), (50, 16, 8), (12, 46, 6), (52, 48, 7), (32, 6, 5), (32, 58, 5)])
                 + '<path d="M26 26 Q30 22 34 24" stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round"/>', 64, 64),
    "bullet": svg(f'<circle cx="12" cy="13" r="10" fill="#E6FBFF" fill-opacity="0.9"{st(2.5, "#3CA8D8")}/>'
                  '<path d="M7 10 Q10 6 14 7" stroke="#FFFFFF" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
                  '<circle cx="12" cy="30" r="4.5" fill="#E6FBFF" stroke="#3CA8D8" stroke-width="2"/>'
                  '<circle cx="12" cy="38" r="2.5" fill="#E6FBFF" stroke="#3CA8D8" stroke-width="1.5"/>', 24, 42),
    "items": [
        svg(f'<path d="M6 40 Q4 16 32 12 Q60 16 58 40 Z" fill="#FFB8C8"{st()}/>'
            f'<path d="M14 38 L20 18 M26 38 L28 14 M38 38 L36 14 M50 38 L44 18" fill="none"{st(2, "#E8849C")}/>'
            f'<path d="M4 40 Q32 60 60 40 Q56 52 32 54 Q8 52 4 40 Z" fill="#FFD0DC"{st()}/>'
            f'<circle cx="32" cy="40" r="9" fill="#FFFFFF"{st(2.5)}/><circle cx="29" cy="37" r="3" fill="#E6F4FF"/>', 64, 64),
        svg(f'<path d="{star_path(32, 34, 28, 12)}" fill="#FF8A5C"{st()}/>'
            + "".join(f'<circle cx="{32+16*math.cos(math.radians(-90+72*k)):.1f}" cy="{34+16*math.sin(math.radians(-90+72*k)):.1f}" r="2" fill="#FFD0B0"/>' for k in range(5))
            + face(32, 35, 0.7, angry=False), 64, 64)],
    "item_names": ["珍珠貝", "小海星"],
}


def ocean_backdrop():
    random.seed(8)
    s = []
    for i, c in enumerate(["#7FE3F0", "#5CCDE6", "#3FB3D9", "#2A93C6", "#1E76AE"]):
        s.append(f'<rect x="0" y="{i*72}" width="480" height="73" fill="{c}"/>')
    for x in (60, 190, 330):
        s.append(f'<path d="M{x} 0 L{x+50} 0 L{x+130} 330 L{x+60} 330 Z" fill="#FFFFFF" fill-opacity="0.1"/>')
    for _ in range(22):
        x, y, r = random.uniform(0, 480), random.uniform(20, 300), random.choice([3, 4, 6, 8])
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#FFFFFF" fill-opacity="0.25" stroke="#FFFFFF" stroke-opacity="0.6" stroke-width="1.5"/>')
    s.append('<path d="M330 230 Q350 214 372 228 Q356 238 340 238 L330 246 Z" fill="#1A5C8A" fill-opacity="0.45"/>')
    s.append('<path d="M90 180 Q106 168 122 178 Q110 186 98 186 L90 192 Z" fill="#1A5C8A" fill-opacity="0.45"/>')
    s.append('<path d="M0 326 Q80 312 160 324 Q240 336 320 322 Q400 310 480 324 L480 360 L0 360 Z" fill="#F2D9A0"/>')
    for x, h, c in [(30, 110, "#3FA65A"), (52, 80, "#5CC070"), (420, 120, "#3FA65A"), (446, 86, "#5CC070"), (250, 60, "#5CC070")]:
        s.append(f'<path d="M{x} 340 Q{x-14} {340-h*0.25:.0f} {x} {340-h*0.5:.0f} Q{x+14} {340-h*0.75:.0f} {x} {340-h}" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/>')
    s.append('<path d="M120 340 L120 300 M120 316 L104 296 M120 310 L138 290 M104 296 L98 286 M138 290 L146 282" fill="none" stroke="#FF8FB1" stroke-width="8" stroke-linecap="round"/>')
    s.append('<path d="M340 340 L340 306 M340 320 L326 302 M340 314 L356 298" fill="none" stroke="#FF9A5C" stroke-width="8" stroke-linecap="round"/>')
    s.append('<path d="M200 346 Q206 336 214 346 Z M290 348 Q298 336 306 348 Z" fill="#E8C68A"/>')
    return svg("".join(s), 480, 360)


OCEAN["backdrop"] = ocean_backdrop()
OCEAN["backdrop_name"] = "海底世界"


