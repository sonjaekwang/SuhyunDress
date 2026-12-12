# 수현이의 옷입히기

어린이를 위한 웹 옷입히기 놀이. 설치 없이 브라우저에서 동작하고, 그림은 모두 클로드가 SVG로 그렸습니다.

## 열어보기

`index.html`을 브라우저로 열면 바로 됩니다. (사진 저장 기능까지 쓰려면 웹 주소로 열어야 해요.)

```bash
python3 -m http.server 8000   # → http://localhost:8000
```

GitHub Pages 등 정적 호스팅에 폴더째 올리면 태블릿에서도 같은 주소로 열 수 있습니다.

## 놀이 방법

- 위쪽 탭에서 주제(여자·남자·공주·왕자·크리스마스·한복)를 고르고, 옷을 누르면 입고 다시 누르면 벗어요.
- 같은 부위는 자동으로 바뀌고, 원피스를 입으면 윗옷과 바지가 벗겨져요.
- 다른 주제의 옷도 섞어 입을 수 있어요. 🎲 랜덤, 🧹 처음부터, 📷 사진 저장, 🔊 소리 켜기/끄기.
- 입은 모습은 이 기기에 자동 저장됩니다.

## 구조

```
index.html          화면
css/style.css       디자인
js/app.js           동작
data/manifest.js    옷장 목록 (여기에 한 줄 추가하면 새 옷이 생겨요)
assets/base/        몸 (여자·남자 × 피부색 4종)
assets/items/<주제>/ 옷·머리·소품 SVG
assets/backdrops/   주제별 배경 무늬
docs/ADD_ITEM.md    새 옷 추가 방법 + 그림 규칙
docs/STYLE_GUIDE.md 승인된 그림 스타일 (새 그림은 모두 이 규칙)
tools/gen_assets.py 그림 도우미 + 생성 스크립트
CLAUDE.md           클로드가 새 그림을 만들 때 따르는 지침
```

새 옷을 만들고 싶으면 [docs/ADD_ITEM.md](docs/ADD_ITEM.md)를 보세요.
