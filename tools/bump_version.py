#!/usr/bin/env python3
"""버전을 올립니다. 커밋할 때마다 실행하세요.

  python3 tools/bump_version.py 1.0.1 "변경 내용 한 줄"

- data/version.js 의 버전/날짜를 바꿉니다. (화면 아래쪽 'v1.0.1' 표시와 새로고침 버튼이 이 값을 씁니다)
- index.html 의 css/js/data 파일 뒤 ?v=버전 도 같이 바꿉니다. (브라우저가 옛날 파일을 쓰지 않게 하는 용도)
- CHANGELOG.md 맨 위에 한 줄을 적습니다.
버전 규칙: 큰 기능 추가는 가운데 숫자(1.1.0), 아이템 추가·고침은 마지막 숫자(1.0.1)를 올립니다.
"""
import datetime, re, sys, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
if len(sys.argv) < 3 or not re.fullmatch(r'\d+\.\d+\.\d+', sys.argv[1]):
    sys.exit('사용법: python3 tools/bump_version.py 1.0.1 "변경 내용"')
ver, note = sys.argv[1], ' '.join(sys.argv[2:])
today = datetime.date.today().isoformat()

p = os.path.join(ROOT, 'data/version.js')
s = open(p).read()
s = re.sub(r"version: '[\d.]+', date: '[\d-]+'", f"version: '{ver}', date: '{today}'", s)
open(p, 'w').write(s)

p = os.path.join(ROOT, 'index.html')
h = open(p).read()
h = re.sub(r'((?:href|src)="(?:css|js|data)/[^"?]+)\?v=[\d.]+"', lambda m: f'{m.group(1)}?v={ver}"', h)
h = re.sub(r'(<span id="ver-text">)v[\d.]+(</span>)', rf'\g<1>v{ver}\g<2>', h)
open(p, 'w').write(h)

p = os.path.join(ROOT, 'CHANGELOG.md')
header = '# 변경 기록\n\n'
old = open(p).read() if os.path.exists(p) else header
body = old[len(header):] if old.startswith(header) else old
open(p, 'w').write(header + f"- **v{ver}** ({today}) — {note}\n" + body)
print(f'v{ver} ({today})')
