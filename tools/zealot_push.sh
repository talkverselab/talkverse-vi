#!/bin/bash
# 가장 최근 release APK 를 Zealot(https://apps.talkverse.uk)에 올린다.
# 사용: tools/zealot_push.sh ["변경 내용 한 줄"]   (없으면 최근 커밋 제목)
# 빌드는 하지 않는다 — 먼저 release APK 를 만들어 둘 것. 앱이름은 CLAUDE.md 의 "Zealot 앱이름" 과 같아야 한다.
set -euo pipefail

APP_NAME="Grab"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/android/app/build/outputs/apk/release"

# 서명 안 된 APK(*-unsigned.apk)는 폰에 설치되지 않으므로 제외
APK="$(ls -t "$OUT"/*.apk 2>/dev/null | grep -v -- '-unsigned\.apk$' | head -n 1 || true)"
if [ -z "$APK" ]; then
  echo "서명된 release APK 가 없습니다: $OUT" >&2
  if ls "$OUT"/*-unsigned.apk >/dev/null 2>&1; then
    echo "서명 안 된 APK 만 있습니다 — android/app/build.gradle 에 release signingConfig 가 필요합니다(CLAUDE.md 참조)." >&2
  fi
  exit 1
fi

NOTE="${1:-$(git -C "$ROOT" log -1 --pretty=%s)}"

echo "올리는 파일: $APK"
echo "변경 내용: $NOTE"
exec "$HOME/bin/zealot-upload" "$APK" "$APP_NAME" -c "$NOTE"
