# Grab (구 English Hinge)

유튜브 링크 기반 다국어 "칼집 듣기" 안드로이드 앱. 이어서 할 일·주의점은 `HANDOFF.md`.

- 패키지 `com.grablanguage.app`, 브랜치 `master`. 원격 `talkverselab/talkverse-app` 은 GitHub 에서 **`talkverse-vi` 로 이름이 바뀌어**(2026-10-26 확인) 베트남어앱이 `main` 브랜치로 쓰고 있다 — 이 앱 기록은 같은 저장소의 `master` 에만 있다. 이 앱 전용 저장소를 따로 둘지는 사용자 결정 대기.
- 구조: 단일 파일 앱 `app/index.html` → `tools/sync_android.py` 로 `android/app/src/main/assets/web/` 에 복사 → 네이티브 Gradle 빌드(Flutter 아님, `pubspec.yaml` 없음). 두 `index.html` 을 따로 편집하지 말 것.
- 콘텐츠: `tools/prepare_link.py <유튜브 링크>` → `app/content/<id>.json`(git 제외, 브라우저 미리보기 전용). **영상 자막에서 만든 content 는 외부 저작물이라 앱 번들(안드로이드·iOS)에 넣지 않는다**(2026-11-02 사용자 결정) — 앱은 라이브러리가 빈 채로 시작하고, 콘텐츠는 나중에 서버(talkverse-api)에서 받는다.
- **세션 이름 "grab"**(원격 제어, `~/logs/rc/start_en_lab.sh` · screen `rc-en-lab`). Talkverse 영어 언어앱 일괄 작업은 별도 세션 **"영어앱"**(`~/talkverse/english`, `~/logs/rc/start_english_lab.sh`)이 받는다(사용자 지시 2026-11-02).
- **다른 Talkverse 언어앱 공통 지시에서 제외(사용자 지시 2026-11-02 "넌 talkverse 다른앱과 다르므로 일단 다 무시해")** — Talkverse ID 로그인·스토어 결제(평생 이용권) 연동 등 언어앱 일괄 작업은 이 앱에 하지 않는다. 다시 하라는 사용자 지시가 있을 때만.
- 저작권: 저장소에 외부 문장·자막·출처 이름을 두지 않는다. 2026-11-02 `master` 이력을 git filter-repo 로 정리하고 강제 push 했다(옛 강연 대본 json·프로토타입·인용 문장 제거).

## 배포
- **Zealot 앱이름: Grab** (2026-10-11 정함 — 그전에 Zealot 에 올린 적 없음. 앱 표시 이름 `app_name` 과 같음)
- 업로드: `tools/zealot_push.sh ["변경 한 줄"]` — `android/app/build/outputs/apk/release/` 의 가장 최근 서명된 APK 를 `~/bin/zealot-upload` 로 올린다(변경 내용 생략 시 최근 커밋 제목). 빌드는 하지 않는다.
- **서명(2026-10-26 새로 만듦)**: `android/key.properties` + `android/app/signing-key.jks`(alias `grab`, 인증서 SHA-256 `7da1fa6b936e47fa…`) — git 제외, 커밋 금지. 백업 = PC `D:\keys\talkverse-en\` + Doppler `keys/prd` 의 `SIGNKEY_TALKVERSE_EN_ANDROID_APP_SIGNING_KEY_JKS`·`SIGNKEY_TALKVERSE_EN_ANDROID_KEY_PROPERTIES`(base64). 다른 맥에서는 이 둘을 복원해 같은 경로에 둔다. `android/app/build.gradle` 은 `key.properties` 가 있을 때만 release 를 서명한다.
- **버전**: `android/app/build.gradle` 의 `versionCode`(2026-10-26 = 2 / `0.2`) — 올릴 때마다 올려야 덮어 설치된다.
- 빌드(맥): `android/local.properties` 에 `sdk.dir=~/Library/Android/sdk`(기계별, git 제외) → `python3 tools/sync_android.py` → `cd android && JAVA_HOME=$(brew --prefix openjdk@17)/libexec/openjdk.jdk/Contents/Home ../tools/gradle/gradle-8.9/bin/gradle assembleRelease` → `tools/zealot_push.sh` + PC `D:\OneDrive\app project\Grab\Grab-latest.apk` 백업.

## iOS (2026-11-01 신규)
- 네이티브 SwiftUI + WKWebView(Flutter 아님). 프로젝트 정의 `ios/project.yml`(XcodeGen, `brew install xcodegen`) → `ios/Runner.xcodeproj` 는 생성물이지만 커밋해 둔다. 웹 앱 `app/index.html` 만 번들 최상위에 넣고 `LocalServer.swift`(127.0.0.1 정적 서버, 웹 파일 형식만)로 띄운다 — 안드로이드 NanoHTTPD 와 같은 방식(유튜브 IFrame 이 http 출처 필요).
- 번들 ID `com.talkverse.grab`, 팀 `QP8QRMA9CC`, 버전 = `project.yml` 의 `MARKETING_VERSION`, 빌드 번호 = 배포 시 KST `yymmddHHMM`.
- 아이콘: `make_icon.py`(TONE.md §2-1) 가 `ios/Runner/Assets.xcassets/AppIcon.appiconset` 에 1024 기본·다크·틴티드를 쓴다.
- 배포: `bash tools/ios_release.sh [--no-build]` → 아카이브 → 자동 서명 export → PC `D:\OneDrive\app project\Grab\ios\` 백업 → App Store Connect 업로드 → TestFlight.
