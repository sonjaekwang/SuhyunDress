/*
  옷장 목록 (manifest)
  새 옷을 추가할 때는 assets/items/<주제>/ 에 SVG(또는 PNG) 파일을 넣고,
  아래 items 배열에 한 줄만 추가하면 됩니다. 자세한 방법은 docs/ADD_ITEM.md 참고.

  - 모든 그림은 400 x 700 크기의 같은 캔버스에 그립니다. (그래서 겹치기만 하면 몸에 딱 맞아요)
  - slot  : 어느 부위인지 (hair, hat, neck, top, dress, bottom, shoes, back, hand)
  - theme : 어느 주제 탭에 보일지 (girl, boy, princess, prince, christmas)
  - src   : 앞에 그려지는 그림.  back : (선택) 몸 뒤에 그려지는 그림 (뒷머리, 망토 등)
  - tint  : (선택) 색 바꾸기에서 바뀔 '주인공 색'. 비우면 tools/build_bundle.py 가 가장 넓은 색을 자동으로 찾아요.
  - crop  : (선택) 버튼 미리보기 영역 [x, y, 크기]. 없으면 부위 기본값을 씁니다.
*/
window.SUHYUN_DATA = {
  title: '수현이의 옷입히기',

  // 위에서부터 아래로 갈수록 앞에 그려집니다. z 값이 클수록 앞.
  slots: {
    back:   { label: '망토·날개', icon: '🦋', z: 10, crop: [30, 180, 340],  anchor: [320, 300] },
    hair:   { label: '머리',      icon: '💇', z: 60, backZ: 15, crop: [70, 20, 260], anchor: [200, 100] },
    bottom: { label: '바지·치마', icon: '👖', z: 30, crop: [70, 320, 260],  anchor: [200, 430] },
    dress:  { label: '원피스',    icon: '👗', z: 35, crop: [15, 190, 370],  anchor: [200, 380] },
    top:    { label: '윗옷',      icon: '👕', z: 40, crop: [100, 180, 200], anchor: [200, 270] },
    shoes:  { label: '신발',      icon: '👟', z: 45, crop: [110, 500, 180], anchor: [200, 590] },
    neck:   { label: '목도리',    icon: '🧣', z: 50, crop: [140, 180, 130], anchor: [200, 215] },
    hat:    { label: '모자',      icon: '🎩', z: 70, crop: [90, 10, 220],   anchor: [200, 60] },
    hand:   { label: '들고 있는 것', icon: '🪄', z: 80, crop: [190, 90, 230], anchor: [290, 300] }
  },

  // 같이 입을 수 없는 부위 (원피스를 입으면 윗옷·바지가 벗겨져요)
  conflicts: {
    dress: ['top', 'bottom'],
    top: ['dress'],
    bottom: ['dress']
  },

  // 몸 (여자아이/남자아이 × 피부색)
  characters: [
    { id: 'girl', label: '여자아이', icon: '👧', defaultHair: 'g-twin' },
    { id: 'boy',  label: '남자아이', icon: '👦', defaultHair: 'b-short' }
  ],
  tones: [
    { id: 'peach',   color: '#FBD9BF', label: '밝은 살구색' },
    { id: 'honey',   color: '#EEC19A', label: '꿀색' },
    { id: 'caramel', color: '#C98F63', label: '카라멜색' },
    { id: 'cocoa',   color: '#8D5B3E', label: '코코아색' }
  ],
  // 색 바꾸기 팔레트 (옷을 입은 뒤 고를 수 있어요)
  palette: ['#FF9BC0', '#E0463F', '#FF9B3D', '#FFD45E', '#4FC08D', '#8CCBF7', '#3F96EE', '#C3A6F5', '#9B74E8', '#FFFFFF', '#2B2540', '#8A5A3C'],

  // 몸 그림 경로: assets/base/<character>-<tone>.svg

  // 주제 탭
  themes: [
    { id: 'girl',      label: '여자',     icon: '🎀', color: '#FF7AA8' },
    { id: 'boy',       label: '남자',     icon: '⚽', color: '#4FA3F7' },
    { id: 'princess',  label: '공주',     icon: '👸', color: '#9B74E8' },
    { id: 'prince',    label: '왕자',     icon: '🤴', color: '#E9A91A' },
    { id: 'christmas', label: '크리스마스', icon: '🎄', color: '#2E9E6B' },
    { id: 'hanbok',    label: '한복',     icon: '🌸', color: '#16A5A5' },
    { id: 'halloween', label: '할로윈',   icon: '🎃', color: '#F28A1B' },
    { id: 'animal',    label: '동물 잠옷', icon: '🐰', color: '#B9784A' },
    { id: 'jobs',      label: '직업놀이', icon: '🚒', color: '#5B6EE1' }
  ],
  // 주제 배경 그림: assets/backdrops/<theme>.svg

  items: [
    // ---- 여자 ----
    { id: 'g-twin',   theme: 'girl', slot: 'hair',   name: '양갈래',   src: 'assets/items/girl/hair-twin.svg', back: 'assets/items/girl/hair-twin-back.svg' },
    { id: 'g-long',   theme: 'girl', slot: 'hair',   name: '긴 생머리', src: 'assets/items/girl/hair-long.svg', back: 'assets/items/girl/hair-long-back.svg' },
    { id: 'g-bun',     theme: 'girl', slot: 'hair',   name: '똥머리',   src: 'assets/items/girl/hair-bun.svg' },
    { id: 'g-bow',    theme: 'girl', slot: 'hat',    name: '리본',     src: 'assets/items/girl/hat-bow.svg' },
    { id: 'g-flower',  theme: 'girl', slot: 'hat',    name: '꽃 화관',   src: 'assets/items/girl/hat-flower.svg' },
    { id: 'g-heart',  theme: 'girl', slot: 'top',    name: '하트 티셔츠', src: 'assets/items/girl/top-heart.svg' },
    { id: 'g-stripe', theme: 'girl', slot: 'top',    name: '노랑 줄무늬', src: 'assets/items/girl/top-stripe.svg' },
    { id: 'g-skirt',  theme: 'girl', slot: 'bottom', name: '분홍 치마', src: 'assets/items/girl/bottom-skirt.svg' },
    { id: 'g-shorts', theme: 'girl', slot: 'bottom', name: '파랑 반바지', src: 'assets/items/girl/bottom-shorts.svg' },
    { id: 'g-polka',  theme: 'girl', slot: 'dress',  name: '물방울 원피스', src: 'assets/items/girl/dress-polka.svg' },
    { id: 'g-sunny',   theme: 'girl', slot: 'dress',  name: '노랑 원피스', src: 'assets/items/girl/dress-sunny.svg' },
    { id: 'g-shoes',  theme: 'girl', slot: 'shoes',  name: '빨간 구두', src: 'assets/items/girl/shoes-red.svg' },
    { id: 'g-balloon', theme: 'girl', slot: 'hand',  name: '하트 풍선', src: 'assets/items/girl/hand-balloon.svg', crop: [230, 70, 150] },
    { id: 'g-boots',   theme: 'girl', slot: 'shoes',  name: '노랑 장화', src: 'assets/items/girl/shoes-boots.svg' },
    { id: 'g-heart-neck', theme: 'girl', slot: 'neck', name: '하트 목걸이', src: 'assets/items/girl/neck-heart.svg', crop: [140, 180, 130] },
    { id: 'g-cape',   theme: 'girl', slot: 'back',   name: '분홍 망토', src: 'assets/items/girl/back-cape.svg' },
    { id: 'g-neck-bow',  theme: 'girl', slot: 'neck', name: '리본 목걸이', src: 'assets/items/girl/neck-bow.svg', crop: [140, 180, 130] },
    { id: 'g-butterfly', theme: 'girl', slot: 'back', name: '나비 날개', src: 'assets/items/girl/back-butterfly.svg' },
    { id: 'g-umbrella', theme: 'girl', slot: 'hand', name: '노랑 우산', src: 'assets/items/girl/hand-umbrella.svg', crop: [240, 140, 160] },

    // ---- 남자 ----
    { id: 'b-short',  theme: 'boy', slot: 'hair',   name: '짧은 머리', src: 'assets/items/boy/hair-short.svg' },
    { id: 'b-spiky',  theme: 'boy', slot: 'hair',   name: '뾰족 머리', src: 'assets/items/boy/hair-spiky.svg' },
    { id: 'b-cap',    theme: 'boy', slot: 'hat',    name: '파랑 모자', src: 'assets/items/boy/hat-cap.svg' },
    { id: 'b-beanie',  theme: 'boy', slot: 'hat',    name: '털모자',   src: 'assets/items/boy/hat-beanie.svg' },
    { id: 'b-star',   theme: 'boy', slot: 'top',    name: '별 티셔츠', src: 'assets/items/boy/top-star.svg' },
    { id: 'b-stripe', theme: 'boy', slot: 'top',    name: '초록 줄무늬', src: 'assets/items/boy/top-stripe.svg' },
    { id: 'b-hero',    theme: 'boy', slot: 'top',    name: '번개 티셔츠', src: 'assets/items/boy/top-hero.svg' },
    { id: 'b-jeans',  theme: 'boy', slot: 'bottom', name: '청바지',   src: 'assets/items/boy/bottom-jeans.svg' },
    { id: 'b-shorts', theme: 'boy', slot: 'bottom', name: '주황 반바지', src: 'assets/items/boy/bottom-shorts.svg' },
    { id: 'b-sneaker', theme: 'boy', slot: 'shoes', name: '운동화',   src: 'assets/items/boy/shoes-sneaker.svg' },
    { id: 'b-ball',   theme: 'boy', slot: 'hand',   name: '축구공',   src: 'assets/items/boy/hand-ball.svg', crop: [240, 330, 120] },
    { id: 'b-curly',   theme: 'boy', slot: 'hair',   name: '곱슬 머리', src: 'assets/items/boy/hair-curly.svg' },
    { id: 'b-boots',   theme: 'boy', slot: 'shoes',  name: '파랑 장화', src: 'assets/items/boy/shoes-boots.svg' },
    { id: 'b-bandana', theme: 'boy', slot: 'neck',   name: '빨강 목수건', src: 'assets/items/boy/neck-bandana.svg', crop: [140, 180, 130] },
    { id: 'b-cape',    theme: 'boy', slot: 'back',   name: '영웅 망토', src: 'assets/items/boy/back-cape.svg' },
    { id: 'b-overalls', theme: 'boy', slot: 'dress', name: '멜빵바지', src: 'assets/items/boy/dress-overalls.svg', tint: '#4A78C8' },
    { id: 'b-bowtie',  theme: 'boy', slot: 'neck', name: '파랑 나비넥타이', src: 'assets/items/boy/neck-bowtie.svg', crop: [140, 180, 130] },
    { id: 'b-dragon',  theme: 'boy', slot: 'back', name: '용 날개', src: 'assets/items/boy/back-dragon.svg' },
    { id: 'b-kite',    theme: 'boy', slot: 'hand', name: '연', src: 'assets/items/boy/hand-kite.svg', crop: [250, 100, 150] },

    // ---- 공주 ----
    { id: 'pr-hair',   theme: 'princess', slot: 'hair',  name: '금발 긴 머리', src: 'assets/items/princess/hair-gold.svg', back: 'assets/items/princess/hair-gold-back.svg' },
    { id: 'pr-tiara',  theme: 'princess', slot: 'hat',   name: '티아라',   src: 'assets/items/princess/hat-tiara.svg' },
    { id: 'pr-pink',   theme: 'princess', slot: 'dress', name: '분홍 드레스', src: 'assets/items/princess/dress-pink.svg' },
    { id: 'pr-lilac',  theme: 'princess', slot: 'dress', name: '보라 드레스', src: 'assets/items/princess/dress-lilac.svg' },
    { id: 'pr-blue',   theme: 'princess', slot: 'dress', name: '하늘 드레스', src: 'assets/items/princess/dress-blue.svg' },
    { id: 'pr-yellow', theme: 'princess', slot: 'dress', name: '노랑 드레스', src: 'assets/items/princess/dress-yellow.svg' },
    { id: 'pr-glass',  theme: 'princess', slot: 'shoes', name: '유리 구두', src: 'assets/items/princess/shoes-glass.svg' },
    { id: 'pr-wings',  theme: 'princess', slot: 'back',  name: '요정 날개', src: 'assets/items/princess/back-wings.svg' },
    { id: 'pr-wand',   theme: 'princess', slot: 'hand',  name: '별 지팡이', src: 'assets/items/princess/hand-wand.svg', crop: [250, 200, 150] },
    { id: 'pr-pearls', theme: 'princess', slot: 'neck',  name: '진주 목걸이', src: 'assets/items/princess/neck-pearls.svg', crop: [140, 180, 130] },
    { id: 'pr-hair2',  theme: 'princess', slot: 'hair',  name: '분홍 긴 머리', src: 'assets/items/princess/hair-pink.svg', back: 'assets/items/princess/hair-pink-back.svg' },
    { id: 'pr-flower', theme: 'princess', slot: 'hat',   name: '꽃 화관',   src: 'assets/items/girl/hat-flower.svg' },
    { id: 'pr-crown',  theme: 'princess', slot: 'hat',   name: '왕관',      src: 'assets/items/prince/hat-crown.svg' },
    { id: 'pr-ballet', theme: 'princess', slot: 'shoes', name: '발레 슈즈', src: 'assets/items/princess/shoes-ballet.svg' },
    { id: 'pr-heartn', theme: 'princess', slot: 'neck',  name: '하트 목걸이', src: 'assets/items/girl/neck-heart.svg', crop: [140, 180, 130] },
    { id: 'pr-cape',   theme: 'princess', slot: 'back',  name: '보라 망토', src: 'assets/items/princess/back-cape.svg' },
    { id: 'pr-bouquet', theme: 'princess', slot: 'hand', name: '꽃다발',    src: 'assets/items/princess/hand-bouquet.svg', tint: '#FF9BC0', crop: [255, 260, 100] },

    // ---- 왕자 ----
    { id: 'pc-hair',   theme: 'prince', slot: 'hair',   name: '금발 머리', src: 'assets/items/prince/hair-gold.svg' },
    { id: 'pc-crown',  theme: 'prince', slot: 'hat',    name: '왕관',     src: 'assets/items/prince/hat-crown.svg' },
    { id: 'pc-red',    theme: 'prince', slot: 'top',    name: '빨강 왕자옷', src: 'assets/items/prince/top-red.svg' },
    { id: 'pc-navy',   theme: 'prince', slot: 'top',    name: '파랑 왕자옷', src: 'assets/items/prince/top-navy.svg' },
    { id: 'pc-pants',  theme: 'prince', slot: 'bottom', name: '흰 바지',   src: 'assets/items/prince/bottom-white.svg' },
    { id: 'pc-boots',  theme: 'prince', slot: 'shoes',  name: '긴 장화',   src: 'assets/items/prince/shoes-boots.svg' },
    { id: 'pc-cape',   theme: 'prince', slot: 'back',   name: '빨간 망토', src: 'assets/items/prince/back-cape.svg' },
    { id: 'pc-scepter', theme: 'prince', slot: 'hand',  name: '왕의 지팡이', src: 'assets/items/prince/hand-scepter.svg', crop: [250, 200, 130] },
    { id: 'pc-sword',   theme: 'prince', slot: 'hand',   name: '멋진 칼',   src: 'assets/items/prince/hand-sword.svg', crop: [200, 180, 200] },
    { id: 'pc-bowtie',  theme: 'prince', slot: 'neck',   name: '나비넥타이', src: 'assets/items/prince/neck-bowtie.svg', crop: [140, 180, 130] },
    { id: 'pc-hair2',  theme: 'prince', slot: 'hair',   name: '갈색 머리', src: 'assets/items/prince/hair-brown.svg' },
    { id: 'pc-navy-pants', theme: 'prince', slot: 'bottom', name: '파랑 바지', src: 'assets/items/prince/bottom-navy.svg' },
    { id: 'pc-feather', theme: 'prince', slot: 'hat',   name: '깃털 모자', src: 'assets/items/prince/hat-feather.svg', crop: [100, 0, 260] },
    { id: 'pc-loafer', theme: 'prince', slot: 'shoes', name: '검정 구두', src: 'assets/items/jobs/shoes-work.svg' },
    { id: 'pc-jabot',  theme: 'prince', slot: 'neck',  name: '레이스 칼라', src: 'assets/items/prince/neck-jabot.svg', tint: '#FFFFFF', crop: [140, 180, 130] },
    { id: 'pc-cape2',  theme: 'prince', slot: 'back',  name: '파랑 망토', src: 'assets/items/prince/back-cape-blue.svg' },

    // ---- 크리스마스 ----
    { id: 'x-santa',   theme: 'christmas', slot: 'hat',    name: '산타 모자', src: 'assets/items/christmas/hat-santa.svg' },
    { id: 'x-antlers', theme: 'christmas', slot: 'hat',    name: '루돌프 뿔', src: 'assets/items/christmas/hat-antlers.svg', tint: '#A56B3F' },
    { id: 'x-elf',     theme: 'christmas', slot: 'hat',    name: '요정 모자', src: 'assets/items/christmas/hat-elf.svg' },
    { id: 'x-sweater', theme: 'christmas', slot: 'top',    name: '눈꽃 스웨터', src: 'assets/items/christmas/top-sweater.svg' },
    { id: 'x-dress',   theme: 'christmas', slot: 'dress',  name: '산타 원피스', src: 'assets/items/christmas/dress-santa.svg' },
    { id: 'x-pants',   theme: 'christmas', slot: 'bottom', name: '빨간 바지', src: 'assets/items/christmas/bottom-pants.svg' },
    { id: 'x-boots',   theme: 'christmas', slot: 'shoes',  name: '산타 장화', src: 'assets/items/christmas/shoes-boots.svg' },
    { id: 'x-scarf',   theme: 'christmas', slot: 'neck',   name: '목도리',   src: 'assets/items/christmas/neck-scarf.svg' },
    { id: 'x-cane',    theme: 'christmas', slot: 'hand',   name: '사탕 지팡이', src: 'assets/items/christmas/hand-cane.svg', crop: [230, 220, 130] },
    { id: 'x-gift',    theme: 'christmas', slot: 'hand',   name: '선물 상자', src: 'assets/items/christmas/hand-gift.svg', crop: [235, 310, 110] },
    { id: 'x-tree',    theme: 'christmas', slot: 'hand',   name: '미니 트리', src: 'assets/items/christmas/hand-tree.svg', crop: [230, 270, 130] },
    { id: 'x-twin',    theme: 'christmas', slot: 'hair',   name: '양갈래',   src: 'assets/items/girl/hair-twin.svg', back: 'assets/items/girl/hair-twin-back.svg' },
    { id: 'x-short',   theme: 'christmas', slot: 'hair',   name: '짧은 머리', src: 'assets/items/boy/hair-short.svg' },
    { id: 'x-sack',    theme: 'christmas', slot: 'back',   name: '선물 자루', src: 'assets/items/christmas/back-sack.svg' },
    { id: 'x-tree-top', theme: 'christmas', slot: 'top',    name: '트리 스웨터', src: 'assets/items/christmas/top-tree.svg' },
    { id: 'x-elf-d',   theme: 'christmas', slot: 'dress',  name: '요정 원피스', src: 'assets/items/christmas/dress-elf.svg' },
    { id: 'x-skirt',   theme: 'christmas', slot: 'bottom', name: '빨간 치마', src: 'assets/items/christmas/bottom-skirt.svg' },
    { id: 'x-elf-s',   theme: 'christmas', slot: 'shoes',  name: '요정 신발', src: 'assets/items/christmas/shoes-elf.svg' },
    { id: 'x-holly',   theme: 'christmas', slot: 'neck',   name: '호랑가시 나비넥타이', src: 'assets/items/christmas/neck-holly.svg', crop: [140, 180, 130] },
    { id: 'x-angel',   theme: 'christmas', slot: 'back',   name: '천사 날개', src: 'assets/items/christmas/back-angel.svg', tint: '#FFFFFF' },

    // ---- 한복 ----
    { id: 'hb-daenggi', theme: 'hanbok', slot: 'hair',   name: '댕기머리',   src: 'assets/items/hanbok/hair-daenggi.svg', crop: [100, 50, 240] },
    { id: 'hb-sangtu',  theme: 'hanbok', slot: 'hair',   name: '상투머리',   src: 'assets/items/hanbok/hair-sangtu.svg', crop: [100, 10, 220] },
    { id: 'hb-jokduri', theme: 'hanbok', slot: 'hat',    name: '족두리',     src: 'assets/items/hanbok/hat-jokduri.svg' },
    { id: 'hb-gat',     theme: 'hanbok', slot: 'hat',    name: '갓',         src: 'assets/items/hanbok/hat-gat.svg', crop: [70, 10, 260] },
    { id: 'hb-pink',    theme: 'hanbok', slot: 'dress',  name: '분홍 한복',  src: 'assets/items/hanbok/dress-pink.svg' },
    { id: 'hb-blue',    theme: 'hanbok', slot: 'dress',  name: '파랑 한복',  src: 'assets/items/hanbok/dress-blue.svg' },
    { id: 'hb-jeogori', theme: 'hanbok', slot: 'top',    name: '저고리',     src: 'assets/items/hanbok/top-jeogori.svg' },
    { id: 'hb-baji',    theme: 'hanbok', slot: 'bottom', name: '바지',       src: 'assets/items/hanbok/bottom-baji.svg' },
    { id: 'hb-kkotsin', theme: 'hanbok', slot: 'shoes',  name: '꽃신',       src: 'assets/items/hanbok/shoes-kkotsin.svg' },
    { id: 'hb-shoes',   theme: 'hanbok', slot: 'shoes',  name: '검정 신발',  src: 'assets/items/hanbok/shoes-dark.svg' },
    { id: 'hb-fan',     theme: 'hanbok', slot: 'hand',   name: '부채',       src: 'assets/items/hanbok/hand-fan.svg', crop: [250, 200, 130] },
    { id: 'hb-pouch',   theme: 'hanbok', slot: 'hand',   name: '복주머니',   src: 'assets/items/hanbok/hand-pouch.svg', crop: [240, 340, 130] },
    { id: 'hb-short',   theme: 'hanbok', slot: 'top',    name: '노랑 저고리', src: 'assets/items/hanbok/top-jeogori-short.svg' },
    { id: 'hb-chima-p', theme: 'hanbok', slot: 'bottom', name: '분홍 치마',  src: 'assets/items/hanbok/bottom-chima-pink.svg' },
    { id: 'hb-chima-b', theme: 'hanbok', slot: 'bottom', name: '파랑 치마',  src: 'assets/items/hanbok/bottom-chima-blue.svg' },
    { id: 'hb-norigae', theme: 'hanbok', slot: 'neck',   name: '노리개',     src: 'assets/items/hanbok/neck-norigae.svg', crop: [140, 270, 130] },
    { id: 'hb-pearls',  theme: 'hanbok', slot: 'neck',   name: '진주 목걸이', src: 'assets/items/princess/neck-pearls.svg', crop: [140, 180, 130] },
    // ---- 할로윈 ----
    { id: 'hw-purple',  theme: 'halloween', slot: 'hair',   name: '보라 긴 머리', src: 'assets/items/halloween/hair-purple.svg', back: 'assets/items/halloween/hair-purple-back.svg' },
    { id: 'hw-twin',    theme: 'halloween', slot: 'hair',   name: '양갈래',     src: 'assets/items/girl/hair-twin.svg', back: 'assets/items/girl/hair-twin-back.svg' },
    { id: 'hw-spiky',   theme: 'halloween', slot: 'hair',   name: '뾰족 머리',  src: 'assets/items/boy/hair-spiky.svg' },
    { id: 'hw-witch',   theme: 'halloween', slot: 'hat',    name: '마녀 모자',  src: 'assets/items/halloween/hat-witch.svg', crop: [90, 0, 220] },
    { id: 'hw-horns',   theme: 'halloween', slot: 'hat',    name: '악마 뿔',    src: 'assets/items/halloween/hat-horns.svg' },
    { id: 'hw-cat',     theme: 'halloween', slot: 'hat',    name: '고양이 귀',  src: 'assets/items/halloween/hat-cat.svg' },
    { id: 'hw-witchd',  theme: 'halloween', slot: 'dress',  name: '마녀 원피스', src: 'assets/items/halloween/dress-witch.svg' },
    { id: 'hw-ghost',   theme: 'halloween', slot: 'dress',  name: '유령 옷',    src: 'assets/items/halloween/dress-ghost.svg' },
    { id: 'hw-skeleton', theme: 'halloween', slot: 'top',   name: '해골 티셔츠', src: 'assets/items/halloween/top-skeleton.svg' },
    { id: 'hw-pumpkin', theme: 'halloween', slot: 'top',    name: '호박 스웨터', src: 'assets/items/halloween/top-pumpkin.svg' },
    { id: 'hw-stripe',  theme: 'halloween', slot: 'bottom', name: '보라 줄무늬 바지', src: 'assets/items/halloween/bottom-stripe.svg' },
    { id: 'hw-shoes',   theme: 'halloween', slot: 'shoes',  name: '마녀 신발',  src: 'assets/items/halloween/shoes-witch.svg' },
    { id: 'hw-bow',     theme: 'halloween', slot: 'neck',   name: '보라 나비넥타이', src: 'assets/items/halloween/neck-bowtie.svg' },
    { id: 'hw-bat',     theme: 'halloween', slot: 'back',   name: '박쥐 날개',  src: 'assets/items/halloween/back-bat.svg' },
    { id: 'hw-vampire', theme: 'halloween', slot: 'back',   name: '뱀파이어 망토', src: 'assets/items/halloween/back-vampire.svg' },
    { id: 'hw-broom',   theme: 'halloween', slot: 'hand',   name: '빗자루',     src: 'assets/items/halloween/hand-broom.svg', crop: [200, 160, 250] },
    { id: 'hw-bucket',  theme: 'halloween', slot: 'hand',   name: '호박 바구니', src: 'assets/items/halloween/hand-bucket.svg', crop: [236, 330, 130] },
    { id: 'hw-skirt',   theme: 'halloween', slot: 'bottom', name: '찢어진 치마', src: 'assets/items/halloween/bottom-skirt.svg' },
    { id: 'hw-boots',   theme: 'halloween', slot: 'shoes',  name: '주황 장화', src: 'assets/items/halloween/shoes-boots.svg' },
    { id: 'hw-spider',  theme: 'halloween', slot: 'neck',   name: '거미 목걸이', src: 'assets/items/halloween/neck-spider.svg', crop: [140, 180, 130] },

    // ---- 동물 잠옷 ----
    { id: 'an-twin',    theme: 'animal', slot: 'hair',   name: '양갈래',     src: 'assets/items/girl/hair-twin.svg', back: 'assets/items/girl/hair-twin-back.svg' },
    { id: 'an-short',   theme: 'animal', slot: 'hair',   name: '짧은 머리',  src: 'assets/items/boy/hair-short.svg' },
    { id: 'an-bunny-h', theme: 'animal', slot: 'hat',    name: '토끼 모자',  src: 'assets/items/animal/hat-bunny.svg', crop: [90, 0, 220] },
    { id: 'an-bear-h',  theme: 'animal', slot: 'hat',    name: '곰 모자',    src: 'assets/items/animal/hat-bear.svg' },
    { id: 'an-cat-h',   theme: 'animal', slot: 'hat',    name: '고양이 모자', src: 'assets/items/animal/hat-cat.svg' },
    { id: 'an-panda-h', theme: 'animal', slot: 'hat',    name: '판다 모자',  src: 'assets/items/animal/hat-panda.svg', tint: '#FFFFFF' },
    { id: 'an-cap',     theme: 'animal', slot: 'hat',    name: '잠자는 모자', src: 'assets/items/animal/hat-nightcap.svg' },
    { id: 'an-bunny',   theme: 'animal', slot: 'dress',  name: '토끼 잠옷',  src: 'assets/items/animal/dress-bunny.svg', crop: [0, 210, 400] },
    { id: 'an-bear',    theme: 'animal', slot: 'dress',  name: '곰 잠옷',    src: 'assets/items/animal/dress-bear.svg', crop: [0, 210, 400] },
    { id: 'an-cat',     theme: 'animal', slot: 'dress',  name: '고양이 잠옷', src: 'assets/items/animal/dress-cat.svg', crop: [0, 210, 400] },
    { id: 'an-panda',   theme: 'animal', slot: 'dress',  name: '판다 잠옷',  src: 'assets/items/animal/dress-panda.svg', crop: [0, 210, 400] },
    { id: 'an-pj-top',  theme: 'animal', slot: 'top',    name: '별 잠옷 윗옷', src: 'assets/items/animal/top-pajama.svg' },
    { id: 'an-pj-pants', theme: 'animal', slot: 'bottom', name: '별 잠옷 바지', src: 'assets/items/animal/bottom-pajama.svg' },
    { id: 'an-slipper', theme: 'animal', slot: 'shoes',  name: '폭신 슬리퍼', src: 'assets/items/animal/shoes-fluffy.svg' },
    { id: 'an-tail-b',  theme: 'animal', slot: 'back',   name: '토끼 꼬리',  src: 'assets/items/animal/back-bunny.svg', crop: [210, 330, 120] },
    { id: 'an-tail-r',  theme: 'animal', slot: 'back',   name: '곰 꼬리',    src: 'assets/items/animal/back-bear.svg', crop: [210, 330, 120] },
    { id: 'an-tail-c',  theme: 'animal', slot: 'back',   name: '고양이 꼬리', src: 'assets/items/animal/back-cat.svg', crop: [210, 260, 150] },
    { id: 'an-teddy',   theme: 'animal', slot: 'hand',   name: '곰인형',     src: 'assets/items/animal/hand-teddy.svg', crop: [240, 330, 100] },
    { id: 'an-pillow',  theme: 'animal', slot: 'hand',   name: '별 베개',    src: 'assets/items/animal/hand-pillow.svg', crop: [240, 330, 110] },
    { id: 'an-moon-top', theme: 'animal', slot: 'top',    name: '달 잠옷 윗옷', src: 'assets/items/animal/top-moon.svg' },
    { id: 'an-moon-pants', theme: 'animal', slot: 'bottom', name: '달 잠옷 바지', src: 'assets/items/animal/bottom-moon.svg' },
    { id: 'an-socks',  theme: 'animal', slot: 'shoes',  name: '줄무늬 양말', src: 'assets/items/animal/shoes-socks.svg' },
    { id: 'an-bow',    theme: 'animal', slot: 'neck',   name: '리본', src: 'assets/items/animal/neck-bow.svg', crop: [140, 180, 130] },
    { id: 'an-heartn', theme: 'animal', slot: 'neck',   name: '하트 목걸이', src: 'assets/items/girl/neck-heart.svg', crop: [140, 180, 130] },

    // ---- 직업놀이 ----
    { id: 'jb-bun',     theme: 'jobs', slot: 'hair',   name: '똥머리',     src: 'assets/items/girl/hair-bun.svg' },
    { id: 'jb-short',   theme: 'jobs', slot: 'hair',   name: '짧은 머리',  src: 'assets/items/boy/hair-short.svg' },
    { id: 'jb-nurse',   theme: 'jobs', slot: 'hat',    name: '의사 모자',  src: 'assets/items/jobs/hat-nurse.svg', tint: '#FFFFFF' },
    { id: 'jb-fire-h',  theme: 'jobs', slot: 'hat',    name: '소방관 헬멧', src: 'assets/items/jobs/hat-firefighter.svg' },
    { id: 'jb-chef-h',  theme: 'jobs', slot: 'hat',    name: '요리사 모자', src: 'assets/items/jobs/hat-chef.svg', tint: '#FFFFFF' },
    { id: 'jb-police-h', theme: 'jobs', slot: 'hat',   name: '경찰 모자',  src: 'assets/items/jobs/hat-police.svg' },
    { id: 'jb-doctor',  theme: 'jobs', slot: 'top',    name: '의사 가운',  src: 'assets/items/jobs/top-doctor.svg', tint: '#FFFFFF', crop: [60, 190, 280] },
    { id: 'jb-fire',    theme: 'jobs', slot: 'top',    name: '소방복',     src: 'assets/items/jobs/top-firefighter.svg' },
    { id: 'jb-chef',    theme: 'jobs', slot: 'top',    name: '요리사 옷',  src: 'assets/items/jobs/top-chef.svg', tint: '#FFFFFF' },
    { id: 'jb-police',  theme: 'jobs', slot: 'top',    name: '경찰 제복',  src: 'assets/items/jobs/top-police.svg' },
    { id: 'jb-white',   theme: 'jobs', slot: 'bottom', name: '흰 바지',    src: 'assets/items/prince/bottom-white.svg' },
    { id: 'jb-fire-p',  theme: 'jobs', slot: 'bottom', name: '소방 바지',  src: 'assets/items/jobs/bottom-firefighter.svg' },
    { id: 'jb-chef-p',  theme: 'jobs', slot: 'bottom', name: '체크 바지',  src: 'assets/items/jobs/bottom-chef.svg', tint: '#FFFFFF' },
    { id: 'jb-police-p', theme: 'jobs', slot: 'bottom', name: '경찰 바지', src: 'assets/items/jobs/bottom-police.svg' },
    { id: 'jb-boots',   theme: 'jobs', slot: 'shoes',  name: '소방 장화',  src: 'assets/items/jobs/shoes-fire.svg' },
    { id: 'jb-shoes',   theme: 'jobs', slot: 'shoes',  name: '검정 구두',  src: 'assets/items/jobs/shoes-work.svg' },
    { id: 'jb-steth',   theme: 'jobs', slot: 'neck',   name: '청진기',     src: 'assets/items/jobs/neck-stethoscope.svg', tint: '#2B2540', crop: [140, 180, 130] },
    { id: 'jb-scarf',   theme: 'jobs', slot: 'neck',   name: '요리사 목수건', src: 'assets/items/jobs/neck-neckerchief.svg', crop: [140, 180, 130] },
    { id: 'jb-whistle', theme: 'jobs', slot: 'neck',   name: '호루라기',   src: 'assets/items/jobs/neck-whistle.svg', crop: [140, 180, 130] },
    { id: 'jb-bag',     theme: 'jobs', slot: 'hand',   name: '진료 가방',  src: 'assets/items/jobs/hand-bag.svg', tint: '#C98F63', crop: [240, 350, 110] },
    { id: 'jb-ext',     theme: 'jobs', slot: 'hand',   name: '소화기',     src: 'assets/items/jobs/hand-extinguisher.svg', crop: [245, 320, 120] },
    { id: 'jb-pan',     theme: 'jobs', slot: 'hand',   name: '달걀 프라이팬', src: 'assets/items/jobs/hand-pan.svg', crop: [250, 300, 120] },
    { id: 'jb-hardhat', theme: 'jobs', slot: 'hat',   name: '공사 헬멧', src: 'assets/items/jobs/hat-construction.svg' },
    { id: 'jb-astro',  theme: 'jobs', slot: 'dress', name: '우주복', src: 'assets/items/jobs/dress-astronaut.svg' },
    { id: 'jb-mech',   theme: 'jobs', slot: 'dress', name: '정비복', src: 'assets/items/jobs/dress-mechanic.svg' },
    { id: 'jb-wrench', theme: 'jobs', slot: 'hand',  name: '멍키 스패너', src: 'assets/items/jobs/hand-wrench.svg', crop: [250, 260, 100] },
  ]
};
