# SuhyunDress — 어린이 옷입히기 놀이 (웹)

정적 웹앱(HTML/CSS/JS, 빌드 없음). 캐릭터와 옷은 모두 Claude가 SVG로 그립니다.

## 새 그림(캐릭터·옷·소품·배경)을 만들 때 반드시
1. `docs/STYLE_GUIDE.md`를 먼저 읽고 **승인된 스타일을 그대로** 따릅니다. (윤곽선 `#4A3566` 두께 4, 납작한 파스텔 면, 흰색 하이라이트, 둥근 모양)
2. `docs/ADD_ITEM.md`의 캔버스(400×700)와 몸 기준 좌표, 부위(slot) 규칙을 따릅니다.
3. `tools/gen_assets.py`의 도우미 함수(`sil`, `P`, `L`, `C`, `hl`, `shade`, `star`, `mirror`)로 그립니다. 새 아이템은 이 파일의 "2차 추가 아이템" 아래에 이어 붙입니다.
4. `data/manifest.js`에 한 줄 등록합니다. 코드(`js/app.js`)는 새 옷 때문에 바꾸지 않습니다.
   그 뒤 **`python3 tools/build_bundle.py`** 를 실행합니다(색 바꾸기용 `data/svg-bundle.js` 갱신). 옷의 가장 큰 면은 한 가지 색으로 칠하고, 자동 감지된 주인공 색이 틀리면 manifest에 `tint`를 적습니다.
5. 몸에 입힌 모습을 스크린샷(Playwright)으로 확인합니다. 기존 아이템과 이질감이 있으면 고칩니다.

## 구조
- `index.html`, `css/style.css`, `js/app.js` — 화면·동작
- `data/manifest.js` — 옷장 목록 (슬롯, 주제, 캐릭터, 피부색)
- `assets/base/` 몸, `assets/items/<주제>/` 옷, `assets/backdrops/` 배경
- `tools/gen_assets.py` — 그림 도우미와 생성 스크립트 (실행하면 정의된 SVG를 덮어씀)
- `data/version.js` — 버전 (직접 고치지 않고 `tools/bump_version.py`로)
- `tools/build_bundle.py` — SVG를 `data/svg-bundle.js`로 묶고 색 바꾸기용 주인공 색을 찾음 (자동 생성 파일은 직접 고치지 않음)

## 버전 (커밋할 때마다)
- **커밋하기 전에 반드시** `python3 tools/bump_version.py <새 버전> "변경 내용 한 줄"` 을 실행합니다. (`data/version.js`, `index.html`의 `?v=`, `CHANGELOG.md`가 같이 바뀝니다)
- 큰 기능 추가는 가운데 숫자(1.1.0), 아이템 추가·고침은 마지막 숫자(1.0.1)를 올립니다.
- **사용자에게 커밋 결과를 알릴 때 새 버전(예: v1.0.1)을 꼭 말합니다.** 화면 아래쪽 '새로고침' 버튼은 이 버전이 바뀌었을 때 새 파일을 받아옵니다.

## 저장·앨범 (js/app.js)
- 현재 코디는 `suhyun-dress-v1`, 앨범은 `suhyun-dress-album-v1`(localStorage)에 저장합니다. 앨범 항목은 옷 id와 색만 저장하므로, 이미 쓰인 옷 id는 바꾸거나 지우지 않습니다(앨범이 깨집니다).

## 하지 말 것
- 스타일 변경(색 톤, 선 두께, 그림체)은 사용자 승인 없이 하지 않습니다.
- 그라데이션, 사진 같은 질감, 글자가 들어간 그림, 무섭거나 폭력적인 소품.
- 실제 아이 사진·얼굴 이미지는 저장소(공개 저장소임)에 올리지 않습니다. 얼굴 아이콘은 앱에서 사진을 골라 그 기기의 localStorage(`suhyun-dress-face-v1`)에만 저장합니다.
- 아이 이름 등 개인정보를 외부 서비스에 보내지 않습니다. 앱은 서버 없이 기기에만 저장합니다.
- 사용자가 요청하지 않으면 PR을 만들지 않습니다.
