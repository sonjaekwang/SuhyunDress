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

# favicon
write('favicon.svg', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#FFE3EE"/><circle cx="32" cy="28" r="14" fill="#FBD9BF" stroke="#4A3566" stroke-width="3"/><path d="M18 28 C16 14 30 10 32 10 C40 10 50 16 46 28 C42 20 36 18 32 18 C26 20 20 22 18 28 Z" fill="#8A5A3C" stroke="#4A3566" stroke-width="3" stroke-linejoin="round"/><path d="M14 52 Q32 38 50 52 Z" fill="#FF7AA8" stroke="#4A3566" stroke-width="3" stroke-linejoin="round"/></svg>\n')
print('done')
