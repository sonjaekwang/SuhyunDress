"""그림 도우미 + 1차 아이템 생성 스크립트.
새 아이템을 만들 때 아래 함수(sil, P, L, C, hl, shade, star, mirror, clip, svg)를 그대로 써서 스타일을 맞춥니다.
주의: 실행하면 여기 정의된 파일이 덮어써집니다. 손으로 고친 SVG는 이 스크립트에 반영하거나 실행하지 마세요.
"""
import os, math
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
INK = '#4A3566'

def svg(body, defs=''):
    d = f'<defs>{defs}</defs>' if defs else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 700">{d}\n{body}\n</svg>\n'

def write(path, content):
    p = os.path.join(R, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(content)

def sil(shapes, color, ow=8):
    """merged silhouette: all shapes share one outline."""
    out, fill = [], []
    for s in shapes:
        k = s[0]
        if k == 'p':
            out.append(f'<path d="{s[1]}" fill="{INK}" stroke="{INK}" stroke-width="{ow}" stroke-linejoin="round"/>')
            fill.append(f'<path d="{s[1]}" fill="{color}"/>')
        elif k == 'l':
            out.append(f'<path d="{s[1]}" fill="none" stroke="{INK}" stroke-width="{s[2]+ow}" stroke-linecap="round" stroke-linejoin="round"/>')
            fill.append(f'<path d="{s[1]}" fill="none" stroke="{color}" stroke-width="{s[2]}" stroke-linecap="round" stroke-linejoin="round"/>')
        elif k == 'c':
            out.append(f'<circle cx="{s[1]}" cy="{s[2]}" r="{s[3]}" fill="{INK}" stroke="{INK}" stroke-width="{ow}"/>')
            fill.append(f'<circle cx="{s[1]}" cy="{s[2]}" r="{s[3]}" fill="{color}"/>')
        elif k == 'e':
            out.append(f'<ellipse cx="{s[1]}" cy="{s[2]}" rx="{s[3]}" ry="{s[4]}" fill="{INK}" stroke="{INK}" stroke-width="{ow}"/>')
            fill.append(f'<ellipse cx="{s[1]}" cy="{s[2]}" rx="{s[3]}" ry="{s[4]}" fill="{color}"/>')
    return '\n'.join(out + fill)

def P(d, fill, sw=4, extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'

def L(d, color, w=4, extra=''):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def C(cx, cy, r, fill, sw=4):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'

def hl(d, w=5):  # highlight
    return L(d, '#fff', w, 'opacity=".55"')

def shade(d, op=.14):
    return f'<path d="{d}" fill="{INK}" opacity="{op}"/>'

def star(cx, cy, R_, r_, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        rad = R_ if i % 2 == 0 else r_
        a = math.radians(rot + i * 180 / n)
        pts.append(f'{cx + rad*math.cos(a):.1f} {cy + rad*math.sin(a):.1f}')
    return 'M' + ' L'.join(pts) + ' Z'

def mirror(inner):
    return f'<g transform="translate(400 0) scale(-1 1)">{inner}</g>'

def clip(d, cid='k'):
    return f'<clipPath id="{cid}"><path d="{d}"/></clipPath>'

# ------------------------------------------------------------------ base characters
TONES = {'peach': '#FBD9BF', 'honey': '#EEC19A', 'caramel': '#C98F63', 'cocoa': '#8D5B3E'}

def character(kind, skin):
    body = [('l', 'M156 228 L130 350', 26), ('l', 'M244 228 L270 350', 26),
            ('l', 'M183 350 L183 586', 30), ('l', 'M217 350 L217 586', 30),
            ('c', 130, 352, 14), ('c', 270, 352, 14),
            ('e', 178, 592, 22, 11), ('e', 222, 592, 22, 11),
            ('p', 'M186 180 H214 V214 H186 Z'),
            ('p', 'M150 206 H250 L254 350 Q254 364 240 364 H160 Q146 364 146 350 Z'),
            ('c', 130, 142, 12), ('c', 270, 142, 12),
            ('e', 200, 135, 70, 64)]
    s = sil(body, skin)
    s += P('M156 208 Q178 200 190 205 Q200 215 210 205 Q222 200 244 208 L246 330 H154 Z', '#FFFFFF')
    s += P('M154 330 H246 L250 374 H205 L200 354 L195 374 H150 Z', '#CFE4FF')
    s += shade('M186 214 H214 V228 Q200 236 186 228 Z', .12)
    # face
    eyes = ''
    for x in (172, 228):
        eyes += f'<ellipse cx="{x}" cy="144" rx="9" ry="12" fill="{INK}"/><circle cx="{x+3}" cy="139" r="3.6" fill="#fff"/><circle cx="{x-3}" cy="148" r="1.8" fill="#fff"/>'
    blush = '<ellipse cx="150" cy="162" rx="13" ry="8" fill="#FF8FA3" opacity=".45"/><ellipse cx="250" cy="162" rx="13" ry="8" fill="#FF8FA3" opacity=".45"/>'
    if kind == 'girl':
        lash = L('M160 136 L154 131', INK, 3.5) + L('M240 136 L246 131', INK, 3.5)
        mouth = L('M188 168 Q200 180 212 168', INK, 4)
        s += eyes + lash + blush + mouth
    else:
        brow = L('M160 124 Q172 118 184 123', INK, 4.5) + L('M216 123 Q228 118 240 124', INK, 4.5)
        mouth = f'<path d="M186 166 Q200 186 214 166 Z" fill="#C8475D" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
        s += eyes + brow + blush + mouth
    return svg(s)

for kind in ('girl', 'boy'):
    for tone, col in TONES.items():
        write(f'base/{kind}-{tone}.svg', character(kind, col))

# ------------------------------------------------------------------ hair
HAIR_FRONT = {
    'bangs': 'M130 146 C122 88 158 64 200 64 C242 64 278 88 270 146 C262 122 250 108 234 104 C218 120 186 118 170 102 C152 110 138 126 130 146 Z',
    'short': 'M130 146 C122 90 156 62 200 62 C244 62 278 90 270 146 C264 120 252 100 236 96 C210 108 170 104 152 92 C140 106 134 124 130 146 Z',
    'spiky': 'M130 146 C120 100 134 76 150 70 L156 50 L176 66 L194 42 L210 64 L232 46 L242 70 L262 74 C280 96 276 124 270 146 C260 124 250 108 232 100 C210 112 186 108 168 98 C150 108 138 124 130 146 Z',
}
HAIR_HL = 'M156 90 Q170 72 196 68'

def hair_front(style, color):
    return svg(P(HAIR_FRONT[style], color) + hl(HAIR_HL))

def hair_long_back(color):
    return svg(P('M124 130 C100 190 104 266 136 284 Q200 298 264 284 C296 266 300 190 276 130 Z', color))

def hair_twin_back(color):
    left = P('M128 130 C94 150 78 214 92 268 C106 298 134 282 136 250 C140 204 142 160 142 140 Z', color)
    return svg(left + mirror(left))

def hair_twin_front(color, tie):
    t = C(130, 148, 11, tie) + C(270, 148, 11, tie)
    return svg(P(HAIR_FRONT['bangs'], color) + hl(HAIR_HL) + t)

G, B, PR, PC, X = 'items/girl/', 'items/boy/', 'items/princess/', 'items/prince/', 'items/christmas/'
write(G + 'hair-twin.svg', hair_twin_front('#8A5A3C', '#FF7AA8'))
write(G + 'hair-twin-back.svg', hair_twin_back('#8A5A3C'))
write(G + 'hair-long.svg', hair_front('bangs', '#2F2445'))
write(G + 'hair-long-back.svg', hair_long_back('#2F2445'))
write(B + 'hair-short.svg', hair_front('short', '#6B4A34'))
write(B + 'hair-spiky.svg', hair_front('spiky', '#2B2540'))
write(PR + 'hair-gold.svg', hair_front('bangs', '#F3BE45'))
write(PR + 'hair-gold-back.svg', hair_long_back('#F3BE45'))
write(PC + 'hair-gold.svg', hair_front('short', '#F3BE45'))

# ------------------------------------------------------------------ hats
def bow(color, dark):
    loops = P('M146 86 C116 54 94 80 108 102 C120 116 138 100 146 86 Z', color) + P('M154 86 C184 52 210 72 198 98 C190 114 168 100 154 86 Z', color)
    return svg(loops + hl('M112 84 Q118 74 128 74') + C(150, 90, 10, dark))
write(G + 'hat-bow.svg', bow('#FF7AA8', '#E0457F'))

def cap(color, brim):
    dome = P('M134 104 C130 44 270 44 266 104 Z', color)
    visor = P('M146 104 Q210 118 306 100 Q300 124 214 124 Q158 124 146 104 Z', brim)
    return svg(dome + hl('M150 84 Q166 62 196 58') + visor + C(200, 52, 6, brim, 3))
write(B + 'hat-cap.svg', cap('#4FA3F7', '#2F7FD1'))

def crown():
    c = P('M152 92 L152 44 L178 68 L200 34 L222 68 L248 44 L248 92 Z', '#FFC83D')
    c += shade('M152 80 H248 V92 H152 Z', .16) + hl('M160 52 L160 74', 4)
    c += C(200, 76, 7, '#E8455C', 3) + C(172, 80, 5.5, '#4FA3F7', 3) + C(228, 80, 5.5, '#4FA3F7', 3)
    c += C(152, 44, 6, '#FFE08A', 3) + C(200, 34, 6, '#FFE08A', 3) + C(248, 44, 6, '#FFE08A', 3)
    return svg(c)
write(PC + 'hat-crown.svg', crown())

def tiara():
    t = P('M160 88 L166 62 L184 76 L200 50 L216 76 L234 62 L240 88 Z', '#FFD7EE')
    t += C(200, 74, 7, '#B28CF0', 3) + C(200, 50, 5, '#fff', 3) + C(166, 62, 4.5, '#fff', 3) + C(234, 62, 4.5, '#fff', 3)
    t += hl('M170 80 L174 70', 3.5)
    return svg(t)
write(PR + 'hat-tiara.svg', tiara())

def santa_hat():
    cone = P('M132 90 C134 40 178 14 222 22 C262 30 286 62 292 104 C262 78 236 74 214 78 L132 96 Z', '#E0463F')
    cone += shade('M240 34 C264 46 280 68 288 96 C272 80 256 72 240 70 Z', .16)
    band = P('M124 86 Q200 112 276 90 Q282 106 272 112 Q200 130 130 112 Q118 102 124 86 Z', '#FFFFFF')
    pom = C(292, 112, 16, '#FFFFFF')
    return svg(cone + band + pom + hl('M146 62 Q160 40 188 30'))
write(X + 'hat-santa.svg', santa_hat())

def antlers():
    one = ''
    for d, w in (('M160 80 Q150 46 138 22', 11), ('M150 52 Q132 50 122 36', 9), ('M155 64 Q176 50 180 34', 9)):
        one += L(d, INK, w + 6)
    for d, w in (('M160 80 Q150 46 138 22', 11), ('M150 52 Q132 50 122 36', 9), ('M155 64 Q176 50 180 34', 9)):
        one += L(d, '#A56B3F', w - 3)
    band = P('M134 96 Q200 62 266 96 L262 106 Q200 76 138 106 Z', '#6B4A34')
    return svg(one + mirror(one) + band)
write(X + 'hat-antlers.svg', antlers())

# ------------------------------------------------------------------ tops
TEE = 'M150 208 Q172 198 190 203 Q200 214 210 203 Q228 198 250 208 L284 250 L260 278 L248 262 L250 340 Q250 348 242 348 L158 348 Q150 348 150 340 L152 262 L140 278 L116 250 Z'

def tee(color, deco=''):
    return svg(P(TEE, color) + shade('M150 330 H250 V342 Q250 348 242 348 H158 Q150 348 150 342 Z', .1) + deco)

def heart(cx, cy, s, color):
    return P(f'M{cx} {cy+s} C{cx-s*1.6} {cy-s*0.2} {cx-s*0.6} {cy-s*1.2} {cx} {cy-s*0.4} C{cx+s*0.6} {cy-s*1.2} {cx+s*1.6} {cy-s*0.2} {cx} {cy+s} Z', color, 3)

write(G + 'top-heart.svg', tee('#FFB6D1', heart(200, 280, 20, '#FF4F86')))

stripe_clip = clip(TEE)
stripes = ''.join(f'<rect x="100" y="{y}" width="200" height="14" fill="#fff" opacity=".7"/>' for y in range(224, 350, 30))
write(G + 'top-stripe.svg', svg(P(TEE, '#FFD45E') + f'<g clip-path="url(#k)">{stripes}</g>' + P(TEE, 'none'), stripe_clip))

write(B + 'top-star.svg', tee('#6DB8F7', P(star(200, 282, 24, 10), '#FFE266', 3)))
stripes2 = ''.join(f'<rect x="100" y="{y}" width="200" height="14" fill="#fff" opacity=".75"/>' for y in range(222, 350, 28))
write(B + 'top-stripe.svg', svg(P(TEE, '#4FC08D') + f'<g clip-path="url(#k)">{stripes2}</g>' + P(TEE, 'none'), stripe_clip))

def sweater(color, cuff, deco='', hem=None):
    shapes = [('l', 'M158 224 L134 336', 34), ('l', 'M242 224 L266 336', 34),
              ('p', 'M150 206 Q172 198 190 203 Q200 214 210 203 Q228 198 250 206 L254 346 Q254 354 246 354 L154 354 Q146 354 146 346 Z')]
    s = sil(shapes, color)
    s += L('M132 338 L129 350', cuff, 36) if False else ''
    s += P('M114 330 Q132 340 152 330 L148 352 Q132 360 118 352 Z', cuff, 4) + P('M248 330 Q268 340 286 330 L282 352 Q268 360 252 352 Z', cuff, 4)
    s += P('M146 342 H254 V354 Q254 358 246 358 H154 Q146 358 146 354 Z', hem or cuff, 4)
    s += P('M178 203 Q200 224 222 203 L222 212 Q200 234 178 212 Z', cuff, 4)
    return svg(s + deco)

flake = ''.join(L(f'M200 {282-18*c} L200 {282+18*c}', '#fff', 5).replace('M200', f'M200') for c in (1,))
snow = ''
for a in (0, 60, 120):
    r = math.radians(a)
    snow += L(f'M{200-20*math.cos(r):.1f} {282-20*math.sin(r):.1f} L{200+20*math.cos(r):.1f} {282+20*math.sin(r):.1f}', '#fff', 5)
snow += ''.join(C(x, y, 3.5, '#fff', 0) for x, y in ((170, 240), (230, 246), (176, 318), (226, 316)))
write(X + 'top-sweater.svg', sweater('#E0463F', '#FFFFFF', snow, '#2E9E6B'))

def jacket(color, trim):
    d = L('M200 214 L200 352', INK, 4)
    d += ''.join(C(188, y, 5.5, '#FFD45E', 3) + C(212, y, 5.5, '#FFD45E', 3) for y in (250, 290, 328))
    d += P('M138 214 Q152 206 172 214 L168 228 Q150 224 140 230 Z', trim, 3) + P('M262 214 Q248 206 228 214 L232 228 Q250 224 260 230 Z', trim, 3)
    d += L('M160 232 L144 250', '#fff', 3, 'opacity=".5"')
    return sweater(color, '#FFFFFF', d, trim)
write(PC + 'top-red.svg', jacket('#D8433F', '#FFC83D'))
write(PC + 'top-navy.svg', jacket('#3E5CC9', '#FFC83D'))

# ------------------------------------------------------------------ bottoms
SKIRT = 'M152 338 H248 L280 442 Q200 462 120 442 Z'
SHORTS = 'M153 338 H247 L252 426 H206 L200 400 L194 426 H148 Z'
PANTS = 'M153 338 H247 L246 578 H203 L200 405 L197 578 H154 Z'

def skirt(color, trim):
    s = P(SKIRT, color)
    s += P('M150 334 H250 V352 H150 Z', trim, 4)
    s += L('M180 356 L168 440', '#fff', 4, 'opacity=".35"') + L('M220 356 L232 440', '#fff', 4, 'opacity=".35"')
    return svg(s + shade('M120 442 Q200 462 280 442 L278 432 Q200 452 122 432 Z', .12))
write(G + 'bottom-skirt.svg', skirt('#FF9BC0', '#FF6FA3'))

def shorts(color, seam='#fff'):
    s = P(SHORTS, color) + P('M150 334 H250 V350 H150 Z', color)
    s += shade('M148 414 H194 L195 426 H148 Z', .12) + shade('M206 414 H252 V426 H206 Z', .12)
    s += L('M200 352 L200 398', INK, 3.5) + L('M156 366 L152 416', seam, 3, 'stroke-dasharray="5 5" opacity=".8"')
    return svg(s)
write(G + 'bottom-shorts.svg', shorts('#6FA8E8'))
write(B + 'bottom-shorts.svg', shorts('#FF9B3D'))

def pants(color, cuff=None, seam='#fff'):
    s = P(PANTS, color) + P('M150 334 H250 V352 H150 Z', color)
    s += L('M200 352 L200 408', INK, 3.5)
    s += L('M164 370 L164 560', seam, 3, 'stroke-dasharray="6 6" opacity=".6"') + L('M236 370 L236 560', seam, 3, 'stroke-dasharray="6 6" opacity=".6"')
    if cuff:
        s += P('M154 548 H198 L197 578 H154 Z', cuff, 4) + P('M202 548 H246 L246 578 H203 Z', cuff, 4)
    return svg(s)
write(B + 'bottom-jeans.svg', pants('#4A78C8', '#3D66AF'))
write(X + 'bottom-pants.svg', pants('#E0463F', '#FFFFFF', '#fff'))
write(PC + 'bottom-white.svg', pants('#F7F3FF', None, '#B6A8E0'))

# ------------------------------------------------------------------ dresses
BODICE = 'M154 206 Q172 200 190 204 Q200 214 210 204 Q228 200 246 206 L250 292'
def dress_gown(color, sash, dots=None):
    shape = BODICE + ' C262 340 336 430 338 540 Q200 570 62 540 C64 430 138 340 150 292 Z'
    shapes = [('p', shape), ('c', 150, 228, 20), ('c', 250, 228, 20)]
    s = sil(shapes, color)
    s += P('M148 284 Q200 304 252 284 L254 304 Q200 322 146 304 Z', sash, 4)
    s += hl('M120 440 C112 470 108 500 108 520', 5) + shade('M62 540 Q200 570 338 540 L336 520 Q200 550 64 520 Z', .13)
    s += hl('M138 218 Q146 208 158 210', 4)
    if dots == 'star':
        for x, y, r in ((110, 470, 9), (200, 500, 11), (290, 470, 9), (160, 400, 8), (250, 410, 8)):
            s += P(star(x, y, r, r*.45), '#FFE266', 2.5)
    return svg(s)
write(PR + 'dress-pink.svg', dress_gown('#FF9BC8', '#FF5FA2', 'star'))
write(PR + 'dress-lilac.svg', dress_gown('#C3A6F5', '#8B6CE0', 'star'))
write(PR + 'dress-blue.svg', dress_gown('#8CCBF7', '#3F8FE0', 'star'))

def dress_short(color, strap, fur=None, dots=False, belt=None):
    shape = BODICE + ' L284 462 Q200 484 116 462 L150 292 Z'
    s = P(shape, color) + P('M150 288 Q200 306 250 288 L252 304 Q200 322 148 304 Z', strap, 4)
    s += shade('M116 462 Q200 484 284 462 L282 452 Q200 474 118 452 Z', .12)
    if dots:
        s += ''.join(C(x, y, 7, '#fff', 0) for x, y in ((130, 440), (170, 420), (214, 446), (254, 424), (186, 360), (232, 350), (160, 330)))
    if fur:
        s += P('M112 446 Q200 470 288 446 L292 472 Q200 498 108 472 Z', fur, 4)
    return s
write(G + 'dress-polka.svg', svg(dress_short('#8CCBF7', '#3F8FE0', dots=True)))

santa = dress_short('#E0463F', '#2B2540', fur='#FFFFFF')
santa += P('M168 296 H232 V312 H168 Z', '#FFC83D', 3) + P('M150 205 Q172 198 190 203 Q200 214 210 203 Q228 198 250 205 L246 220 Q200 238 154 220 Z', '#FFFFFF', 4)
santa += C(200, 304, 0.1, '#FFC83D', 0)
write(X + 'dress-santa.svg', svg(santa))

# ------------------------------------------------------------------ shoes
LSHOE = 'M164 572 H200 V600 Q200 613 188 613 H150 Q141 613 143 602 Q148 590 164 586 Z'
def shoe(color, accent):
    left = P(LSHOE, color) + P('M143 602 H200 V608 Q200 613 190 613 H150 Q141 613 143 602 Z', accent, 3) + hl('M166 580 L166 592', 3.5)
    return svg(left + mirror(left))
write(G + 'shoes-red.svg', shoe('#F0506E', '#FFFFFF'))
write(B + 'shoes-sneaker.svg', shoe('#FFFFFF', '#E0463F'))

def boots(color, fur):
    LB = 'M162 546 H202 V600 Q202 613 190 613 H150 Q141 613 143 602 Q148 590 162 586 Z'
    left = P(LB, color) + P('M156 538 H208 V560 H156 Z', fur, 4) + hl('M168 568 L168 590', 3.5)
    return svg(left + mirror(left))
write(X + 'shoes-boots.svg', boots('#2B2540', '#FFFFFF'))
write(PC + 'shoes-boots.svg', boots('#3B2A24', '#FFC83D'))

def slipper():
    left = f'<path d="{LSHOE}" fill="#BFE8FF" fill-opacity=".85" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    left += hl('M166 580 L166 594', 4) + P(star(188, 596, 6, 2.6), '#fff', 2)
    return svg(left + mirror(left))
write(PR + 'shoes-glass.svg', slipper())

# ------------------------------------------------------------------ back
def cape(color, lining):
    s = P('M150 204 L250 204 L306 534 Q200 560 94 534 Z', color)
    s += shade('M94 534 Q200 560 306 534 L303 520 Q200 546 97 520 Z', .15)
    s += P('M94 534 Q200 560 306 534 L304 524 Q200 550 96 524 Z', lining, 3)
    return svg(s)
write(PC + 'back-cape.svg', cape('#D8433F', '#FFFFFF'))

def wings():
    up = f'<path d="M140 238 C84 160 40 150 36 196 C34 236 96 262 140 252 Z" fill="#E9DDFF" fill-opacity=".92" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    lo = f'<path d="M142 258 C96 270 62 312 84 336 C108 350 140 304 146 270 Z" fill="#FFD7EE" fill-opacity=".92" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    inner = L('M138 244 C100 214 70 192 50 196', '#fff', 4, 'opacity=".7"') + P(star(70, 214, 9, 4), '#FFF2A8', 2.5)
    half = up + lo + inner
    return svg(half + mirror(half))
write(PR + 'back-wings.svg', wings())

# ------------------------------------------------------------------ neck
def scarf():
    s = P('M164 196 Q200 226 236 196 L240 222 Q200 252 160 222 Z', '#2E9E6B')
    s += P('M214 232 L246 240 L254 310 L222 314 Z', '#E0463F')
    s += ''.join(L(f'M{x} {y} l{dx} 6', '#fff', 5) for x, y, dx in ((176, 214, 12), (200, 224, 12), (222, 216, 12)))
    s += L('M217 262 L250 270', '#fff', 6) + L('M220 288 L252 295', '#fff', 6)
    return svg(s)
write(X + 'neck-scarf.svg', scarf())

# ------------------------------------------------------------------ hand props
def balloon():
    s = L('M308 164 C302 230 288 300 272 346', INK, 3)
    s += P('M308 164 C262 130 264 86 290 86 C300 86 308 94 308 102 C308 94 316 86 326 86 C352 86 354 130 308 164 Z', '#FF5C8A')
    s += hl('M280 100 Q272 108 274 120', 5) + P('M302 168 L314 168 L308 176 Z', '#E0457F', 3)
    return svg(s)
write(G + 'hand-balloon.svg', balloon())

def ball():
    s = C(296, 378, 27, '#FFFFFF')
    s += P(star(296, 378, 11, 11, 5), INK, 2).replace(f'M', 'M', 1)
    pent = 'M296 366 L307 374 L303 388 L289 388 L285 374 Z'
    s = C(296, 378, 27, '#FFFFFF') + P(pent, INK, 2) + L('M296 366 L296 352', INK, 3) + L('M307 374 L321 370', INK, 3) + L('M303 388 L312 400', INK, 3) + L('M289 388 L280 400', INK, 3) + L('M285 374 L271 370', INK, 3)
    return svg(s)
write(B + 'hand-ball.svg', ball())

def wand():
    s = L('M270 352 L318 268', INK, 14) + L('M270 352 L318 268', '#FFB6D1', 8)
    s += P(star(326, 246, 32, 14), '#FFE266', 4) + hl('M312 238 L322 228', 4)
    s += P(star(366, 214, 8, 3.5), '#fff', 2) + P(star(284, 232, 6, 2.6), '#fff', 2)
    return svg(s)
write(PR + 'hand-wand.svg', wand())

def scepter():
    s = L('M270 352 L304 252', INK, 14) + L('M270 352 L304 252', '#FFC83D', 8)
    s += C(308, 236, 18, '#FFC83D') + C(308, 236, 8, '#E8455C', 3) + hl('M298 226 L302 222', 3.5)
    return svg(s)
write(PC + 'hand-scepter.svg', scepter())

def cane():
    d = 'M278 364 L278 274 Q278 244 302 244 Q326 244 326 270'
    s = L(d, INK, 20) + L(d, '#fff', 12) + f'<path d="{d}" fill="none" stroke="#E0463F" stroke-width="12" stroke-dasharray="9 9"/>'
    s += hl('M272 330 L272 280', 3)
    return svg(s)
write(X + 'hand-cane.svg', cane())

def gift():
    s = P('M258 346 H326 V404 H258 Z', '#E0463F') + P('M254 336 H330 V354 H254 Z', '#F46A63')
    s += '<rect x="286" y="336" width="12" height="68" fill="#FFD45E" stroke="%s" stroke-width="3"/>' % INK
    s += P('M292 336 C270 306 252 322 270 336 Z', '#FFD45E', 3) + P('M292 336 C314 306 332 322 314 336 Z', '#FFD45E', 3)
    s += C(292, 338, 6, '#FFC83D', 3)
    return svg(s)
write(X + 'hand-gift.svg', gift())

# ------------------------------------------------------------------ 2차 추가 아이템
def flower(cx, cy, r, petal, center='#FFD45E'):
    s = ''.join(C(round(cx + r*1.05*math.cos(math.radians(a)), 1), round(cy + r*1.05*math.sin(math.radians(a)), 1), r*0.62, petal, 3) for a in range(-90, 270, 72))
    return s + C(cx, cy, r*0.5, center, 3)

# 여자: 똥머리, 꽃 화관, 노랑 원피스
write(G + 'hair-bun.svg', svg(C(200, 48, 26, '#D9822B') + P(HAIR_FRONT['bangs'], '#D9822B') + hl(HAIR_HL) + hl('M186 38 Q192 30 202 29', 4) + L('M182 68 Q200 80 218 68', '#FF7AA8', 9)))

crown_f = ''.join(C(x, y, 9, '#7BCB8A', 3) for x, y in ((152, 94), (176, 78), (224, 78), (248, 94)))
for (x, y, col) in ((146, 104, '#FF7AA8'), (166, 84, '#FFFFFF'), (190, 74, '#FFD45E'), (214, 74, '#FF7AA8'), (236, 84, '#FFFFFF'), (256, 104, '#FFD45E')):
    crown_f += flower(x, y, 10, col, '#FF9B3D' if col != '#FFD45E' else '#FF7AA8')
write(G + 'hat-flower.svg', svg(crown_f))

sunny = dress_short('#FFE08A', '#FF9B3D')
sunny += ''.join(heart(x, y, 6, '#FF7AA8') for x, y in ((140, 440), (190, 424), (240, 440), (170, 372), (228, 360)))
write(G + 'dress-sunny.svg', svg(sunny))

# 남자: 털모자, 히어로 티셔츠
beanie = P('M134 106 C132 52 268 52 266 106 Z', '#3DBFA8') + hl('M150 86 Q166 66 196 62') + P('M128 96 H272 V118 Q200 128 128 118 Z', '#2A9D8A') + C(200, 52, 15, '#FFFFFF')
beanie += ''.join(L(f'M{x} 100 L{x-2} 120', INK, 3, 'opacity=".35"') for x in range(148, 260, 16))
write(B + 'hat-beanie.svg', svg(beanie))

bolt = C(200, 282, 25, '#FFD45E') + P('M207 262 L189 287 H201 L195 305 L213 278 H201 Z', '#E0463F', 3)
write(B + 'top-hero.svg', tee('#E0463F', bolt))

# 공주: 노랑 드레스, 진주 목걸이
write(PR + 'dress-yellow.svg', dress_gown('#FFD66B', '#FF9B3D', 'star'))
pearls = ''
for i in range(9):
    t = i / 8
    x = (1-t)**2*166 + 2*(1-t)*t*200 + t*t*234
    y = (1-t)**2*212 + 2*(1-t)*t*262 + t*t*212
    pearls += C(round(x, 1), round(y, 1), 7, '#FFFFFF', 3)
pearls += P('M200 270 C188 258 190 246 200 250 C210 246 212 258 200 270 Z', '#B28CF0', 3)
write(PR + 'neck-pearls.svg', svg(pearls))

# 왕자: 칼, 나비넥타이
sword = '<g transform="rotate(12 272 350)">' + P('M265 332 V204 L272 188 L279 204 V332 Z', '#E4ECF6') + L('M272 200 V326', '#fff', 3, 'opacity=".8"') + P('M250 334 H294 V346 H250 Z', '#FFC83D') + P('M267 346 H277 V368 H267 Z', '#8B5A3C') + C(272, 372, 7, '#FFC83D', 3) + '</g>'
write(PC + 'hand-sword.svg', svg(sword))
bt = P('M200 224 L164 206 L164 242 Z', '#D8433F') + P('M200 224 L236 206 L236 242 Z', '#D8433F') + C(200, 224, 8, '#A92F2B', 3)
write(PC + 'neck-bowtie.svg', svg(bt))

# 크리스마스: 요정 모자, 미니 트리
elf = P('M132 96 C136 56 170 30 214 20 C240 14 262 18 278 32 C258 36 252 58 268 96 Z', '#2E9E6B') + hl('M148 70 Q160 48 190 34') + C(280, 34, 9, '#FFD45E') + P('M124 88 Q200 114 276 88 L278 106 Q200 132 122 106 Z', '#E0463F')
write(X + 'hat-elf.svg', svg(elf))
tree = P('M296 296 L274 338 H318 Z', '#2E9E6B') + P('M296 318 L268 364 H324 Z', '#37B07A') + P('M296 340 L262 394 H330 Z', '#2E9E6B') + P('M288 394 H304 V410 H288 Z', '#8B5A3C') + P(star(296, 288, 13, 6), '#FFD45E', 3)
tree += C(284, 372, 5, '#E0463F', 2.5) + C(310, 360, 5, '#FFD45E', 2.5) + C(296, 330, 4.5, '#E0463F', 2.5)
write(X + 'hand-tree.svg', svg(tree))

# ------------------------------------------------------------------ 3차 추가: 한복 주제
H = 'items/hanbok/'

def goreum(color):  # 옷고름
    return P('M203 258 Q196 296 188 322 L200 326 Q210 296 214 262 Z', color, 3) + P('M207 260 Q218 294 224 318 L212 322 Q206 292 202 264 Z', color, 3)

def collar(strip):  # 깃(V자 동정)
    return L('M184 204 L216 262', strip, 8) + L('M218 204 L192 244', strip, 8)

def hanbok_girl(jacket, cuff, skirt, trim):
    sk = 'M146 262 H254 C262 360 320 470 332 562 Q200 586 68 562 C80 470 138 360 146 262 Z'
    s = P(sk, skirt) + shade('M68 562 Q200 586 332 562 L330 548 Q200 572 70 548 Z', .13)
    s += hl('M128 440 C116 480 108 520 104 546', 5)
    s += P('M146 262 H254 L256 272 H144 Z', trim, 3)
    arms = [('l', 'M158 224 L134 336', 34), ('l', 'M242 224 L266 336', 34),
            ('p', 'M150 206 Q172 198 190 203 Q200 214 210 203 Q228 198 250 206 L254 274 Q254 280 246 280 L154 280 Q146 280 146 274 Z')]
    s += sil(arms, jacket)
    s += P('M114 330 Q132 340 152 330 L148 352 Q132 360 118 352 Z', cuff, 4) + P('M248 330 Q268 340 286 330 L282 352 Q268 360 252 352 Z', cuff, 4)
    s += collar('#FFFFFF') + goreum(trim) + hl('M160 222 L146 300', 4)
    return svg(s)
write(H + 'dress-pink.svg', hanbok_girl('#FFE08A', '#FF9BC0', '#FF7AA8', '#E0463F'))
write(H + 'dress-blue.svg', hanbok_girl('#FFFFFF', '#FFC83D', '#6DB8F7', '#3F96EE'))

def hanbok_top(color, cuff, trim):
    shapes = [('l', 'M158 224 L134 336', 34), ('l', 'M242 224 L266 336', 34),
              ('p', 'M150 206 Q172 198 190 203 Q200 214 210 203 Q228 198 250 206 L254 346 Q254 354 246 354 L154 354 Q146 354 146 346 Z')]
    s = sil(shapes, color)
    s += P('M114 330 Q132 340 152 330 L148 352 Q132 360 118 352 Z', cuff, 4) + P('M248 330 Q268 340 286 330 L282 352 Q268 360 252 352 Z', cuff, 4)
    s += collar('#FFFFFF') + goreum(trim) + hl('M160 222 L146 300', 4)
    return svg(s)
write(H + 'top-jeogori.svg', hanbok_top('#8CCBF7', '#FFFFFF', '#E0463F'))

BAJI = 'M150 338 H250 C268 400 262 480 240 556 L238 578 H204 L200 410 L196 578 H162 L160 556 C138 480 132 400 150 338 Z'
baji = P(BAJI, '#4FC08D') + P('M150 334 H250 V352 H150 Z', '#4FC08D') + L('M200 352 L200 408', INK, 3.5)
baji += shade('M140 470 C138 500 150 540 160 556 L170 556 C158 520 150 490 150 470 Z', .12)
baji += P('M160 548 H198 V568 H160 Z', '#E0463F', 3.5) + P('M202 548 H240 V568 H202 Z', '#E0463F', 3.5)
baji += hl('M158 380 C152 420 150 450 154 480', 4)
write(H + 'bottom-baji.svg', svg(baji))

KS = 'M164 572 H200 V602 Q200 613 188 613 H148 Q138 613 138 602 Q140 592 150 594 Q160 588 164 572 Z'
def kkotsin(color, accent, flower=True):
    left = P(KS, color) + P('M139 604 H200 V609 Q200 613 190 613 H148 Q139 613 139 604 Z', accent, 3) + hl('M168 580 L168 590', 3.5)
    if flower: left += P(star(176, 596, 6, 3), '#FFFFFF', 2)
    return svg(left + mirror(left))
write(H + 'shoes-kkotsin.svg', kkotsin('#FF7AA8', '#FFD45E'))
write(H + 'shoes-dark.svg', kkotsin('#2B2540', '#FFFFFF', False))

# 머리: 댕기머리, 상투
braid = ''
for i, (x, y) in enumerate(((266, 168), (270, 190), (272, 212), (274, 234), (275, 256))):
    braid += f'<ellipse cx="{x}" cy="{y}" rx="12" ry="13" fill="#2B2540" stroke="{INK}" stroke-width="4"/>'
braid += P('M262 274 L286 274 L292 304 L270 296 L252 306 Z', '#E0463F', 4) + P('M262 150 Q274 156 280 168 L262 172 Z', '#E0463F', 3)
write(H + 'hair-daenggi.svg', svg(P(HAIR_FRONT['bangs'], '#2B2540') + hl(HAIR_HL) + braid))
write(H + 'hair-sangtu.svg', svg(C(200, 50, 17, '#2B2540') + P(HAIR_FRONT['short'], '#2B2540') + hl(HAIR_HL) + L('M186 62 Q200 72 214 62', '#E0463F', 7)))

# 모자: 족두리, 갓
jok = P('M154 92 Q156 56 200 50 Q244 56 246 92 Z', '#2B2540') + hl('M168 76 Q176 64 192 60', 4)
jok += C(200, 66, 8, '#E0463F', 3) + C(176, 82, 6, '#FFC83D', 3) + C(224, 82, 6, '#FFC83D', 3) + C(200, 86, 5, '#6DB8F7', 3)
jok += ''.join(L(f'M{x} 92 L{x} {y}', '#FFC83D', 3) + C(x, y + 2, 4, '#4FC08D', 2.5) for x, y in ((156, 112), (244, 112)))
write(H + 'hat-jokduri.svg', svg(jok))
gat = P('M92 90 Q200 120 308 90 Q312 106 200 126 Q88 106 92 90 Z', '#2B2540') + P('M162 92 L166 44 Q200 30 234 44 L238 92 Q200 106 162 92 Z', '#2B2540')
gat += hl('M172 52 Q200 42 228 50', 4) + L('M170 108 Q200 122 230 108', '#E0463F', 5) + shade('M96 98 Q200 126 304 98 L300 94 Q200 118 100 94 Z', .0)
write(H + 'hat-gat.svg', svg(gat))

# 소품: 부채, 복주머니
fan = L('M270 352 L296 292', INK, 14) + L('M270 352 L296 292', '#C98F63', 8)
fan += C(310, 258, 38, '#FFFFFF') + f'<path d="M272 258 A38 38 0 0 1 348 258 A19 19 0 0 1 310 258 A19 19 0 0 0 272 258 Z" fill="#E0463F"/>' + f'<path d="M272 258 A38 38 0 0 0 348 258 A19 19 0 0 0 310 258 A19 19 0 0 1 272 258 Z" fill="#3F96EE"/>' + f'<circle cx="310" cy="258" r="38" fill="none" stroke="{INK}" stroke-width="4"/>'
write(H + 'hand-fan.svg', svg(fan))
pouch = L('M272 352 Q282 362 292 366', INK, 4) + P('M270 376 Q262 414 294 424 Q326 414 318 376 Q306 366 294 372 Q282 366 270 376 Z', '#E0463F')
pouch += P('M270 376 Q282 366 294 372 Q306 366 318 376 L316 388 Q294 396 272 388 Z', '#FFD45E') + P(star(294, 406, 9, 4), '#FFD45E', 2.5) + hl('M274 396 Q272 408 278 416', 3.5)
pouch += L('M294 424 L294 446', '#FFD45E', 6) + C(294, 450, 5, '#FFD45E', 3)
write(H + 'hand-pouch.svg', svg(pouch))

# ------------------------------------------------------------------ 4차 추가: 부족한 부위 채우기
# 신발(장화), 목걸이·반다나, 망토, 머리, 바지, 산타 자루, 한복 분리형
write(G + 'shoes-boots.svg', boots('#FFD45E', '#FF7AA8'))
write(B + 'shoes-boots.svg', boots('#3F96EE', '#FFD45E'))

chain = L('M168 208 Q200 266 232 208', '#FFC83D', 4) + heart(200, 268, 10, '#FF4F86')
write(G + 'neck-heart.svg', svg(chain))
band = P('M160 198 Q200 220 240 198 L234 216 L200 262 L166 216 Z', '#E0463F') + ''.join(C(x, y, 4, '#FFFFFF', 0) for x, y in ((184, 218), (216, 218), (200, 238), (200, 214)))
write(B + 'neck-bandana.svg', svg(band))

write(G + 'back-cape.svg', cape('#FF9BC0', '#FFFFFF'))
write(B + 'back-cape.svg', svg(P('M150 204 L250 204 L306 534 Q200 560 94 534 Z', '#3F96EE') + shade('M94 534 Q200 560 306 534 L303 520 Q200 546 97 520 Z', .15) + P('M94 534 Q200 560 306 534 L304 524 Q200 550 96 524 Z', '#FFD45E', 3) + P(star(200, 400, 26, 11), '#FFD45E', 3)))

curls = sil([('c', 150, 96, 24), ('c', 176, 76, 26), ('c', 206, 70, 26), ('c', 234, 78, 26), ('c', 254, 98, 24), ('c', 136, 128, 16), ('c', 264, 128, 16), ('e', 200, 88, 64, 30)], '#6B4A34')
write(B + 'hair-curly.svg', svg(curls + hl('M160 66 Q174 56 190 56') + hl('M142 90 Q146 82 152 78', 4)))

write(PR + 'hair-pink.svg', hair_front('bangs', '#FF9BC0'))
write(PR + 'hair-pink-back.svg', hair_long_back('#FF9BC0'))
write(PC + 'hair-brown.svg', hair_front('short', '#6B4A34'))
write(PC + 'bottom-navy.svg', pants('#3E5CC9', '#FFC83D', '#fff'))

sack = P('M232 262 Q330 226 340 330 Q346 424 280 432 Q238 424 234 342 Z', '#E0463F') + shade('M280 432 Q346 424 340 330 L330 340 Q330 410 280 420 Z', .14)
sack += P('M226 270 Q262 236 306 250 L300 274 Q262 262 232 292 Z', '#FFFFFF') + hl('M300 310 Q312 340 304 380', 5)
sack += P(star(300, 350, 14, 6), '#FFD45E', 3)
write(X + 'back-sack.svg', svg(sack))

def chima(color, trim):
    sk = 'M146 262 H254 C262 360 320 470 332 562 Q200 586 68 562 C80 470 138 360 146 262 Z'
    s = P(sk, color) + shade('M68 562 Q200 586 332 562 L330 548 Q200 572 70 548 Z', .13) + hl('M128 440 C116 480 108 520 104 546', 5)
    s += P('M146 258 H254 V274 H146 Z', trim, 3.5)
    return svg(s)
write(H + 'bottom-chima-pink.svg', chima('#FF7AA8', '#E0463F'))
write(H + 'bottom-chima-blue.svg', chima('#6DB8F7', '#3F96EE'))

def hanbok_short(jacket, cuff, trim):
    arms = [('l', 'M158 224 L134 336', 34), ('l', 'M242 224 L266 336', 34),
            ('p', 'M150 206 Q172 198 190 203 Q200 214 210 203 Q228 198 250 206 L254 274 Q254 280 246 280 L154 280 Q146 280 146 274 Z')]
    s = sil(arms, jacket)
    s += P('M114 330 Q132 340 152 330 L148 352 Q132 360 118 352 Z', cuff, 4) + P('M248 330 Q268 340 286 330 L282 352 Q268 360 252 352 Z', cuff, 4)
    s += collar('#FFFFFF') + goreum(trim) + hl('M160 222 L146 300', 4)
    return svg(s)
write(H + 'top-jeogori-short.svg', hanbok_short('#FFE08A', '#FF9BC0', '#E0463F'))

nori = C(205, 304, 8, '#E0463F', 3.5) + L('M205 312 L205 340', '#FFC83D', 5) + C(205, 346, 10, '#4FC08D', 3.5)
nori += P('M196 358 L214 358 L218 394 L192 394 Z', '#FF7AA8', 3) + L('M198 372 L212 372', '#FFFFFF', 3) + L('M197 384 L213 384', '#FFFFFF', 3)
write(H + 'neck-norigae.svg', svg(nori))

# ------------------------------------------------------------------ 5차 추가: 할로윈 / 동물 잠옷 / 직업놀이
HW, AN, JB = 'items/halloween/', 'items/animal/', 'items/jobs/'
DARK = '#2B2540'

# ===== 할로윈 =====
def witch_hat():
    s = P('M104 92 Q200 122 296 92 Q300 108 200 130 Q100 108 104 92 Z', DARK)
    s += P('M152 98 C158 62 184 40 208 24 C226 14 248 22 254 36 C232 36 228 62 248 98 Q200 114 152 98 Z', '#9B74E8')
    s += hl('M166 84 Q172 62 192 46', 4) + P('M150 90 Q200 110 250 90 L249 106 Q200 124 151 106 Z', '#FFD45E', 3.5)
    s += P('M188 100 H212 V114 H188 Z', DARK, 3) + P(star(246, 44, 7, 3), '#FFE266', 2)
    return svg(s)
write(HW + 'hat-witch.svg', witch_hat())

horn = P('M156 90 C138 62 144 34 168 20 C160 46 174 64 182 88 Z', '#E0463F') + hl('M158 66 Q158 50 164 38', 3.5)
write(HW + 'hat-horns.svg', svg(P('M134 100 Q200 64 266 100 L262 110 Q200 76 138 110 Z', DARK) + horn + mirror(horn)))
ear = P('M142 98 L146 40 L188 72 Z', DARK) + P('M152 84 L153 58 L172 72 Z', '#FF9BC0', 3)
write(HW + 'hat-cat.svg', svg(ear + mirror(ear) + P('M134 100 Q200 66 266 100 L262 108 Q200 76 138 108 Z', DARK)))

write(HW + 'hair-purple.svg', hair_front('bangs', '#9B74E8'))
write(HW + 'hair-purple-back.svg', hair_long_back('#9B74E8'))

witch = P(BODICE + ' L284 462 L262 446 L238 470 L212 448 L188 472 L162 448 L138 470 L116 462 L150 292 Z', DARK)
witch += P('M148 286 Q200 306 252 286 L254 304 Q200 324 146 304 Z', '#9B74E8', 4) + shade('M116 462 L138 470 L162 448 L188 472 L212 448 L238 470 L262 446 L284 462 L282 452 L262 434 L238 458 L212 436 L188 460 L162 436 L138 458 L118 452 Z', .0)
witch += P(star(170, 400, 11, 5), '#FFD45E', 2.5) + P(star(230, 380, 9, 4), '#FFD45E', 2.5) + P(star(206, 436, 8, 3.5), '#C3A6F5', 2.5)
write(HW + 'dress-witch.svg', svg(witch + hl('M160 224 L150 280', 4)))

ghost = P('M142 208 Q200 192 258 208 L264 306 L304 522 Q288 544 272 524 Q254 552 236 526 Q218 556 200 528 Q182 556 164 526 Q146 552 128 524 Q112 544 96 522 L136 306 Z', '#E9DDFF')
ghost += shade('M96 522 Q112 544 128 524 Q146 552 164 526 Q182 556 200 528 Q218 556 236 526 Q254 552 272 524 Q288 544 304 522 L300 506 Q200 540 100 506 Z', .12) + hl('M140 300 L112 480', 5)
ghost += P(star(200, 420, 12, 5), '#FFFFFF', 2.5)
write(HW + 'dress-ghost.svg', svg(ghost))

ribs = L('M200 216 L200 338', '#fff', 5) + ''.join(L(f'M200 {y} Q{200-s*30} {y-6} {200-s*44} {y+10}', '#fff', 5) for y in (240, 266, 292) for s in (1, -1))
ribs += L('M128 260 L146 268', '#fff', 4) + L('M272 260 L254 268', '#fff', 4)
write(HW + 'top-skeleton.svg', tee(DARK, ribs))

jack = P('M176 270 L192 270 L184 252 Z', '#FFE266', 3) + P('M208 270 L224 270 L216 252 Z', '#FFE266', 3) + P('M172 292 L182 302 L191 292 L200 302 L209 292 L218 302 L228 292 L228 304 Q200 320 172 304 Z', '#FFE266', 3)
write(HW + 'top-pumpkin.svg', sweater('#FF9B3D', DARK, jack, DARK))

cl = clip(PANTS)
st_ = ''.join(f'<rect x="100" y="{y}" width="200" height="22" fill="#9B74E8"/>' for y in range(334, 600, 44))
write(HW + 'bottom-stripe.svg', svg(P(PANTS, DARK) + f'<g clip-path="url(#k)">{st_}</g>' + P(PANTS, 'none') + P('M150 334 H250 V352 H150 Z', DARK) + L('M200 352 L200 408', INK, 3.5), cl))

wing = P('M142 240 C102 188 52 186 28 212 C52 214 58 238 68 254 C80 238 98 244 102 264 C114 248 130 254 142 264 Z', DARK) + L('M138 246 C100 220 70 214 48 216', '#9B74E8', 4) + L('M130 254 C100 246 84 252 70 258', '#9B74E8', 4)
write(HW + 'back-bat.svg', svg(wing + mirror(wing)))
vcol = P('M150 214 L116 138 L176 190 Z', DARK) + P('M158 212 L130 158 L172 196 Z', '#E0463F', 3)
vcape = P('M150 204 L250 204 L306 534 Q200 560 94 534 Z', DARK) + P('M94 534 Q200 560 306 534 L304 524 Q200 550 96 524 Z', '#E0463F', 3) + shade('M94 534 Q200 560 306 534 L303 520 Q200 546 97 520 Z', .15)
write(HW + 'back-vampire.svg', svg(vcol + mirror(vcol) + vcape))

bt = P('M200 224 L164 206 L164 242 Z', '#9B74E8') + P('M200 224 L236 206 L236 242 Z', '#9B74E8') + C(200, 224, 8, '#FFD45E', 3) + C(178, 224, 3.5, '#FFFFFF', 0) + C(222, 224, 3.5, '#FFFFFF', 0)
write(HW + 'neck-bowtie.svg', svg(bt))
write(HW + 'shoes-witch.svg', kkotsin(DARK, '#9B74E8', False))

broom = L('M282 378 L294 168', INK, 14) + L('M282 378 L294 168', '#C98F63', 8)
broom += P('M258 376 Q278 366 300 378 L310 442 Q280 456 248 442 Z', '#E9B44C') + P('M256 372 H302 V388 H256 Z', '#8B5A3C', 3.5)
broom += L('M268 396 L264 436', INK, 3, 'opacity=".3"') + L('M284 396 L282 440', INK, 3, 'opacity=".3"')
write(HW + 'hand-broom.svg', svg(broom))
bucket = L('M272 354 Q286 336 300 372', INK, 5) + f'<ellipse cx="294" cy="402" rx="34" ry="28" fill="#FF9B3D" stroke="{INK}" stroke-width="4"/>' + P('M290 376 Q294 362 304 366 L300 378 Z', '#4FC08D', 3)
bucket += P('M278 396 L288 396 L283 386 Z', '#FFE266', 2.5) + P('M300 396 L310 396 L305 386 Z', '#FFE266', 2.5) + P('M278 410 L286 416 L294 410 L302 416 L310 410 L310 418 Q294 428 278 418 Z', '#FFE266', 2.5)
write(HW + 'hand-bucket.svg', svg(bucket))

# ===== 동물 잠옷 =====
def onesie(c_body, c_limb, belly, deco='', pad='#FFFFFF'):
    limbs = [('l', 'M158 224 L134 338', 34), ('l', 'M242 224 L266 338', 34),
             ('l', 'M183 350 L183 592', 36), ('l', 'M217 350 L217 592', 36),
             ('e', 172, 598, 26, 14), ('e', 228, 598, 26, 14), ('c', 131, 350, 17), ('c', 269, 350, 17)]
    s = sil(limbs, c_limb)
    s += L('M200 372 L200 592', INK, 3) + C(131, 354, 6, pad, 0).replace('fill="' + pad + '"', 'fill="' + INK + '" fill-opacity=".22"') + C(269, 354, 6, pad, 0).replace('fill="' + pad + '"', 'fill="' + INK + '" fill-opacity=".22"')
    s += sil([('p', 'M150 208 Q172 200 190 205 Q200 214 210 205 Q228 200 250 208 L254 350 Q254 368 240 368 H160 Q146 368 146 350 Z')], c_body)
    if belly:
        s += f'<ellipse cx="200" cy="298" rx="34" ry="52" fill="{belly}" stroke="{INK}" stroke-width="3.5"/>'
    s += P('M178 203 Q200 224 222 203 L222 212 Q200 234 178 212 Z', belly or c_body, 3.5) + hl('M158 224 L146 296', 4)
    return svg(s + deco)
stripes_cat = ''.join(L(f'M{x1} {y} l{dx} 6', INK, 4, 'opacity=".3"') for x1, y, dx in ((118, 296, 14), (122, 314, 12), (282, 296, -14), (278, 314, -12), (176, 520, 16), (176, 548, 16), (224, 520, -16), (224, 548, -16)))
write(AN + 'dress-bunny.svg', onesie('#FFD7EE', '#FFD7EE', '#FFFFFF'))
write(AN + 'dress-bear.svg', onesie('#C98F63', '#C98F63', '#EEC19A'))
write(AN + 'dress-cat.svg', onesie('#FF9B3D', '#FF9B3D', '#FFE08A', stripes_cat))
write(AN + 'dress-panda.svg', onesie('#FFFFFF', DARK, '#FFFFFF'))

HOOD = 'M122 128 a78 74 0 1 0 156 0 a78 74 0 1 0 -156 0 Z M144 142 a56 52 0 1 1 112 0 a56 52 0 1 1 -112 0 Z'
def hood(color, ears, deco=''):
    return svg(ears + P(HOOD, color, 4, 'fill-rule="evenodd"') + hl('M146 86 Q164 62 196 56', 4) + deco)
bunny_ear = P('M146 78 C124 34 132 4 152 6 C174 8 178 50 176 78 Z', '#FFD7EE') + P('M152 66 C142 40 146 18 154 18 C164 20 166 46 164 68 Z', '#FF9BC0', 3)
write(AN + 'hat-bunny.svg', hood('#FFD7EE', bunny_ear + mirror(bunny_ear)))
bear_ear = C(138, 66, 22, '#C98F63') + C(138, 66, 11, '#EEC19A', 3)
write(AN + 'hat-bear.svg', hood('#C98F63', bear_ear + mirror(bear_ear)))
cat_ear = P('M130 100 L128 40 L178 72 Z', '#FF9B3D') + P('M140 86 L140 58 L164 74 Z', '#FF9BC0', 3)
write(AN + 'hat-cat.svg', hood('#FF9B3D', cat_ear + mirror(cat_ear), L('M190 66 L189 82', INK, 4, 'opacity=".3"') + L('M200 62 L200 80', INK, 4, 'opacity=".3"') + L('M210 66 L211 82', INK, 4, 'opacity=".3"')))
panda_ear = C(136, 68, 22, DARK)
write(AN + 'hat-panda.svg', hood('#FFFFFF', panda_ear + mirror(panda_ear)))

write(AN + 'back-bunny.svg', svg(C(268, 376, 19, '#FFFFFF') + hl('M258 368 Q262 360 270 360', 4)))
write(AN + 'back-bear.svg', svg(C(264, 378, 14, '#C98F63')))
write(AN + 'back-cat.svg', svg(P('M240 366 Q314 372 308 322 Q304 296 320 284 Q342 310 330 342 Q318 396 240 394 Z', '#FF9B3D') + L('M312 320 L324 324', INK, 4, 'opacity=".3"') + L('M310 342 L324 342', INK, 4, 'opacity=".3"')))

fl = f'<ellipse cx="176" cy="594" rx="30" ry="19" fill="#FFD7EE" stroke="{INK}" stroke-width="4"/>' + C(160, 580, 9, '#FFFFFF', 3.5) + C(186, 578, 9, '#FFFFFF', 3.5) + C(176, 600, 5, '#FF9BC0', 2.5)
write(AN + 'shoes-fluffy.svg', svg(fl + mirror(fl)))
write(AN + 'hat-nightcap.svg', svg(P('M138 94 C140 58 170 32 214 26 C246 22 268 40 278 66 C260 60 252 72 262 98 Q200 110 138 94 Z', '#8CCBF7') + hl('M152 70 Q164 50 192 38', 4) + P('M134 88 Q200 110 266 92 L266 108 Q200 126 134 106 Z', '#FFFFFF') + C(280, 68, 13, '#FFFFFF') + P(star(196, 62, 9, 4), '#FFE266', 2.5)))

pj_stars = ''.join(P(star(x, y, r, r*.45), '#FFE266', 2.5) for x, y, r in ((176, 262, 9), (226, 252, 8), (206, 296, 10), (172, 322, 8), (234, 326, 9)))
write(AN + 'top-pajama.svg', sweater('#8CCBF7', '#FFFFFF', pj_stars, '#FFFFFF'))
pj = P(PANTS, '#8CCBF7') + P('M150 334 H250 V352 H150 Z', '#8CCBF7') + L('M200 352 L200 408', INK, 3.5)
pj += P('M154 548 H198 L197 578 H154 Z', '#FFFFFF', 4) + P('M202 548 H246 L246 578 H203 Z', '#FFFFFF', 4)
pj += ''.join(P(star(x, y, 8, 3.6), '#FFE266', 2.5) for x, y in ((174, 400), (226, 430), (176, 480), (224, 510), (180, 530)))
write(AN + 'bottom-pajama.svg', svg(pj))

teddy = C(290, 366, 17, '#C98F63') + C(278, 354, 7, '#C98F63', 3.5) + C(302, 354, 7, '#C98F63', 3.5) + f'<ellipse cx="290" cy="404" rx="20" ry="24" fill="#C98F63" stroke="{INK}" stroke-width="4"/>' + C(286, 362, 2.4, INK, 0) + C(296, 362, 2.4, INK, 0) + C(291, 369, 3.5, INK, 0) + f'<ellipse cx="290" cy="406" rx="11" ry="14" fill="#EEC19A" stroke="{INK}" stroke-width="3"/>'
write(AN + 'hand-teddy.svg', svg(teddy))
pillow = P('M256 346 Q292 336 328 346 Q336 380 328 414 Q292 424 256 414 Q248 380 256 346 Z', '#FFB6D1') + P(star(292, 380, 16, 7), '#FFE266', 3) + C(256, 346, 5, '#FFFFFF', 3) + C(328, 346, 5, '#FFFFFF', 3) + C(256, 414, 5, '#FFFFFF', 3) + C(328, 414, 5, '#FFFFFF', 3)
write(AN + 'hand-pillow.svg', svg(pillow))

# ===== 직업놀이 =====
cross = lambda cx, cy, s: P(f'M{cx-s/3} {cy-s} h{2*s/3} v{s*2/3} h{s*2/3} v{2*s/3} h{-s*2/3} v{s*2/3} h{-2*s/3} v{-s*2/3} h{-s*2/3} v{-2*s/3} h{s*2/3} Z', '#E0463F', 2.5)
write(JB + 'hat-nurse.svg', svg(P('M140 98 Q146 58 200 54 Q254 58 260 98 Q200 112 140 98 Z', '#FFFFFF') + shade('M140 98 Q200 112 260 98 L258 90 Q200 104 142 90 Z', .1) + cross(200, 78, 14)))
fh = P('M118 102 Q200 120 282 102 Q282 116 200 126 Q118 116 118 102 Z', '#E0463F') + shade('M118 102 Q200 120 282 102 L282 112 Q200 126 118 112 Z', .15)
fh += P('M132 104 C130 46 270 46 268 104 Z', '#E0463F') + hl('M148 84 Q164 60 196 54') + P('M188 54 Q200 42 212 54 L210 104 H190 Z', '#FFD45E', 3.5) + P('M178 78 L222 78 L222 98 Q200 110 178 98 Z', '#FFD45E', 3) + P(star(200, 90, 8, 3.5), '#E0463F', 2)
write(JB + 'hat-firefighter.svg', svg(fh))
chef = sil([('c', 166, 54, 26), ('c', 200, 38, 30), ('c', 234, 54, 26), ('p', 'M154 56 H246 V100 H154 Z')], '#FFFFFF')
write(JB + 'hat-chef.svg', svg(chef + shade('M154 88 H246 V100 H154 Z', .12) + L('M176 44 Q182 36 192 36', '#FFFFFF', 0) + hl('M156 40 Q166 30 180 30', 4) + L('M170 66 L170 98', INK, 3, 'opacity=".2"') + L('M200 62 L200 98', INK, 3, 'opacity=".2"') + L('M230 66 L230 98', INK, 3, 'opacity=".2"')))
pol = P('M140 102 Q200 118 262 102 Q256 120 200 120 Q150 120 140 102 Z', DARK) + P('M138 102 C136 58 264 58 262 102 Z', '#3E5CC9') + hl('M150 84 Q166 66 196 62') + P('M142 100 H258 V110 Q200 122 142 110 Z', DARK, 3) + P(star(200, 82, 11, 5), '#FFD45E', 3)
write(JB + 'hat-police.svg', svg(pol))

def coat(color, trim, deco='', long_=True):
    hem = 440 if long_ else 354
    shapes = [('l', 'M158 224 L134 336', 34), ('l', 'M242 224 L266 336', 34),
              ('p', f'M150 206 Q172 198 190 203 Q200 214 210 203 Q228 198 250 206 L{262 if long_ else 254} {hem-8} Q{262 if long_ else 254} {hem} 252 {hem} L148 {hem} Q{138 if long_ else 146} {hem} {138 if long_ else 146} {hem-8} Z')]
    s = sil(shapes, color)
    s += P('M114 330 Q132 340 152 330 L148 352 Q132 360 118 352 Z', trim, 4) + P('M248 330 Q268 340 286 330 L282 352 Q268 360 252 352 Z', trim, 4)
    s += P('M178 203 Q200 224 222 203 L222 212 Q200 234 178 212 Z', trim, 4) + L('M200 224 L200 ' + str(hem - 2), INK, 3.5)
    return svg(s + deco)
dcoat = cross(232, 300, 12) + P('M222 330 H248 V348 H222 Z', '#FFFFFF', 3) + C(186, 270, 4, INK, 0) + C(186, 310, 4, INK, 0) + C(186, 350, 4, INK, 0)
write(JB + 'top-doctor.svg', coat('#FFFFFF', '#E4ECF6', dcoat))
fire = ''.join(f'<rect x="146" y="{y}" width="108" height="12" fill="#FFE266" stroke="{INK}" stroke-width="3"/>' for y in (296, 322)) + L('M142 318 L136 334', '#FFE266', 8) + L('M258 318 L264 334', '#FFE266', 8)
write(JB + 'top-firefighter.svg', coat('#FF9B3D', '#FFE266', fire, False))
chefj = ''.join(C(x, y, 5, '#8CCBF7', 3) for x in (186, 214) for y in (256, 286, 316))
write(JB + 'top-chef.svg', coat('#FFFFFF', '#FFFFFF', chefj + L('M200 224 L200 350', INK, 3.5), False))
polt = P('M184 204 L200 232 L216 204 Z', '#FFFFFF', 3) + P('M196 226 L204 226 L208 290 L200 300 L192 290 Z', DARK, 3) + P(star(230, 262, 12, 5.5), '#FFD45E', 3) + L('M170 296 H190', INK, 3, 'opacity=".3"')
write(JB + 'top-police.svg', coat('#3E5CC9', '#FFFFFF', polt, False))

fp = P(PANTS, '#FF9B3D') + P('M150 334 H250 V352 H150 Z', '#FF9B3D') + L('M200 352 L200 408', INK, 3.5)
fp += ''.join(f'<rect x="{x}" y="470" width="44" height="12" fill="#FFE266" stroke="{INK}" stroke-width="3"/>' for x in (154, 202))
write(JB + 'bottom-firefighter.svg', svg(fp))
ck = ''.join(f'<rect x="{x}" y="{y}" width="20" height="20" fill="{DARK}" fill-opacity=".85"/>' for x in range(140, 260, 40) for y in range(334, 600, 40)) + ''.join(f'<rect x="{x+20}" y="{y+20}" width="20" height="20" fill="{DARK}" fill-opacity=".85"/>' for x in range(120, 260, 40) for y in range(314, 600, 40))
write(JB + 'bottom-chef.svg', svg(P(PANTS, '#FFFFFF') + f'<g clip-path="url(#k)">{ck}</g>' + P(PANTS, 'none') + P('M150 334 H250 V352 H150 Z', '#FFFFFF') + L('M200 352 L200 408', INK, 3.5), clip(PANTS)))
write(JB + 'bottom-police.svg', pants(DARK, None, '#FFD45E'))
write(JB + 'shoes-fire.svg', boots(DARK, '#FFD45E'))
write(JB + 'shoes-work.svg', shoe(DARK, '#FFFFFF'))

steth = L('M172 206 Q166 268 200 282 Q234 268 228 206', DARK, 5) + C(200, 292, 11, '#E4ECF6', 3.5) + C(200, 292, 4, '#8CCBF7', 2) + C(172, 204, 4.5, '#E4ECF6', 3) + C(228, 204, 4.5, '#E4ECF6', 3)
write(JB + 'neck-stethoscope.svg', svg(steth))
write(JB + 'neck-neckerchief.svg', svg(P('M168 198 Q200 218 232 198 L226 220 L200 250 L174 220 Z', '#E0463F') + ''.join(C(x, y, 3.5, '#FFFFFF', 0) for x, y in ((184, 216), (216, 216), (200, 232)))))
whistle = L('M174 206 Q200 272 226 206', '#FFD45E', 4) + P('M188 264 H214 V280 Q214 288 206 288 H196 Q188 288 188 280 Z', '#E4ECF6', 3.5) + C(200, 274, 3.5, DARK, 0)
write(JB + 'neck-whistle.svg', svg(whistle))

bag = L('M280 382 Q296 352 312 382', INK, 6) + P('M262 380 H330 L326 432 Q326 440 318 440 H274 Q266 440 266 432 Z', '#C98F63') + C(296, 410, 13, '#FFFFFF', 3) + cross(296, 410, 8)
write(JB + 'hand-bag.svg', svg(bag))
ext = L('M296 338 Q322 336 320 372', DARK, 5) + P('M272 346 H304 V420 Q304 432 294 432 H282 Q272 432 272 420 Z', '#E0463F') + P('M278 328 H298 V346 H278 Z', '#FFD45E', 3.5) + P('M274 376 H302 V396 H274 Z', '#FFFFFF', 3) + hl('M278 356 L278 366', 3.5)
write(JB + 'hand-extinguisher.svg', svg(ext))
pan = L('M270 356 L292 352', INK, 14) + L('M270 356 L292 352', '#8B5A3C', 8) + f'<ellipse cx="318" cy="352" rx="36" ry="12" fill="{DARK}" stroke="{INK}" stroke-width="4"/>' + '<ellipse cx="318" cy="350" rx="20" ry="6" fill="#FFFFFF"/><circle cx="320" cy="349" r="5" fill="#FFD45E"/>'
write(JB + 'hand-pan.svg', svg(pan))

# ------------------------------------------------------------------ 6차 추가: 부족한 아이템 채우기
def crescent(cx, cy, r, col):
    return P(f'M{cx} {cy-r} A{r} {r} 0 1 0 {cx+r*.7:.1f} {cy+r*.7:.1f} A{r*.8:.1f} {r*.8:.1f} 0 1 1 {cx} {cy-r} Z', col, 2.5)
def bowshape(cx, cy, col, dark, k=1.0):
    l = P(f'M{cx} {cy} C{cx-22*k} {cy-14*k} {cx-34*k} {cy+2*k} {cx-26*k} {cy+12*k} C{cx-18*k} {cy+20*k} {cx-6*k} {cy+8*k} {cx} {cy} Z', col, 3.5)
    r = P(f'M{cx} {cy} C{cx+22*k} {cy-14*k} {cx+34*k} {cy+2*k} {cx+26*k} {cy+12*k} C{cx+18*k} {cy+20*k} {cx+6*k} {cy+8*k} {cx} {cy} Z', col, 3.5)
    return l + r + C(cx, cy + 2, 6 * k, dark, 3)

# ===== 여자 =====
write(G + 'neck-bow.svg', svg(P('M166 200 Q200 218 234 200 L234 212 Q200 230 166 212 Z', '#FF7AA8', 4) + bowshape(200, 224, '#FF9BC0', '#FF4F86', .8)))
bw_up = P('M142 240 C96 150 30 160 34 214 C38 252 106 270 142 252 Z', '#FF9BC0') + C(70, 204, 12, '#FFFFFF', 3) + C(100, 190, 7, '#FFD45E', 2.5)
bw_lo = P('M144 262 C100 262 56 304 80 340 C106 360 142 306 148 272 Z', '#C3A6F5') + C(98, 322, 9, '#FFFFFF', 3)
write(G + 'back-butterfly.svg', svg(bw_up + bw_lo + mirror(bw_up + bw_lo)))
umb = L('M270 352 L324 236', INK, 12) + L('M270 352 L324 236', '#C98F63', 6)
umb += P('M262 230 Q320 146 382 230 Q366 216 352 230 Q336 214 322 230 Q306 214 292 230 Q278 216 262 230 Z', '#FFD45E') + L('M322 178 L292 228', INK, 3, 'opacity=".35"') + L('M322 178 L322 226', INK, 3, 'opacity=".35"') + L('M322 178 L352 228', INK, 3, 'opacity=".35"') + C(322, 165, 4, '#E0463F', 2.5)
write(G + 'hand-umbrella.svg', svg(umb))

# ===== 남자 =====
ov = P(TEE, '#FFE266')
ov += P('M148 296 H252 L246 578 H203 L200 405 L197 578 H154 Z', '#4A78C8') + P('M166 256 H234 V304 H166 Z', '#4A78C8') + L('M172 258 L160 214', INK, 16) + L('M172 258 L160 214', '#4A78C8', 9) + L('M228 258 L240 214', INK, 16) + L('M228 258 L240 214', '#4A78C8', 9)
ov += C(166, 262, 6, '#FFD45E', 3) + C(234, 262, 6, '#FFD45E', 3) + P('M184 278 H216 V298 H184 Z', '#3D66AF', 3) + L('M200 304 L200 408', INK, 3.5)
write(B + 'dress-overalls.svg', svg(ov))
write(B + 'neck-bowtie.svg', svg(P('M200 224 L164 206 L164 242 Z', '#3F96EE') + P('M200 224 L236 206 L236 242 Z', '#3F96EE') + C(200, 224, 8, '#FFD45E', 3) + ''.join(C(x, y, 3, '#FFFFFF', 0) for x, y in ((176, 220), (176, 232), (224, 220), (224, 232)))))
dw = P('M142 240 C102 188 52 186 28 212 C52 214 58 238 68 254 C80 238 98 244 102 264 C114 248 130 254 142 264 Z', '#4FC08D') + L('M138 246 C100 220 70 214 48 216', '#2E9E6B', 5) + L('M130 254 C100 246 84 252 70 258', '#2E9E6B', 5) + P('M30 214 L24 196 L44 206 Z', '#FFD45E', 3)
write(B + 'back-dragon.svg', svg(dw + mirror(dw)))
kite = L('M318 224 Q292 300 272 350', INK, 3) + P('M318 118 L352 172 L318 226 L284 172 Z', '#3F96EE') + L('M318 118 L318 226', '#FFD45E', 4) + L('M284 172 L352 172', '#FFD45E', 4)
kite += P('M308 236 L322 242 L312 252 Z', '#E0463F', 2.5) + P('M300 268 L314 272 L304 282 Z', '#E0463F', 2.5) + P('M290 300 L304 304 L294 314 Z', '#E0463F', 2.5)
write(B + 'hand-kite.svg', svg(kite))

# ===== 공주 =====
bal = P(LSHOE, '#FFD7EE') + L('M158 584 L186 592', '#FF7AA8', 3.5) + L('M186 584 L158 592', '#FF7AA8', 3.5) + bowshape(172, 580, '#FF7AA8', '#E0457F', .32) + hl('M150 600 Q166 606 184 604', 3)
write(PR + 'shoes-ballet.svg', svg(bal + mirror(bal)))
write(PR + 'back-cape.svg', cape('#C3A6F5', '#FFFFFF'))
bq = L('M270 352 L286 300', '#4FC08D', 5) + L('M272 350 L306 296', '#4FC08D', 5) + L('M274 350 L322 312', '#4FC08D', 5)
bq += P('M290 296 Q310 322 336 308 Q330 336 298 330 Z', '#7BCB8A', 3)
bq += flower(284, 292, 14, '#FF9BC0') + flower(306, 280, 13, '#FFFFFF', '#FF9BC0') + flower(326, 300, 13, '#FFD45E', '#E0463F') + bowshape(284, 334, '#C3A6F5', '#9B74E8', .5)
write(PR + 'hand-bouquet.svg', svg(bq))

# ===== 왕자 =====
fh_ = P('M244 80 C284 46 322 44 340 22 C334 54 304 82 254 92 Z', '#FFE266') + L('M248 84 Q304 62 336 26', INK, 3)
write(PC + 'hat-feather.svg', svg(P('M142 98 C138 48 262 48 258 98 Z', '#3E5CC9') + hl('M154 78 Q168 60 196 56') + P('M116 98 Q200 120 294 86 Q282 114 200 120 Q128 118 116 98 Z', '#3E5CC9') + fh_ + C(236, 84, 6, '#FFC83D', 3)))
jab = P('M172 204 Q200 222 228 204 L238 230 Q236 242 226 238 Q224 254 212 248 Q206 262 196 252 Q184 260 180 246 Q168 250 168 238 Q162 238 162 228 Z', '#FFFFFF') + L('M196 226 L198 244', INK, 3, 'opacity=".25"') + L('M206 226 L206 244', INK, 3, 'opacity=".25"') + C(200, 232, 5, '#E0463F', 3)
write(PC + 'neck-jabot.svg', svg(jab))
write(PC + 'back-cape-blue.svg', cape('#3E5CC9', '#FFC83D'))

# ===== 크리스마스 =====
tree = P('M200 246 L176 280 H224 Z', '#FFFFFF', 3) + P('M200 264 L170 304 H230 Z', '#FFFFFF', 3) + P('M193 304 H207 V316 H193 Z', '#8B5A3C', 3) + P(star(200, 240, 8, 3.6), '#FFD45E', 2.5) + C(190, 292, 3.5, '#E0463F', 0) + C(210, 284, 3.5, '#E0463F', 0) + C(200, 272, 3.5, '#FFD45E', 0)
write(X + 'top-tree.svg', sweater('#2E9E6B', '#FFFFFF', tree, '#E0463F'))
elf = dress_short('#2E9E6B', '#E0463F', fur='#E0463F') + P('M168 296 H232 V312 H168 Z', '#FFD45E', 3) + ''.join(C(x, y, 4, '#FFFFFF', 0) for x, y in ((140, 420), (180, 400), (226, 420), (260, 400), (200, 440)))
write(X + 'dress-elf.svg', svg(elf))
write(X + 'bottom-skirt.svg', skirt('#E0463F', '#2E9E6B'))
el = P(KS, '#2E9E6B') + P('M139 604 H200 V609 Q200 613 190 613 H148 Q139 613 139 604 Z', '#E0463F', 3) + C(137, 596, 6, '#FFD45E', 3) + hl('M168 580 L168 590', 3.5)
write(X + 'shoes-elf.svg', svg(el + mirror(el)))
write(X + 'neck-holly.svg', svg(P('M200 224 L164 206 L164 242 Z', '#2E9E6B') + P('M200 224 L236 206 L236 242 Z', '#2E9E6B') + C(200, 224, 7, '#E0463F', 3) + C(190, 232, 5, '#E0463F', 3) + C(210, 232, 5, '#E0463F', 3)))
aw = P('M142 240 C100 170 50 158 28 186 C26 208 50 218 40 238 C60 244 70 262 62 278 C90 278 118 268 142 258 Z', '#FFFFFF') + L('M138 244 C100 214 72 196 52 190', INK, 3, 'opacity=".3"') + L('M132 252 C104 244 82 246 62 252', INK, 3, 'opacity=".3"') + shade('M62 278 C90 278 118 268 142 258 L140 248 C116 260 90 266 66 266 Z', .1)
write(X + 'back-angel.svg', svg(aw + mirror(aw)))

# ===== 할로윈 =====
rag = 'M152 338 H248 L284 452 L262 436 L240 458 L214 438 L190 460 L164 438 L140 458 L118 436 L116 452 Z'
write(HW + 'bottom-skirt.svg', svg(P(rag, DARK) + P('M150 334 H250 V352 H150 Z', '#9B74E8', 4) + P(star(176, 410, 9, 4), '#FFD45E', 2.5) + P(star(226, 396, 8, 3.6), '#FF9B3D', 2.5)))
write(HW + 'shoes-boots.svg', boots('#FF9B3D', DARK))
sp = ''.join(L(f'M{200+dx} {y0} q{dx*0.9:.0f} {-14} {dx*1.6:.0f} {dy}', DARK, 3.5) for dx, y0, dy in ((8, 266, -8), (10, 270, 2), (10, 274, 12), (8, 278, 22), (-8, 266, -8), (-10, 270, 2), (-10, 274, 12), (-8, 278, 22)))
write(HW + 'neck-spider.svg', svg(L('M170 208 Q200 262 230 208', '#C3A6F5', 4) + sp + C(200, 276, 9, DARK, 3.5) + C(200, 266, 5.5, DARK, 3) + C(198, 265, 1.5, '#FF9B3D', 0) + C(202, 265, 1.5, '#FF9B3D', 0)))

# ===== 동물 잠옷 =====
moons = crescent(176, 264, 10, '#8CCBF7') + crescent(228, 258, 9, '#8CCBF7') + crescent(202, 300, 11, '#8CCBF7') + crescent(172, 328, 9, '#8CCBF7') + P(star(232, 322, 7, 3), '#8CCBF7', 2)
write(AN + 'top-moon.svg', sweater('#FFE08A', '#FFFFFF', moons, '#FFFFFF'))
pm = P(PANTS, '#FFE08A') + P('M150 334 H250 V352 H150 Z', '#FFE08A') + L('M200 352 L200 408', INK, 3.5) + P('M154 548 H198 L197 578 H154 Z', '#FFFFFF', 4) + P('M202 548 H246 L246 578 H203 Z', '#FFFFFF', 4)
pm += crescent(174, 410, 9, '#8CCBF7') + crescent(226, 440, 9, '#8CCBF7') + crescent(176, 490, 9, '#8CCBF7') + crescent(224, 516, 9, '#8CCBF7')
write(AN + 'bottom-moon.svg', svg(pm))
sock = P('M162 552 H204 V598 Q204 610 190 610 H150 Q140 610 142 598 Q146 586 162 582 Z', '#FFFFFF') + P('M162 560 H204 V568 H162 Z', '#FF9BC0', 2.5) + P('M162 574 H204 V582 H164 Z', '#FF9BC0', 2.5)
write(AN + 'shoes-socks.svg', svg(sock + mirror(sock)))
write(AN + 'neck-bow.svg', svg(P('M166 200 Q200 218 234 200 L234 210 Q200 228 166 210 Z', '#C3A6F5', 3.5) + bowshape(200, 226, '#FF9BC0', '#E0457F', .9)))

# ===== 직업놀이 =====
write(JB + 'hat-construction.svg', svg(P('M120 102 H280 V114 Q200 124 120 114 Z', '#FFD45E') + P('M134 104 C132 46 268 46 266 104 Z', '#FFD45E') + hl('M150 84 Q166 62 196 56') + P('M188 50 H212 V104 H188 Z', '#FFE266', 3.5) + L('M170 96 L170 62', INK, 3, 'opacity=".25"') + L('M230 96 L230 62', INK, 3, 'opacity=".25"')))
astro = onesie('#E4ECF6', '#E4ECF6', None, P('M176 258 H224 V302 H176 Z', '#FFFFFF', 3) + C(188, 272, 5, '#E0463F', 2.5) + C(212, 272, 5, '#3F96EE', 2.5) + L('M184 290 H216', INK, 3.5) + P(star(160, 252, 8, 3.6), '#FFD45E', 2.5) + P('M170 330 H230 V344 H170 Z', '#FF9B3D', 3) + C(200, 337, 4, '#FFFFFF', 2))
write(JB + 'dress-astronaut.svg', astro)
mech = onesie('#3F96EE', '#3F96EE', None, P('M214 262 H240 V286 H214 Z', '#2F7FD1', 3) + L('M200 214 L200 368', INK, 3.5) + C(190, 270, 4, '#FFD45E', 2.5) + C(190, 310, 4, '#FFD45E', 2.5) + P('M160 262 H182 V274 H160 Z', '#FFFFFF', 3))
write(JB + 'dress-mechanic.svg', mech)
wr = P('M268 350 L280 358 L322 290 L310 282 Z', '#E4ECF6') + C(316, 278, 17, '#E4ECF6') + P('M306 264 L316 280 L328 266 Z', '#FFFFFF', 3) + hl('M276 352 L308 296', 3)
write(JB + 'hand-wrench.svg', svg(wr))

# ------------------------------------------------------------------ 7차 추가: 신발 · 악세사리(머리 장식, 목걸이, 손에 드는 것)
def E(cx, cy, rx, ry, fill, sw=4):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
def lp(d, col, w):  # 윤곽선이 있는 굵은 선(끈, 막대)
    return L(d, INK, w + 6) + L(d, col, w)
def qpt(p0, p1, p2, t):
    return ((1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0], (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1])
def dual(left):
    return svg(left + mirror(left))

# ---- 신발 ----
LB2 = 'M162 556 H202 V600 Q202 613 190 613 H150 Q141 613 143 602 Q148 590 162 586 Z'
SOLE = 'M143 602 H200 V608 Q200 613 190 613 H150 Q141 613 143 602 Z'
# 보라 구두 (끈 + 단추)
mary = P(LSHOE, '#B28CF0') + P(SOLE, '#FFFFFF', 3) + P('M163 576 H200 V586 H163 Z', '#FFFFFF', 3.5) + C(181, 581, 3.2, '#B28CF0', 2) + hl('M150 594 L156 590', 3.5)
write(G + 'shoes-mary.svg', dual(mary))
# 롤러스케이트
def roller(color):
    s = P(LB2.replace('M162 556', 'M162 566').replace('V600', 'V600'), color) + P(SOLE, '#FFFFFF', 3) + P('M141 613 H202 V618 H141 Z', '#6B5B8C', 3)
    s += L('M170 572 L192 578', '#fff', 3.5) + L('M168 582 L192 588', '#fff', 3.5) + hl('M166 592 L166 602', 3)
    s += C(156, 626, 8, '#FFFFFF', 3.5) + C(156, 626, 2.5, color, 0) + C(189, 626, 8, '#FFFFFF', 3.5) + C(189, 626, 2.5, color, 0)
    return dual(s)
write(G + 'shoes-roller.svg', roller('#FF7AA8'))
write(B + 'shoes-roller.svg', roller('#4FA3F7'))
# 하이탑 운동화
hit = P(LB2, '#E0463F') + P(SOLE, '#FFFFFF', 3) + C(182, 570, 8.5, '#FFFFFF', 3) + P(star(182, 570, 5.5, 2.4), '#E0463F', 1.5)
hit += L('M168 586 L192 592', '#fff', 3.5) + L('M166 596 L192 600', '#fff', 3.5) + hl('M168 562 L168 576', 3)
write(B + 'shoes-hightop.svg', dual(hit))
# 별 부츠
sb = P(LB2, '#FFB6D9') + P('M156 548 H208 V564 H156 Z', '#FFFFFF', 4) + P(star(184, 580, 9, 4), '#FFE266', 2.5) + P(SOLE, '#FF7AA8', 3) + hl('M168 570 L168 588', 3)
write(PR + 'shoes-starboot.svg', dual(sb))
# 금색 구두
gold = P(LSHOE, '#FFC83D') + P(SOLE, '#FFFFFF', 3) + P('M158 580 H186 V592 H158 Z', '#FFE9A8', 3) + L('M172 580 V592', INK, 2.5) + hl('M150 596 L156 592', 3.5)
write(PC + 'shoes-gold.svg', dual(gold))
# 눈 장화
snow_b = P(LB2, '#8CCBF7') + P('M156 540 H208 V560 H156 Z', '#FFFFFF', 4) + L('M166 572 H198', '#fff', 4, 'opacity=".8"') + P(SOLE, '#FFFFFF', 3) + hl('M168 566 L168 588', 3.5)
write(X + 'shoes-snow.svg', dual(snow_b))
# 버선 (코가 위로 올라간 흰 양말)
BS = 'M166 568 H200 V602 Q200 613 190 613 H148 Q134 613 132 600 Q131 592 140 584 Q146 592 154 592 Q162 590 166 584 Z'
bs = P(BS, '#FFFFFF') + shade('M148 604 H200 V610 Q200 613 190 613 H148 Q140 613 138 606 Z', .12) + P('M166 568 H200 V578 H166 Z', '#FF9BC0', 3.5) + L('M150 598 Q158 592 166 592', INK, 2.5, 'opacity=".4"')
write(H + 'shoes-beoseon.svg', dual(bs))
# 호박 신발
pk = P(LSHOE, '#FF9B3D') + P(SOLE, '#4FC08D', 3) + L('M160 582 Q154 596 160 606', INK, 3, 'opacity=".3"') + L('M176 578 Q172 594 176 606', INK, 3, 'opacity=".3"') + P('M180 572 H188 V580 H180 Z', '#4FC08D', 3) + hl('M150 596 L156 592', 3.5)
write(HW + 'shoes-pumpkin.svg', dual(pk))
# 토끼 슬리퍼
bunny_s = P('M148 566 Q136 530 152 524 Q166 532 162 566 Z', '#FFFFFF') + P('M150 558 Q144 538 152 534 Q158 542 156 558 Z', '#FFB6D9', 2.5)
bunny_s += P(LSHOE, '#FFFFFF') + P(SOLE, '#FFB6D9', 3) + C(157, 598, 3.5, '#FFB6D9', 2.5) + hl('M166 580 L166 592', 3.5)
write(AN + 'shoes-bunny.svg', dual(bunny_s))
# 곰 발 슬리퍼
bear_s = P(LSHOE, '#C98F63') + P(SOLE, '#EEC19A', 3) + E(158, 600, 8, 5.5, '#EEC19A', 2.5) + C(148, 592, 3.4, '#EEC19A', 2.2) + C(156, 588, 3.4, '#EEC19A', 2.2) + C(165, 589, 3.4, '#EEC19A', 2.2) + hl('M170 578 L170 590', 3.5)
write(AN + 'shoes-bear.svg', dual(bear_s))
# 병원 신발 (흰 크록스)
clog = P(LSHOE, '#FFFFFF') + P('M163 576 H200 V588 H163 Z', '#8CCBF7', 3.5) + P(SOLE, '#E4ECF6', 3) + ''.join(C(x, 600, 2.6, INK, 0) for x in (152, 160, 168)) + hl('M148 596 L154 592', 3.5)
write(JB + 'shoes-clog.svg', dual(clog))
# 안전화
saf = P(LB2, '#D9A441') + P('M162 546 H202 V558 H162 Z', '#8B5A3C', 3.5) + P('M143 602 Q148 590 162 586 L174 596 V612 H150 Q141 613 143 602 Z', '#C9D2DE', 3.5) + L('M170 566 L192 572', '#fff', 3.5) + L('M168 576 L192 582', '#fff', 3.5) + P(SOLE, '#6B4A34', 3)
write(JB + 'shoes-safety.svg', dual(saf))

# ---- 머리 장식 (hat 부위) ----
# 하트 머리띠
band = lp('M138 116 C132 42 268 42 262 116', '#FF7AA8', 7)
write(G + 'hat-headband.svg', svg(band + heart(200, 62, 12, '#FFFFFF') + heart(160, 74, 8, '#FFD45E') + heart(240, 74, 8, '#FFD45E')))
# 밀짚모자
straw = P('M92 102 Q200 66 308 102 Q304 126 200 130 Q96 126 92 102 Z', '#F2D08B') + P('M140 100 C134 38 266 38 260 100 Z', '#F2D08B')
straw += L('M150 70 Q200 56 250 70', INK, 3, 'opacity=".2"') + L('M146 84 Q200 72 254 84', INK, 3, 'opacity=".2"') + hl('M152 80 Q164 56 196 50')
straw += P('M140 90 H260 L262 104 Q200 112 138 104 Z', '#FF7AA8') + bowshape(252, 100, '#FF7AA8', '#E0457F', .65)
write(G + 'hat-sunhat.svg', svg(straw))
# 벙거지
bucket = P('M118 98 Q200 82 282 98 Q292 114 272 118 Q200 126 128 118 Q108 114 118 98 Z', '#3FA877') + P('M138 100 C134 50 266 50 262 100 Z', '#7BCB8A')
bucket += hl('M150 80 Q164 62 194 58') + L('M138 92 Q200 104 262 92', INK, 3, 'opacity=".3"') + L('M126 110 Q200 120 274 110', '#fff', 3, 'opacity=".5"')
write(B + 'hat-bucket.svg', svg(bucket))
# 자전거 헬멧
hel = P('M130 108 C124 38 276 38 270 108 Q200 96 130 108 Z', '#FFD45E') + ''.join(L(d, '#fff', 6, 'opacity=".9"') for d in ('M170 98 C166 82 176 70 192 64', 'M200 98 V64', 'M230 98 C234 82 224 70 208 64'))
hel += L('M150 106 L144 146', INK, 4) + L('M250 106 L256 146', INK, 4) + C(145, 138, 4, '#E0463F', 2.5) + C(255, 138, 4, '#E0463F', 2.5) + hl('M142 84 Q148 62 166 52', 4)
write(B + 'hat-helmet.svg', svg(hel))
# 진주 머리띠
pt = ''
for i in range(10):
    x, y = qpt((138, 108), (200, 36), (262, 108), i / 9)
    pt += C(round(x, 1), round(y, 1), 6.5, '#FFFFFF', 3)
write(PR + 'hat-pearlband.svg', svg(L('M138 108 Q200 36 262 108', INK, 5) + pt + P(f'M200 52 L210 62 L200 76 L190 62 Z', '#FF9BC0', 3)))
# 실크 모자
silk = P('M126 94 Q200 74 274 94 Q274 108 200 110 Q126 108 126 94 Z', '#4B4F9C') + P('M150 92 V30 Q200 20 250 30 V92 Z', '#4B4F9C') + P('M150 72 H250 V92 H150 Z', '#FFC83D') + hl('M160 40 L160 64', 4)
write(PC + 'hat-silk.svg', svg(silk))
# 귀마개
earm = lp('M130 132 C124 46 276 46 270 132', '#FFFFFF', 7)
for sx in (126, 274):
    earm += C(sx, 140, 20, '#E0463F') + C(sx, 140, 11, '#FF8A80', 3)
write(X + 'hat-earmuff.svg', svg(earm))
# 눈꽃 머리띠
def flake(cx, cy, r):
    a = ''.join(f'M{cx} {cy} l{r*math.cos(math.radians(t)):.1f} {r*math.sin(math.radians(t)):.1f} ' for t in (0, 60, 120, 180, 240, 300))
    return L(a, INK, 9) + L(a, '#FFFFFF', 4.5) + C(cx, cy, 3.5, '#FFFFFF', 2)
write(X + 'hat-flake.svg', svg(lp('M138 116 C132 42 268 42 262 116', '#8CCBF7', 7) + flake(200, 58, 15) + flake(158, 76, 10) + flake(242, 76, 10)))
# 아얌
ay = P('M136 108 C130 50 270 50 264 108 Z', '#D8467A') + P('M126 98 Q200 76 274 98 Q286 118 268 122 Q200 110 132 122 Q114 118 126 98 Z', '#3A3050') + hl('M148 76 Q164 58 192 54')
ay += C(200, 72, 7, '#FFD45E', 3) + C(172, 80, 4.5, '#FFD45E', 2.5) + C(228, 80, 4.5, '#FFD45E', 2.5) + L('M140 106 Q200 94 260 106', '#fff', 3, 'opacity=".4"')
write(H + 'hat-ayam.svg', svg(ay))
# 호박 모자
pm = E(160, 76, 34, 36, '#FF9B3D') + E(240, 76, 34, 36, '#FF9B3D') + E(200, 74, 40, 40, '#FFB45E') + L('M200 36 Q188 74 200 112', INK, 3, 'opacity=".3"')
pm += L('M168 44 Q150 76 170 108', INK, 3, 'opacity=".25"') + L('M232 44 Q250 76 230 108', INK, 3, 'opacity=".25"') + P('M194 38 Q194 18 212 14 L216 24 Q206 28 208 40 Z', '#4FC08D', 3.5) + hl('M176 54 Q164 66 168 84', 4)
write(HW + 'hat-pumpkin.svg', svg(pm))
# 수면 안대 (이마 위로 올림)
mask = lp('M134 112 Q140 92 164 96', '#B28CF0', 5) + lp('M266 112 Q260 92 236 96', '#B28CF0', 5) + E(200, 96, 42, 19, '#B28CF0')
mask += L('M176 98 Q184 106 192 98', INK, 3.5) + L('M208 98 Q216 106 224 98', INK, 3.5) + P(star(160, 88, 4.5, 2), '#FFE266', 1.5) + P(star(240, 88, 4.5, 2), '#FFE266', 1.5) + hl('M170 86 Q186 80 204 80', 4)
write(AN + 'hat-eyemask.svg', svg(mask))
# 선장 모자
cp = P('M134 96 C130 48 270 48 266 96 Z', '#FFFFFF') + P('M140 100 Q200 120 260 100 Q256 122 200 124 Q144 122 140 100 Z', '#3B4F9C') + P('M132 84 Q200 98 268 84 L270 100 Q200 114 130 100 Z', '#3B4F9C') + P(star(200, 68, 10, 4.5), '#FFC83D', 2.5) + hl('M148 74 Q162 56 188 52')
write(JB + 'hat-captain.svg', svg(cp))

# ---- 목걸이 (neck 부위) ----
lei = ''
for i in range(7):
    x, y = qpt((164, 204), (200, 268), (236, 204), i / 6)
    lei += flower(round(x), round(y), 8, '#FF9BC0' if i % 2 == 0 else '#FFFFFF', '#FFD45E')
write(G + 'neck-lei.svg', svg(lei))
write(B + 'neck-medal.svg', svg(lp('M170 198 L200 250 L230 198', '#E0463F', 9) + C(200, 268, 17, '#FFD45E') + C(200, 268, 10.5, '#FFC83D', 2.5) + P(star(200, 268, 7, 3), '#FFFFFF', 1.5) + hl('M188 258 Q190 254 194 252', 3)))
write(PR + 'neck-gem.svg', svg(L('M166 204 Q200 252 234 204', '#FFC83D', 3.5) + P('M200 244 L214 260 L200 284 L186 260 Z', '#FF9BC0') + L('M200 244 V284', INK, 2, 'opacity=".25"') + hl('M192 256 L196 252', 3) + C(200, 244, 4, '#FFC83D', 2.5)))
write(PC + 'neck-chain.svg', svg(L('M162 204 Q200 266 238 204', INK, 9) + L('M162 204 Q200 266 238 204', '#FFC83D', 4.5, 'stroke-dasharray="6 4"') + C(200, 262, 14, '#FFC83D') + C(200, 262, 7.5, '#4FA3F7', 2.5) + hl('M193 255 L196 252', 3)))
write(X + 'neck-bell.svg', svg(P('M164 196 Q200 218 236 196 L236 208 Q200 230 164 208 Z', '#E0463F') + C(200, 238, 13, '#FFC83D') + L('M190 242 H210', INK, 3) + C(200, 226, 3.5, '#FFE08A', 2.5) + hl('M192 230 Q190 236 193 240', 3) + P('M214 218 q8 -10 18 -4 q-4 10 -14 10 Z', '#2E9E6B', 3) + C(222, 222, 3, '#E0463F', 1.5)))
bat_n = P('M164 198 Q200 220 236 198 L236 208 Q200 230 164 208 Z', '#2B2540') + P('M200 240 Q186 228 168 236 Q174 242 176 250 Q184 244 190 252 Q196 246 200 256 Q204 246 210 252 Q216 244 224 250 Q226 242 232 236 Q214 228 200 240 Z', '#9B74E8') + C(194, 243, 2, '#fff', 0) + C(206, 243, 2, '#fff', 0)
write(HW + 'neck-bat.svg', svg(bat_n))
write(AN + 'neck-moon.svg', svg(L('M166 204 Q200 252 234 204', '#FFD45E', 3.5) + crescent(200, 262, 15, '#FFD45E') + P(star(222, 268, 6, 2.6), '#FFFFFF', 2) + hl('M192 254 Q188 262 192 270', 3)))
tie = P('M190 206 H210 L214 222 H186 Z', '#E0463F') + P('M187 222 H213 L222 304 L200 326 L178 304 Z', '#E0463F') + L('M184 252 L216 246', '#fff', 5, 'opacity=".8"') + L('M182 276 L218 270', '#fff', 5, 'opacity=".8"') + hl('M192 232 L190 290', 3.5)
write(JB + 'neck-tie.svg', svg(tie))

# ---- 손에 드는 것 (hand 부위, 오른손 (270,352)) ----
def lollipop(candy, swirl):
    s = lp('M270 356 L304 266', '#FFFFFF', 5) + C(312, 244, 25, candy)
    s += L('M312 244 m0 0 a4 4 0 0 1 8 0 a9 9 0 0 1 -18 0 a15 15 0 0 1 30 0', swirl, 4) + hl('M296 232 Q300 224 308 221', 4)
    return svg(s)
write(G + 'hand-lollipop.svg', lollipop('#FF7AA8', '#FFFFFF'))
write(HW + 'hand-lollipop.svg', lollipop('#9B74E8', '#FF9B3D'))
ice = P('M254 318 H286 L270 362 Z', '#E8B070') + L('M258 326 L278 346', INK, 2.5, 'opacity=".3"') + L('M282 326 L262 346', INK, 2.5, 'opacity=".3"') + C(270, 306, 21, '#FFB6D9') + C(270, 286, 16, '#9BE3C8') + C(270, 268, 6, '#E0463F', 2.5) + hl('M256 298 Q256 290 262 286', 4)
write(G + 'hand-icecream.svg', svg(ice))
rock = P('M274 336 L254 362 L276 352 Z', '#E0463F') + P('M308 336 L328 362 L306 352 Z', '#E0463F') + P('M291 246 Q316 282 308 340 H274 Q266 282 291 246 Z', '#E4ECF6') + P('M291 246 Q306 266 310 284 H272 Q276 266 291 246 Z', '#E0463F') + C(291, 306, 10, '#8CCBF7') + P('M280 340 Q291 376 302 340 Z', '#FF9B3D') + hl('M279 302 Q277 318 280 328', 4)
write(B + 'hand-rocket.svg', svg(rock))
mir = lp('M270 358 L296 296', '#FF9BC0', 6) + C(306, 268, 27, '#FF9BC0') + C(306, 268, 18, '#DFF3FF', 3) + hl('M296 260 Q298 254 304 252', 4) + P(star(306, 238, 6, 2.6), '#FFFFFF', 1.5)
write(PR + 'hand-mirror.svg', svg(mir))
trum = P('M262 346 H316 V358 H262 Z', '#FFC83D') + P('M316 338 L348 318 V386 L316 366 Z', '#FFC83D') + P('M254 347 H264 V357 H254 Z', '#FFE08A', 3) + ''.join(P(f'M{x} 332 h8 v14 h-8 Z', '#FFE08A', 3) for x in (278, 292, 304)) + hl('M268 350 H308', 3.5)
write(PC + 'hand-trumpet.svg', svg(f'<g transform="rotate(-38 270 352)">{trum}</g>'))
stock = P('M262 346 H300 V392 Q300 410 322 414 Q338 424 322 436 Q286 444 268 420 Q262 404 262 346 Z', '#E0463F') + P('M318 414 Q338 424 322 436 Q312 440 304 436 Q316 430 318 414 Z', '#FFFFFF', 3) + P('M258 330 H304 V350 H258 Z', '#FFFFFF') + L('M268 372 H298', '#fff', 5, 'opacity=".8"') + L('M270 388 H298', '#fff', 5, 'opacity=".8"') + hl('M268 356 V400', 3.5)
write(X + 'hand-stocking.svg', svg(stock))
lant = lp('M270 362 L330 256', '#8B5A3C', 5) + L('M330 256 V282', INK, 3) + P('M306 286 H354 Q362 322 354 356 H306 Q298 322 306 286 Z', '#E0463F') + P('M304 280 H356 V292 H304 Z', '#3F6FD0') + P('M304 350 H356 V362 H304 Z', '#3F6FD0') + E(330, 322, 11, 18, '#FFE9A8', 3) + L('M330 362 V384', '#FFD45E', 4) + C(330, 388, 4.5, '#FFD45E', 2.5)
write(H + 'hand-lantern.svg', svg(lant))
milk = lp('M308 334 Q332 334 328 354 Q324 370 306 368', '#8CCBF7', 5) + P('M262 322 H308 V372 Q308 384 296 384 H274 Q262 384 262 372 Z', '#8CCBF7') + E(285, 322, 23, 7, '#FFFFFF') + P(star(285, 354, 9, 4), '#FFFFFF', 2) + hl('M270 336 V368', 3.5)
write(AN + 'hand-milk.svg', svg(milk))
lad = lp('M270 358 L316 272', '#C9D2DE', 6) + C(328, 252, 19, '#C9D2DE') + C(328, 252, 11, '#9AA7BA', 2.5) + hl('M314 242 Q318 236 324 234', 3.5)
write(JB + 'hand-ladle.svg', svg(lad))

# ------------------------------------------------------------------ 8차 추가: 머리 모양
BANGS_STRAIGHT = 'M128 150 C118 86 156 60 200 60 C244 60 282 86 272 150 L260 150 C258 132 254 120 248 112 Q200 124 152 112 C146 120 142 132 140 150 Z'
def whair(folder, name, front, back=None):
    write(folder + f'hair-{name}.svg', svg(front))
    if back:
        write(folder + f'hair-{name}-back.svg', svg(back))

def h_bob(color):
    return P(BANGS_STRAIGHT, color) + hl(HAIR_HL), P('M122 128 C108 170 112 206 132 222 Q200 236 268 222 C288 206 292 170 278 128 Z', color)

def h_braid(color, tie):
    one = sil([('e', 114, 164, 20, 22), ('e', 110, 196, 19, 21), ('e', 106, 228, 18, 20), ('e', 104, 258, 16, 18), ('e', 104, 282, 13, 14)], color, 8)
    one += ''.join(L(f'M{x-10} {y-6} L{x+10} {y+8}', INK, 3, 'opacity=".25"') for x, y in ((114, 164), (110, 196), (106, 228), (104, 258)))
    one += C(104, 296, 8, tie, 3)
    return P(HAIR_FRONT['bangs'], color) + hl(HAIR_HL), one + mirror(one)

def h_ponytail(color, tie):
    tail = P('M262 96 C306 84 332 128 322 186 C316 226 296 258 270 272 C288 236 282 206 270 176 C262 150 262 120 262 96 Z', color) + L('M300 120 Q314 150 306 190', '#fff', 5, 'opacity=".55"')
    return P(HAIR_FRONT['bangs'], color) + hl(HAIR_HL) + C(266, 98, 11, tie), tail

def h_wavy(color):
    back = P('M122 128 C96 190 108 230 98 262 Q112 294 138 278 Q164 304 200 286 Q236 304 262 278 Q288 294 302 262 C292 230 304 190 278 128 Z', color)
    return P(HAIR_FRONT['bangs'], color) + hl(HAIR_HL) + L('M150 130 Q140 170 148 206', '#fff', 4, 'opacity=".35"'), back

def h_pigtails(color, tie):
    one = P('M140 98 C104 62 56 84 62 140 C66 176 96 186 108 168 C98 146 112 122 144 116 Z', color) + L('M90 96 Q70 110 72 140', '#fff', 5, 'opacity=".55"')
    return P(HAIR_FRONT['bangs'], color) + hl(HAIR_HL) + C(138, 104, 9, tie) + C(262, 104, 9, tie), one + mirror(one)

def h_afro(color):
    sh = [('e', 200, 120, 92, 80)]
    for a in range(-200, 21, 24):
        sh.append(('c', round(200 + 86 * math.cos(math.radians(a))), round(122 + 80 * math.sin(math.radians(a))), 28))
    sh += [('c', 112, 176, 26), ('c', 288, 176, 26)]
    return P(HAIR_FRONT['short'], color) + hl(HAIR_HL), sil(sh, color, 8)

def h_bunbun(color, tie):
    return C(150, 58, 25, color) + C(250, 58, 25, color) + P(HAIR_FRONT['bangs'], color) + hl(HAIR_HL) + hl('M138 50 Q144 42 154 40', 4) + hl('M238 50 Q244 42 254 40', 4) + L('M150 80 Q150 88 150 90', tie, 1) + C(150, 82, 7, tie) + C(250, 82, 7, tie)

def h_mohawk(color):
    crest = P('M176 100 C170 72 176 46 186 22 C192 40 196 44 200 24 C204 44 208 40 214 22 C224 46 230 72 224 100 Z', color)
    return P(HAIR_FRONT['short'], color) + crest + hl('M184 60 L190 40', 4) + hl(HAIR_HL)

def h_quiff(color):
    return P('M130 148 C114 90 134 38 186 30 C242 22 284 66 270 148 C264 122 254 104 238 100 C226 90 190 80 164 90 C146 100 136 124 130 148 Z', color) + hl('M150 70 Q166 44 204 40') + L('M214 48 Q238 54 246 76', INK, 3, 'opacity=".25"')

def h_bowl(color):
    return P(BANGS_STRAIGHT, color) + hl(HAIR_HL)

def h_bun_high(color):
    return C(200, 48, 26, color) + P(HAIR_FRONT['bangs'], color) + hl(HAIR_HL) + hl('M186 38 Q192 30 202 29', 4) + L('M182 68 Q200 80 218 68', '#FFC83D', 9)

# 여자
f, b = h_bob('#2F2445');   whair(G, 'bob', f, b)
f, b = h_braid('#C9783D', '#FF7AA8'); whair(G, 'braid', f, b)
f, b = h_ponytail('#5A3E2B', '#FF7AA8'); whair(G, 'ponytail', f, b)
f, b = h_wavy('#D9822B'); whair(G, 'wavy', f, b)
f, b = h_pigtails('#2B2540', '#FF7AA8'); whair(G, 'pigtails', f, b)
whair(G, 'bunbun', h_bunbun('#5A3E2B', '#FF7AA8'))
f, b = h_afro('#3B2A24'); whair(G, 'afro', f, b)
# 남자
whair(B, 'mohawk', h_mohawk('#3F96EE'))
whair(B, 'quiff', h_quiff('#4B3425'))
whair(B, 'bowl', h_bowl('#2B2540'))
# 공주·왕자
f, b = h_braid('#F3BE45', '#FF9BC0'); whair(PR, 'braid', f, b)
whair(PR, 'bun', h_bun_high('#F3BE45'))
f, b = h_bob('#F3BE45'); whair(PC, 'bob', f, b)
whair(PC, 'quiff', h_quiff('#F3BE45'))
# 한복·할로윈·동물
f, b = h_braid('#2B2540', '#E0457F'); whair(H, 'braid', f, b)
f, b = h_bob('#2B2540'); whair(HW, 'bob', f, b)
whair(HW, 'mohawk', h_mohawk('#FF9B3D'))
whair(AN, 'bunbun', h_bunbun('#D9B27C', '#FFFFFF'))

F = 'items/face/'
# ------------------------------------------------------------------ 9차 추가: 얼굴 악세사리 (face 부위, 눈 (172,144)/(228,144), 입 y168~180)
def fring(d_shape, col, w=4, lens='#DFF3FF', lens_op=.35):
    """윤곽선 + 색 테두리 + 투명한 렌즈를 가진 안경알 하나. d_shape는 path d."""
    return (f'<path d="{d_shape}" fill="{lens}" fill-opacity="{lens_op}" stroke="{INK}" stroke-width="{w+6}" stroke-linejoin="round"/>'
            f'<path d="{d_shape}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>')
def circ_d(cx, cy, r):
    return f'M{cx-r} {cy} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0 Z'
def rrect_d(cx, cy, w, h, r):
    x, y = cx - w/2, cy - h/2
    return f'M{x+r} {y} H{x+w-r} Q{x+w} {y} {x+w} {y+r} V{y+h-r} Q{x+w} {y+h} {x+w-r} {y+h} H{x+r} Q{x} {y+h} {x} {y+h-r} V{y+r} Q{x} {y} {x+r} {y} Z'
def heart_d(cx, cy, s):
    return f'M{cx} {cy+s} C{cx-s*1.6} {cy-s*0.2} {cx-s*0.6} {cy-s*1.2} {cx} {cy-s*0.4} C{cx+s*0.6} {cy-s*1.2} {cx+s*1.6} {cy-s*0.2} {cx} {cy+s} Z'
def glasses(shape_fn, col, w=4):
    s = lp('M189 142 Q200 136 211 142', col, w) + lp('M154 140 L133 136', col, w) + lp('M246 140 L267 136', col, w)
    s += fring(shape_fn(172, 146), col, w) + fring(shape_fn(228, 146), col, w)
    return s + hl('M160 138 Q164 133 170 132', 3.5) + hl('M216 138 Q220 133 226 132', 3.5)

write(F + 'glasses-round.svg', svg(glasses(lambda x, y: circ_d(x, y, 17), '#FF7AA8')))
write(F + 'glasses-round-orange.svg', svg(glasses(lambda x, y: circ_d(x, y, 17), '#FF9B3D')))
write(F + 'glasses-square.svg', svg(glasses(lambda x, y: rrect_d(x, y, 36, 28, 8), '#3F96EE')))
write(F + 'glasses-doctor.svg', svg(glasses(lambda x, y: rrect_d(x, y, 36, 26, 7), '#2B2540')))
write(F + 'glasses-heart.svg', svg(glasses(lambda x, y: heart_d(x, y - 2, 13), '#FF4F86', 3.5)))
write(F + 'glasses-star.svg', svg(glasses(lambda x, y: star(x, y, 21, 10), '#FFC83D', 3.5)))
# 선글라스
sun = lp('M189 142 Q200 138 211 142', '#2B2540', 4) + lp('M153 138 L133 134', '#2B2540', 4) + lp('M247 138 L267 134', '#2B2540', 4)
for cx in (172, 228):
    sun += P(f'M{cx-21} 132 H{cx+21} Q{cx+22} 164 {cx} 162 Q{cx-22} 164 {cx-21} 132 Z', '#2B2540', 4)
sun += hl('M158 140 L164 134', 3.5) + hl('M214 140 L220 134', 3.5)
write(F + 'sunglasses.svg', svg(sun))
# 외알 안경 (오른쪽 눈 + 사슬)
mono = L('M244 160 Q260 190 252 232', INK, 6) + L('M244 160 Q260 190 252 232', '#FFC83D', 2.5, 'stroke-dasharray="4 3"') + fring(circ_d(228, 146, 19), '#FFC83D', 4) + hl('M216 138 Q220 133 227 132', 3.5)
write(F + 'monocle.svg', svg(mono))
# 고글
gog = lp('M130 148 H270', '#3A3050', 8) + lp('M190 146 H210', '#3F96EE', 6)
gog += fring(circ_d(172, 146, 21), '#3F96EE', 5, '#BFE8FF', .5) + fring(circ_d(228, 146, 21), '#3F96EE', 5, '#BFE8FF', .5) + hl('M158 138 Q162 132 170 130', 4) + hl('M214 138 Q218 132 226 130', 4)
write(F + 'goggles.svg', svg(gog))

# 볼 스티커
write(F + 'cheek-heart.svg', svg(heart(150, 165, 7, '#FF7AA8') + heart(250, 165, 7, '#FF7AA8')))
write(F + 'cheek-sparkle.svg', svg(P(star(150, 164, 11, 4.8), '#B28CF0', 3) + P(star(250, 164, 11, 4.8), '#B28CF0', 3) + P(star(162, 154, 5, 2.2), '#FFFFFF', 2) + P(star(238, 154, 5, 2.2), '#FFFFFF', 2)))
write(F + 'cheek-snow.svg', svg(flake(150, 165, 10) + flake(250, 165, 10)))
write(F + 'freckles.svg', svg(''.join(C(x, y, 2.4, '#B5703E', 0) for x, y in ((156, 160), (148, 166), (162, 168), (244, 160), (252, 166), (238, 168), (194, 157), (206, 157), (200, 162)))))
band = P('M229 161 H263 Q267 161 267 165 V171 Q267 175 263 175 H229 Q225 175 225 171 V165 Q225 161 229 161 Z', '#F6D2B0') + P('M240 161 H252 V175 H240 Z', '#FFFFFF', 2.5) + C(232, 168, 1.6, INK, 0) + C(260, 168, 1.6, INK, 0) + C(246, 168, 1.6, INK, 0)
write(F + 'bandaid.svg', svg(f'<g transform="rotate(-25 246 168)">{band}</g>'))
# 콧수염
write(F + 'mustache.svg', svg(P('M200 163 Q186 154 168 160 Q158 167 172 172 Q188 170 200 168 Q212 170 228 172 Q242 167 232 160 Q214 154 200 163 Z', '#5A3E2B') + hl('M176 163 Q184 160 192 162', 3.5)))
# 영웅 눈 마스크 (눈 구멍이 뚫려 있음)
hole = lambda cx: f'M{cx-12} 144 a12 15 0 1 0 24 0 a12 15 0 1 0 -24 0 Z'
mask = f'<path d="M132 130 Q200 108 268 130 Q276 164 244 166 Q222 164 200 154 Q178 164 156 166 Q124 164 132 130 Z {hole(172)} {hole(228)}" fill="#E0463F" fill-rule="evenodd" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
write(F + 'mask-hero.svg', svg(mask + hl('M146 130 Q166 120 186 120', 4)))
# 루돌프 코
write(F + 'nose-rudolph.svg', svg(C(200, 160, 10, '#E0463F') + hl('M195 155 Q197 152 201 152', 3)))
# 산타 수염
beard = P('M126 148 C122 214 160 242 200 242 C240 242 278 214 274 148 C268 168 252 176 238 174 C222 168 214 168 200 168 C186 168 178 168 162 174 C148 176 132 168 126 148 Z', '#FFFFFF')
beard += shade('M150 214 Q200 236 250 214 Q226 244 200 244 Q174 244 150 214 Z', .1) + E(178, 172, 20, 10, '#FFFFFF') + E(222, 172, 20, 10, '#FFFFFF') + P('M190 182 Q200 192 210 182 Q200 186 190 182 Z', '#C8475D', 3) + L('M150 190 Q156 206 170 212', INK, 3, 'opacity=".15"') + L('M250 190 Q244 206 230 212', INK, 3, 'opacity=".15"')
write(F + 'beard-santa.svg', svg(beard))
# 연지 곤지
write(F + 'yeonji.svg', svg(f'<circle cx="150" cy="165" r="10" fill="#F46A63"/><circle cx="250" cy="165" r="10" fill="#F46A63"/><circle cx="200" cy="104" r="6.5" fill="#F46A63" stroke="{INK}" stroke-width="2.5"/>'))
# 송곳니
write(F + 'fangs.svg', svg(P('M188 172 L193 187 L198 174 Z', '#FFFFFF', 2.8) + P('M202 174 L207 187 L212 172 Z', '#FFFFFF', 2.8)))
# 고양이 수염 + 코
wh = ''.join(L(d, INK, 3) for d in ('M146 160 L116 154', 'M146 168 L114 170', 'M148 176 L120 188', 'M254 160 L284 154', 'M254 168 L286 170', 'M252 176 L280 188'))
write(F + 'whiskers.svg', svg(wh + P('M193 155 Q200 151 207 155 Q204 165 200 165 Q196 165 193 155 Z', '#FF9BC0', 3)))
# 판다 눈
pan = ''
for cx, rot in ((172, -22), (228, 22)):
    pan += f'<g transform="rotate({rot} {cx} 146)">' + E(cx, 146, 17, 23, '#2B2540', 0) + '</g>'
    pan += E(cx, 145, 7, 9, '#FFFFFF', 0) + f'<ellipse cx="{cx}" cy="146" rx="4.2" ry="5.5" fill="{INK}"/><circle cx="{cx+1.8}" cy="143.5" r="1.6" fill="#fff"/>'
pan += E(200, 160, 7, 5, '#2B2540', 0)
write(F + 'panda.svg', svg(pan))
# 토끼 이빨
write(F + 'teeth.svg', svg(P('M190 177 H199 V188 Q199 192 195 192 Q190 192 190 188 Z', '#FFFFFF', 3) + P('M201 177 H210 V188 Q210 192 206 192 Q201 192 201 188 Z', '#FFFFFF', 3)))

# ------------------------------------------------------------------ 10차 추가: 슈퍼히어로 / 동화 공주 (원작 그림, 특정 캐릭터를 따라 그리지 않음)
HE, TL = 'items/hero/', 'items/tale/'
def bolt(cx, cy, k, col, sw=3):
    pts = [(8, -22), (-12, 4), (0, 4), (-8, 24), (14, -6), (2, -6)]
    d = 'M' + ' L'.join(f'{cx + x*k:.1f} {cy + y*k:.1f}' for x, y in pts) + ' Z'
    return P(d, col, sw)
def leaf(cx, cy, rot, col, k=1.0):
    return f'<g transform="translate({cx} {cy}) rotate({rot}) scale({k})">' + P('M-13 0 Q0 -13 13 0 Q0 13 -13 0 Z', col, 3) + L('M-9 0 H9', '#fff', 2.5, 'opacity=".55"') + '</g>'
def shellp(cx, cy, k, col):
    s = P(f'M{cx-16*k} {cy+10*k} Q{cx-20*k} {cy-12*k} {cx} {cy-16*k} Q{cx+20*k} {cy-12*k} {cx+16*k} {cy+10*k} Z', col, 3)
    s += ''.join(L(f'M{cx} {cy+9*k} L{cx+dx*k} {cy-11*k}', INK, 2, 'opacity=".3"') for dx in (-9, 0, 9))
    return s + P(f'M{cx-9*k} {cy+10*k} H{cx+9*k} L{cx} {cy+16*k} Z', col, 2.5)

# ================= 슈퍼히어로 =================
def suit(body, limb, deco='', belt=None):
    d = deco
    if belt:
        d += P('M146 340 H254 V356 H146 Z', belt, 3.5) + P('M189 338 H211 V358 H189 Z', '#FFD45E', 3)
    return onesie(body, limb, None, d)
write(HE + 'dress-star.svg', suit('#E0463F', '#3F6FD0', C(200, 272, 25, '#FFE266', 3.5) + P(star(200, 272, 17, 7.5), '#E0463F', 2.5), '#FFD45E'))
hexp = 'M200 248 L219 259 L219 281 L200 292 L181 281 L181 259 Z'
write(HE + 'dress-steel.svg', suit('#C9D2DE', '#9AA7BA', P(hexp, '#8CCBF7', 3.5) + C(200, 270, 8, '#FFFFFF', 2.5) + hl('M170 232 L170 300', 4), '#6F7F96'))
write(HE + 'dress-bolt.svg', suit('#FFD45E', '#FFD45E', bolt(200, 274, 1.15, '#E0463F'), '#E0463F'))
write(HE + 'dress-fire.svg', suit('#FF7A3D', '#2B2540', P(star(200, 272, 27, 12, 8), '#FFE266', 3), '#FFE266'))
write(HE + 'dress-night.svg', suit('#2B2540', '#2B2540', crescent(200, 272, 17, '#FFD45E') + P(star(226, 258, 6, 2.6), '#FFD45E', 2), '#9B74E8'))
write(HE + 'dress-heart.svg', suit('#FF7AA8', '#B28CF0', heart(200, 274, 17, '#FFFFFF'), '#FFFFFF'))
for nm, c1, c2 in (('red', '#E0463F', '#FFD45E'), ('blue', '#3F6FD0', '#FFFFFF'), ('dark', '#2B2540', '#9B74E8'), ('yellow', '#FFD45E', '#E0463F')):
    write(HE + f'back-cape-{nm}.svg', cape(c1, c2))
# 두건 · 헬멧 · 머리띠
cat_e = P('M130 100 L128 40 L178 72 Z', DARK) + P('M140 86 L140 58 L164 74 Z', '#9B74E8', 3)
write(HE + 'hat-cowl.svg', hood(DARK, cat_e + mirror(cat_e)))
helm = P('M128 118 C120 36 280 36 272 118 L262 152 H250 L248 112 Q200 96 152 112 L150 152 H138 Z', '#C9D2DE') + L('M200 46 V92', INK, 3.5, 'opacity=".3"') + C(200, 100, 8, '#8CCBF7', 3) + hl('M146 78 Q158 54 186 46', 4)
write(HE + 'hat-helmet.svg', svg(helm))
write(HE + 'hat-boltband.svg', svg(lp('M138 116 C132 42 268 42 262 116', '#E0463F', 7) + bolt(200, 62, 1.0, '#FFD45E')))
# 눈 마스크
def hmask(col, outer, hole_rx=12, hole_ry=15):
    hole = lambda cx: f'M{cx-hole_rx} 144 a{hole_rx} {hole_ry} 0 1 0 {2*hole_rx} 0 a{hole_rx} {hole_ry} 0 1 0 {-2*hole_rx} 0 Z'
    return svg(f'<path d="{outer} {hole(172)} {hole(228)}" fill="{col}" fill-rule="evenodd" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + hl('M146 130 Q166 120 186 120', 4))
FULL = 'M132 130 Q200 108 268 130 Q276 164 244 166 Q222 164 200 154 Q178 164 156 166 Q124 164 132 130 Z'
DOMINO = 'M138 134 Q200 120 262 134 Q268 160 244 162 Q222 160 200 152 Q178 160 156 162 Q132 160 138 134 Z'
write(HE + 'mask-blue.svg', hmask('#3F6FD0', FULL))
write(HE + 'mask-dark.svg', hmask('#2B2540', DOMINO, 11, 14))
write(HE + 'mask-pink.svg', hmask('#FF7AA8', FULL))
write(HE + 'mask-visor.svg', svg(f'<path d="M134 130 H266 Q274 130 274 140 V158 Q274 166 266 166 H134 Q126 166 126 158 V140 Q126 130 134 130 Z" fill="#8CCBF7" fill-opacity=".55" stroke="{INK}" stroke-width="4"/>' + hl('M142 138 H176', 4) + L('M200 130 V166', INK, 3, 'opacity=".3"') + C(130, 148, 4, '#FFD45E', 2.5) + C(270, 148, 4, '#FFD45E', 2.5)))
# 부츠 · 바지
write(HE + 'shoes-red.svg', boots('#E0463F', '#FFD45E'))
write(HE + 'shoes-blue.svg', boots('#3F6FD0', '#FFFFFF'))
write(HE + 'shoes-dark.svg', boots('#2B2540', '#9B74E8'))
write(HE + 'shoes-yellow.svg', boots('#FFD45E', '#E0463F'))
write(HE + 'bottom-blue.svg', pants('#3F6FD0', '#E0463F', '#fff'))
write(HE + 'bottom-dark.svg', pants('#2B2540', '#9B74E8', '#fff'))
write(HE + 'bottom-trunks.svg', shorts('#E0463F', '#FFD45E'))
# 목걸이 · 손
write(HE + 'neck-badge.svg', svg(L('M166 204 Q200 254 234 204', '#FFC83D', 3.5) + C(200, 264, 15, '#E0463F') + P(star(200, 264, 11, 4.8), '#FFFFFF', 2) + hl('M190 254 Q192 250 196 249', 3)))
write(HE + 'neck-scarf.svg', svg(P('M162 198 Q200 222 238 198 L240 218 Q200 244 160 218 Z', '#E0463F') + P('M226 226 Q262 236 280 278 L264 288 Q248 258 220 246 Z', '#E0463F') + L('M236 240 Q258 252 268 274', '#FFD45E', 3.5)))
sh_out = 'M258 312 H338 V368 Q338 408 298 426 Q258 408 258 368 Z'
sh_in = 'M268 322 H328 V366 Q328 398 298 414 Q268 398 268 366 Z'
write(HE + 'hand-shield.svg', svg(P(sh_out, '#FFD45E') + P(sh_in, '#3F6FD0', 3) + P(star(298, 362, 19, 8), '#FFE266', 3) + hl('M276 330 Q274 346 276 358', 3.5)))
write(HE + 'hand-boltwand.svg', svg(lp('M270 358 L312 276', '#FFD45E', 6) + bolt(326, 244, 1.5, '#FFE266', 3.5)))

# ================= 동화 공주 =================
def gown_inner(color, sash):
    shape = BODICE + ' C262 340 336 430 338 540 Q200 570 62 540 C64 430 138 340 150 292 Z'
    s = sil([('p', shape), ('c', 150, 228, 20), ('c', 250, 228, 20)], color) + P('M148 284 Q200 304 252 284 L254 304 Q200 322 146 304 Z', sash, 4)
    return s + hl('M120 440 C112 470 108 500 108 520', 5) + shade('M62 540 Q200 570 338 540 L336 520 Q200 550 64 520 Z', .13) + hl('M138 218 Q146 208 158 210', 4)
# 인어공주
merm = BODICE + ' L254 346 C256 430 268 484 306 544 Q272 548 252 528 Q236 568 200 582 Q164 568 148 528 Q128 548 94 544 C132 484 144 430 146 346 L150 292 Z'
m = sil([('p', merm), ('c', 150, 228, 20), ('c', 250, 228, 20)], '#4FC0A8') + P('M148 284 Q200 304 252 284 L254 302 Q200 320 146 302 Z', '#FFB6D9', 4)
m += ''.join(L(f'M{x} {y} q8 8 16 0', '#fff', 3, 'opacity=".55"') for y in (380, 412, 444, 476) for x in range(170 - (0 if y % 64 == 0 else 8), 230, 16))
m += shellp(182, 252, 1.0, '#FFB6D9') + shellp(218, 252, 1.0, '#FFB6D9') + L('M200 536 V576', INK, 3, 'opacity=".25"') + hl('M166 330 C160 380 160 440 170 490', 4) + hl('M138 218 Q146 208 158 210', 4)
write(TL + 'dress-mermaid.svg', svg(m))
# 장미 공주
rose = gown_inner('#FF8FB5', '#E0457F')
for x, y, r, pc in ((124, 498, 10, '#FF4F86'), (200, 528, 12, '#FFFFFF'), (276, 498, 10, '#FF4F86'), (168, 446, 9, '#FFFFFF'), (232, 456, 9, '#FF4F86'), (200, 296, 9, '#FFFFFF')):
    rose += flower(x, y, r, pc, '#FFD45E')
write(TL + 'dress-rose.svg', svg(rose))
# 얼음 공주
ice = gown_inner('#BFE8FF', '#8CCBF7') + flake(200, 470, 17) + flake(128, 512, 10) + flake(272, 512, 10) + flake(160, 404, 9) + flake(240, 414, 9) + flake(200, 252, 9)
ice += ''.join(P(star(x, y, 6, 2.6), '#FFFFFF', 2) for x, y in ((100, 470), (300, 470), (120, 410), (280, 420)))
write(TL + 'dress-ice.svg', svg(ice))
# 숲 공주
fo = gown_inner('#7BCB8A', '#3FA877')
for x, y, r, k in ((90, 528, -20, 1.1), (126, 548, 10, 1.1), (166, 562, 30, 1.1), (234, 562, -30, 1.1), (274, 548, -10, 1.1), (310, 528, 20, 1.1), (120, 470, 40, 1.0), (290, 480, -40, 1.0), (200, 505, 90, 1.1), (160, 420, 40, .9), (244, 430, -40, .9)):
    fo += leaf(x, y, r, '#3FA877', k)
write(TL + 'dress-forest.svg', svg(fo))
# 별밤 공주
nt = gown_inner('#4B5BC8', '#FFD45E') + crescent(200, 250, 15, '#FFD45E')
nt += ''.join(P(star(x, y, r, r*.45), '#FFE266', 2.5) for x, y, r in ((110, 470, 9), (200, 500, 11), (290, 470, 9), (160, 400, 8), (250, 410, 8), (130, 520, 7), (270, 520, 7)))
write(TL + 'dress-night.svg', svg(nt))
# 푸른 무도회 드레스
bl = gown_inner('#A8D8FF', '#FFFFFF')
for i in range(9):
    x, y = qpt((160, 214), (200, 236), (240, 214), i / 8)
    bl += C(round(x, 1), round(y, 1), 5, '#FFFFFF', 2.5)
bl += bowshape(200, 304, '#FFFFFF', '#8CCBF7', 1.3) + ''.join(P(star(x, y, 6, 2.6), '#FFFFFF', 2) for x, y in ((110, 480), (290, 480), (150, 420), (250, 430), (200, 520)))
write(TL + 'dress-ball.svg', svg(bl))
# 사막 공주 (윗옷 + 헐렁한 바지 한 벌)
leg = P('M148 336 H200 L198 424 L194 542 Q168 562 136 542 L140 440 Z', '#2FB5B5') + P('M136 542 Q168 562 194 542 L194 558 Q166 576 134 558 Z', '#FFD45E', 3.5) + hl('M156 360 C148 410 146 460 150 510', 4)
des = leg + mirror(leg) + L('M200 352 L200 420', INK, 3, 'opacity=".3"')
des += sil([('p', 'M154 206 Q172 200 190 204 Q200 214 210 204 Q228 200 246 206 L252 342 H148 Z'), ('c', 150, 228, 20), ('c', 250, 228, 20)], '#16A5A5')
des += P('M146 322 H254 V342 H146 Z', '#FFD45E', 3.5) + C(200, 332, 7, '#E0457F', 3) + P('M168 214 Q200 252 232 214 L222 214 Q200 238 178 214 Z', '#FFD45E', 3) + hl('M138 218 Q146 208 158 210', 4)
des += ''.join(P(star(x, y, 6, 2.6), '#FFD45E', 2) for x, y in ((176, 270), (224, 270), (200, 292)))
write(TL + 'dress-desert.svg', svg(des))
# 머리
f, b = h_wavy('#D9533B'); whair(TL, 'wavy-red', f, b)
write(TL + 'hair-silver.svg', hair_front('bangs', '#DCE3F5'))
write(TL + 'hair-silver-back.svg', hair_long_back('#DCE3F5'))
# 머리 장식
lc = L('M136 112 Q200 40 264 112', '#3FA877', 4, '')
lc = lp('M136 112 Q200 40 264 112', '#3FA877', 4)
for i in range(8):
    x, y = qpt((136, 112), (200, 40), (264, 112), i / 7)
    ang = math.degrees(math.atan2(2 * (1 - i/7) * (40 - 112) + 2 * (i/7) * (112 - 40), 2 * (1 - i/7) * (200 - 136) + 2 * (i/7) * (264 - 200)))
    lc += leaf(round(x), round(y), round(ang + (35 if i % 2 else -35)), '#4FC08D' if i % 2 else '#7BCB8A', 1.0)
lc += flower(200, 60, 8, '#FFFFFF', '#FFD45E')
write(TL + 'hat-leaf.svg', svg(lc))
it = P('M148 98 L154 54 L176 76 L200 34 L224 76 L246 54 L252 98 Q200 110 148 98 Z', '#DFF3FF') + L('M158 90 Q200 100 242 90', '#fff', 3.5, 'opacity=".8"') + flake(200, 72, 9) + C(154, 54, 5, '#FFFFFF', 3) + C(246, 54, 5, '#FFFFFF', 3) + C(200, 34, 5, '#FFFFFF', 3)
write(TL + 'hat-ice.svg', svg(it))
write(TL + 'hat-desert.svg', svg(lp('M138 114 Q200 90 262 114', '#FFD45E', 6) + C(200, 100, 10, '#16A5A5') + hl('M196 96 L199 93', 3) + P('M190 112 Q200 132 210 112 Z', '#FFD45E', 3) + P(star(166, 102, 6, 2.6), '#FFFFFF', 2) + P(star(234, 102, 6, 2.6), '#FFFFFF', 2)))
write(TL + 'hat-shell.svg', svg(shellp(254, 100, 1.5, '#FFB6D9') + C(254, 124, 5, '#FFFFFF', 3)))
write(TL + 'hat-moon.svg', svg(lp('M138 112 Q200 52 262 112', '#FFD45E', 4) + crescent(200, 66, 17, '#FFE266') + P(star(166, 84, 6, 2.6), '#FFFFFF', 2) + P(star(234, 84, 6, 2.6), '#FFFFFF', 2)))
# 망토 · 날개
ic = cape('#DFF3FF', '#8CCBF7') + ''.join(P(star(x, y, r, r*.45), '#FFFFFF', 2.2) for x, y, r in ((112, 470, 8), (292, 440, 8), (130, 400, 6), (276, 500, 7), (200, 548, 6)))
write(TL + 'back-ice.svg', ic.replace('</svg>', '</svg>') if False else svg(P('M150 204 L250 204 L306 534 Q200 560 94 534 Z', '#DFF3FF') + shade('M94 534 Q200 560 306 534 L303 520 Q200 546 97 520 Z', .15) + P('M94 534 Q200 560 306 534 L304 524 Q200 550 96 524 Z', '#8CCBF7', 3) + ''.join(P(star(x, y, r, r*.45), '#FFFFFF', 2.2) for x, y, r in ((112, 470, 8), (292, 440, 8), (130, 400, 6), (276, 500, 7), (200, 548, 6)))))
def wings2(c1, c2, acc):
    up = f'<path d="M140 238 C84 160 40 150 36 196 C34 236 96 262 140 252 Z" fill="{c1}" fill-opacity=".92" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    lo = f'<path d="M142 258 C96 270 62 312 84 336 C108 350 140 304 146 270 Z" fill="{c2}" fill-opacity=".92" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    half = up + lo + L('M138 244 C100 214 70 192 50 196', '#fff', 4, 'opacity=".7"') + leaf(76, 214, -20, acc, 1.0)
    return svg(half + mirror(half))
write(TL + 'back-leafwings.svg', wings2('#CFF5D6', '#9BE3B0', '#3FA877'))
write(TL + 'back-night.svg', svg(P('M150 204 L250 204 L306 534 Q200 560 94 534 Z', '#3C4BB0') + shade('M94 534 Q200 560 306 534 L303 520 Q200 546 97 520 Z', .15) + P('M94 534 Q200 560 306 534 L304 524 Q200 550 96 524 Z', '#FFD45E', 3) + ''.join(P(star(x, y, r, r*.45), '#FFE266', 2.2) for x, y, r in ((112, 470, 8), (292, 440, 8), (130, 400, 6), (276, 500, 7), (200, 548, 6)))))
# 신발
fin = P('M143 600 Q122 582 116 606 Q122 620 144 612 Z', '#7BE0C8') + L('M138 602 L124 606', INK, 2.5, 'opacity=".35"') + P(LSHOE, '#4FC0A8') + P(SOLE, '#FFB6D9', 3) + hl('M166 580 L166 592', 3.5)
write(TL + 'shoes-fin.svg', dual(fin))
lfs = P(LSHOE, '#7BCB8A') + P(SOLE, '#3FA877', 3) + leaf(160, 586, -30, '#3FA877', 1.0) + hl('M170 580 L170 592', 3.5)
write(TL + 'shoes-leaf.svg', dual(lfs))
CURL = 'M164 574 H200 V602 Q200 613 188 613 H146 Q132 613 130 600 Q130 588 140 580 Q146 590 154 592 Q162 590 164 586 Z'
cs = P(CURL, '#FFD45E') + P('M132 604 H200 V609 Q200 613 190 613 H146 Q134 613 132 604 Z', '#2FB5B5', 3) + C(152, 599, 4, '#E0457F', 2.5) + hl('M168 582 L168 594', 3.5)
write(TL + 'shoes-curl.svg', dual(cs))
ib = P(LB2, '#BFE8FF') + P('M156 540 H208 V560 H156 Z', '#FFFFFF', 4) + P(star(184, 582, 8, 3.6), '#FFFFFF', 2.2) + P(SOLE, '#8CCBF7', 3) + hl('M168 568 L168 588', 3.5)
write(TL + 'shoes-ice.svg', dual(ib))
# 목걸이 · 손
pe = ''.join(C(round(qpt((166, 204), (200, 252), (234, 204), i / 8)[0], 1), round(qpt((166, 204), (200, 252), (234, 204), i / 8)[1], 1), 5, '#FFFFFF', 2.5) for i in range(9))
write(TL + 'neck-shell.svg', svg(pe + shellp(200, 252, 1.2, '#FFB6D9')))
write(TL + 'neck-flake.svg', svg(L('M166 204 Q200 252 234 204', '#C9D2DE', 3.5) + C(200, 262, 15, '#8CCBF7') + flake(200, 262, 11)))
apple = P('M290 340 C262 330 252 362 266 388 C276 404 290 400 290 400 C290 400 304 404 314 388 C328 362 318 330 290 340 Z', '#E0463F') + L('M290 340 Q292 328 298 320', INK, 4) + P('M296 330 Q312 318 324 326 Q312 340 296 330 Z', '#4FC08D', 3) + hl('M270 352 Q266 366 272 378', 4)
write(TL + 'hand-apple.svg', svg(apple))
gr = P('M254 398 H330 V412 H254 Z', '#C98F63') + flower(292, 362, 13, '#E0457F', '#FFD45E') + L('M292 376 V398', '#3FA877', 4) + f'<path d="M262 398 H322 V362 Q322 322 292 322 Q262 322 262 362 Z" fill="#DFF3FF" fill-opacity=".5" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + hl('M272 340 Q272 354 274 366', 4)
write(TL + 'hand-glassrose.svg', svg(gr))
sm = lp('M270 358 L294 314', '#FFB6D9', 5) + P('M300 316 C268 306 258 262 272 246 Q300 228 328 246 C342 262 332 306 300 316 Z', '#FFB6D9') + ''.join(L(f'M300 312 L{300 + dx} 250', INK, 2.5, 'opacity=".3"') for dx in (-22, -11, 0, 11, 22)) + C(300, 284, 11, '#DFF3FF', 3) + hl('M294 280 Q295 276 299 275', 3)
write(TL + 'hand-shellmirror.svg', svg(sm))
iw = lp('M270 358 L316 274', '#C9D2DE', 5) + C(326, 250, 20, '#DFF3FF') + flake(326, 250, 15) + P(star(352, 224, 7, 3), '#FFFFFF', 2)
write(TL + 'hand-icewand.svg', svg(iw))
lamp = P('M322 364 Q346 354 354 334 Q352 360 328 376 Z', '#FFD45E') + L('M260 362 Q240 358 244 384 Q250 398 264 392', INK, 9) + L('M260 362 Q240 358 244 384 Q250 398 264 392', '#FFD45E', 4) + P('M256 374 Q256 346 290 346 Q324 346 324 374 Q324 396 290 398 Q256 396 256 374 Z', '#FFD45E') + E(290, 346, 14, 6, '#FFE08A', 3.5) + C(290, 336, 4.5, '#FFD45E', 3) + C(290, 374, 6, '#E0457F', 2.5) + hl('M268 360 Q264 372 268 382', 4)
write(TL + 'hand-lamp.svg', svg(lamp))

# ------------------------------------------------------------------ backdrops (tiles)
def tile(shapes, bg, name):
    write(f'backdrops/{name}.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160" width="160" height="160"><rect width="160" height="160" fill="{bg}"/>{shapes}</svg>\n')
def hrt(cx, cy, s, col, op):
    return f'<path d="M{cx} {cy+s} C{cx-s*1.6} {cy-s*0.2} {cx-s*0.6} {cy-s*1.2} {cx} {cy-s*0.4} C{cx+s*0.6} {cy-s*1.2} {cx+s*1.6} {cy-s*0.2} {cx} {cy+s} Z" fill="{col}" opacity="{op}"/>'
def st(cx, cy, r, col, op):
    return f'<path d="{star(cx, cy, r, r*.45)}" fill="{col}" opacity="{op}"/>'
tile(hrt(30, 36, 11, '#FF7AA8', .35) + hrt(110, 90, 14, '#FF7AA8', .28) + hrt(60, 130, 8, '#fff', .8) + hrt(136, 28, 8, '#fff', .8), '#FFE3EE', 'girl')
tile(st(30, 36, 13, '#4FA3F7', .3) + f'<circle cx="112" cy="40" r="9" fill="#fff" opacity=".8"/>' + st(100, 112, 15, '#4FA3F7', .25) + f'<circle cx="38" cy="124" r="7" fill="#fff" opacity=".8"/>', '#DDEEFF', 'boy')
tile(st(32, 38, 12, '#fff', .9) + st(116, 70, 9, '#fff', .9) + st(70, 128, 14, '#B28CF0', .3) + hrt(128, 130, 8, '#FF9BC8', .5) + st(120, 20, 6, '#B28CF0', .3), '#EBDDFF', 'princess')
tile(st(36, 40, 12, '#F2B632', .4) + f'<path d="M96 100 L100 80 L110 90 L120 76 L130 90 L140 80 L144 100 Z" fill="#F2B632" opacity=".3"/>' + st(60, 128, 8, '#fff', .8) + st(130, 30, 8, '#fff', .8), '#FFF0C9', 'prince')
snow = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".9"/>' for x, y, r in ((24, 30, 5), (90, 18, 4), (130, 70, 6), (50, 90, 4), (110, 132, 5), (20, 140, 3), (76, 60, 3)))
tile(snow, '#D8F0E4', 'christmas')
def blossom(cx, cy, r, col, op):
    return ''.join(f'<circle cx="{cx+r*math.cos(math.radians(a)):.1f}" cy="{cy+r*math.sin(math.radians(a)):.1f}" r="{r*0.62:.1f}" fill="{col}" opacity="{op}"/>' for a in range(-90, 270, 72)) + f'<circle cx="{cx}" cy="{cy}" r="{r*0.4:.1f}" fill="#FFD45E" opacity="{min(1, op+.4)}"/>'
tile(blossom(34, 38, 11, '#FF9BC0', .45) + blossom(112, 92, 13, '#FF9BC0', .4) + blossom(52, 128, 8, '#fff', .9) + blossom(136, 30, 8, '#fff', .9) + '<circle cx="84" cy="64" r="5" fill="#16A5A5" opacity=".25"/><circle cx="20" cy="92" r="4" fill="#16A5A5" opacity=".25"/>', '#D9F1EE', 'hanbok')
def bat(cx, cy, k, col, op):
    return f'<path d="M{cx} {cy} q{-6*k} {-10*k} {-16*k} {-8*k} q{4*k} {2*k} {4*k} {8*k} q{6*k} {-4*k} {12*k} {0*k} q{6*k} {-4*k} {12*k} {0*k} q{0*k} {-6*k} {4*k} {-8*k} q{-10*k} {-2*k} {-16*k} {8*k} Z" fill="{col}" opacity="{op}"/>'
def pumpkin(cx, cy, r, op):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.82:.1f}" fill="#FF9B3D" opacity="{op}"/><rect x="{cx-2}" y="{cy-r*.82-5:.1f}" width="4" height="7" rx="2" fill="#4FC08D" opacity="{op}"/>'
tile(pumpkin(36, 40, 15, .5) + pumpkin(116, 112, 11, .45) + st(110, 40, 9, '#9B74E8', .35) + st(40, 120, 8, '#9B74E8', .3) + bat(82, 84, 1.1, '#9B74E8', .3) + '<circle cx="140" cy="70" r="3" fill="#fff" opacity=".9"/>', '#FFE6CC', 'halloween')
def moon(cx, cy, r, op):
    return f'<path d="M{cx} {cy-r} A{r} {r} 0 1 0 {cx+r*.7:.1f} {cy+r*.7:.1f} A{r*.8:.1f} {r*.8:.1f} 0 1 1 {cx} {cy-r} Z" fill="#FFD45E" opacity="{op}"/>'
tile(moon(40, 44, 16, .5) + st(110, 36, 8, '#fff', .95) + st(96, 108, 11, '#8CCBF7', .4) + st(30, 118, 7, '#fff', .95) + hrt(140, 130, 6, '#FF9BC0', .5) + '<circle cx="76" cy="72" r="3" fill="#fff"/>', '#DCEBFF', 'animal')
def plus(cx, cy, s_, col, op):
    return f'<rect x="{cx-s_/6}" y="{cy-s_/2}" width="{s_/3}" height="{s_}" rx="{s_/10}" fill="{col}" opacity="{op}"/><rect x="{cx-s_/2}" y="{cy-s_/6}" width="{s_}" height="{s_/3}" rx="{s_/10}" fill="{col}" opacity="{op}"/>'
tile(plus(34, 38, 22, '#5B6EE1', .3) + plus(112, 104, 16, '#E0463F', .3) + st(110, 34, 9, '#FFD45E', .6) + '<circle cx="50" cy="118" r="9" fill="#fff" opacity=".9"/><circle cx="136" cy="64" r="5" fill="#5B6EE1" opacity=".25"/>' + st(80, 76, 7, '#fff', .9), '#E3E8FF', 'jobs')

def tbolt(cx, cy, k, col, op):
    pts = [(8, -22), (-12, 4), (0, 4), (-8, 24), (14, -6), (2, -6)]
    return '<path d="M' + ' L'.join(f'{cx + x*k:.1f} {cy + y*k:.1f}' for x, y in pts) + f' Z" fill="{col}" opacity="{op}"/>'
tile(tbolt(36, 40, 1.0, '#E0463F', .35) + st(112, 36, 12, '#3F6FD0', .3) + tbolt(108, 112, 1.2, '#FFB020', .55) + st(36, 120, 9, '#E0463F', .3) + '<circle cx="76" cy="76" r="4" fill="#fff" opacity=".9"/><circle cx="138" cy="146" r="3" fill="#3F6FD0" opacity=".3"/><circle cx="18" cy="84" r="3" fill="#fff" opacity=".9"/>', '#FFF0C9', 'hero')
def bubble(cx, cy, r, op):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" opacity="{op}"/><circle cx="{cx - r*.3:.1f}" cy="{cy - r*.3:.1f}" r="{r*.25:.1f}" fill="#fff" opacity="{min(1, op + .3)}"/>'
tile(st(34, 38, 12, '#E0457F', .3) + bubble(112, 34, 10, .55) + hrt(112, 112, 10, '#E0457F', .25) + bubble(40, 118, 8, .6) + st(130, 70, 7, '#fff', .9) + '<path d="M70 92 q10 -18 20 0 q-10 6 -20 0 Z" fill="#FF9BC0" opacity=".45"/>' + st(76, 146, 8, '#9B74E8', .3), '#E3F1FA', 'tale')
# favicon
write('favicon.svg', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#FFE3EE"/><circle cx="32" cy="28" r="14" fill="#FBD9BF" stroke="#4A3566" stroke-width="3"/><path d="M18 28 C16 14 30 10 32 10 C40 10 50 16 46 28 C42 20 36 18 32 18 C26 20 20 22 18 28 Z" fill="#8A5A3C" stroke="#4A3566" stroke-width="3" stroke-linejoin="round"/><path d="M14 52 Q32 38 50 52 Z" fill="#FF7AA8" stroke="#4A3566" stroke-width="3" stroke-linejoin="round"/></svg>\n')
print('done')
