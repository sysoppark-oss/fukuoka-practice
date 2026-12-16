# 배포 메모 — fukuoka-practice (일본어·찬양 연습 웹앱 본체)

- 공개 URL: https://sysoppark-oss.github.io/fukuoka-practice/
- 저장소: https://github.com/sysoppark-oss/fukuoka-practice (public)
- Pages 소스: **`main` / (root), build_type legacy, 상태 built** (2026-12-13 18:44 확인 — 이전에 적힌 `gh-pages` 소스는 그사이 바뀜)
  - Pickle의 GitHub 앱에는 Pages 설정을 바꾸는 권한이 없음(403).
  - 소스가 어느 쪽이든 **`main`과 `gh-pages` 두 브랜치를 같은 커밋으로 유지**해 두면 안전함. 푸시는 항상 둘 다:
    `git push origin main && git push origin main:gh-pages`
- 2026-12-13: `pickle.com` 보기 전용 링크로 넘기던 리다이렉트 랜딩 페이지를 없애고,
  `mini-apps/fukuoka-japanese/` 의 앱 본체(`index.html`, `banner.png`, `audio/*.mp3`)를 그대로 배포.
  이제 이 URL 자체가 연습 화면이다(Pickle 바 없음).

## 구성
- `index.html` — 연습 앱 본체(기본회화 24문장 · 꽃들도 · 그리스도의 신부). 외부 리소스 없음(자체 완결).
- `banner.png` — 2033×767, 1.47MB
- `audio/p01.mp3` ~ `p24.mp3`, `audio/song_hanamo.mp3`, `audio/song_cb.mp3`
- `index.html` `<head>` 의 og/twitter 메타는 **절대 경로**(https://sysoppark-oss.github.io/fukuoka-practice/...) 사용.

## 수정 방법
```
cd work_gh_fukuoka
# mini-apps/fukuoka-japanese/ 에서 파일을 다시 복사한 뒤 og 메타(절대 경로) 블록이 유지됐는지 확인
git add -A && git commit -m "..."
git push origin main
git push origin main:gh-pages     # 배포 반영
```

## 배너 이미지 교체 시
- `mini-apps/fukuoka-japanese/banner.png` 를 저장소 루트 `banner.png` 로 복사하고,
  index.html 의 `og:image:width/height` 를 실제 픽셀 크기로 맞출 것.

## 오프라인(PWA) 캐시 — 2026-12-14 v7부터
- `sw.js`의 `CACHE_NAME`(현재 `fukuoka-practice-20261214_v8`)을 올리면 다음 방문 때 새 캐시로 다시 저장되고 옛 캐시는 자동 삭제된다.
- `audio/*.mp3`, `banner.png`, 아이콘을 바꿨다면 **`CACHE_NAME`도 함께 올릴 것** (안 올리면 폰에 옛 파일이 남는다).
- `version.json`은 SW가 캐시하지 않고 항상 네트워크로 통과시킨다(자동 업데이트 확인용). index.html은 네트워크 우선이라 새 화면이 바로 반영된다.
- 아이콘은 `python3 make_icons.py`로 다시 만든다(아이콘을 바꾸면 `CACHE_NAME`도 올릴 것).

## 홈 화면에 앱으로 추가 버튼 — 2026-12-14 v8부터
- 탭 바 바로 위(`#installBar`)와 하단 오프라인 저장 카드 안(`#installBtnCard`)에 `📲 홈 화면에 앱으로 추가` 버튼이 상시 노출된다.
- 이미 홈 화면 앱(standalone)으로 실행 중이면 두 버튼은 숨겨진다.
- `beforeinstallprompt`를 잡아 두었다가(`deferredInstallPrompt`) 버튼에서 `prompt()`를 다시 띄우고, 이벤트가 없으면(아이폰 Safari·카톡 인앱·한 번 닫은 Chrome) 안내 모달 `#installGuideOverlay`가 열린다.
- 버전만 올릴 때는 `NOTICE_KEY`를 그대로 두어 업데이트 팝업이 또 뜨지 않게 한다(v8에서는 `fk_notice_20261214_v7` 유지).

## 카톡 미리보기 캐시
- 이미 공유해 옛 미리보기가 캐시됐다면: https://developers.kakao.com/tool/clear/og 에서 URL 초기화.

## 2026-12-16 v10 — 생활 일본어 15문장 · 큰 글씨 현장 대화판
- 버전: `20261216_v10` (`version.json` · `APP_BUILD_VER`), 업데이트 안내 키 `fk_notice_20261216_v10`.
- 회화 탭에 **`🍱 생활 일본어 (15)`** 서브탭 추가 — 식당·카페 / 편의점·가게 / 계산·결제 / 길찾기·화장실 / 사진 / 약국 / 감사.
  - 데이터: `index.html` 의 `LIFE_PHRASES` (id `p25`~`p39`), 음성: `audio/p25.mp3`~`p39.mp3` (gTTS ja, 기존과 동일 64kbps).
  - 음성을 다시 만들 때: `python3 make_life_audio.py` (문장 순서 = p25~p39 순서).
- 문장 카드마다 **`🎴 보여주기`** 버튼 → 전체 화면 대화판(`#showcaseOverlay`). 큰 일본어 + 작은 한국어/발음, `🔊 일본어로 들려주기`, `◀ 이전 / 다음 ▶`, `✕ 닫기`.
- `sw.js`: `CACHE_NAME` → `fukuoka-practice-20261216_v10`, `AUDIO_FILES` 24 → 39곡(음원 총 41개). index.html 오프라인 상태 표시도 41 기준.
- 미니앱(`mini-apps/fukuoka-japanese/`)도 같은 화면·같은 음성을 씀(`audio/p25~p39.mp3` 복사 완료).

## 2026-12-17 v11 — 서브탭 오른쪽 힌트 · 탭 색 통일 · 홈화면 추가 버튼 강조
- 버전: `20261217_v11` (`version.json` · `APP_BUILD_VER` · `CACHE_NAME`), 업데이트 안내 키 `fk_notice_20261217_v11`.
- 일본어 연습 서브탭(`.subtabs-wrap`)에 **오른쪽 끝 페이드 + 둥근 `›` 버튼**(`#subtabsArrow`) 추가.
  - `has-more` 클래스로 표시. `scroll`·`resize`·`orientationchange`·첫 로딩(60ms·520ms·load·fonts.ready)에서 재계산.
  - 버튼을 누르면 `scrollBy`(뷰포트의 72%, 최소 180px)로 부드럽게 넘기고, 오른쪽 끝(남은 거리 8px 이하)에선 자동으로 숨긴다.
- 생활 일본어 탭의 별도 금색 스타일(`.tab.tab-life`)을 없애 일반 `.tab` / `.tab.active`와 색을 통일.
- 상단·하단 `📲 홈 화면에 앱으로 추가` 버튼을 오렌지~코랄 그라데이션 + `오프라인 필수` 배지 + 그림자/펄스로 강조(다크모드도 흰 글자 유지).
- `currentCat` 기본값을 항상 `all`(전체)로 — 지난번 선택(sessionStorage `fk_cat`)은 더 이상 복원하지 않음.
- 검증: 390×844 Playwright 스크린샷 `reports/fukuoka_v11/` (`01`~`11`), `?v=3` → `?v=20261217_v11` 자동 전환 확인.

## 2026-12-17 v12 — 전체 탭 39문장 통합 · 듣기 퀴즈 생활 일본어 추가
- 버전: `20261217_v12` (`version.json` · `APP_BUILD_VER` · `CACHE_NAME`), 업데이트 안내 키 `fk_notice_20261217_v12`.
- `ALL_PHRASES = [...TALK_PHRASES, ...LIFE_PHRASES]`(39문장) 추가.
  - `'전체 (39)'` 탭에서 기본회화 24 + 생활 일본어 15가 순서대로 모두 보이고, 카드마다 카테고리 뱃지(인사·자기소개 / 🍽 식당·카페 …)가 그대로 붙는다.
  - 진행률(`0 / 39 문장`)과 `▶ 전체 이어 듣기`, `🎴 보여주기` 넘김도 39문장 기준.
  - `currentPhraseList()`는 `all`·`quiz`에서 `ALL_PHRASES`를 돌려준다. 개별 탭(생활 일본어 15 / 1~4장)은 그대로.
- `🎯 듣기 퀴즈` 출제·오답 풀을 39문장 전체로 확장. 보기 4개는 뜻이 서로 겹치지 않도록 고른다(중복 뜻 제외).
- 퀴즈 탭 위쪽 안내도 39문장 기준으로 바꿈. 모드 버튼 라벨 `🗣️ 기본회화 (24)` → `🗣️ 회화 연습 (39)`.
- 검증: 로컬 file:// + 실서버 390×844 Playwright, `reports/fukuoka_v12/` · `reports/fukuoka_v12_local/`.

## 2026-12-17 v13 — 📅 일정·안내 탭 정식 반영 · 상단 4탭 2×2 · 미리보기판 승격
- 버전: `20261217_v13` (`version.json` · `APP_BUILD_VER` · `CACHE_NAME`), 업데이트 안내 키 `fk_notice_20261217_v13`.
- `/preview/`(v13 후보) 화면을 루트 실서버로 승격. 미리보기 전용이던 것들은 원래대로 되돌림:
  - `🧪 미리보기` 배지·제목·og:title 제거, `../audio/`·`../banner.png`·`../icon-192.png` → 루트 상대경로 복원.
  - `manifest.webmanifest` 연결·`sw.js` 서비스워커 등록·`version.json` 감시·`?v=` 자동 전환 다시 켬.
  - 임시 저장 키 `fk_preview_mode`·`fk_preview_pack_v1` → `fk_mode`(v12와 동일)·`fk_pack_v1`(신규 준비물 체크).
- 새 기능: **📅 일정·안내** 탭(1~5일차 일정·자동 오늘 열기·숙소/교회 4곳 구글 지도·준비물 체크리스트 11항목·수하물·응급·에티켓).
  - 준비물 체크는 `fk_pack_v1`(localStorage, `{"0":true}` 형태)에 저장 — 앱을 닫아도 남는다.
- 회화 서브탭: `전체 (39)` → `1. 인사·자기소개` → … → `4. 복음 전하기` → **`5. 생활 일본어 (15)`** → `🎯 듣기 퀴즈`.
- 상단 모드 탭 4개(회화 연습 / 꽃들도 / 그리스도의 신부 / 일정·안내)는 폰(≤460px)에서 2×2, 홈 화면 추가 버튼은 슬림·테라코타 톤(펄스 없음).
- 다음 버전 올릴 때: `version.json`·`APP_BUILD_VER`·`sw.js` `CACHE_NAME` 세 곳 + `NOTICE_KEY`(안내 띄울 때만).

## 2026-12-16 — guide/ : 팀 위치 공유 안내 (별도 페이지)
- URL: https://sysoppark-oss.github.io/fukuoka-practice/guide/
- 원본: `work_gh_team_guide/` (index.html, make_images.py → og.png·icon-*.png). 고칠 때는 원본을 고쳐 `guide/` 로 복사 후 main·gh-pages 둘 다 푸시.
- 구성: 단일 HTML(외부 리소스 없음) + `og.png`(1200×630) + 아이콘 2개. 루트 앱과 무관(루트 `sw.js`/`index.html` 건드리지 않음, guide 안에는 SW 없음).
- 내용: 구글 지도 위치 공유 6단계(한 화면 한 단계, 하단 큰 ‘다음’). 카톡 친구위치는 사용자가 빼기로 함.
  - 2026-12-16 확인: 카카오맵은 대한민국 영토만 지도 제공(카카오 데브톡) → 일본에서 지도가 흰 화면. 그래서 카톡 위치공유는 이번 팀 자료에서 제외.
  - 구글 지도 기간: ‘이 기능을 사용 중지할 때까지’ + 23일 수동 중지 체크리스트. 시간 지정 최대치는 공식 문서에 없음(24시간으로 안내).
- 검증: 390×844 iframe 하니스로 표지·각 단계·완료 확인, 하단 버튼 가림 없음. 스크린샷 `reports/fukuoka_team_guide/`.
