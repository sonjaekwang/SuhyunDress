#!/usr/bin/env python3
"""assets/items 아래 SVG를 data/svg-bundle.js 로 묶습니다. (색 바꾸기 기능에 필요)

새 아이템을 추가한 뒤 이 스크립트를 한 번 실행하세요:  python3 tools/build_bundle.py
- 파일 경로를 열쇠로 SVG 글자를 담아서, 브라우저가 서버 없이도 색을 바꿔 그릴 수 있게 합니다.
- 각 SVG에서 '가장 큰 색 면'의 색을 자동으로 찾아 기본 바꿀 색(tint)으로 적어둡니다.
  자동으로 찾은 색이 틀리면 data/manifest.js 아이템에 tint: '#RRGGBB' 를 직접 적으면 우선합니다.
- 번들에 없는 아이템(PNG 등)은 그대로 보이고 색 바꾸기만 꺼집니다.
"""
import glob, json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
INK = '#4A3566'
SKIP = {INK, '#FFFFFF'}

ARGS = {'M': 2, 'L': 2, 'T': 2, 'H': 1, 'V': 1, 'C': 6, 'S': 4, 'Q': 4, 'A': 7, 'Z': 0}

def path_bbox_area(d):
    """절대좌표 path의 대략적인 가로x세로 넓이 (제어점 포함)."""
    xs, ys = [], []
    x = y = 0.0
    cmd, buf = None, []
    for m in re.finditer(r'([MLHVCSQTAZmlhvcsqtaz])|(-?\d*\.?\d+)', d):
        if m.group(1):
            cmd, buf = m.group(1).upper(), []
            continue
        buf.append(float(m.group(2)))
        n = ARGS.get(cmd, 2)
        if len(buf) < n:
            continue
        if cmd == 'H':
            x = buf[0]
        elif cmd == 'V':
            y = buf[0]
        else:
            pts = buf[-2:] if cmd == 'A' else buf
            for i in range(0, len(pts), 2):
                xs.append(pts[i]); ys.append(pts[i + 1])
            x, y = pts[-2], pts[-1]
        xs.append(x); ys.append(y)
        buf = []
    return (max(xs) - min(xs)) * (max(ys) - min(ys)) if xs else 0

def detect_tint(txt):
    """가장 넓은 색 면의 색을 찾습니다. (윤곽선 색과 흰색은 제외)"""
    score = {}
    for m in re.finditer(r'<(path|ellipse|circle)\b([^>]*)>', txt):
        kind, attrs = m.group(1), m.group(2)
        f = re.search(r'\bfill="(#[0-9A-Fa-f]{6})"', attrs)
        if not f or f.group(1).upper() in SKIP:
            continue
        num = lambda k: float((re.search(r'\b' + k + r'="(-?[\d.]+)"', attrs) or [0, 0])[1])
        if kind == 'path':
            d = re.search(r'\bd="([^"]*)"', attrs)
            area = path_bbox_area(d.group(1)) if d else 0
        elif kind == 'circle':
            area = (2 * num('r')) ** 2
        else:
            area = 4 * num('rx') * num('ry')
        h = f.group(1).upper()
        score[h] = score.get(h, 0) + area
    return max(score, key=score.get) if score else None

svgs, tints = {}, {}
for path in sorted(glob.glob(os.path.join(ROOT, 'assets', 'items', '**', '*.svg'), recursive=True)):
    rel = os.path.relpath(path, ROOT).replace(os.sep, '/')
    txt = open(path, encoding='utf-8').read().strip()
    svgs[rel] = re.sub(r'>\s+<', '><', txt)
    t = detect_tint(txt)
    if t:
        tints[rel] = t

out = '/* 자동 생성 파일 — tools/build_bundle.py 로 만듭니다. 직접 고치지 마세요. */\n'
out += 'window.SUHYUN_SVG = ' + json.dumps(svgs, ensure_ascii=False, separators=(',', ':')) + ';\n'
out += 'window.SUHYUN_TINT = ' + json.dumps(tints, ensure_ascii=False, separators=(',', ':')) + ';\n'
open(os.path.join(ROOT, 'data', 'svg-bundle.js'), 'w', encoding='utf-8').write(out)
print(f'{len(svgs)}개 SVG 묶음, 바꿀 색 {len(tints)}개 → data/svg-bundle.js ({len(out)//1024} KB)')
