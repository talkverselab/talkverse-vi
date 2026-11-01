# Supabase → Cloudflare 이관 — 영어앱(Grab)

**Supabase 사용 없음 — 확인 2026-10-26.**

- 코드·스크립트·웹 파일에 Supabase 주소·키·클라이언트가 없다. 코드 안의 "Supabase" 글자는 `CONTENT_BASE` 위 주석 하나뿐이었고 2026-11-02 Cloudflare 로 바꿔 적었다. Supabase 에 이 앱의 표·버킷은 없다.
- 표·저장소 버킷·RPC·로그인(Auth) 모두 쓰지 않는다. 앱이 바깥으로 부르는 곳은 글꼴과 유튜브(IFrame Player·썸네일)뿐이다.
- 콘텐츠는 `tools/prepare_link.py` 가 만든 `content/*.json` 을 앱 안 로컬 서버(127.0.0.1)로 읽고, 단어장·대기 링크는 기기 `localStorage` 에만 저장한다.

## 앞으로
- 콘텐츠를 서버로 옮기거나 로그인을 붙일 때는 Supabase 가 아니라 공용 규칙을 따른다: 학습 데이터 → `talkverse-db`(`lang='en'`), 계정 → `talkverse-accounts` + `talkverse-auth`, 파일 → R2. 바꿀 곳은 `CONTENT_BASE` 한 줄과 저장 함수(`saveVocab`·`savePending`).
- 지금 할 일·대기 항목 없음.
