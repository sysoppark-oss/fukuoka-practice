#!/usr/bin/env bash
# 저장소 sysoppark-oss/fukuoka-practice 가 (사용자가 github.com/new 에서) 만들어진 뒤 실행하는 마무리 스크립트.
#   1) work_gh_fukuoka 의 커밋을 main 으로 푸시  2) GitHub Pages 활성화  3) 실제 배포 검증
set -u

REPO=sysoppark-oss/fukuoka-practice
BASE="https://sysoppark-oss.github.io/fukuoka-practice/"

echo "== 1) 저장소 확인 =="
gh api "repos/$REPO" --jq '.full_name, .private, .default_branch' || { echo "저장소가 아직 없습니다."; exit 1; }

echo "== 2) 푸시 =="
cd "$(dirname "$0")/work_gh_fukuoka" || exit 1
git remote remove origin 2>/dev/null
git remote add origin "https://github.com/$REPO.git"
git push -u origin main || exit 1

echo "== 3) Pages 활성화 =="
gh api -X POST "repos/$REPO/pages" -f 'source[branch]=main' -f 'source(path)=/' 2>&1 | head -20
gh api "repos/$REPO/pages" --jq '.html_url, .status' 2>&1

echo "== 4) 배포 대기 및 검증 =="
for i in $(seq 1 40); do
  code_page=$(curl -s -o /dev/null -w '%{http_code}' "$BASE")
  code_img=$(curl -s -o /dev/null -w '%{http_code}' "${BASE}banner.png")
  echo "  try $i: / -> $code_page, banner.png -> $code_img"
  if [ "$code_page" = "200" ] && [ "$code_img" = "200" ]; then break; fi
  sleep 15
done

echo "== 5) og:image 포함 확인 =="
curl -s "$BASE" | grep -o '<meta property="og:[^"]*" content="[^"]*"' | head -10
echo "== 6) 이미지 크기/타입 =="
curl -sI "${BASE}banner.png" | grep -iE 'HTTP/|content-type|content-length|cache-control'
