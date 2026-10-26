# Zealot 설정 — 해결 (2026-10-26)

- 사용자 지시("다 새로 키를 만들어야 해")로 release 서명 키를 새로 만들어 빌드 2(`0.2`)를 Zealot 앱 `Grab` 에 처음 올렸다. 키 위치·백업은 `CLAUDE.md` §배포.
- 폰에 옛 debug 빌드(노트북 키)가 있으면 **삭제 후 설치**해야 한다(앱 데이터 = 단어장·대기 링크 소실).
- 아이콘 `A`·화면 톤은 talkverse.uk 에 맞춤(`~/talkverse/branding/TONE.md`).

# 다음에 할 내용 (2026-10-11)

_세션 정리용 점검 메모. 이 폴더의 git 기록·작업 트리만 읽고 썼다(코드 실행·빌드 없음). 이 폴더에는 `CLAUDE.md` 가 없고, `HANDOFF.md` 도 이 메모가 처음이다._

## 현재 상태
- 앱 = **Grab**(구 English Hinge), 안드로이드 `com.grablanguage.app`. 저장소 `talkverselab/talkverse-app`(HTTPS 원격), 브랜치 `master` = `origin/master` 와 같음(밀린 커밋 없음).
- 마지막 커밋 `5d47624`(2026-08-17) — 유튜브 링크 기반·다국어 "칼집 듣기"로 피벗:
  - 외부 강연 번들 mp4·`juncture.json` 제거(저작권), 영상은 YouTube IFrame Player 로 직접 재생하고 앱은 칼집 오버레이만.
  - `tools/prepare_link.py`: 링크 → 자막(json3) 단어 타이밍 → 칼집 분석 → `app/content/<id>.json`. 코어는 `tools/juncture_core.py`, 에셋 복사는 `tools/sync_android.py`.
  - 앱(`app/index.html` 단일 파일): 영상 탭(링크 입력 + 라이브러리), LocalMedia/YouTubeMedia 추상화, 구간 재생, localStorage 저장.
  - Android: NanoHTTPD 로컬 서버(`WebServer.java`) + WebView. `android/app/src/main/assets/web/index.html` 은 `app/index.html` 의 사본.
- 그 뒤 약 두 달간 커밋 없음. 폴더 수정 흔적은 2026-09-29(`android/`, `tools/`)가 마지막.
- **작업 트리에 수정 표시 4개**(`app/index.html`, `android/.../web/index.html`, `tools/juncture_core.py`, `tools/prepare_link.py`)가 있지만 **내용 변경은 없다** — 줄 끝만 CRLF 로 바뀐 것(`git diff --ignore-cr-at-eol` 결과가 비어 있음, 저장소는 LF·작업 파일은 CRLF). 노트북(Windows)에서 옮겨 올 때 생긴 것으로 보인다(추정).

## 남은 일 순서
1. **줄 끝 정리** — 위 4개 파일은 실제 변경이 없으니 되돌리거나(`git checkout -- <파일>`) `.gitattributes` 로 LF 를 고정한다. 되돌리기 전에 `git diff --ignore-cr-at-eol` 이 여전히 비어 있는지 다시 확인.
2. **`CLAUDE.md` 작성** — 이 저장소의 SSOT 가 없다. 앱 이름·패키지명, 준비 순서(`prepare_link.py` → `sync_android.py` → 빌드), Zealot 앱이름을 적어 둔다.
3. **맥미니 빌드 환경 확인** — `android/local.properties`(git 제외, 기계별)의 SDK 경로와 `tools/gradle/`(git 제외, 내려받은 Gradle)이 맥 기준으로 맞는지. 이 폴더에서 맥 빌드가 된 적이 있는지는 확인하지 못했다(`tools/_build.log` 미열람).
4. **콘텐츠 다시 만들기** — `app/content/` 와 안드로이드 에셋의 `content/`·`media/` 는 git 제외라 기계마다 `prepare_link.py` 로 새로 만들어야 한다. 링크 하나로 끝까지(자막 → 칼집 → 앱 재생) 돌려 본다.
5. **빌드 → 실기기 확인** — APK 빌드 뒤 전역 규칙대로 PC `D:\OneDrive\app project\<앱>\` 백업 + `~/bin/zealot-upload`. 유튜브 IFrame 재생·구간 재생·칼집 오버레이가 폰 WebView 에서 되는지 본다(피벗 뒤 실기기 확인 여부는 기록에 없음).
6. 그다음 기능 작업은 사용자 지시를 받아 정한다 — 피벗 커밋 이후의 계획 문서는 저장소에 없다.

## 주의할 점
- `data/`(외부 강연 병렬 말뭉치 parquet)·`media/`(외부 강연 mp4)는 **개인 학습용 — 공개 저장소·웹 금지**(`.gitignore` 주석). 커밋·업로드하지 말 것.
- 자막에서 만든 `content/*.json` 도 로컬 전용(git 제외)이다.
- `app/index.html` 을 고치면 `tools/sync_android.py` 로 안드로이드 에셋 사본을 맞춘다 — 두 파일을 따로 편집하지 말 것.
- 패키지명이 `com.englishhinge.app` → `com.grablanguage.app` 으로 바뀌었다. 폰에 옛 앱이 남아 있으면 별개 앱으로 설치된다. 서명 키 위치는 확인하지 못했다 — 키가 바뀌면 덮어 설치가 안 되니 빌드 전에 확인.
- 폴더 이름은 `~/talkverse/en` 이지만 원격 저장소 이름은 `talkverse-app` 이다(다른 언어 폴더와 저장소를 혼동하지 말 것).
- 원격이 HTTPS 다. 맥의 GitHub 접근은 SSH 키(`~/.ssh/id_ed25519_github`) 기준이라 push 때 인증이 막힐 수 있다.
