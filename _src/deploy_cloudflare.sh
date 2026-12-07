#!/usr/bin/env bash
# Cloudflare(Workers 정적 사이트) 배포: 저장소 최신 커밋을 복사해 미리보기 주소만 바꿔 올린다.
set -e
U=https://remotion-video-course.edunfuture.workers.dev/
W=$(mktemp -d); mkdir -p "$W/public"
git -C "$(dirname "$0")/.." archive HEAD | tar -x -C "$W/public"
rm -rf "$W/public/_src"
sed -i "s#https://mc-jeon.github.io/remotion-video-course/#$U#g" "$W/public/index.html"
printf '{ "name": "remotion-video-course", "compatibility_date": "2026-12-03", "assets": { "directory": "./public" } }\n' > "$W/wrangler.jsonc"
(cd "$W" && npx --yes wrangler deploy)
