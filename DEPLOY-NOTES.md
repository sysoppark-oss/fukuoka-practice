# 배포 메모 — fukuoka-practice (일본어·찬양 연습 웹앱 본체)

- 공개 URL: https://sysoppark-oss.github.io/fukuoka-practice/
- 저장소: https://github.com/sysoppark-oss/fukuoka-practice (public)
- **실제 배포 브랜치: `gh-pages`** (Pages 소스 = gh-pages /, build_type legacy, 상태 built)
  - Pickle의 GitHub 앱에는 Pages 권한이 없어 API로 소스를 바꿀 수 없음(403).
  - Pages는 `gh-pages` 브랜치 푸시 시 GitHub이 자동 배포함(2026-12-13 확인).
  - 따라서 페이지를 수정하면 `main`이 아니라 **`gh-pages`로도** 푸시해야 사이트가 갱신됨.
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

## 카톡 미리보기 캐시
- 이미 공유해 옛 미리보기가 캐시됐다면: https://developers.kakao.com/tool/clear/og 에서 URL 초기화.
