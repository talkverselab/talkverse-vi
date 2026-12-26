## 지금 상태 12-25 밤 (12-26 lab 계정으로 옮김)
- 배포: 안드로이드 268 https://apps.talkverse.uk/qPapz/1523 · 아이폰 TestFlight 2612251922(둘 다 커밋 4162d8d2 의 앱 내용, 심사 제출 안 함). 새 화면(상대 이름표·첫 실행 언어)은 기기에서 못 봄. PC 백업은 PC 재개 뒤.
- 서버 rev 92(12-26, WORDFIX4): 지적 20개 가운데 넷을 고침 — 읽기 què 꿰·giựt 이읏, 뜻 họa mi 「화미조(노래하는 새)」·mụ 「여자(낮잡아 부르는 말)」(번역 z4_fix4 28개 언어, 옛 열쇠 「꾀꼬리」「아낙」은 깔린 앱이 쓰니 묶음에 그대로 둠). giựt 처럼 첫소리가 빠진 남부 읽기 dưới 이으어이·dược 이으억·dứt 이읏·dứa 이으어도 함께 고침(읽기 모두 27곳). 뺀 낱말 없음(욕설·성 낱말이 없었음). 영어 뜻 지적 4개(xông·mười ngàn·nhóc·lối thoát)는 앱에서 이미 맞았음. 퀴즈·성조 연습·시험 단어 묶음은 다음 빌드부터.
- 서버 rev 91(12-26, WORDFIX3): lộn 읽기 「롱」→「론」 109곳(33개 파일, 회화·낱말·성조 연습), 낱말 카드에서 you·i·ráy 뺌(절벽·퀴즈 자료에 `x`, L2 학습 낱말 335→332). 표(cliff_words_2888.csv)가 앱보다 5낱말 뒤처져 있던 것도 맞춤 — build_cliff_app_vi.py 를 돌려도 같은 결과. 퀴즈·성조 연습·회화 낱말 묶음은 앱에 든 자료라 다음 빌드부터. 시험 109개 통과.
- 서버 rev 90(12-26, WORDCHECK2 의 마·바·사·아·자): 「이 편의 핵심 표현」 2,652개 가운데 대사에 없던 139개를 고침 — 92개는 북부 대사의 말로 바꾸고(coi → xem 등) 47개는 뺌. 칩의 짧은 뜻이 괄호 안 쉼표에서 잘리던 것(「만(10」)은 다음 빌드부터(lemma_chips.dart shortGloss). 칩 뜻 1,492개는 28개 언어에 모두 있음, 「새 단어」는 칩에서 바로 뽑아 옛 목록이 없음, 뜻으로 찾는 화면은 없음. 그림 목록의 뜻 114개는 uk 가 단어장에 맞춰 고침. 시험 108개(word_gloss_test 에 둘 더함, sync_ask_test 는 화면이 바뀔 때까지 기다리게 함).
  - 차(이어 붙인 글): tr() 가 앞의 그림 글자를 떼기 전에 넓은 틀(「{0}일」「{0}개」)을 먼저 봐서 회화 제목 10개·언어감각 팁 1개가 28개 언어에서 깨지던 것 — ui_lang.dart `_whole`(남김없이 옮겨지는 풀이를 먼저 씀, 다음 빌드부터) + 깔린 앱은 pack_content.py `composed` 가 그 글을 완성된 꼴로 묶음에 실어 바로 고쳐짐. 다음 빌드부터: 입 모양·모음표·절벽 곡선·추상어 그림의 글자와 도움말·읽어 주기 이름표도 화면 언어로. 시험 test/composed_text_test.dart. 전체 109개 통과.
- 서버 rev 89(12-26 새벽, uk 가 전한 사용자 결정 「단어 카드를 고치기」 + WORDCHECK2): ① 단어 카드 읽기를 회화 읽기에 맞춤 — 낱말 284개(목록 READY/hints_run/reread/vi.tsv, yêu 이에우·vừa 브어·thành 탄). 회화 쪽이 제 규칙과 어긋난 nghĩa·dép·dựa·me·lẻ·dự 는 양쪽을 고침 ② 회화 낱말 칩 1,234줄 고침(잘못 잘린 것, 뜻이 문장과 다른 것, 문장에 없던 5개). 칩은 이제 모두 문장에 있음 ③ 회화에 자주 나오는 뜻이 빠져 있던 낱말 50개의 뜻을 넓힘(còn·mới·tấm·quả 등, 번역 z3_chip 28개 언어).
  - 다음 빌드부터: 회화 낱말 칩·새 낱말 카드의 뜻을 그림 목록이 아니라 단어장에서 먼저 찾음(ArtService.word). 깔린 앱은 그림 목록의 옛 뜻을 보임 — 다른 114개를 READY/wordfix2/vi_manifest_ko.tsv 로 uk 에 넘김.
  - 남음: 뜻이 없어 설명이 안 나오는 칩 424종류(1,177번). 칩의 뜻·잘림은 Opus 5.6 이 문장마다 봄, 원어민 확인은 없음.
  - 시험 test/word_gloss_test.dart(28개 언어 낱말 뜻 = 낱말 번역, 칩은 문장 안에). sync_ask_test 가 바쁠 때 영영 멈추던 것은 시험 쪽 기다림이 짧아서였고 고침.
- 서버 rev 88(12-26 밤, 사용자 결정 둘 + uk 안내): ① 회화·문장·성조 연습의 한글 읽기 약 1,400칸을 단어장 읽기에 맞춤(đọc 독·họp 홉·đòi 도이·nhìn 닌 등, 대사·턴 번호 그대로, 북부판은 ㅈ 소리로 따로) ② 단어 뜻을 28개 언어에서 확인 — 번역값 1,540칸 고침(`data/i18n/content_tr/*/z1_meaning.json` 이 마지막에 이김), 한국어 뜻 64곳을 갈라 적음(z2_split) ③ 이름이 든 회화 문장 22개가 영어로 나오던 것 — 화면 문구 묶음에도 그 언어 틀을 실어 깔린 앱까지 고침(tools/i18n/pack_ui.py `name_templates`), 코드는 다음 빌드부터(test/name_template_test.dart).
  - 다음 빌드부터: 낱말 창·부록·성조 연습이 화면 문구 번역보다 낱말 뜻 번역을 먼저 씀(회사 = Office 로 나오던 것), 시험 단어장에서 rượu 뺌.
  - 안 고침: 시험 실전연습 고르는 말 「듣기」(kỹ năng nghe)는 화면 문구라 영어로 Listen. 옛 열쇠 8개(일·개·차·다리·바퀴·세다·이루다·버리다)는 깔린 앱에서 다른 낱말도 써서 값을 그대로 둠.
- rev 86(12-26 단어표 고치기, 사용자 결정 「모두 고치기·모두 빼기」): 절벽 낱말 뜻 43·읽기 101·제외 1(ngu). 글자가 같아 번역이 섞이던 뜻은 「배 (신체)」「배 (탈것)」처럼 갈라 적음(번역 e10·e11, 28개 언어). 단어 뜻 번역 빠짐 0. 단어 퀴즈·새 낱말 카드에서 12세 기준 낱말이 안 나오게 함(**다음 빌드부터**), 시험 test/word_exclude_test.dart.
  - 단어 카드 읽기는 남부 소리 하나뿐(gì·giờ 등은 북부 음성과 안 맞음).
- rev 85(절벽 낱말 1051위 my = 회화에 없음, 사람 이름으로 제외 표시. 단계별 학습 낱말 수도 실제에 맞춤 L3 749·L4 1,000). rev 84(83·84 = 내려받기 화면 문구 번역 28개 언어). rev 82: ① 필수 회화 1편 11·12번 — 전화번호 끝자리를 말하지 않게(사용자 결정, 옛 번호는 번역 묶음에서도 지움) ② 말하기 시험 실전연습 원고 몇 문장 고침(nấu → làm 등).
- 말하기 시험 실전연습 「나라를 고르게 하기」(사용자 12-25 고르는 창): 화면 언어가 한국어가 아니면 한국 기준 8개 주제를 opi/practice_world_vi.json 으로 바꿔 끼움(나라·지역 56곳, 도시, 직접 쓰기). 원고 data/opi/practice_world_src.py → tools/build_opi_practice_vi.py, 화면 lib/screens/opi_practice_screen.dart, 시험 test/opi_world_test.dart. **다음 빌드부터**(268 에는 없음).
- 다시 녹음할 줄 = ~/talkverse/READY/rerecord/vi.tsv (필수 회화 1편 11·12번 남·북 포함 — 서버에 옛 번호를 말하는 녹음 8개가 있으나 글이 달라 앱은 쓰지 않음. 필수 6~10편은 녹음 없음).
- 켤 때 첫 화면(12-25, 다음 빌드부터): 언어 이름+도는 표시(lib/screens/boot_screen.dart)를 바로 그리고, 서버 원고(3초)·그림 목록(8초)은 함께 뒤에서. 늦게 온 원고는 ScriptSync.applied 로 떠 있는 회화 목록·커리큘럼이 다시 읽음. 시험 test/startup_test.dart(단독·통합). 기기에서는 아직 안 봄.
- 그림·음성 내려받기는 묻고 나서만(12-25 사용자 승인, 다음 빌드부터): lib/screens/sync_screen.dart 가 개수·크기를 보이고 「지금 받기 / 나중에」. 「나중에」·「멈추기」 = 정말 멈추고(받던 파일도 끊음) 켤 때 다시 묻지 않음(art_later_v1) → 설정의 「그림과 음성 내려받기」에서 남은 것만 이어 받기. 받기를 누른 뒤에만 「앱 먼저 열기(뒤에서 계속)」. 새 그림이 생겨도 먼저 물음. 크기는 서버 파일 표본 평균으로 다시 맞춤(폰 약 240MB, 전에는 약 350MB 로 크게 보임). 받기·멈춤을 빨리 번갈아 눌러도 마지막에 누른 대로 함. 판 번호는 방언·성별과 상관없음 — 다 받은 뒤 바꾸면 켤 때 묻지 않고 설정에서 남은 음성을 받음(그전에는 주소로 재생). 태블릿 장면 컷은 실측 83~88KB(300장·60장). 시험 test/sync_ask_test.dart. 기기에서 안 봄.
- 화면 문구를 바꿀 때: 깔린 앱이 쓰는 옛 문구는 tools/i18n/pack_ui.py 의 OLD_S·OLD_T 에 남길 것(묶음을 서버에서 받아, 빼면 옛 앱에 한국어가 나옴).
- 필수 1편 11·12번의 옛 음성 8개(아래)는 이름이 줄 번호라, 새 녹음을 같은 이름으로 올리면 덮여서 따로 지울 것이 없음. 이름이 달라졌을 때만 uk 에 지워 달라고 하기. 올린 뒤 8개 모두 새 글인지 목록에서 확인하고 uk 에 알리기:
    vi 11 f audio/vi/tv_01/11_f.mp4
    vi 11 m audio/vi/tv_01/11_m.mp4
    vi 12 f audio/vi/tv_01/12_f.mp4
    vi 12 m audio/vi/tv_01/12_m.mp4
    vin 11 f audio/vin/tv_01/11_f.mp4
    vin 11 m audio/vin/tv_01/11_m.mp4
    vin 12 f audio/vin/tv_01/12_f.mp4
    vin 12 m audio/vin/tv_01/12_m.mp4
- 다음 제미나이 검수 묶음에 필수 1편 11·12번(바꾼 숫자) 두 줄 넣기.
- 남은 것: 새 그림·녹음(PC 재개 뒤, uk 차례), 북부판 「liền」 약 20줄, 원어민 확인.

## 2026-12-21 밤 — 필수 회화 6~10편 원고(앱에는 아직 안 넣음)
- uk 전달(READY/RELAY_tv_from_ko_20261221.md): 한국어 10편을 보고 베트남어에 없는 5편을 Fable 하위 에이전트가 새로 씀 — 06 호칭 · 07 나이 묻기 · 08 성조 · 09 분류사 · 10 시제. 원고 data/newdlg/TV/new_20261221.json(남부·북부·여자판·뜻·설명, 맨 위 _fix_01_05 = 있던 1~5편에서 고칠 곳 7가지, 다시 쓰지는 않음). 제미나이 검수(자동 모드, 남부·북부 따로) 반영함: gemini_review_20261221b_*.txt.
- 아티팩트 「베트남어 필수 회화」 https://claude.ai/artifact/6vUY7F7kn3hG922z9BkbHa (10편, 만드는 도구 tools/tv_artifact_vi.py → publish, slug 2ff5153e-4869-4516-85eb-9ddf14a1b2a1).
- **하지 않은 것(사용자가 말할 때까지)**: 앱 원고로 변환(assets …/essential/tv_06~10)·서버 올림·번역·음성·그림 요청·빌드. 6편은 화자 넷(어린이 목소리 필요). 사용자 확인이 남은 곳: 7편 북부 동갑 cậu–tớ(제미나이 「조금 이르다」), 남부 부정 không/hông.

## 2026-12-21 — 필수 회화 5편 Fable 재작성 공개(다음 세션은 여기부터)
- Fable 하위 에이전트가 대사만 다시 씀 → 제미나이 검수(Opus 하위 에이전트, 다섯 곳 반영) → 서버 원고 rev 75. 장면·컷 37·줄 번호·사용자 두 줄(1편 7·2편 13) 그대로. 원고 data/newdlg/TV/rewrite_20261221.json, 검수 답 gemini_review_20261221.txt, 변환 tools/tv_rewrite_apply_vi.py(tv_to_app_vi.py 는 옛 12-13 원고용 — 다시 돌리면 덮어씀).
- 음성: 남부 vbee 109조각, 북부 MOSS 146조각(12-21 문법 세션 3090, 1273c251) 모두 올림. 4편 6번 「k」→「ca」 받아쓰기 확인. 받아쓰기 미달 1조각: 1편 11번 남자판(일치도 0.69, 가장 나은 판).
- 7편·조연 이름 12-25(사용자 지시, uk 전달): 7편 북부 동갑 호칭을 mình–bạn 으로 바꾸고(제미나이 확인) 남부·북부 올림. 역할로만 적힌 조연 314편에 베트남 흔한 이름을 지어 이름표에 넣음(tools/name_speakers_vi.py, 대사는 그대로). 서버 rev 79 → 80, 올리기 전 사본 data/newdlg/TV/server_before_20261225/rev79_dialogues.tgz. 번역 242줄 × 28개 언어(e6·e7.json). 지금 앱 화면은 이름표를 보여 주지 않고 「A · 나」「B」로만 나옴.
- 첫 실행 언어 12-25(uk 부탁): 화면 언어를 아직 안 골랐으면 UiLang.init 이 기기 언어(guess, 없는 말은 영어)로 묶음을 읽는다 — 내려받기·언어 고르기 화면이 한국어로 나오던 것. chosen 은 false 그대로. 시험 test/ui_lang_first_run_test.dart. 다음 빌드부터, 화면은 띄워 보지 않음.
- 문화 점검 고침 12-25(사용자가 고르는 창에서 정함): 목록 ~/talkverse/READY/culture/vi.md. 도구 tools/culture_fix_vi.py(고친 줄 표). 서버 rev 80 → 81.
  · 회화 55줄(남·북 합침), 언어감각 20문장·L0 2문장의 mày·tao → 남부 bạn·tui / 북부 cậu·tớ, 뜻풀이 què·câm·mù, 12세 기준 낱말 제외 추가(hiếp·trinh·cút·thằng cha·xỉn). 접근·외모 칭찬 문장 카드는 hidden(다음 빌드부터 — 앱에 든 자료라 서버로 안 바뀜). 옛 회화 70편은 이미 rev 68 부터 숨김이었음.
  · 회화 화면에 상대 이름표(Dialogue.speakerLabel). 다음 빌드부터. 화면을 띄워 보지는 않음.
  · 그림 22장·장면 11컷: uk 가 vi 목록에서 숨김, 새 그림 대기(READY/vi_culture_art_request_20261225.md).
  · **다시 녹음할 줄**(그때까지 앱은 기기 목소리로 새 글을 읽음) 남부(vbee): r1_moto_s1 3, r1_tailor_s1 8, r1_chat_s1 4·5·6, r1_chat_s7 1·7, r1_grab_s1 6·8, r1_rain_s2 7, r1_market_s6 4, r1_moto_s7 6, r1_visa_s1 4·8, r1_office_s3 1, r1_rand_s5 3, r1_l2_love_02 8, r1_l3_greet_05 8 / 북부(MOSS): r1_balut_s1 1·2·3·4·6·7, r1_home_s6 6, r1_tailor_s1 8, r1_chat_s1 4·5·6·7, r1_chat_s7 1·7·8, r1_grab_s1 6·7·8, r1_rain_s2 7, r1_market_s6 4, r1_moto_s7 6, r1_taxi_s1 5, r1_train_s1 5, r1_visa_s1 4·8, r1_interview_s1 4, r1_office_s4 2, r1_rand_s5 3, r1_l2_friend_03 9, r1_l2_greet_04 5, r1_l2_greet_07 10, r1_l2_hobby_05 4, r1_l2_love_02 8, r1_l2_love_09 9, r1_l2_shop_05 11, r1_l3_love_07 9, r1_l3_greet_05 8. 언어감각·L0 고친 문장도 녹음이 있으면 함께.
  · 남은 것: 말하기 시험 연습(opi)이 한국 사람 기준(도시·음식·나라 소개) · 북부판의 남부식 「liền」 약 20줄(하노이는 ngay — 틀린 말은 아님, 다시 녹음할 때) · 북부판 원어민 확인 · 중·하 등급 장면 그림.
- 결제 12-25: 안드로이드 구독 바꾸기·갱신 뒤 잠김 고침(54653c52, 5665263c). 실구매 확인 못 함, 빌드 없음.
- 필수 회화 새 편 12-25(사용자 승인, uk 전달): 6·8·9·10편을 앱 원고로 바꿔(tools/tv_new_to_app_vi.py) 서버에 올림(rev 78 → 79, 올리기 전 편 목록 사본 data/newdlg/TV/server_before_20261225). 번역 89줄 × 28개 언어(Opus 5.6, content_tr/*/e5.json). 7편은 사용자 확인(북부 동갑 cậu–tớ)이 남아 뺌. 그림·음성 없음(요청도 안 함), 줄 풀이(note)는 앱이 안 보여 줘 싣지 않음. 앱에서 열어 본 적 없음.
- 번역 12-25(정지 풀림): 20개 언어 남은 번역 0. 새 화면 언어 8개(간체·러·튀·폴·헝·그·아랍·페르시아, 듀엣 번역)를 합치고 뜻풀이 8개 언어·화면 문구를 서버에 올림(rev 78), 새 언어 이름 8개는 기존 20개 언어로 옮김(Opus 5.6). 코드 변경(언어 목록 29개·오른쪽→왼쪽 화면)은 빌드 없이 합치기만 — 다음 빌드에 실림, 아랍어·페르시아어 화면은 눈으로 본 적 없음. 필수 회화 6~10편은 앱에 넣을 때 번역.
- 번역: 12-21 필수 회화 새 글 91줄 20개 언어 끝(클로드 듀엣 「talkverse앱번역」 채널 → PR → vi 검사·서버 올림). 앞으로 번역은 그 채널로. 시뮬레이터는 M4 에서만(~/bin/sim-m4).

## 2026-12-13 — 외부 앱 리뷰 수정 끝(uk 빌드 38 재료)(다음 세션은 여기부터)
- uk 가 넘긴 외부 리뷰(RELAY_from_uk_20261213.md) vi 항목 전부 고침 3b89e4ac: 구매·복원 예외(복원 30초 제한)·영수증 400 만 버림·기한 남은 것만 복원 알림·이용 기록 로그인 때만(로그아웃·탈퇴 때 비움)·결제창 닫기 단추/「설정」/상품 없으면 구매 단추 숨김/숨긴 묶음 줄 조건부·하단 탭 ~70pt 흰 띠(탭 줄 MediaQuery 복사로 위쪽 여백이 다시 들어감)·두 화면 기기 여백(lib/core/display_feature_inset.dart, MaterialApp.builder)·복습 「단어 · 플래시카드」·성조연습 「완료 n/m」 오른쪽 고정. TV-iPhone 시뮬레이터 확인.
- 새 문구 번역 20개 언어 추가 → 서버 원고 rev 72. uk 가 공용 usage_log 원본도 이 판으로 바꿈.
- 듀오 가림 2차 56b85532: TV-Duo 는 displayFeatures 없이 padding.right 84 → 맨 바깥 틀이 좌우 시스템 여백을 지킴. layout_audit_test 도 같은 틀로 감쌈. 듀오 촬영은 simctl screenshot --display=primary.
- 안드로이드 빌드 도구 Gradle 9.3.1·AGP 9.1.1·Kotlin 2.4.0(Flutter 3.50.1 요구, lo 본보기). 앱 안 APK 설치(REQUEST_INSTALL_PACKAGES·FileProvider·installApk·update_service/screen) 뺌, 릴리스 키 없으면 빌드 멈춤(디버그 서명으로 안 떨어짐). **로컬 빌드 261** https://apps.talkverse.uk/qPapz/1377 (PC 백업 함). CI Release APK 는 아직 옛 Gradle 기준이라 이 커밋은 [skip ci].
- L0 상황 지도: vi 는 이미 그림 지도(home_map.jpg, 장소 8·묶음 19). 핀 44pt 이상·이름표 칸을 지도 폭 23% 로(겹침 없음). 확인 컷 integration_test/l0_map_test.dart.
- 통합 앱 빌드 38 은 uk 가 한다. 아래 12-11 밤의 남은 일(로컬 모델 장면 그림 등)은 그대로.

## 2026-12-13 밤 — 토크버스 필수 회화 5편(숨김, 그림 대기)
- 원고: 한국어앱 5편을 북부·남부 L1 낱말로 다시 씀 → 제미나이 검수(자동 모드) 확정. data/newdlg/TV/(gemini_review_20261213.txt = 베트남어 정본, tv_meta.txt = 한국어 뜻·감정·화자), 변환 tools/tv_to_app_vi.py → assets/data/dialogues/*/R1/essential/tv_01~05.json.
- 앱: 편 파일의 "series": "토크버스 필수 회화" 태그만 보고 그 단계 주제 목록 맨 위 「⭐ 토크버스 필수 회화」 줄 + 편 카드 붉은 「★ 필수」 뱃지(dialogue_home_screen.dart kEssential·EssentialBadge). 새 편은 서버 원고만 올리면 붙는다(한국어앱과 같은 방식, 사용자 뜻).
- 2026-12-14 06:50 그림 37컷 게시(vi-art 1ea1aaf5a, uk R2) → 숨김 풀고 서버 원고 rev 74. 음성 끝(12-14 09:20 13번 남자판 다시 만듦 — 받아쓰기 「Hả? Thật à?」 일치).
- **12-14 사용자: 필수 회화 5편 Fable 재작성**(uk 전달) — 장면·컷 구성 그대로(그림 37컷 살림), 대사만, 사용자 두 줄(1편 7줄·2편 13줄) 뜻 유지. 12-14 11:2x Fable 하위 에이전트 시도 → 429(한도 12-19 13:00 풀림). **12-19 13:00 뒤** Agent(model fable) 재시도(브리프 = 이 세션 기록, 산출 scratchpad/tv_fable/rewrite.json 형태 {tv_0N:[{num,speaker,north,south,ko,emotion}]}) → 제미나이 검수(Opus 하위 에이전트) → tv_to_app_vi 식으로 반영·서버 원고 → 바뀐 줄 음성은 uk 가 GB10 차례 → uk 에 「vi 필수 회화 Fable 재작성 끝」. 그때까지 지금 판 공개 유지.
- 1편 화자 넷: C·D 손님(턴 male=true), 음성 cast C man_y·D man_m.
- 음성: 남부 vbee 올림(e5ca3178). 북부 MOSS 는 GB10 ~/tts_work/vi_moss1213/run_gb10.sh — uk 가 중국어 다음에 건다.

## 2026-12-11 밤 — 회화 장면 그림 Grok 멈춤(사용자 「그만작업하고 나중에 로컬로 돌리자」)(다음 세션은 여기부터)
- **심사 빌드 2612112057**(uk, vi a2e898cf) 제출됨. 그림 없는 회화는 서버 원고 hidden 으로 숨김(지우지 않음) — 숨김 풀기 `python3 tools/scene_unhide_vi.py` → `tools/script_publish.py --publish`. 지금 rev 70, 숨김 남부·북부 각 168편 + 옛 묶음 70편(hidden: true).
- **장면 그림 상태**(목록 ~/talkverse/READY/vi_scene_sheets/): _todo.txt 181편 중 _done.txt 47편 그림 다 있음(13편 uk 통과·서버·태그 끝 = _pass_2.txt), 34편 uk 리뷰 대기(3묶음 보냄 — 32편 + 다시 그린 17편 = _redo_done.txt). _redo_2.txt 의 나머지(r1_msg_s8·r1_l2_friend_08·r1_l2_greet_04 실패 등)와 약 109편 미착수. 그림은 vi-art 작업 폴더에만(통과분만 push, 그때 scene/vi/_temp.json 에서 그 편 줄 빼기).
- **멈춘 이유**: Grok 요청 108번 중 빈 답 25번, 1묶음 38편 중 25편 연속성 탈락(벽색·이불·옷 바뀜). 사용자: 나중에 **로컬 모델로** 돌린다. Grok 도구는 그대로 남김: tools/grok_scene_vi.py(편 단위 한 요청 SCENE_CHUNK=99, 남은 통과 컷 참고 첨부, rules() 고정 방·옷), ~/tts_work/vi/scene_par2_1211.sh·scene_redo_1211.sh. 요청문의 「한국인 학습자 역」 문구는 12-21 에 여행자 Alex·Stella 로 고침.
- **uk 리뷰 결과가 오면**: _review_3.tsv PASS → vi-art add·_temp.json 줄 빼기·push → uk R2 → scene_unhide_vi.py → rev↑, vi_scene_unreviewed.tsv·"art_review":"opus-1211" 태그.
- 낱말 그림: 남은 것 hố·đồ lưu niệm(요청문 고침, 안 그림). tiêu biểu 는 그림에서 뺌(글자 카드).
- 스토어 스크린숏 끝: ~/talkverse/READY/store_shots/vi/ (integration_test/store_shots_test.dart).

## 2026-12-10 저녁 — 영어 화면 네 곳·북부 음성 끝(다음 세션은 여기부터)
- 영어 화면 네 곳(uk EN_SCREEN_CHECK): 고침 f40770a → 빌드 260 https://apps.talkverse.uk/qPapz/1320 (PC 백업 함). 확인 테스트 integration_test/en_check_test.dart(남은 한글 0). 어근·접사 화면은 앱에 없음.
- 북부 L2·L3 음성: PC 3090 MOSS 로 남은 23편 + 재녹음 38 = 628조각(871487a), 120편 전부 음성, 받아쓰기 미달 16조각은 가장 나은 판. 북부 원고 원어민·Gemini 검수는 아직.
- 남은 것: 빌드 259 의 다섯 가지 고친 곳 실기기 확인(다음 컷 차례), 남부 vbee r1_l2_shop_07 02_0_f 귀 확인.

## 2026-11-25 저녁 — L0 커리큘럼 구현(다음 세션은 여기부터)
- **L0 커리큘럼 앱 구현**(bd7ab2e, 빌드 172 https://apps.talkverse.uk/qPapz/700 , PC 백업 함 · 단독 iOS 2611251546 · 통합 앱 1.0.0+17 https://apps.talkverse.uk/IfB4M/702 , iOS 2611251551): lib/screens/l0_course_screen.dart — 홈 「L0 자주 쓰는 문장 200」, 하루 20문장 × 10일, 2일차부터 맨 위 누적 복습(필수)·달성률, 플래시카드(아는 문장만 체크 → 「달성률 보기」), 복습 버튼(첫 화면·하루 화면), 칭찬(L0Cheer: 10% 고지마다 + 매일·3일 안·7일 안·그 뒤에도). 사용자 지시 원문은 파일 머리 주석. 달성률 = 복습 묶음 중 체크한 비율(Claude 가 정함). 실기기 미확인.
- **2일차 소개 영상**: 앱은 https://auth.talkverse.uk/art/video/vi/cumulative_review.mp4 가 있으면 2일차 맨 위에 튼다(없으면 숨김). 문법영상 세션(grammar-anim-3c)이 만들고 있음(11-25 저녁 예상, 1920×1088 약 40초) → 경로를 받으면 R2 talkverse-art `video/vi/cumulative_review.mp4` 로 올리고 주소가 200 인지 확인할 것. **/art/video/… 경로가 실제로 내려지는지 아직 확인 못 함**(안 되면 uk 에 물을 것).
- **문장 음성 완료**: vi·vin 각 1,592줄·734파일(l0_em·anh·chi·toi), 실패 0. 북부 남자 목소리(hn_male_thanhlong_talk) 귀 확인 전.
- **그림**: uk 가 다른 문화권 그림 175개를 vi 목록에서 뺌(1,841개) — 157개 새로 그림, 기능어 18개는 안 그림. 문장 그림은 manifest level "PH"·concept phrase_sNNN(ArtService.phraseUrl), L0 100장 발주됨(s07 = 베트남 밥상, s50 = 빈 슈퍼마켓 진열대로 사용자 지시). 오기 전에는 카드에 💬.
- 미확인: 사용자 「300 200 200 200 100」의 뜻(두 번 물음, 답 없음).

## 2026-11-25 오후 — 자주 쓰는 문장·커리큘럼 L0(다음 세션은 여기부터)
- **문장 200개**: Claude 초안 → Gemini(자동 모드, 「심층 분석」은 계정이 무료라 안 됨) 가 다시 쓴 판으로 교체(97eaaee). 원본 assets/data/sentences/vi_l0_sentences.json(나 em·상대 anh). 호칭 4개 × 남부·북부 = 8벌 assets/data/sentences/addr/(tools/build_l0_addr_vi.py — 북부판은 Claude 가 옮긴 79문장 표 NORTH, 북부 원어민 검수 전). 문장을 고치면: build_l0_addr_vi.py → build_ns_diff_vi.py → build_tone_drill_vi.py → tools/tts/phrase_audio.py.
- **문장 음성 = 서버**: tools/tts/phrase_audio.py(vbee 남부 sg_*, 북부 hn_male_thanhlong_talk·hn_female_ngochuyen) → R2 audio/<vi|vin>/l0/<sha>.mp4 + D1 audio_lines 편 id `l0_<호칭>`. 앱은 음성 목록에서 글자로 찾아 재생(DialogueAudio.phrase / speakPhrase). 11-25 14시쯤 1,468개 생성 시작(~/tts_work/vi_phrase/run.log) — **끝났는지·D1 줄 수(3,184) 확인할 것**.
- **토크버스 커리큘럼 L0 시안**(사용자): L0 100문장 = 5일(하루 20). 2일차부터 **맨 위에 누적 복습 필수**. 문구(사용자 원문): 「달성률이 10%가 나와도 괜찮아요... 믿고 5일만 누적복습해보세요 달성률이 50% 이상 올라갈거에요... 한주 더 복습하면 80%가 되요.. 놀랍지 않나요. 하루 10~20분이면 2주만에 200문장을 80%이상 말할 수 있는거에요」. 레이아웃 시안 https://claude.ai/artifact/Pg42bBG7bpEfLTPK5Te29x (2주 10일, 그림은 낱말 그림·도식을 빌림). **앱에는 아직 안 넣음 — 사용자 확인 뒤 구현.** 「300 200 200 200 100」이 무엇인지 미확인(물어봄).
- 문장 그림 200장: uk 에 요청(data/review/art/vi_phrase_art_request_20261125.csv).
- 회화: 레벨 → 도메인 지도(HomeMap repoKeys) → 편(7ef04ba). 종결사·기능어는 언어감각 안에만. 옛 묶음 이름 없앰, 술자리·클럽 문장 묶음은 감춤(SceneCardRepository.hidden).
- 빌드: Zealot 단독 앱 169 https://apps.talkverse.uk/qPapz/697 · 빌드 171(7ef04ba) https://apps.talkverse.uk/qPapz/699 , PC 백업 함. 통합 앱 1.0.0+16(uk) Android https://apps.talkverse.uk/IfB4M/698 · iOS TestFlight 2611251353.
- Gemini 창: 9226 로그인됨(구독 종료 안내, 자동 모드로 사용), 9227 은 쓰다가 다시 로그아웃. tools/gemini_send.py 에 GEMINI_AUTO=1·GEMINI_RAW=1.
- 아직: 12세 12편 Gemini 다시 쓰기(data/review/gem12/) · 12세로 바뀐 회화 줄 음성 · 문장 카드 펍·클럽 80문장 교체 · 북부 MOSS 14줄 · L0 리뷰 아티팩트(https://claude.ai/artifact/UNDvr5weiNGraNr3nCL8gA)는 Gemini 판 반영 전 문장.

## 2026-11-25 낮 — 첫 출시 언어가 베트남어로(통합 앱, 사용자 지시·uk 전달)
- 단어 작업·Gemini·단어 그림은 베트남어만 돌린다(uk 가 다른 언어 레인을 멈춤). 새 그림 161개 중 117개 남음(12:26).
- uk 에 보낸 출시 전 할 일: 통합 앱 마이크 권한·record·talkverse_pitch·개인정보 문구 / api/curriculum/vi 2단계 desc 「데이팅앱 채팅」→「앱·메신저 채팅」 / 남은 그림·cậu·mày / Gemini 구독·9226 재로그인 알림 / 통합 앱에 새 홈 반영.
- 확인: 공개 앞 65편 장면 컷 260컷·남부 음성 모두 있음.
- 사용자 지시로 M4 Gemini 창 9227(~/chrome-gemini2) 끔. Gemini 로 쓸 수 있는 창은 지금 없다(9226 무응답).
- vi 에 남은 출시 전 일: 문장 카드 펍·클럽 80문장 12세 교체(사용자 「나중에」), 바뀐 줄 음성(사용자 「지금 만들지 마」), 12세 12편 Gemini 재작성, 북부 MOSS 14줄, L0 문장(리뷰 중), 실기기 확인(새 홈·성조연습).

## 2026-11-25 사용자 직접 지시 묶음(다음 세션은 여기부터)
- **Grok 비교표**: 레벨별 한 편(R1 남부·북부 cafe_s1, r2-2, flirt-4)을 같은 뼈대로 Grok 이 새로 쓴 것 vs 앱 원고 — https://claude.ai/artifact/3WfUU4DJ6P2CvwQrSSsVuR . 답 원본 data/review/compare_20261125/(앱에는 반영 안 함).
- **UI 일본어앱 구조로**(5d263c3): 홈 = 탭 4개(배우기·복습·탐색·설정 및 프로필)·줄 메뉴·넓은 화면 두 칸(lib/core/pane.dart). 회화 = lib/screens/dialogue_home_screen.dart 레벨 → 주제 → 편. 플러팅 편(연애 주제)·문장 카드 묶음(친구·문화·연애)은 본편 4편마다 하나씩 끼움. 종결사·기능어는 언어감각 화면 맨 위 타일(+탐색 탭). chat_list_screen.dart 는 이제 안 씀(파일만 남음). 실기기 확인은 아직 — 넓은 화면 두 칸은 테스트(1024px)만 통과.
- **절벽 단어 카드**: 그림 크게(일본어 단어장 꼴), 번호는 오른쪽 아래 옅게, 독음 진하게. 추상어는 선·화살표 도식(e423b54, 원고 assets/data/words/abstract_glyphs.json 44낱말, 시안 https://claude.ai/artifact/1jb8hh2ukE1Wn6Bhz8XKQi — 사용자 검토 대기).
- **단어 그림 채우기**: uk 에 요청함(68d7702, data/review/art/) — 일본어 그림 연결 1,242(+em·thầy 고침 2), 중·한 후보 62, 새 그림 285. 매니페스트 반영은 uk 몫. 호칭 그림 문제: em(남동생 그림)·thầy(여자 선생님)·cậu/mày(일본 옷).
- **12세 버전(끝, c8cac30 · 서버 원고 rev 15)**: 채팅 10편(r2 1 3 5 7 8 16 35 37 40 42)·연애 2편(flirt 1 6)을 새 상황으로 Grok 이 다시 씀(유부남·바 호객·변태남·취중·동거·클럽 → 건전한 반전), 주제 이름 「데이팅앱」→「앱 채팅」. 답 원본 data/review/kid12/(r2_16 은 호칭 오류로 한 번 다시 받음, 한국어 뜻의 「형」→「오빠」만 손봄). **Gemini 검수 안 거침. 음성은 안 만듦(바뀐 96줄은 기기 음성).** 문장 카드 펍·클럽 80문장은 사용자가 「나중에」(프롬프트 data/review/kid12/cards_*.prompt.txt). M4 크롬 9228(~/chrome-grok-vi2)·터널은 끔.
- **남부 회화 음성(정정)**: 남부 126편은 이미 11-23 02:02(df1c4ad)부터 vbee 다(서버 manifest 2,016줄 전부 vbee 판 sha, 조각 wav ~/tts_work/vi_vbee 1,780개, 도구 tools/tts/vbee_make.py, 묶음 ~/tts_work/vi/vbee_all.sh). 11-25 에 「남부는 VieNeu」라고 사용자에게 잘못 답했다가 정정함(CLAUDE.md 가 옛 내용이었음 — 고침). 사용자 「지금 만들지마, 나중에 한번에」: 음성은 사용자가 말할 때까지 새로 만들지 않는다. 그때 할 것 = 12세 버전으로 바뀐 채팅·연애 줄(tool/synth_dialogues.py --src r2|flirt), 문장 카드 80문장(바꾼 뒤). 알아 둘 것: vbee 목소리가 남 1(sg_male_minhhoang)·여 1(sg_female_thaotrinh)뿐이라 cafe_s1 남자판처럼 A·B 가 같은 목소리인 편이 있다. vbee 받아쓰기 검사에서 16조각이 0.72 미만(~/tts_work/vi/vbee_qa.log).
- **성조연습(9404cd8, 중국어앱 전달·사용자 지시 11-25)**: 배우기 → 기초 「성조연습」. 조합 36칸(앞 성조별 묶음), 낱말 247개 중 204개(묶음 51) — 단어 DB 2음절 낱말 + 보충 64개(tools/tone_drill_extra_vi.json, Claude 가 고른 흔한 낱말·뜻 — 원어민 검수 안 거침). 문장 = 있는 회화 음성 곡선(남부 51묶음 전부, 북부 39묶음 — 없는 묶음은 낱말까지만). 낱말 판정 = 문서 3절 1번 변형: 본보기 음성 없이 **목표 곡선(대표 모양)** 과 모양 비교(참고 점수), 성조 이름 판정 없음. 남부는 hỏi·ngã 같은 모양. 자료 다시 만들기 `python3 tools/build_tone_drill_vi.py`(회화 대사를 고치면 다시 — 테스트가 옛 문장을 잡는다). 마이크 권한 추가(안드로이드 RECORD_AUDIO, iOS NSMicrophoneUsageDescription) — **통합 앱(uk)에도 권한이 있어야 함, 스토어 개인정보 항목 확인 필요**. 기기에서 녹음·채점은 확인 못 함(합성 소리 테스트만).
- **새 글 쓰는 순서(사용자 11-25)**: Grok 이 쓰고 → Claude 가 고치고 → Gemini 에게 문법 고쳐 새로 써 달라고 해서 그 판을 쓴다(메모리 new-writing-grok-claude-gemini). 12세 버전 12편용 Gemini 프롬프트 = data/review/gem12/*.prompt.txt (답 형식이 grab() 과 같아 받은 뒤 `grok_write_vi.py btake <r2|flirt> <번호> data/review/gem12/<b>_<n>.md`). 사용자 11-25 「제미나이는 현재 베트남어 말고는 못쓰게해」(uk 전달) — Gemini 는 지금 vi 세션만 쓴다. **멈춤: M4 Gemini 창 9227(~/chrome-gemini2)에 「Google AI Pro 구독 기간이 종료되었습니다」가 떠 「심층 분석」이 안 골라짐(BADMODEL). 9226 은 무응답. 사용자 결정 대기(구독 재신청 또는 자동 모드로 진행).** 12편 한국어 뜻의 조사 오류 10곳은 고침(4deefdf, rev 16).
- **L0·자주 쓰는 짧은 문장(사용자 11-25)**: 절벽 낱말 기준 급 대응(Claude 가 잡음, 사용자 확인 전) L0 = 1–89위, L1 = 90–115, L2 = 116–199, L3 = 200–362, L4 = 363–2,000, L5 = 그 밖. **L0 = 회화가 아니라 정말 자주 쓰는 짧은 문장, Claude 가 남부로 직접 씀(Grok 아님).** 비슷한 문장을 빼고 100 + 100 으로 추림(b849187): 첫 100 = L0·L1 낱말만(data/review/l0/L0_100.json), 둘째 100 = L2 이상 낱말(L0_plus_100.json), 분석 l0_analysis_v6.json. 사용자 「손볼 게 없다, 니가 추리고 완성해서 제미나이 리뷰받고 빌드」. 앱 자산 = assets/data/sentences/vi_l0_sentences.json(문장을 고치면 이 파일 → `python3 tools/build_tone_drill_vi.py`·`tools/build_ns_diff_vi.py` 다시). 리뷰 아티팩트 https://claude.ai/artifact/UNDvr5weiNGraNr3nCL8gA (ArtifactData reviews/l0_v1).
  - 쓰는 곳: 성조연습 「자주 쓰는 짧은 문장」(첫 100, 3a66f60) · 키보드 연습 「문장 따라 쓰기」(200, 7c3f025 — lib/screens/keyboard_practice_screen.dart, lib/core/vi_text.dart) · 탐색 「북부 발음과의 차이」(200 중 58문장, 48887a0).
  - **Gemini 검수 대기**: 프롬프트 data/review/l0/gemini/{l0,l0plus}.prompt.txt. M4 Gemini 창 9227(~/chrome-gemini2)을 11-25 오후 다시 띄웠으나 **로그아웃 상태**(9226 도 로그아웃) — 사용자가 M4 에서 로그인해야 함. 창은 로그인하시라고 켜 둠.
  - **아직 안 한 것(사용자 지시)**: 「베트남어는 호칭이 중요하므로 자기 호칭을 미리 정하게 해서 다른 DB로 저장」 — 문장을 호칭 프리셋(tool/expand_address.py 의 peer·to_anh·to_chi·as_anh·as_chi)별 DB 로 따로 만들고 설정에서 자기 호칭을 고르게. 지금 200문장은 자칭 em·상대 anh 한 벌뿐. 한국어 뜻(존댓말·반말)도 프리셋마다 다시 써야 함.
- 테스트: test/widget_test.dart(스플래시)는 이번 변경 전부터 실패.

## 2026-11-24 14:xx Grok 3차 — uk 지시로 멈춤(단어 그림 먼저)
- 반영: 연애 묶음 6편(f3e327f, rev 13) + R2 채팅 r2_1(2afca2b, rev 14). 바뀐 줄 31개 vbee 완료.
- 남은 R2 27편: 4 9 12 13 14 15 16 17 21 22 23 24 25 26 27 28 29 32 33 38 39 40 42 43 45 47 50.
- 사용자 「회화 65편까지만」: 커리큘럼 순서 앞 65편 = 1단계 R1 편(1단계 126편, 2단계 R2 50편). **남은 27편 중 앞 65편에 드는 것 0** → 「vi Grok 차례」가 와도 할 것 없음(출시 뒤로).
- 11-24 20:36 M4 9226(pid 92818, 11-23 00:22 시작, 띄운 사람 미확인, Gemini 공용) /json 무응답. vi 가 쓴 grok 탭이 닫혔는지 미확인. vi 는 끄지 않음 — uk·사용자 결정 대기. vi Grok 반복 작업 0.
- **Grok 규칙(사용자, 11-24 uk 전달)**: 단어·문법·짐프리는 상시, 언어 세션은 동시에 2개 언어까지. 쓰기 전 uk 에 먼저 묻기(지금 1자리 pl). 9226 창은 다른 세션 기록상 uk 관리(띄운 직접 증거는 없음) — vi 가 끄지 않음.
- 11-24 run_all.py 3회째 재생성본 미채점 버그 고침(f28fa8b). 북부 t3 9조각 재채점 끝: 합격으로 바뀐 것 r1_market_s1 07_m 1조각(올림), 아직 불합격 7조각(= 9줄: market_s1 2m·2f·7f, moto_s4 1m·1f, office_s1 2c, rooftop_s2 2c) → 목록에서 빠져 기기 음성. 백업 ~/tts_work/vin/backup_rescore_20261124. retake 파일은 그대로 둠. 한글 섞인 대사·조각 0. 14줄은 uk 「vi 지금 시작」 뒤(PC retake 에 옛 판 없음).
- **회화 그림(사용자 11-25, uk 전달)**: 공개 65편(커리큘럼 앞 65편) 것만. 65편 밖 회화 장면 그림은 단어 그림이 끝날 때까지 멈춤. vi 는 그리던 것 없음.
- 북부 MOSS 14줄(school_s2·s3)은 3090 id 다음 대기(11-24 uk 변경, id 가 「GPU 끝」을 직접 보냄).

## 2026-11-22 Grok 재작성·음성 마무리(다음 세션은 여기부터)
- Grok 재작성 완료(11-19, 사용자 「응 그대로 해」): 북부 R1 30편 남녀판 9f223b5 · 옛 묶음 70편(R1 10·연애 10·R2 50) 9292d62 · 언어감각 10급 100줄 6fdbaef. 도구 tools/grok_write_vi.py(btake), tools/grok_sense_vi.py, tools/r2_json_vi.py.
- 북부 MOSS 음성 30/30편(413조각) 11-20 03:58~05:12, 목록 7e6f0b5. 옛 결과는 ~/tts_work/vin/*_old_20261119 · PC D:\tts_test\job\out\vin_old_20261119 (지워도 됨).
- 남부 옛 묶음·언어감각 slug mp3 708문장 vbee 합성(사용자 결정 11-22 「vbee 로 진행해」) 5f51b1e — 남 271·여 437, 언어감각은 화면이 여성 목소리라 여성만. 연애 4편 thật→thiệt(사용자 「그 정도는 니가 해」), 서버 원고 rev 5.
- 크롬 규칙(11-22): 작업 때만 켜고 끝나면 직접 끔, 세션당 하나, 켜기 전 부하·스왑 확인(메모리 chrome-usage-rule). 9226 은 꺼져 있음 — 페르시아어(fa-0d) → 카자흐어(kk-0b) 순서로 Gemini 검수에 빌려 줌.
- 남은 일: 없음(이번 범위). 그림·알파벳 청취·결제 스토어 등록·통합 앱 데이터 유지 확인은 아래 옛 목록 그대로.

## 2026-11-10 정리 후 종료(사용자 지시 "m6 꽉찼네 … 캐쉬등 필요없는 파일 삭제하고 세션 닫아줘", 허브 전달)
- 지운 것(다시 만들 수 있음): .dart_tool 1.6GB, ios/Pods, tmp_*.png 10개, __pycache__ — 약 1.65GB. 다음 빌드 전 `flutter pub get`·`pod install` 필요.
- 지울 후보(안 지움, 프로젝트 밖): ~/tts_work/vi 8.4MB·~/tts_work/vin 4.4MB(카페 s3·s4 원본 wav, 이미 R2·D1 에 올라감).
- 자산 DB 점검(uk 지시 11-10): 새로 올릴 것 없음 — 음성 cafe_s3·s4 남·북 D1 audio_lines 각 32줄, 장면 컷 D1 60편 240컷, vi-art 미푸시 없음. 회화 본문·단어표는 앱 에셋이 정본(D1 표 없음).
- uk 전달: Grok 주간 한도 11-16 초기화, 음성 새벽 원칙은 사용자가 폐기(11-10). 북부 전편 음성은 대사 확정 뒤 uk 에 "준비됨".
- **11-10 13:50 사용자: Grok 한도 풀림, "그림은 하지말고 집필만", "북부까지 완료하는것으로"** — 범위 = 남부 남은 편 + 두 판 같은 기존 편 재작성 + 북부판 대사. 그림·음성 제외. M4 크롬 9226(chrome-grok-vi) 13:48 다시 켬. **북부 = Claude 초안 → Gemini 에게 "AI 지문 안 남게 다시 작성" → Gemini 답을 정본으로(사용자 지시 11-10).**
- **11-10 18:40 현황**: 옛 Grok 계정(8d79a6f8 방) 없어짐 → 지금 계정 방 d73988ce 에서 `tools/grok_rewrite_chat_vi.sh`(채팅 첫 메시지에 규칙, 8편마다 새 채팅). 남은 5편 Grok 반영·확정·커밋 9aa72df(Gemini 대기). 두 벌 없는 남부 104편 Grok 대기열 실행 중(목록 = f_written 없는 편). Gemini Pro 한도 20:45 초기화 → 그 뒤 Gemini 검수(5편 + 대기열), 이어서 북부(Claude 초안 → Gemini 재작성).
- 다음 할 일: Grok 풀리면 남은 5편(durian_s1 interview_s1 tailor_s2 alley_s1 midautumn_s1) → 두 판 같은 기존 편 재작성(약 74편) → 북부 → 음성 → 그림.

## 2026-11-10 00:25 대기 중(사용자 지시 "uk 외 모든 세션 작업 마무리하고 끄고 탭 닫고 대기", uk 전달)
- Grok 대기열 16편 중 11편 확정·커밋(pharmacy·photo·tutor·flower·office_s8·library·birthday·lixi·river·blackout·postoffice). 남은 5편: durian_s1 interview_s1 tailor_s2 alley_s1 midautumn_s1 — 재개는 scratchpad grokq.sh 와 같은 방식(tools/grok_rewrite_vi.sh <id>, 이제 답 3분 상한·grok_stop.py).
- Grok 화면 변경(보내기 단추·완료 판정) 수정 8cc7e81, 3분 상한 e03e9eb. Gemini 9226 한도 00:45 재설정(hu-a3 와 공용, Gemini 탭 열려 있으면 기다리기).
- 남부 R1 126편 중 남녀 두 벌 확정 17편.

# 현재 상태 2026-11-09 11:50 (세션 종료 전 정리 — 다음 세션은 여기부터)
## 남은 일(순서대로)
0. **일상 우선(사용자 지시 11-09)**: 반전·러브·플러팅은 줄이지 않고(정정) 일상 장면 안에서 터지게, 비현실적 설정만 금지. Grok 방 지시 사항 4번 11-09 정정판 저장. 기존 편 점검 data/review/everyday_audit_20261109.md — A 표 21편은 반전을 줄여 다시(남녀 두 벌 재작성과 함께).
1. **대사(최우선)**: 11-09 13:30 재개 → 4편 확정(beach_s2·balut_s1·office_s7·grab_s1, 남녀 두 벌·감정, Gemini 반영, 커밋 3278322~819e99e) 뒤 다시 Grok 주간 한도(화면 표시 11월 10일 초기화). **남은 18편은 bus_s3 부터.** 확정 = data/review/final/<id>.txt 명세 → `python3 tools/finalize_vi.py <명세>`(독음 없는 낱말은 read 줄로) → Gemini(프롬프트가 두 벌 포함) → 반영 → 파이프라인. Grok·Gemini 프롬프트도 두 벌·감정용으로 고침. M4 크롬 9226 은 11-09 13:55 다시 띄움(open -na), 켜 둔 상태. **11-09 uk 공지: 사용자가 M4 uk 크롬(9231)에 Grok 다시 로그인(옛 계정, 「베트남어 회화 검수」 방 그대로) — 9226 을 쓰기 전에 `/usr/bin/python3 ~/talkverse-uk/tools/grok_cookie_sync.py 9231 9226`.** 한도가 풀렸는지는 한 편으로 먼저 확인. **Grok 요청 방식(11-09 오후)**: 옛 계정 방 = project/8d79a6f8(tools/grok_rewrite_vi.sh 기본값, GROK_ROOM 으로 변경). 두 벌을 한 답에 담으면 잘려서 판마다 새 채팅 2개(prompt_m·prompt_f). 사용자 지시 "프롬프터 최소화" → 규칙은 방 「지시 사항」(원문 tools/prompts/grok_project_instructions_vi.md, 11-09 저장)에 한 번, 채팅은 편 정보 1KB 만. pagoda_s1 여자판은 손녀→손자(cháu trai)로 확정 때 고칠 것. 원래 대기열 22편(beach_s2·balut_s1·office_s7·grab_s1·bus_s3·pagoda_s1·midautumn_s1·pharmacy_s1·photo_s1·tutor_s1·flower_s1·office_s8·library_s1·birthday_s1·lixi_s1·river_s1·blackout_s1·postoffice_s1·durian_s1·interview_s1·tailor_s2·alley_s1)을 **남녀 두 벌(tl·tl_f) + 턴 emotion/segs + 어조사 emoji** 로 Grok → Gemini → 확정. 그다음 두 판 대사가 같은 기존 편 재작성(약 74편, 22편과 겹침 제외). 흐름·세트 추가는 아래 옛 메모, 규칙은 메모리 male-female-two-scripts·dialogue-emotion-column·grok-rewrite-mandatory.
   - 확정 뒤 도구 순서: make_female_vi.py → add_lemmas_vi.py → add_emoji_vi.py → tools/tts/make_plan.py(감정 계획 자동) → 커밋.
2. **음성**: 남부 = VieNeu(`~/.venvs/vieneu/bin/python tools/tts/vieneu_make.py --lang vi <wav> <편>` → `tools/tts/pack.py --lang vi <wav> <편> --upload`, PC 불필요). 북부 = MOSS(`tools/tts/run_all.py --lang vin ~/tts_work/vin`, PC 순서는 uk 에게). 시험 r1_cafe_s3·s4 만 올라가 있음. 사용자 청취 결과: 북부 통과, 남부 MOSS 실패 → VieNeu 로 교체(사용자가 판단 맡김), VieNeu 남부 청취 결과는 아직 없음. **전편 음성은 대사 확정 뒤, uk 신호 뒤.** 감정 계획 104편 data/tts/plan(손으로 씀), 검사 tools/tts/check_plan.py. 검사 venv `~/.venvs/whisper`.
   - vbee: 키 Doppler keys/prd VBEE_TOKEN·VBEE_APP_ID, 도구 tools/tts/vbee_make.py(비교용). **토큰이 대화 기록에 노출됨 → 사용자에게 재발급 권함(아직 확인 안 됨).**
3. **알파벳·발음 메뉴**(빌드 132): 소리 108개 VieNeu(tools/tts/alpha_audio.py). 단음절이라 받아쓰기 검사 불가 → 사용자 청취 대기. 조음 그림은 임시(출처 표기 없음, 출시 전 Grok 그림으로 교체).
4. **결제·스토어**(빌드 133): 가격표 ~/talkverse/PRICING.md, 상품 6개 — **사용자가 App Store Connect·Play 에 등록해야 함.** 스토어 문안 docs/store/listing.md·review_notes.md. 출시 대상 아님(준비 중 화면 목록 listing.md 끝).
5. **통합 앱 연결**(dc4212b, 빌드 134 / iOS 2611091140): lib/embed.dart·core/embed_env.dart, 저장 이름 vi_ 이전. **폰 업데이트 뒤 방언·읽은 편·외운 단어가 유지되는지 미확인.** 통합 앱 빌드 2 https://apps.talkverse.uk/IfB4M/411 (uk 담당, 직접 고치지 말 것).
6. 그 밖: 북부판 대사, 그림(대사 확정 뒤 한 번에), 남부 다 끝나면 PushNotification + mn-14 에 ~/talkverse/GEMINI_REVIEW_GUIDE.md.
## 주의
- M6 디스크 99%(11-09) — 첫 iOS 업로드가 공간 부족으로 실패. Xcode DerivedData 16GB 는 공용, 지우지 않음.
- test/widget_test.dart 스플래시 시험은 원래부터 실패(5e46299 전부터).
- Grok·Gemini 크롬 프로필 ~/chrome-grok-vi(M4 9226 포트) — 일이 끝나면 탭 닫고 끌 것.

# 메모 2026-11-07 빌드 129 / iOS 2611071650(뜻 합침 6bf0f01, 단어장 재합침 = tools/freq/merge_words_vi.py): 메뉴·단어 개편(90d0614) + 레마 탭·독음 기본 꺼짐(47aec99). 자료 재생성 = tools/freq/build_word_freq_vi.py <corpus/analysis_vi/vi_app_tiers.csv> <매니페스트 JSON>. 회화 추가 시 재생성.

# 메모 2026-11-07 빌드 규칙: 앱을 고치면 Zealot + TestFlight(tools/ios_release.sh) 한 번에. uk·일본어앱 세션이 사용자 지시를 전달.

# 메모 2026-11-07 13:55
- 사용자 "그록 복귀 작업시작" → 11-07 시험에서 3편(school_s5·chat_s18·airport_s2)을 받은 뒤 다시 주간 한도(화면 표시 11월 10일 초기화). 이 3편은 확정·Gemini(rv13). 나머지 대기열은 beach_s2 부터 그대로. 한도 상향 버튼은 사용자 결정 없이 누르지 않는다.

# 메모 2026-11-06 일본어 세션 전달: 회화 음성(mp4)

- 구조 문서 M6 `~/talkverse/ja/docs/DIALOGUE_AUDIO.md`. 지금은 구조만 봐 둔다. **시작 시점은 uk 세션 안내를 따른다**(순서 ja → ko → zh → th → vi 남부 → vi 북부 → id).
- uk 전달: 3090 대기열 규칙(`D:\gpu_queue`) 폐지. 음성 작업 때 hold·release 를 쓰지 말고, 문서에 언급이 남아 있어도 무시. 시작은 앞 언어가 끝난 뒤 uk 가 알린다.
- 남부·북부를 lang 값으로 어떻게 나눌지는 uk 세션과 정해야 한다.

# HANDOFF 갱신 2026-11-06 22:10

- **Grok 주간 한도(11-06 20:15 도달, 11-10 초기화). 사용자 지시: Grok 은 건너뛰지 않는다("안그러면 니 지문이 남아").** 한도 동안 새 초안은 쌓아 두기만 하고 Gemini 로 보내지 않는다. Gemini 에는 Grok 을 거친 일(여자판 등)만 보낸다.
- 11-10 재개 대기열: 18묶음 4편(beach_s2·balut_s1·office_s7·grab_s1), 19묶음 6편(bus_s3·pagoda_s1·midautumn_s1·pharmacy_s1·photo_s1·tutor_s1). 모두 rd 가 `·` 자리표시, Grok → fin → Gemini 순서.
- 20·21묶음 12편 초안 추가(대기열): flower_s1·office_s8·library_s1·birthday_s1·lixi_s1·river_s1 / blackout_s1·postoffice_s1·durian_s1·interview_s1·tailor_s2·alley_s1. 확정 때 LOVE: flower_s1·library_s1·river_s1·tailor_s2, AS_CHI: office_s8·lixi_s1·blackout_s1·interview_s1, FRIEND_ONG: birthday_s1·durian_s1. photo_s1·birthday_s1·durian_s1 의 A 호칭 bà 는 여자판도 확인. postoffice_s1 은 그대로.
- 확정 때 할 일: bus_s3·tutor_s1 은 LOVE, pharmacy_s1·midautumn_s1 은 AS_CHI, photo_s1 은 FRIEND_ONG 세트에 추가. tutor_s1 여자판 cô giáo→thầy, pagoda_s1 여자판 cháu gái→cháu trai.
- 여자판 Gemini 2차 15편 반영 완료. 남기로 한 지적: cinema_s1·bookstore_s1 직원의 작업 멘트(반전), moto_s8 đỏ mặt(7번 헬멧 농담의 복선), chat_s17 vầng trăng, 남자 직원 Dạ 없음. 연애 여자판 ko 규칙: A 존대·오빠, 친밀한 B 는 반말(점원·초면은 존대).

# HANDOFF 갱신 2026-11-06 19:40

- 사용자 지시: 남부 약 250편 + Gemini 검수를 다 끝낸 뒤 **그림**, 그리고 **몽골어 세션(mn-14)에 `~/talkverse/GEMINI_REVIEW_GUIDE.md` 전달**, 끝나면 푸시 알림. 몽골어 쪽은 사용자가 직접 회화 시작을 지시해야 한다.
- 남부 파일 96편(앱 목록 30편, 나머지는 index.json 미등록, draft:true). 북부 30편 재검수 반영 완료. 빌드 126 이후 대사 수정은 다음 빌드에.
- 묶음 흐름: `$S/bN/draft.py`(초안) → Grok(`run.sh`, 간격 45초로 시험 중) → `fin.py`(확정) → Gemini(`rvN`, -j 1 --gap 60) → 지적 반영(실제 오류만).
- 여자판: LOVE·AS_CHI·FRIEND_ONG 세트에 새 편 추가. 남자 B 가 되는 줄의 Dạ 는 overrides 에서 뺀다. 여자 학습자 A 줄은 Dạ 를 넣는다.
- 새 연애 편 여자판 Gemini 검수는 5편만 했다(chat_s1·s4, cafe_s5, park_s4, hotel_s1). 이후 연애 편은 여자판 검수 대기.
- 없는 레마 약 500개(data/review/write/missing_lemmas.csv) — uk 세션에 보낼 것.
- PC D: 는 11-06 16:39 복구(Hitachi 2TB). 빌드 126 백업 완료.

## 2026-11-06 11:30 — 1~4묶음 Pro 재검수 반영 끝, Gemini 는 Google 로봇 확인에 막힘
- 남·북 60편 + 여자판 12건 모두 3.1 Pro 검수 받음. 반영 뒤 재검수(반영본 확인)는 아직 안 함.
- **막힘: Google "비정상 트래픽" 확인 페이지**(gemini.google.com → google.com/sorry, M4 회선). 3창 동시 시험 뒤 확인. 우회하지 말 것 — 사용자가 M4 Chrome 에서 직접 풀거나, 공식 API 키(Doppler 에 없음)를 쓸지 사용자 결정.
- `tools/gemini_send.py` 전용 창 방식, `tools/gemini_batch.py -j N` 병렬(건당 약 1분). 다시 쓰면 -j 1~2 로 낮춰 시작.
- 사용자 지시(11-06): 대사·검수 전부 끝낸 뒤 그림. home_s3 8번(장미 → 제가 저한테), moto_s4 북부(동쑤언 시장), office_s1 B = 회사 직원으로 바뀜 → 그림 단계에서 해당 컷 확인.
- 안 따른 지적: 남부 con chào cả nhà ạ, anh chủ, moto_s2 dạ 연발·được được(농담의 축), cafe_s4 mái hiên, park_s1 호칭 전환, moto_s1 "머리 크네"(농담), office_s2 dễ thương.
- PC D: 드라이브 안 보임(11-05 22:34 재부팅 뒤 디스크 C: 만) → APK PC 백업 밀림.

## 2026-11-06 07:00 — Gemini 3.1 Pro 재검수·여자판 완료(715d6c2)
- **Gemini 모델 주의**: 기본이 Flash-Lite 라 5묶음·여자판 첫 검수는 Lite 로 돌았다. 화면 왼쪽 아래 선택기에서 3.1 Pro 로 바꿈(새 채팅에도 유지). 1~4묶음은 모델 기록 없음 → Pro 로 재검수 중. `tools/gemini_send.py` 는 이제 Lite 면 BADMODEL, ①~⑤ 없으면 REFUSED(저장 안 함), 저장 첫 줄에 모델 표시. Pro 도 가끔 답을 안 만든다(TIMEOUT) → 5분 뒤 다시 보낸다.
- 재검수 진행: `scratchpad/grok/gem_pro3.sh`(첫 줄이 Pro 인 파일은 건너뜀, 다시 돌려도 안전) 48건. 끝나면 지적 판단 → 반영 → make_female_vi → add_lemmas_vi → 커밋 → 빌드.
- 반영 안 한 지적(판단): 남부 `con chào cả nhà ạ`·점원 문장 끝 ạ(서비스·어른 인사는 남부에서도 씀), anh chủ, cafe_s1 여자 자칭 chị(B 가 먼저 chị 로 불러 상호적), cafe_s4 mái hiên, park_s1 bạn→anh/em 전환(설렘 지점). moto_s2 자칭 chị 는 뺌.
- 핵심 표현(`expressions`, 편 끝 카드): 북부판 남부 낱말을 북부형으로, 대사에 없는 낱말 삭제(34편). 대사를 고치면 함께 확인할 것. 북부 `note` 는 아직 남부 설명.
- 여자판: 대사 60파일·연애편 _f 컷 16장 재생성 게시 완료. 남자 주인공 시트 hero_m_vi_01 확정.
- M4 Chrome(~/chrome-grok-vi) 재검수 끝나면 탭 닫고 끌 것.

## 2026-11-04 03:30 — 일본어앱 전달 8가지 적용(a7b850b)
- 적용: ① 오늘의 컷 = 그림 아래 띠, 리더 컷 말풍선 없음 ③ 레마 칩(`tools/add_lemmas_vi.py`, venv `~/.venvs/vi`=python3.12+underthesea — 회화 고치면 다시 돌릴 것, 없는 레마 297개 `data/review/write/missing_lemmas.csv` → uk 세션에 보냄) ④ `ContentSync`·`SyncScreen`(시작 때 그림 기기 내려받기) ⑥ `{name}` 치환(이전엔 화면·음성에 「{name}」 그대로였음!)·이름·성별 창·「나」 탭 줄 ⑦ 여자면 `<편id>_f` 컷 먼저, `grok_scene_vi.py --female`.
- 해당 없음: ② 카드 앞면 한국어(이미 됨) ⑤ DB 번호(DB 없음) ⑧ 조연 시트(cast_vi_01 있음).
- 여자 학습자 시트 사용자 확정(04:00) → 여자판 컷 30편 120장 완료·uk 게시 확인(매니페스트 240장 = 기본 120 + _f 120). 노래방 편 컷에 A·B 글자 → 다시 그림. 장면 컷 게시는 이제 uk 세션이 따로 함(직접 돌릴 필요 없음). 빌드 120·121 Zealot, iOS 2611040317.
- 미결: 여자 학습자일 때 호칭(anh→em/chị)·연애 편(B=여자 주인공) 처리는 아직 — CLAUDE.md §6 성별판 규칙대로 별도 작업 필요.
- Gemini 는 여전히 로그아웃(쿠키 복사로는 Google 로그인이 안 넘어옴 — 사용자가 M4 vi Chrome 에서 직접 로그인해야 함). 감지기 b417vynhp.

## 2026-11-04 00:40 — 4묶음 Grok 반영(25a9005)·5묶음 Grok 반영(63ee25e)·북부판(10ac121) 완료, 남·북 30편
- **막힘: Gemini 로그아웃** — Chrome 재시작 때 vi 프로필 쿠키가 날아가 사용자가 해 둔 Gemini 로그인이 풀림(Google 계정 선택 화면에 "로그아웃됨"). 00:20 PushNotification 으로 M4 화면 로그인 요청함. 로그인되면 `gem_batch.sh south r1_moto_s5 r1_market_s4 r1_cafe_s4 r1_home_s5 r1_rooftop_s4 r1_school_s3` → 반영 → 같은 6편 `north` → 반영 → 커밋.
- 5묶음 장면 컷 24장 완료(vi-art 1db4d9aa). **uk 게시는 자동이 아니다** — uk 세션의 감시기가 돌 때만 자동. 직접 올리려면 M4 에서 `ssh macmini4 'source ~/.zprofile; export PATH=/opt/homebrew/bin:$PATH; cd ~/talkverse-uk && python3 tools/grok_art.py scene vi'`(npx 가 ssh PATH 에 없어 PATH 필요, 새 파일만 올림, 끝에 「장면 컷 올림 N장」). 매니페스트 `GET https://auth.talkverse.uk/art/vi/scene/manifest?episode=<id>` 로 확인(새 회화 30편 × 4 = 120장 게시됨 00:57).
- **빌드 119 완료 01:20** — CI 19 는 1차 시도가 Build APK 단계에서 55분 멈춰 취소·재실행(2차 10분). Zealot https://apps.talkverse.uk/qPapz/241 · PC `D:\OneDrive\app project\vietnamese_universe\vietnamese_universe-latest.apk` · iOS 2611040031(00:34 업로드). apksigner 는 PATH 에 없음 → `~/Library/Android/sdk/build-tools/36.0.0/apksigner`.
- 5묶음 북부판은 Grok 반영 남부에서 옮김. r1_school_s3 북부판은 화자를 북부 사람으로 바꿔 "Bọn mình nói chúng mình" 으로 뒤집음(남부판과 2~5번 내용이 거울상).

## 2026-11-03 23:50 — M4 Chrome 멈춤 사고 → 4묶음 Grok 재작성 재시작, 5묶음 초안 커밋(4492139)
- 사용자 23:45 "버전올렸아 참고해" → **Grok 요금제 상향으로 이해**(pubspec·원격 커밋엔 변화 없음). 이제 주간 한도·이미지 한도 걱정 없이 재작성·장면 컷 진행. 다른 뜻이면 사용자가 바로잡을 것.
- 사고: 19:48 moto_s4 뒤 M4 9226 Chrome 이 멈춤(포트 LISTEN, /json 무응답) → grok_send 가 4시간 대기. 복구 순서 = M4 `pkill -f chrome-grok-vi` → `cp ~/chrome-grok/Default/Cookies ~/chrome-grok-vi/Default/` → **반드시 `open -na "Google Chrome" --args …`** 로 띄움(ssh 에서 실행 파일을 nohup 으로 직접 띄우면 키체인 접근이 안 돼 쿠키 173개가 전부 버려지고 로그아웃 상태 — 두 번 겪음). `~/talkverse/GROK_M4_LOGIN.md` 에 적음.
- 버그 수정: `tools/grok_rewrite_vi.sh` 가 답을 0번 `.response-content-markdown`(= 내 프롬프트)으로 받고 있었음 → `-1`. 19:48 의 `r1_moto_s4_grok_rewrite2.md` 는 프롬프트 사본이었음(다시 받는 중). 단계별 `perl alarm` 상한 추가.
- 진행 중(백그라운드): moto_s4·rooftop_s3·park_s3·school_s2·office_s2 재작성 → 검토·반영(남·북 동시, 3~12음절·rd 토큰 수) → 커밋 → 5묶음(moto_s5·market_s4·cafe_s4·home_s5·rooftop_s4·school_s3) 같은 흐름 → Gemini 남부 → 북부판 → Gemini 북부 → 장면 컷(UXUI 방 ea655da2) → 아트 푸시 → 빌드.
- Grok 계정은 중국어·태국어·일본어 세션도 같이 씀(채팅 목록에 섞여 보임) — 방(project) 단위로만 구분, 한 번에 한 건.

## 2026-11-03 오후 — Grok 주간 한도 도달(11월 9일 초기화)
- 장면 컷 못 그린 편: r1_moto_s3·home_s3·market_s3·rooftop_s2·park_s2·cafe_s3(3묶음 전부). 2묶음 r1_market_s2 cut4 는 간판 글씨가 있어 다시 그려야 함(지금 것은 유지).
- 다시 그리기: `GROK_CDP_PORT=9226 /usr/bin/python3 tools/grok_scene_vi.py <편id…> --tab project/0dcdbcb5`(UXUI 탭이 열려 있어야 함 — 재작성 단계가 그 탭을 다른 방으로 옮기지 않게 조심).
- 그때까지는 초안 → Gemini 남부 → 북부판 → Gemini 북부 로 진행(Grok 재작성 생략, review 에 표시). 한도가 풀리면 생략한 편만 Grok 재작성 한 번.
- 빌드 116(예정)·iOS: 3묶음 포함, 컷 없는 편은 단어 그림·장면 카드로 대신 보임.

## 2026-11-03 09:40 — 회화 1묶음(6편) 남부·북부 완료, 빌드 114 / iOS 2611030939
- 6편: 카페(chaos)·시장(reveal)·그랩(chaos)·밤거리(reveal)·공원(emotion)·홈스테이(chaos) — 학습자 = 여행객, chaos 50%.
- 흐름(한 편): 초안 → Grok v2 재작성(project/8d79a6f8) → 좋은 줄 반영 + 카오스 보강 → 남부 Gemini → 북부판 작성 → 북부 Gemini → 장면 컷(남·북 공용) → 빌드.
- Gemini: `tools/gemini_send.py <프롬프트> <저장> --new`(M4 Chrome 9226, 답이 안 그려지면 1분마다 새로 고침). 프롬프트 `python3 tools/vi_dialogue.py gemini <편.json>`(variant 로 남/북 자동).
- 남은 정리: 북부판 note 가 남부 설명 그대로(화면엔 안 보임). 카페 점원이 그림에서 여자로 나옴(조연 시트는 남자).

## 2026-11-03 새벽 — 회화 작성 시작(남부 R1 시범 2편)
- 편: `assets/data/dialogues/south/R1/{friends,life}/r1_cafe_s1.json`·`r1_market_s1.json`(새 스키마: turns[{num,speaker,tl,rd,ko,note,tags,twist}], draft:true). 도구 `tools/vi_dialogue.py check|prompt|gemini`.
- Grok 재작성 방 「베트남어 회화 검수」 = project/8d79a6f8(M4 Chrome 9226, `ssh -fN -L 9226:127.0.0.1:9226 macmini4`). 프롬프트 `tools/prompts/rewrite_grok_vi.md`. 기록 `data/review/dialogues/`.
- 장면 컷: `tools/grok_scene_vi.py <편id>`(UXUI 방 project/0dcdbcb5, 첨부 M4 /tmp/grok_att/char_vi_03_sheet.jpg·cast_vi_01_sheet.jpg) → `~/talkverse/vi-art/talkverse_art/scene/vi/<편id>/cutN.jpg` → 푸시하면 uk 가 자동 게시, `GET /art/vi/scene/manifest?episode=<편id>`.
- **Gemini 검수 막힘**: M4 vi 프로필에서 Gemini 로그인 안 됨(손님 Flash-Lite) — 사용자 로그인 또는 공용 9222 사용 허락 대기. 프롬프트 `tools/prompts/review_gemini_vi.md`.
- 앱 연결 아직: 새 편(문자열 id)을 읽는 저장소·리더 연결, SceneCut 이 `dialogue.id`(옛 정수) 대신 편 id 문자열을 쓰게 바꿔야 함.

## 2026-11-02 23:35 — 홈 지도(시안 03) 적용, 빌드 110 / iOS 2611022334
- 사용자 "길거리 지도형 좋다" → 홈 「우리 동네」: `lib/widgets/home_map.dart` + `assets/images/home_map.jpg`(Grok) + `assets/data/map_places.json`(장소 8곳 = 주제 8개, 기존 편 70개 분류, 핀 x·y).
- 시안 비교: `data/review/uxui/sian_compare.jpg`(01 리더·02 메신저·03 지도·04 카드). 적용 = 01(편 화면)·03(홈). 02·04 는 보관.
- 편 완주 기록 `AppPrefs.doneEpisodes` → 핀 배지.

## 2026-11-02 밤 — 폰트·그림 DB·캐릭터
- 앱 폰트 = **Be Vietnam Pro** 하나(사용자 "좋은거 하나로"; Grok 추천 1위). Raleway 삭제(성조 글자 없던 문제 해결). 커밋 704039f.
- 그림 DB 단어표 푸시함: talkversehanja `talkverse_art/words/vi.csv`(362단어, picturable 열) + `vi_food.csv`(50개). 음식·인물·장소는 uk 세션이 베트남에 맞게 새로 그리고, 개념 겹치는 건 일본 그림 공유. 그림이 들어오면 `/art/vi/manifest` 로 받아 앱에 연결(아직 로더 없음).
- 고정 캐릭터 = 태국어앱 캐릭터 공용(여자 피부만 밝게): `data/review/uxui/char_vi_01_sheet.jpg` + `CHARACTERS.md`. 1차 시트는 비율이 태국판과 조금 다름 — 사용자 확정 대기.
- Grok 시안 02(메신저형) 받아 둠 — 적용 범위 미정(추천: 챗 대화만 02, 나머지 01).
- 태국어앱 폰트 선택(Sarabun/Kanit/Bai Jamjuree)은 태국어앱 세션에 전달함.

## UX/UI — Grok 시안 01 적용됨 (2026-11-02, 사용자 "적용해")
- 시안: `data/review/uxui/sian_01.md|jpg`, 톤 기준 그림 `sian_01_clay.jpg`(Grok, 우리 점토 단어 그림 3장 첨부해 받음). 적용 전 태그 `pre-grok-uxui`.
- 코드: `lib/widgets/episode_play_pane.dart`(리더) · `tone_text.dart`(성조 팝업) · `today_cut.dart`(홈 오늘의 컷) · `lib/screens/episode_screen.dart`. 옛 `chat_screen.dart` 는 이제 안 쓰임(남겨 둠).
- **Grok·Gemini 는 이제 M4 Chrome 에서**(한자 세션 전달, 사용자 지시 2026-11-03): M4 `~/chrome-grok` 로그인됨 → 방법 `~/talkverse/GROK_M4_LOGIN.md`(M4 안에서 Cookies 만 자기 프로필로 복사 → M4 자기 포트로 띄움 → M6 에서 ssh -L 터널, 첨부는 M4 /tmp 로 scp; 쿠키를 M6 로 복사하면 안 풀림, 연 탭은 닫기). 각 세션이 따로 직접 함(한자 세션에 맡기는 건 취소됨). M6 의 9226 Chrome 은 지금까지 쓴 임시 방편.
- **Grok 요청문 작성법(중국어앱 정리, 사용자 지시 2026-11-03)**: `~/talkverse/GROK_PROMPT_GUIDE.md`. 요점 — 전문가 모델·**편마다 새 대화방**(한 방에 여러 편이면 답 순서 꼬임)·답은 30초 뒤 다시 받기 / 재작성은 '모든 줄 새로, 유지 금지'·카오스·심쿵 맨 위 / 받은 재작성은 리뷰(깎임·부호 삭제·직원 반말·좋은 줄 삭제) / 컷은 시트 첨부·조연 외모 고정·글자 없는 간판, 전문가 모델은 한 메시지 1~2장일 수 있음. 새 계정 방: UXUI = project/ea655da2, 회화 = project/d73988ce.
- **M4 Grok·Gemini 운영(사용자 지시 2026-11-03, uk 전달)**: 첨부는 M4 `/tmp/grok_att/vi/`. M4 Chrome 은 사용자 지시가 있을 때만 켜고, 한 번에 한 작업, 연 탭은 끝나면 닫고(`/json/close/<id>`), 작업이 끝나면 `~/chrome-grok-vi` Chrome 도 끈다. 반전: 카오스 30%+ · 심쿵 많이 · twist_type 필수 · 새 편은 왕초보·초급 위주.
- Grok 요청 규칙(일본어앱 전달, 사용자 확인 2026-11-02): **그림은 한 메시지에 최대 4장**(편 하나의 장면 컷 4장을 한 요청에, 캐릭터 시트+장면 함께 가능). 글 시안은 1개씩.
- Grok: 전용 Chrome 포트 9226 / 프로필 `~/chrome-grok-vi`, 방 「talkverse UXUI vi」 = project/0dcdbcb5. `tools/grok_send.py`·`grok_fetch.py`·`grok_wait.py`. 「베트남어 회화 검수」 방은 만들기 실패 — 회화 작성 풀리면 다시.
- 검증: `python3 tools/pane_shots.py <UDID> <폴더> integration_test/episode_pane_test.dart` (아이패드 13 UDID 6E0FE39A-…).
- 남은 것: 장면 컷(편마다 A·B 쌍당 1컷, 회화 확정 뒤 Grok) → `SceneCut.artUrl` · 호칭 설정(「나」 탭 프로필) · 성과 표시(커버율 등) · 단어 그림 연결(그림 DB).

## 회화 — 방언 분리·검수 (사용자 결정 2026-11-02)
- 화면 위 「남부 | 북부」 버튼으로 언제든 전환(커밋 bbbfa57). 그림·단어 DB 공용(방언별로 다른 단어는 두 형태 다 적음), **회화 DB 는 방언별 파일**(`…_north.json`).
- 남부 회화도 아직 제대로 만든 게 아님 — 다시 만든다. **남부·북부 회화 모두 제미나이(Gemini) 검수를 거쳐야 완료.**
- 콘텐츠 생성 금지 기간이 풀린 뒤 작업.

## 그림 DB — 연결 대기 (2026-11-02, talkverse.uk 세션 전달)

- 매니페스트 `GET https://auth.talkverse.uk/art/<lang>/manifest?level=R1`(level 생략 = 전부) → `items[].key_512`·`key_1024` 를 `base`(`https://auth.talkverse.uk/art/`) 뒤에 붙여 `Image.network`. GET 만(HEAD 404), 매니페스트 5분·그림 1년 캐시.
- vi 는 아직 `art_words` 가 없어 매니페스트가 비어 있다. 쓰려면 단어표 CSV(rank, word, reading, ko, en, pos, level, concept 영어 슬러그)를 talkverse.uk 세션에 넘긴다 → ja 그림을 개념으로 임시 연결, vi 전용 세트는 나중에 별도 제작.
- **사용자 결정(2026-11-02)**: 한중일처럼 공용 그림(일본 세트, 개념 연결)을 그대로 쓴다. 베트남 전용은 나중에 아오자이·베트남 음식처럼 꼭 필요한 것만 talkverse.uk 세션에 따로 요청한다. 단어표에서 그런 단어는 「vi 전용 필요」로 표시해 공용 그림을 붙이지 않는다.
- **보류 이유**: 2026-11-02 콘텐츠 생성 금지(단어표의 뜻·개념 작성 = 새 콘텐츠). 해제되면 `corpus/analysis_vi/vi_app_tiers.csv`(R1~R4 362음절) 기준으로 단어표를 만들고 앱에 매니페스트 로더를 붙인다.

# HANDOFF — talkverse-vi (베트남어 앱)

## 아이콘·화면 톤 변경 — 사용자 결정 대기 (2026-10-26)

일본어앱 세션이 전달한 사용자 지시(`~/talkverse/branding/TONE.md`, 대표 글자 「Ơ」)는 **아직 적용하지 않았다.**
바꿀 파일(런처 아이콘 PNG 전부·iOS AppIcon·`lib/core/theme.dart`·`lib/screens` 8개)이 모두 2026-09 브랜딩 개편의
**커밋 안 된 수정분**이라, 생성기를 돌리면 그 작업이 백업 없이 덮어써진다. 선택지:
① 옛 개편분을 먼저 커밋(공개 저장소 점검 필요)한 뒤 적용 ② 옛 수정분을 PC `D:\` 로 백업한 뒤 덮어쓰기 ③ vi 는 보류.
끝나면 M6 에 "[vi] 톤 끝" 을 보낸다.

## Zealot 설정 — 확인 필요

_2026-10-11 설정만 함(빌드·업로드·커밋·푸시 없음). 앱이름 `베트남어유니버스`, 스크립트 `tools/zealot_push.sh`, 규칙 CLAUDE.md §5._

1. **빌드 번호를 어느 쪽 기준으로 할지** — 로컬은 `pubspec.yaml` `+41`, CI(`release.yml`)는 워크플로 실행 번호를 쓴다.
   `release.yml` 이 아직 커밋 전이라 CI 번호는 작은 수에서 시작할 것으로 보이는데(원격은 확인 안 함), 그러면 폰에 깔린 것(41 이하 추정)보다
   낮아 덮어 설치도 「앱 업데이트」 판정도 안 된다. 제안: Zealot 용 로컬 빌드는 42 부터 올리고, CI 는 실행 번호에 일정 수를 더하도록 고친다.
2. **폰에 지금 깔린 빌드 번호** — 확인되지 않음. 첫 Zealot 업로드 전에 이 번호보다 큰 값으로 빌드해야 한다.
3. **올릴 APK 가 없다** — 이 맥에 release APK 가 아직 없어 첫 업로드 전에 빌드가 필요하다. 미커밋 변경 739개가 섞인 상태 그대로
   빌드해 올릴지, 아래 "남은 일" 1~4(묶음별 커밋)를 먼저 할지 결정.
4. **이 맥의 `~/.android/debug.keystore` 는 폰과 다른 키**(SHA-1 `BE:B3:…:0B:81`). 리포의 `android/app/signing-key.jks` 는 맞는 키
   (`9C:C4:…:47:6B`)라 지금은 문제없지만, CLAUDE.md §1 의 `cp` 명령을 이 맥에서 쓰면 안 된다 — §1 문구를 고칠지 결정.
5. 이 맥에 `apksigner` 가 PATH 에도 SDK 기본 위치에도 없어, 스크립트의 서명 확인이 건너뛰어진다(경고만 출력). Android SDK build-tools 위치 확인 필요.

## 다음에 할 내용 (2026-10-11)

_세션 정리용 점검 메모. CLAUDE.md · git 기록 · 작업 트리만 읽고 썼다(코드·빌드·원격 저장소는 확인하지 않음)._

### 현재 상태

- 브랜치 `main`, 마지막 커밋 `546227d`(2026-09-11, corpus 이력 제거 안내). **그 뒤 한 달간 커밋 없음.**
  로컬 기준으로는 `origin/main` 과 같은 위치(이번에 `git fetch` 는 하지 않음).
- `pubspec.yaml` 버전 `0.1.0+41`(마지막 빌드 커밋 `9efb622`, 2026-06-07).
- **커밋 안 된 변경 739개** — 수정 91 · 삭제 10 · 미추적 638.
  - 미추적 638 중 617개가 `assets/audio/south/`(남부 음성 mp3). 나머지: `.github/`(release.yml), `.claude/`,
    `android/app/src/main/res/xml/`, `lib/services/`, `lib/screens/update_screen.dart`·`home_shell_screen.dart`,
    `lib/data/models`·`repositories` 일부, `assets/icon/vi_icon*.png`, `assets/fonts/`,
    `assets/data/dialogues` 2개·`sentences` 1개, `tool/*.py` 7개.
  - 수정 91: `ios/Runner` 29 · `android/app` 20(런처 아이콘·매니페스트·gradle) · `lib/screens` 8 · `assets/data` 3 등.
  - 삭제 10: 옛 화면·위젯(`home_screen`·`main_screen`·`skill_tree_screen`·`solar_system_screen`·
    `level_journey_screen`, `skill_tree` 모델, `character_avatar`·`glow_planet`·`starfield`·`tiny_planet`)
    — 홈이 `home_shell_screen.dart` 로 바뀐 브랜딩·화면 개편의 일부로 보임(추정).
- 앱 내 업데이트 기능(CLAUDE.md "미결 사항" 목록)은 **적용만 되고 커밋 안 된 상태 그대로.**
- 로컬 서명 파일 `android/key.properties`·`android/app/signing-key.jks` 는 이미 있음(gitignore 대상).
- `corpus/` 는 추적 0개 · gitignore 됨(이력 재작성 완료).

### 남은 일 (순서대로)

1. **미커밋 변경을 묶음별로 나눠 보기** — 브랜딩·아이콘 / 화면 개편(삭제 10 포함) / 남부 음성·대화 데이터 /
   앱 업데이트 기능. 한 달 묵은 것이라 어느 것이 끝난 작업인지 사용자에게 확인.
2. **공개 저장소 점검(CLAUDE.md §4)** — 커밋 전에 미추적 파일(음성 파일명, `assets/data`, `tool/*.py`, `.claude/`)에
   출처·작품 제목·원문이 드러나는지 확인. 루트의 `opus_vi/`·`tmp_vsl/`·`tmp_*`·`새 폴더` 가 추적 대상이 아닌지도 확인.
3. `git fetch` 로 원격과 갈라졌는지 확인(갈라졌으면 `git reset --soft origin/main`).
4. 브랜딩·화면 개편 → 데이터·음성 → 앱 업데이트 기능 순으로 커밋.
5. 로컬에서 `flutter analyze`·릴리스 빌드로 삭제된 화면 참조가 남지 않았는지 확인한 뒤 푸시.
6. 푸시 후 CI(`release.yml`)가 `latest` 릴리스에 APK·`latest.json` 을 올리는지, 서명 SHA-1 이
   `9cc4bc93…476b` 인지 확인. 리포 시크릿 `ANDROID_DEBUG_KEYSTORE_BASE64` 가 들어 있는지도 확인.
7. 저장소 공개 여부 확인(공개여야 앱이 APK 를 받는다) → 폰에서 「앱 업데이트」 실동작 확인.
8. 빌드했으면 전역 규칙대로 Zealot 업로드(`~/bin/zealot-upload`) + PC OneDrive 백업. Zealot 앱이름은 아직 안 정해짐
   — 정하면 CLAUDE.md 에 기록.
9. CLAUDE.md 의 "미결 사항 (2026-09-11)" 절을 실제 상태에 맞게 정리.

### 주의할 점

- **새 키스토어 금지.** `~/.android/debug.keystore` 와 같은 키만 쓴다. 서명이 바뀌면 폰의 학습 기록이 사라진다.
- **`git reset --hard`·`git checkout .`·`git clean` 금지** — 739개 미커밋 작업이 전부 날아간다.
- `git add -A` 로 한꺼번에 올리지 말 것. 공개 저장소라 한 번 커밋되면 이력에 남는다.
- mp3 617개가 한 번에 들어가면 저장소·APK 크기가 크게 는다 — 넣기 전 용량 확인.
- CI 빌드 번호는 워크플로 실행 번호라 로컬 `+41` 과 무관. `**.md` 만 고친 푸시는 빌드되지 않는다.
- 케이블 설치는 `adb -s R3CY20HDN2K install --user 0 -r <apk>`(프로필 지정 안 하면 앱이 두 개 깔림).

## 2026-11-10 21:55 vi 회화 현황
- 남부 확정(f_written) +58편: Grok 반영 전부, Gemini 반영 25편(첫 5편 + 20편). Gemini 대기 33편(tet_s2… + 2차 17편).
- Gemini Pro 한도 11-11 01:45 초기화 → 01:47 자동 실행(세션 scratchpad night.sh): 북부 재작성 15편(`tools/north_vi.py`) → 남부 검수 남은 편.
- 북부: 초안 `data/review/north/*.txt` 15편(rooftop·cafe 1~4·home 1~5·market 1~2). Gemini 답 → `north_vi.py take` → `finalize_vi.py --north`.
- Grok 큐(남부 104편 중 53편 완료) 계속 진행 중 — 채팅 규칙 1회 + 8편마다 새 채팅.

## 2026-11-11 01:20 현황
- Grok 재작성 남부 104편 전부 끝. 새로 51편 확정 커밋(349db14), Gemini 검수 대기.
- 북부 초안 30편 전부(b03b5fc). 15편(cafe·home·market_s1·s2·rooftop_s1–4)은 01:47 Gemini 재작성, 나머지 15편은 남부 Gemini 검수 뒤 재작성.
- 남부 Gemini 대기열(scratchpad srest.txt 84편) — 북부 관련 15편 먼저. gemq.sh 가 Pro 가 아니면 멈춤.

## 2026-11-11 07:35
- 북부 13편 Gemini 재작성 정본 커밋 5a621a6. 남은 북부: rooftop_s3·s4(n15) + nn15 15편(남부 Gemini 검수 먼저).
- Pro 한도 11:45 초기화 → 11:47 scratchpad/day3.sh 로 rooftop_s3·s4 → 남부 검수 대기열(srest.txt).
- 북부 답 처리: scratchpad/ntake.sh(독음 사전 nread.py) → 표현 없음이면 expr 줄 → nnotes.py 식 note 줄 → 파이프라인.

## 2026-11-11 12:50 상태 (vi)
- 커밋 654bc24: 북부 rooftop_s3·s4 정본. fbd9b2a: 남부 11편 Gemini 검수 반영(market_s3·s4, park_s1–3, school_s1–3, moto_s1–3).
- 음성 준비 목록: ~/tts_work/vi/ready_reviewed.txt 62편 / pending_gemini.txt 64편. 음성 생성은 사용자 지시 전까지 보류.
- Pro 한도 12:27 → 16:45 초기화. 백그라운드 day4.sh(16:47): 북부 nn15 재작성 15편 → 남부 검수 대기열 64편.
- 전역 CLAUDE.md 새벽원칙 줄 삭제: uk 경유 전달만 있음 — 사용자 직접 확인 대기.
- 12:55 M6 재부팅(허브 전달). 커밋할 내 작업 없음(전부 푸시됨). day4.sh(16:47 예약)는 재부팅으로 끊김 → 재개 시 `bash /Users/talkverse/tts_work/vi/scratchpad_20261111/day4.sh` (스크립트 안 S 경로를 /Users/talkverse/tts_work/vi/scratchpad_20261111 로 바꿔서). 스크래치 백업 = /Users/talkverse/tts_work/vi/scratchpad_20261111
- 12:58 uk 전달(사용자 원문 「PC켜졌어 사운드 작업은 내일 00:01부터 다음날 오전 10시까지 수행해」): 남부 51편 → 지금은 62편(ready_reviewed.txt) VieNeu M6 를 11-12 00:01 시작·10:00 정지. 재부팅 뒤 예약할 것. 전역 CLAUDE.md 줄 교체는 사용자 직접 확인 뒤에만.
- 17:10 재부팅 뒤 재개: 스크래치를 백업에서 복원, M4 크롬 터널(ssh -f -N -L 9226:127.0.0.1:9226 macmini4) 다시 열고 Gemini 작업(day4.sh) 즉시 재시작.
- 음성 예약: ~/tts_work/vi/snd_20261112.sh (백그라운드) — 11-12 00:01 시작, 10:00 이후 새 편 시작 안 함. 대상 ready_reviewed.txt(62편), 완료 기록 ~/tts_work/vi/uploaded.txt. 옛 시험 음성(cafe_s3·s4, 대사 수정 전)은 ~/tts_work/vi/wav_vieneu_pilot_old 로 옮김.
- 18:40 북부 30편 정본 완료(b9ed1c6). 남부 moto_s4·s5 검수 반영(8b2440c) → 음성 대상 64편. Gemini Pro 한도 18:16(남부 검수 62편 남음, srest.txt).
- 북부 음성 준비: uk 의 "지금 시작" 받으면 `bash ~/tts_work/vin/run_window.sh`(백그라운드) — 3편씩, 09:35 이후 새 묶음 없음, 10:00 강제 정지. PC ref_vin 34개 있음. 옛 시험 결과(cafe_s3·s4, 대사 수정 전)는 M6 ~/tts_work/vin/pilot_old, PC out/vin_pilot_old_20261111 로 옮김. PC 작업 스케줄러는 중국어와 공용.
- 19:00 uk 알림: PC 3090 순서 = 문법영상 "3090 끝" → 중국어 → 북부(vin). 북부는 uk "지금 시작" 전에는 PC 에 아무것도 올리지 않음. 남부 64편 00:01 예약 그대로.

## 2026-11-11 22:50 (vi)
- Gemini 남부 검수 11편 반영·커밋 4fb99f8 (office_s1·s2, tet_s2, wedding_s1, home_s6–8, laundry_s1, lottery_s1, sim_s1, spa_s1). ready_reviewed 75편, 대기 51편.
- Pro 한도 → 11-12 02:47 day6.sh 로 남은 51편 재전송 예약. photo_s1 한 줄 13음절(검수 때 같이 고칠 것).

## 2026-11-12 00:45 (vi)
- 남부 음성 75편 VieNeu 생성 + R2·D1 업로드 완료(00:01–00:44, 실패 0). 목록 ~/tts_work/vi/uploaded.txt.

## 2026-11-12 03:55 (vi)
- Gemini 남부 검수 19편 반영·커밋 16160a1. ready_reviewed 94편, 대기 32편. bus_s1 반전을 길 안내→맛집 추천으로 바꿈(현지인이 벤탄을 모를 리 없다는 지적), scene 도 수정.
- 19편 음성 snd_20261112.sh 재실행(10:00 전). 남은 32편은 07:47 day7.sh 로 Gemini 재전송 예약.

## 2026-11-12 08:35 (vi 남부 검수)
- day7(07:47~08:28) Gemini 14편 → 3196a6d 반영·push(chat_s3·s6·s9·s18, cinema, coconut, food_s2, hotel, market_s5–8, moto_s6·s7). 독음 khao·nên·né·kịp·leo·vịn 추가. market_s7 scene_f(아들) 추가.
- ready_reviewed 108, 남은 남부 검수 18편(srest.txt, 다음 r1_moto_s8). day8.sh 12:47 대기(Pro 리셋 12:45).
- 음성: snd_20261112.sh 08:33 재실행(14편, 10:00 이후 새 편 시작 안 함).
- 미결: r1_photo_s1 13음절 줄(검수 반영 때 고침).

## 2026-11-12 13:55 (vi 남부 검수 완료)
- day8(12:47~13:40) Gemini 18편 → 10e867d 반영·push. photo_s1 13음절 줄도 고침(음성 재생성 필요 → uploaded.txt 에서 뺌).
- **남부 126편 Gemini 검수 전부 반영 완료**(pending_gemini 0). ready_reviewed 126, 음성 올림 107.
- 남은 음성 19편(18편 + photo_s1): 다음 음성 시간대에 `bash ~/tts_work/vi/snd_20261112.sh`(창 시각 조건 확인·고칠 것).
- 북부 음성: uk "지금 시작" 대기.

## 2026-11-13 02:55
- 남부 음성 126/126 올림 완료(02:52, 실패 0; photo_s1 8번 남자판 재생성).
- uk "지금 시작"(02:37) → 북부 vin `~/tts_work/vin/run_night.sh` 02:45 시작(1편씩, 01:00~06:30·3090<8GB 일 때만 새 편, 06:55 정지). 남은 편은 다음 밤 같은 스크립트 재실행. 30편 끝나면 uk 에 "GPU 끝". uk 가 "3090 끝" 알리면 시간 제한 해제.

## 2026-11-13 05:40 북부 음성 완료
- 참고 음성 부족(woman_y_cheerful 등)으로 첫 실행 실패 → 2060 에서 refs 생성(90개) 후 재실행.
- vin R1 30/30편 완료·업로드(05:35). uk 에 "GPU 끝" 전송.

## 2026-11-17 22:05 장면 컷 시작 시도 → Grok 그림 실패
- 글·음성 끝, 다음 = 장면 컷 96편(남부 새 편, 북부는 남부 컷 공용) × 남·여판. 도구 `GROK_CDP_PORT=9226 GROK_ATT_DIR=/tmp/grok_att/vi /usr/bin/python3 tools/grok_scene_vi.py <편> --tab project/ea655da2`(+ `--female`).
- M4 /tmp/grok_att/vi 시트 4장 다시 올림(재부팅으로 사라졌었음), 터널 9226 다시 열고 쿠키 동기화(9231→9226)까지 함.
- 그러나 Grok 그림 타일이 전부 "불러올 수 없습니다. 다시 시도하세요"(airport_s1 4장, 귤 1장 시험도). 다른 세션 마지막 그림 커밋 16:19 — 계정 이미지 한도 의심. 사용자 확인 대기.
- 22:20 문법 세션 답(9237 크롬, 프로젝트 밖 채팅·Imagine 캔버스, 1장씩, 14~18시 35건 성공). 프로젝트 밖 새 채팅 1장 시험도 같은 실패 → 계정 쪽 문제로 보고 시도 중단.

## 2026-11-18 15:05 (vi)
- 장면 컷: 「빠른」 모드, tools/grok_scene_vi.py(생성 그림만·짧은 프롬프트·요청당 1컷 SCENE_CHUNK). 배치 scratchpad/scene_run.sh, 남은 83편(남·여). 아직 vi-art 푸시 안 함(끝나면 푸시 + grok_art.py scene vi).
- 일본어앱 수준 맞춤(사용자 지시 11-18): ScriptSync(4f96431, 서버 원고 rev 1→2), 언어감각 10급·단어 퀴즈(e88c71b), CI Flutter 3.47.7 고정(cabb628). Android 137 Zealot qPapz/509, iOS 2611181435.
- 회화 원칙 11-18: Claude 초안 → Grok 대사 그대로. Grok 안 거친 것: 북부 30·옛 묶음 70·언어감각 100줄 — uk 보고함, 다시 쓰기는 사용자 결정.
- 심사 기준(일본어앱 전달): 회화 30%·단어 그림 공용 DB·장면 컷 10장 이상 + 원고 서버 받기.
- 15:58 장면 컷 126장(13편) 게시 완료. 게시 절차: vi-art 커밋·푸시 → (M4 ~/talkverse-art 가 깨끗하면) `ssh macmini4 git -C ~/talkverse-art pull --ff-only origin main` → `ssh macmini4 "source ~/.zprofile; export PATH=/opt/homebrew/bin:$PATH; cd ~/talkverse-uk && python3 tools/grok_art.py scene vi"`. 그린 세션이 직접 게시(uk 대행 안 함). 다 끝나면 uk 에 「Grok 끝」.
- 17:30 게시 방식 확정: vi 는 1시간마다 vi-art 푸시만(scratchpad/scene_publish.sh), 게시할 분량이 모이면 uk 에 「vi pull <커밋>」 → uk 가 M4 사본 pull → vi 가 grok_art.py scene vi → 편·컷 수 보고. 누계 412장·폴더 103.

## 2026-11-23 16:10 Grok 지적 반영 — 한도로 중간 멈춤
- 완료: 북부 25편(cafe_s1~rooftop_s4) 반영 2fe8988, 서버 원고 rev 11. 바뀐 줄 221줄 목록 ~/tts_work/vi/north_changed_20261123.json(음성 = uk 3090 순서).
- 남음(초기화 11-24 13:32 뒤): `FIX=1 bash tools/grok_write_vi.sh --north r1_school_s2 r1_school_s3`, 이어서 ~/tts_work/vi/grokfix.sh 의 --bundle 세 줄(r1 6·flirt 6·r2 28) → 북부 finalize_vi --north·make_female·add_lemmas·add_emoji, 묶음 `grok_write_vi.py btake` → strip_records → script_publish --publish → uk 에 「Grok 끝」.

## 2026-11-23 21:40 Grok 2차 — 한도 도달로 멈춤
- 완료: 북부 school_s2·s3 + 옛 R1 묶음 2·3·5·7·8·10 → 51a22c2, 서버 원고 rev 12. (북부 25편은 2fe8988·rev 11, 음성 211줄 올림 4129749)
- 한도 뒤 받은 flirt·r2 답 34개는 한도 문구라 지움.
- **남음(초기화 11-24 13:32 뒤)**: `FIX=1 GROK_PER_CHAT=25 bash tools/grok_write_vi.sh --bundle flirt 1 2 3 5 8 9` 그리고 `--bundle r2 1 4 9 12 13 14 15 16 17 21 22 23 24 25 26 27 28 29 32 33 38 39 40 42 43 45 47 50` → `grok_write_vi.py btake <b> <i> data/review/dialogues/bundle_<b>_<i>_grokfix.md`(독음 없으면 data/review/bundle_reads.txt 에 추가) → strip_records → script_publish --publish → uk 「Grok 끝」.
- 음성: 옛 R1 묶음 32줄 vbee 완료(de1254b). 북부 school_s2·s3 14줄(~/tts_work/vi/north_changed_20261123b.json, MOSS)은 uk 3090 순서(de 다음) — 「vi 차례」 오면 run_changed 식으로.
- grok_write_vi.sh 한도 검사 고침(출력 쪽 「한도에 도달」도 잡음).

- **2일차 소개 영상 올림(11-25 18:30)**: 문법영상 1판(REVIEW_ko_v1_16x9.mp4)을 720p·5.6MB 로 줄여 R2 `video/vi/cumulative_review.mp4` 에 올림 — https://auth.talkverse.uk/art/video/vi/cumulative_review.mp4 200·범위 요청 206. 새 빌드 없이 2일차 화면에 보인다(실기기 미확인). 2판(v2)이 오면 같은 방법(ffmpeg scale=1280:-2 crf 24 faststart → wrangler r2 object put)으로 덮어쓴다.

- **문장 그림 L0 100장 공개(11-25 저녁, uk)**: manifest 2,098개 중 level PH 100개 = 앱 1~5일차 문장 전부(날마다 20/20), 6~10일차(L0+ 100)는 uk 가 발주함 — 그때까지 💬. 그림 주소 200 확인, s07(베트남 밥상)·s50(빈 진열대) 눈으로 확인. 앱 코드 변경 없음(phraseUrl 이 그대로 읽음). 실기기 미확인.

- **Grok 전면 중지(사용자 11-26, uk 전달 「모든세션전달 그록 작업 중지」)**: vi 는 돌던 Grok 작업·루프·예약이 없었음(M6·M4 확인). 사용자가 다시 말할 때까지 Grok 에 새로 보내지 않는다 — 회화 쓰기·옛 줄 다시 쓰기(북부 30·옛 70·감각 100)·장면 프롬프트 전부 보류. uk 의 vi 그림 레인은 r216 에서 멈춤(L0+ 100문장 그림은 받은 것까지만).

- **문장 그림 194/200(11-26, uk)**: 1~5일차 100 + L0+ 94. 없는 6개 = s01·s02·s03·s04(발주 안 됨)·s51·s205(리뷰 불통과) → 💬 로 나옴. Grok 재개 지시 뒤 uk 가 다시 발주.

- **11-26 오전**: 지역 선택 카드 그림 2장(uk 가 Grok 예외 2장 발주, 사용자 확인) → assets/images/dialect_{hanoi,hcmc}.jpg, 9a82d0f. Android 173 Zealot, iOS 2611261102. 12세 12편 Gemini 판(자동 모드, 9226 chrome-grok-vi 로그인됨) 반영 aaa6971 · 서버 원고 rev 18, 음성 안 만듦. Gemini·Grok 를 같은 크롬에서 동시에 돌리면 탭이 닫혀 끊긴다(차례로). vi 9226 의 Grok 은 로그아웃, 9231 에 탭이 없으면 쿠키 옮기기 불가. 「300 200 200 200 100」= 사용자 「토크버스 커리큘럼 1일치 2일치라는 뜻」 — 다섯 숫자의 대상은 아직 미확정(내 해석: L0 뒤 다섯 단계 문장 수, 하루 20문장).

- **11-26 낮**: 사용자 「종결사 기능어는 … 아예 지워 앱에서」 → 종결사·기능어 화면·모델·저장소·에셋 등록 삭제(aaa99a2, 자료 json 은 리포에 남음 — 서버 원고 기준표가 가리킴). 언어감각 과정에 안 나오는 낱말: 종결사 à·ha·nghen·ạ·hen·nhỉ·ư·đấy·cơ, 기능어 22개(đừng·khỏi·ai·nào·chi·liền·ấy·và·như·dù·với·từ·theo·trong·trên·ngoài·rất·dữ·những/các·mọi·dám·chắc). 사용자 「언어감각익히기에는 영상이 들어가야 하잖아. 문법에 요청해」 → grammar-anim-3c 에 10급 영상 요청함. 받으면 720p 로 줄여 R2 video/vi/sense_L<N>.mp4 → sense_course.json 의 L<N>-talk video 칸 → script_publish.py --publish.

- Android 174 Zealot · iOS 2611261341(종결사·기능어 삭제). 언어감각 2급 각주 고침 0a2d6b9 rev 19. 문법영상: 대본(~/talkverse/grammar-anim/anim/vi/sense/SCRIPT.md) 사용자 검토 뒤 급별 영상.
- **11-26 오후 낱말 그림 오류(사용자 「단어 조금 오류있는건 그록써서 고쳐」 = 낱말 그림)**: vi/ 그림 837장을 훑어 uk 에 목록 보냄(다시 그리기·공개는 uk, Grok 사용은 uk 가 사용자 확인 뒤). 분명히 틀림 10 = năm mươi(귤 40개)·bốn(공 3개)·sóng(vẫy 그림 공유)·sắt(ủi 그림 공유)·nồi(머리에 쓴 냄비)·thư(신발 줍기)·ừ·dừa(흰 공)·hàn quốc(지도·태극기)·nhịn/chịu. 약함 10 = gầy·muối·sàn·gạo·nắng·miệng·nghìn·ngàn·té·an. 없음 = trẻ·quốc. uk 가 끝냈다고 하면 매니페스트에서 다시 확인.
- **11-26 15:5x 언어감각 영상 자리(6c38c67, Android 175 / iOS 2611261545)**: L<N>-talk 의 video 칸이 비어 있으면 앱이 https://auth.talkverse.uk/art/video/vi/sense_L<N>.mp4 를 HEAD 로 확인해 있으면 보여 줌 → R2 video/vi/sense_L<N>.mp4 에 올리기만 하면 됨(원고·빌드 불필요). 문법 세션에 자리·규격 알림. test/widget_test.dart 스플래시 테스트는 대기 타이머로 실패(이번 변경과 무관, CI 는 테스트 안 돌림). uk: 문장 그림 200 전부·trẻ·quốc 공개(매니페스트 2,207), 낱말 그림 20개 재작업은 사용자 「나중에」.
- **11-26 16시대**: 사용자 「1급이 아니라 이번세션에서는 으로 바꿔줘」 → 영상 대본 내레이션(「N급은 …」→「이번 세션에서는 …」)으로 읽고 문법 세션에 전달(앱 화면엔 「1급」 글자 없음). 사용자 「음질이 안좋은데 따로 생성해서 붙이는건 어때」→「진행」 → 문법 세션에 내레이션을 따로 만들어 붙여 달라고 요청(대상 = 누적 복습 영상, 10급 영상 적용 여부는 문법이 확인). 새 파일이 오면 소리 AAC 160k 로 줄여 video/vi/cumulative_review.mp4 덮어쓰기.

- **11-28~29 Gemini 매일 검수(사용자 「제미나이 검수 제한 많지만 매일 알아서 진행해줘」)**: 대기열 `python3 tools/gemini_daily_vi.py`(언어감각 10급 10 · 옛 R1 문장 2 · 문장 카드 5 · L0 북부판 4 · 여자판 안 본 남부 회화 21 = 42건, 프롬프트·답 data/review/daily/), 실행 `~/tts_work/vi/gemini_daily.sh`(M4 vi 크롬 9226 을 켰다 끔, 스왑 2.6G 넘으면 건너뜀, 로그 ~/tts_work/vi/gemini_daily_<월일>.log). 세션 예약 493a4420(매일 09:17쯤, 세션이 꺼지면 사라짐 — 다시 걸 것). 답은 실제 오류만 반영 → script_publish → 커밋. 사용자 「장면컷은 리뷰후」(대사를 사용자가 직접 검토한 뒤) · 「그록 멈춤」(vi 는 Grok 안 씀, uk 에 알림).
- 11-28 uk 낱말 그림: 그림 없는 낱말 370개 목록 data/review/art_missing_20261128.csv 넘김 → 매니페스트 2,323(118개 채움, 252 남음). 빈도 목록의 사람 이름·음절 조각·오타(khanh·nhiên·xaanh 등 약 60)는 목록에서 뺄지 사용자 답 대기. 낱말 칩 6건 고침 f39b9cb rev 21. 언어감각 5급 Rẽ→Quẹo 45ce9da rev 20.

- 2026-11-28 Gemini 매일 검수 1일차(자동 모드): 42건 중 26건 답 받음(언어감각 10급 전부·기초 문장 2·문장 카드 5·북부판 4·여자판 회화 5), 남은 16건은 전부 여자판 회화(답이 ①~⑤ 다 나오기 전에 읽혀 REFUSED — 내일 다시). 반영 = 언어감각 대화 25줄(muộn→trễ, 비교 겹침 hơn lắm·quá hơn·hơn bằng, 끝말 잘못 붙은 mà/hông, Sài Gòn 대문자 등 — json 을 직접 고침, tools/sense_course_vi.py·grok_talk.json 은 옛 내용이라 다시 돌리면 안 됨) · 문장 카드 2줄 · L0 번역 3줄(bao xa = 얼마나 멀어요). 반영 안 함 = tui/tôi·bạn 을 em 으로 바꾸라는 지적(설계), 옛 R1 문장 99(작업 멘트 묶음, 교체 보류 — nhé 2줄·어순 2줄 지적 있음), 북부판 「Vui được gặp bạn」「Chút nữa gặp」(음성 있는 줄이라 보류). 서버 원고 rev 22.
- 2026-11-28(2회차) Gemini 매일 검수: 여자판 회화 7편 답 추가(bakery_s1·airport_s2·office_s7·rooftop_s4·park_s2·chat_s14·tutor_s1) — 문법이 분명히 틀린 줄 없음, 반영 0. 후보 1건만 기록: chat_s14 6번 「đứng nhà số mấy」→「đứng trước nhà số mấy」(음성 있는 줄이라 음성 다시 만들 때 함께). 남은 9건(여자판 회화), 답이 덜 써진 채 읽혀 실패 — 다음 실행 때 다시.
- 2026-11-29 Gemini 매일 검수 2일차: 여자판 회화 6편 답 추가(alley_s1·sim_s1·school_s2·grab_s1·library_s1·river_s1) — 문법이 분명히 틀린 줄 없음, 반영 0(지적은 남부 강조 luôn·친구 ông/bà·장면 설정 등 취향·설계). 후보 1건: library_s1 여자판 8번 「Ừa」의 한국어가 「네」(반말 「응」이 맞음). 남은 3편(cafe_s2·tailor_s1·beach_s2)은 Gemini 가 항목 번호를 ①만 달아 걸러짐 → gemini_send.py 가 40초 멈춘 400자 넘는 답은 그대로 받게 고침. CI 는 GitHub 결제 문제로 11-28 부터 실패(저장소 비공개) — 로컬 빌드 181 Zealot·iOS 2611290106 올림. uk 의 북부 MOSS 14줄 「지금 시작」은 보류(사용자 11-25 「지금 만들지 마」·새벽 원칙 — 사용자 확인 대기).
- 2026-11-29 14:12~14:15 북부 school_s2·s3 바뀐 줄 MOSS 다시 만듦(사용자 「베트남어 바로 진행」 uk 경유 + vi 창 「진행」) — 검사 나쁨 0, 두 편 올림. 옛 조각 백업 ~/tts_work/vin/backup_20261129. 남은 음성 후보: 남부 chat_s14 6번·북부 L0 s105·s87(문장 먼저 고칠지 사용자 답 대기).
- 2026-11-29 14:40 누적 복습 영상 2판(REVIEW_ko_v2, 내레이션 -8dB 다시 섞음) 올림 — 사용자 「올려」. R2 video/vi/cumulative_review.mp4 덮어씀(720p 5.9MB, 200 확인). 「300 200 200 200 100」 다섯 숫자 건은 사용자 「무시하라고 했을텐데」 — 할 일 목록에서 뺌, 다시 묻지 말 것. L0 s105(Rất vui được gặp …)·북부 s87(Lát nữa gặp nhé) 음성 vbee 14개 새로 만들어 서버 목록 3,184줄 다시 올림.
- 2026-11-29 L1 회화 대사 리뷰 페이지(사용자 「L0리뷰아티팩트를 L1으로」→ 다음 단계 L1 = 옛 회화 R1 126편, world 계정): https://claude.ai/artifact/PZaSSNc5m3sCGzYNZeftXH — 저장 ArtifactData reviews/l1_v1(notes{편id:글}, ok[], overall, done). 자료 = 남부 R1 남자판 + 여자판 다른 줄. 리뷰 끝나면 반영 → 장면 컷. 단계 표기: 화면만 절벽 R1~R5→L0~L4, 회화 R1→L1(사용자 11-29, uk 공지).
- 2026-11-29 언어감각 화면 이름 S1~S10 — S = 세션(사용자 정정, 문법 세션 경유; 스토리 아님). 순서 1 어순·2 호칭·3 종결사·4 아니라고 묻기·5 부탁하고 권하기·6 당하고 받기·7 때 말하기·8 이유와 조건·9 비교와 정도·10 세는 말(서버 원고 rev 27, 영상 번호와 같음). 무료 S1~S5(서버 freeSenseLevels 5 는 uk 몫, 앱 기본값 5).
- 2026-11-29 임시 파일 정리(uk 공지 11-29): flutter clean(build 1.9G·.dart_tool 0.5G)·android/.gradle·__pycache__ 지움 → 약 2.6GB 늘어남. 서명 키·key.properties 그대로. 뒤이어 사용자 「지워」로 지움(약 0.77GB): ~/tts_work/vi/apk·apk_new·apk169·apk_l0 옛 APK 4개(약 490MB, Zealot·PC 에 있음), ~/tts_work/vin/wav_old_20261119·job_old_20261119(약 73MB, 11-19 이전 북부 옛 음성), ~/tts_work/vi/wav_vieneu(204MB, 안 쓰는 VieNeu 남부 음성).
- 2026-11-30 Gemini 매일 검수 3일차: 새 S1 두 문장·S4 반보 가게 10줄 답 받음 → S4 「Em người …」 두 줄에 là 넣음(rev 28). S1 「더 달게 타 준다」 어색 지적은 일부러 넣은 반전이라 그대로. 참고에 옮긴 옛 대화(카페 첫날·편의점) 지적(tui/em 섞임·thêm sữa free·không→hông)은 참고용 옛 판이라 보류. 여자판 beach_s2 답 받음, 남은 2편(cafe_s2·tailor_s1).
- 2026-11-30 언어감각 영상 S1~S10 서버에 올림(사용자 「올려」): video/vi/sense_L1(4판)·L2(2판)·L3(4판 남부)·L4~L10(1판), 720p crf24, 모두 200 확인. 북부판 S3 은 sense_L3_north.mp4 로 올려만 둠(앱은 아직 안 씀 — 방언별로 틀지 사용자 답 대기). 문법 세션 발음 의심 4곳(S4 묻기→묶기, S3 되물을·말끝까지, S6 칸→판)은 그대로 올림.
- 2026-11-30 L1 회화 리뷰 페이지를 lab 계정으로 다시 올림(계정이 world → lab 으로 돌아와 옛 주소 PZaSSNc5… 는 안 열림): https://claude.ai/artifact/AwPsfZNQ7d7B5vDMoz1pRW — 저장 reviews/l1_v1. 옛 주소에 저장된 리뷰는 없었음.
- 2026-11-30 저장소 talkverse-vi 를 다시 공개로(사용자 「공개」) — 비공개라 Actions 가 결제 실패로 11-28 부터 막혀 있었음. 서명 키·.env·corpus 추적 없음 확인. 마지막 실행 다시 돌림.
- 2026-11-30 그림 요청 목록 정리(사용자 「권한대로」): data/review/art_missing_20261130.csv 296개(조각·이름·오타 74개 뺌, 뜻 채움, 지명 7개 pos=place). 회화 낱말 칩의 같은 조각 77개를 낱말 하나씩으로 풂(53편, 서버 원고 rev 29) — 한 턴 안 같은 기본형 칩은 하나로 합쳐짐.
- 2026-11-30 Gemini 매일 검수 끝(대기열 42건 0 남음, 세션 예약 493a4420 지움). 마지막 2편 여자판 cafe_s2·tailor_s1 은 Gemini 가 「① 북부색 0개」 한 줄만 답함(여러 번 같은 답 — ②~⑤ 없음, GEMINI_RAW=1 로 그대로 저장) → 지적 없음으로 처리하되 ②~⑤ 는 사실상 검수 안 된 편. S4 고친 판 답(sense_71694e74)은 참고로 옮긴 옛 편의점 대화의 không→hông 등만 지적 — 반영 0. 새 대화를 쓰면 python3 tools/gemini_daily_vi.py 로 대기열이 다시 생김.

- 11-30 저장소 공개 뒤 자동 빌드(Release APK) 다시 성공 — latest.json build 189(3d732d5). 앱 안 「앱 업데이트」로 받을 수 있음. 이후 커밋(a133e05·01b2ea2)은 원고·테스트뿐이라 [skip ci], 원고는 서버 rev 29 로 반영.

- 12-01 언어감각 영상 S1~S10 최종본(문법 세션 전달) 11개를 1280폭으로 줄여 R2 video/vi/sense_L<n>.mp4 에 덮어 올림(L3 은 남부 = 기본, 북부 = sense_L3_north.mp4). S4 는 v2 임시 — 카수스 판이 오면 같은 이름으로 다시 올린다. 카드 베트남어(S2·S3·S8) 는 내가 읽어 보고 틀린 곳 없음(원어민 검수는 아님). 소리는 아직 아무도 직접 듣지 않음(받아쓰기에서 걸린 곳: S4 「전혀라는」, S8 「만약도」).

- 12-01 절벽구간 화면 이름 = L0A·L0B·L1·L2·L3(옛 L0~L4, 사용자 「L0A L0B로 하고 지금의 L2가 L1」), 회화 단계는 L1~L4 까지만. 앱 표기 579c4b4(내부 키 R1~R5 그대로), 아티팩트 https://claude.ai/artifact/8k64kFePmXKjD3XcsYZABe , uk 에 전 언어 반영 요청 보냄. 지금 회화 126편(화면 표기 아직 L1)은 새 L2 로 옮기자고 제안 — 사용자 확정 대기. 새 L1 회화(1~199위 낱말, 짧게)는 아직 없음.

- 12-01 **절벽구간 사용자 확정**: L0A 1~89 · L0B 90~115 · L1 116~413 · L2 414~983 · L3 984~1,195 · L4 1,196~1,528위, 그 뒤 「L4 밖」(끊는 법은 메모리 level-names-20261201). 오전의 「L1 = 116~199」 안과 커밋 579c4b4 의 화면 이름은 이 확정과 다름 — 앱 kCliffs·구간 수(5→7) 변경은 아직 안 함(단원·퀴즈·열람 카탈로그·저장 기록 키에 걸림). 지금 회화 126편이 담은 낱말: L0A 97% · L0B 85% · L1 75% · L2 45% · L3 25% · L4 19%. L0 문장 31개: Grok 답·Gemini 답 data/review/l0/add31/ 에 있음, 정리 전.

- 12-01 사용자 「1,528 단어가 우리 기준」 — 홈페이지·단어 만들기 범위 = 1~1,528위(L4 끝). 목록 data/review/cliff_words_1528.csv(표에 실린 1,4xx개 + 구간). uk 에 전달.

- 12-01 **L1 = 채팅 회화**(사용자: 랜덤 챗방·언어교류 앱·SNS·친구 문자, 낱말 L2 983위까지, 상황 낱말·고유명사는 되도록 적게, Grok 프롬프트는 짧게 「그록의 감을 믿자」, 그림은 대화문 리뷰 뒤). 지금 회화 분류: tools/freq/cliff_classify_vi.py → 남부 126편 L1 15·L2 84·L3 13·L4 14(편 파일 cliff 필드, 앱 화면 미반영). 옛 2단계 채팅 50편 중 46편·채팅 편 18편 중 17편·플러팅 10편이 L1 조건에 맞음. 새 30편 = Grok(~/tts_work/vi/l1chat_grok.sh) → Gemini(l1chat_gemini.sh) 판 data/review/l1chat/final_30.json, 리뷰 아티팩트 https://claude.ai/artifact/2egdmS3c87HzjcDPXV6v1c (db reviews/l1chat_v1). 리뷰 뒤 할 일: 고침 → 독음·여자판·앱 편 파일 → 음성(새벽) → 그림. M4 vi 크롬은 꺼 둠.

- 12-01 저녁 진행 중(커밋 전): L0 보충 35문장을 vi_l0_sentences.json sets[2](l0fill, s301~s335)로 넣음 → build_l0_addr(FIXED s307, CASUAL 추가)·build_ns_diff 돌림, l0_course_screen 11일째 제목, 테스트 숫자 235. **북부판(NORTH 표)이 아직 없어 keyboard_practice_test 북부 검사 실패** — Gemini 답(data/review/l0/add31/gemini_answer2.md)이 한 줄만 저장돼 다시 받아야 함(~/tts_work/vi/north_l1_l0.sh 가 Grok L1 북부판을 받는 중이라 끝난 뒤). 그 뒤 build_tone_drill·phrase_audio(음성은 새벽).

- 12-01 밤: L1 사용자 리뷰 완료·반영(af4379f·05cc1ee, 서버 원고 rev 30, r1_home_s4 는 목록에서만 숨김 — 파일을 지우면 turn_lock 경고로 publish 가 막힘). L0 보충 35문장 235문장 12일, vbee 남·북 올림. 음성 방침: L0 = vbee 남·북, L1 회화부터 북부 MOSS. Grok 은 회화를 남·북 한 번에. 절벽구간은 낱말 단위로 다시 세는 중(안: 93·120·525·879·1,688·2,888, corpus/analysis_vi/vi_word_freq.csv = 자막 원문 절반 + underthesea, venv ~/.venvs/vi-seg2) — 사용자 확정 전, 저장소의 cliff 필드·cliff_words_*.csv·cliff_classify 는 아직 음절 기준. 다음: 새 30편 남·북 Gemini 2차(~/tts_work/vi/l1chat_gemini2.sh → data/review/l1chat/*_gemini2.md) → 앱 편 파일(독음·여자판·lemmas) → 남부 vbee·북부 MOSS(새벽) → 그림은 사용자 말 뒤.

- 12-01 밤: L1 채팅 30편 앱 반영(3b951f0, rev 31, 주제 chat, tools/l1chat_build_vi.py). 남부 음성은 계획 파일(make_plan.py <편…>)이 없어 첫 실행이 실패 → 다시 돌려 올림(~/tts_work/vi/l1chat_south_audio2.log). 북부 MOSS 는 세션 예약 b47a4741(12-02 01:07). 남은 것: 여자판(없음, f_written false) · 반전 줄(전부 7로 둠) · 서버 커리큘럼(uk 에 알림) · 그림(사용자 말 뒤).

- 12-01 밤: L1 채팅 30편 여자 학습자판 = 호칭만 규칙으로 바꿈(tools/l1chat_build_vi.py female(), 사용자 「니가 바꿔」), 남부 여자판 음성 다시 올림. 북부(남·여)는 새벽 MOSS 예약 b47a4741.

- 12-02: 새벽 북부 MOSS(L1 채팅 30편) 못 함 — 01:07 에 PC 3090 을 Ollama gemma4:31b(20GB, 사용률 97%, 다른 세션 작업)가 쓰고 있었고 세션도 09:29 까지 멈춰 있었음. 09:29 엔 3090 이 비었지만 새벽 시간(01~07)이 지나 시작하지 않음. 12-03 01:07 로 다시 예약(b47a4741 대체). 사용자가 낮에 돌리라고 하면 바로 실행.

- 12-02 **절벽구간 최종 확정(낱말 단위 5구간)**: L0 1~120(L0A 93·L0B 120) · L1 525 · L2 879 · L3 1,688 · L4 2,888위. 도구·목록·분류·편 cliff 필드 갱신, 아티팩트 v9, uk 전달. 앱 화면(절벽 단어 kCliffs 89·115·199·362, 2,000위, 음절 단위 freq_vi.json)은 아직 옛 기준 — 낱말 단위 목록으로 바꾸려면 뜻풀이(2,888 중 1,557개만 있음)·독음·단원·퀴즈를 같이 바꿔야 함. 회화 분류(남부 155편): L1 25 · L2 52 · L3 60 · L4 18(새 채팅 30편은 L1 7 · L2 14 · L3 6 · L4 3). 북부 MOSS: 참고 음성(woman_y·man_y 북부)이 없어 첫 실행 실패 → --refs 뒤 다시, 낮에 돌림(사용자 「지금 PC놀고 있네 MOSS 돌리고」).

- 12-02 낮: 리뷰 원칙 = 안 본 편만 올린다(메모리 review-only-unreviewed). L1 추가 8편 리뷰 반영(r1_park_s1 5·6, r1_spa_s1 7·8 — 북부 r1_park_s1 음성은 MOSS 다시 필요). 회화 배치 기준 = 90% + 구간 밖 4종 이하(cliff_classify_vi.py --maxout 4): 남부 L1 16(기존 9+새 7) · L2 37(23+14) · L3 67 · L4 35. 진행률 페이지 도구 tools/review/progress_vi.py → 아티팩트 https://claude.ai/artifact/PWQ5yzpiZZAQ75tuPwGr29 . L2 연애 10편 Grok 원고 data/review/l2love/(Gemini 대기), L1 낱말 채우기 20편 Grok 중 data/review/l1fill/(목표 낱말 194개, 사용자 「98%」).

- 12-02 **레벨의 뜻 사용자 확정**: L0 화자들이 가장 많이 쓰는 문장 · L1 챗으로 갈 수 있는 교두보(짧은 채팅 8줄) · L2 친구를 만들 수 있는 교두보(연애 위주 긴 채팅·대화 8~12줄) · L3 일상 회화 가능(장면 회화) · L4 원하는 분야의 이야기 가능(다섯 주제). 옛 회화 125편은 쓸 만한 45편만 L1~L3(data/review/cliff_keep_old.json), 나머지 L4. L1 목표 = L1 낱말 95% 를 L0 문장 + L1 회화에서 만나게. 리뷰 페이지에는 안 본 편만(지금 L2 연애 10 + L1 채팅 8, db reviews/l2love_v1). Grok L1 다시 쓰기 30편 ~/tts_work/vi/l1fill2_grok.sh → data/review/l1fill/r*_grok.md(편당 낱말 5개). 앱 화면(레벨별 회화·절벽 단어 낱말 단위·소개 글)은 아직 옛 구조.

- 12-02 **새 레벨 회화 계획 사용자 승인**: L1 30편(8줄·편당 새 낱말 6) · L2 30편(8~12줄·9) · L3 40편(12~16줄·14) ≈ 100편 + L1 자주 쓰는 문장 60~70개로 L1 95%. 한 편에 낱말 10개를 넣으면 대화가 무너짐(L1 채우기 20편 중 12편 버림).

- 12-02 낮: 아티팩트는 하나로(사용자) — 「베트남어 절벽구간과 진행률」 https://claude.ai/artifact/PWQ5yzpiZZAQ75tuPwGr29 (tools/review/progress_vi.py <옛 절벽 페이지 HTML> <출력>; 옛 절벽 링크 8k64… 는 더 고치지 않음). 리뷰 판정: 새 메모가 아예 없으면 리뷰 안 한 것. L2 연애 10 + L1 채팅 8 은 저장된 메모 없음 → 리뷰 대기(db reviews/l2love_v1), 그동안 리뷰 페이지를 다시 올리지 말 것. r1_park_s2 8번 줄 고침. 북부 MOSS 다시 필요: r1_park_s1(5·6) · r1_park_s2(8).

- 12-02: 진행률 페이지 사본을 ~/talkverse/_shared/cliff_progress_sample_vi.html 에 둔다(uk 요청, 다른 언어 본보기) — 페이지를 다시 올릴 때마다 이 사본도 덮어쓰고 uk 에 한 줄 알릴 것. 페이지 틀(구간·낱말 목록 HTML)은 data/review/cliff_page/base.html 에 보관(스크래치가 지워져도 progress_vi.py 를 돌릴 수 있게): ~/.venvs/vi-seg2/bin/python tools/review/progress_vi.py data/review/cliff_page/base.html <출력.html>.

- 12-02 13:30 **장면 컷 중지**(사용자 「그림은 일단 그만하자, 다이얼로그 돌릴 토큰도 모자라네」). 그린 것: r1_rand_s1·s2 남자판 4컷씩(vi-art 796e48510 에 올라감, 앱 게시는 uk 몫 — 아직 요청 안 함). 재개할 때: ~/tts_work/vi/scene_l1chat_all.sh(편당 4컷 한 번에, 채팅 편은 반으로 나눈 화면 침실/거실·표정 변화·상대 인물 편마다 다르게 = tools/grok_scene_vi.py). 사용자가 말할 때만 재개. 크롬(M4 9226)은 켜 둔다(사용자 「창이 계속 떠 있는 편이 좋아」). 9226 터널이 두 번 죽은 원인 = mn 세션의 pkill(uk 가 정정, 9226 은 vi 전용으로 공지).

- 12-02 임시 장면 컷: 새 채팅 30편(남·여 60폴더 중 58개)은 기존 r1_chat_s* 컷을 빌림 — 편 파일 scene_temp{m,f} = 빌려 온 편, 목록 data/review/scene_placeholder_vi.json. 진짜 컷을 그리면 그 키를 지우고 다시 publish. uk 에 「vi pull」·매니페스트에도 임시 표시 요청함.

- 12-02 장면 컷 게시: 진짜 컷 2폴더(r1_rand_s1·s2 남자판 8장)만 게시(M4 에서 `sudo launchctl asuser 501 sudo -u talkverse -H zsh -c "… SCENE_ONLY=r1_rand_s1,r1_rand_s2 python3 tools/grok_art.py scene vi"`, 매니페스트 확인). 임시 58폴더는 art_scenes 에 temp_of 칸이 생길 때까지 보류(uk 가 사용자 승인 요청 중, _temp.json 에 든 폴더는 도구가 자동으로 건너뜀).

- 12-02 13:5x 배포: 빌드 197(무료 범위, 12d7987) Zealot https://apps.talkverse.uk/qPapz/836 · iOS 2612021322 / 그다음 빌드(회화 앞 새 단어, 3050d99) 는 ~/tts_work/vi/ship_1202c.log 참조.

- 12-02 14:1x 홈 정규과정 = 언어감각(매일 읽으세요) → L0 → L1~L4 → 절벽 단어, 토크버스 커리큘럼·주제별 회화 줄 뺌(af2e4ad). 배포 로그 ~/tts_work/vi/ship_1202d.log. 영어판 약관(talkverse.uk/en/terms·privacy·refund)은 글로벌판을 만들 때 링크로 — 지금은 바꿀 것 없음(uk 공지).

- 12-02 14:5x 주제 다섯 개(Domains — 기본값은 dialogue_home_screen.dart, 서버 cliff/levels_vi.json 의 domains{list,merge} 가 우선, 만드는 곳 tools/freq/build_cliff_app_vi.py): 여행·생활·연애·친구·문화(culture·chat·언어교류앱·채팅)·일·공부(study·직장). 지도 map_places.json 장소 8곳은 그대로, topic 만 다섯 주제로·moto 이름 「여행」. r1_park_s2 → R1/life. 편의 주제 = 폴더 이름이라 서버에서 폴더만 옮기면 주제가 바뀜.

- 12-02 15:4x **계정이 jhaha 로 바뀜** — lab 계정에서 만든 아티팩트(진행률 PWQ5…, 리뷰 2egdmS3…, 절벽 8k64…)는 이 계정에서 읽기·고치기 불가(not found). 진행률 페이지는 새로 게시: https://claude.ai/artifact/Ui9damtV2wsxzFvDiZ1hep (slug e0658ea8-f752-4770-b035-a19d0879ea51, mcp claude-artifacts publish_files, 파일 /tmp/claude-501/pub/index.html = progress_vi.py 출력 — 이제 온전한 문서). 리뷰 진행표 = data/review/review_status_vi.json. 리뷰 페이지(lab 계정)의 메모 DB 는 이 계정에서 못 읽음 → 사용자가 어느 계정으로 보는지 확인 필요, 필요하면 이 계정에 리뷰 페이지를 새로 만든다. 공용 사본 ~/talkverse/_shared/cliff_progress_sample_vi.html 갱신함.

- 12-02 16:0x 리뷰 페이지를 이 계정에 새로 게시: https://claude.ai/artifact/Bgej34fJgYxi5d5EokKCkC (slug 5684a46f-fe09-44b8-8b3e-af52982778d5, 파일 /tmp/claude-501/rev/{index.html,l1chat.json}, db 문서 reviews/batch_1202, capabilities db+user). 33편 = L2 연애 10 · L1 채팅 8 · L1 채팅 15(l1fill2b). 메모 읽기 = mcp claude-artifacts db_get. 리뷰 중에는 다시 게시하지 말 것. uk 공지: 학습자 이름 Alex·Stella, 한국 출신 문장 금지(L0 s109 → 「Em là người nước ngoài.」, app_prefs.fill 기본 이름). 새 채팅 30편에 Hàn 이 든 대사 6줄·리뷰 대기 1줄(「dạy mình tiếng Hàn」)은 아직 그대로 — 사용자 결정 대기.

- 12-02 밤 uk 전달(사용자): 음성(TTS) 생성에 시간창 없음 — 「01:00~07:00 에만」 원칙 폐지. 위 11월 기록의 run_night.sh(01:00~06:30 에만 새 편)는 옛 방식이니 그대로 쓰지 말 것. 남는 규칙: 3090 순서 짐프리 → 문법 영상 → 음성.

- 12-02 18:3x 언어감각 S1 영상을 MOSS 음성판(문법 세션 SENSE_vi_v4_ko_v4_tts_16x9.mp4)으로 R2 video/vi/sense_L1.mp4 에 덮어 올림(1280폭 crf24). S2~S10 도 문법 세션이 한 편씩 넘기면 같은 식으로(사용자 문법 창 「차례대로 바로 DB에 수정하고 한편씩 알려줘」).
- 12-02 언어감각 S3 남부(sense_L3)·북부(sense_L3_north) MOSS 음성판으로 덮어 올림. 도구 tools/sense_video_put.sh <원본> <이름>.
- 12-02 언어감각 S2·S4~S10 MOSS 음성판 덮어 올림(S2 는 첫 컷·란 첫 두 대사·카드도 바뀐 판, S4 는 v2 음성판 — 카수스판 L4c 는 사용자 결정 전이라 올리지 않음).

- 12-02 19:5x 글자와 발음 새 화면(lib/screens/alphabet_screen.dart, 그림 lib/widgets/articulation_painter.dart = my 앱에서 옮김, 옛 sound_sheet.dart 삭제). 자료 vi_sounds.json 에 step(1~5)·why·say, meta.steps. 예시 낱말 = L0·L1(p 만 pin). 소리 = tools/tts/alpha_vbee.py --force(say 를 읽음). UX 는 ar 세션이 전한 옛 사알투무니하 화면(글자 띠 → 본문). 기기 확인 전.

- 12-02 20:4x 글자와 발음 그림 = assets/images/sagittal/*.svg 21장(문법 세션 ~/talkverse/grammar-anim/phon/src/commons/sagittal_cc0 의 CC0 조음도, viewBox 78 72 96 118 로 입 둘레만). IPA → 그림 표는 alphabet_screen.dart _sagittal. 모음은 VowelChart 그대로(모음 단면은 a·i·u 뿐이라). 사알투무니하 구성으로 다시 씀(8d501ba) → 그림 교체 커밋 뒤 ship_1202i.

## 운영 사실(2026-12-02 CLAUDE.md 를 지우며 옮김 — 사용자 「지워」. 지금도 맞는 것만)

**서명(가장 자주 사고 나는 곳)** — 앱이 GitHub 릴리스로 스스로 업데이트하므로 폰에 깔린 앱과 서명 키가 같아야 덮어 설치된다.
- 쓰는 키: `android/app/signing-key.jks` + `android/key.properties`(둘 다 .gitignore, 커밋 금지). SHA-1 `9C:C4:BC:93:26:38:BE:43:A3:98:2D:F2:0B:71:C4:75:02:88:47:6B`. 같은 키가 리포 시크릿 `ANDROID_DEBUG_KEYSTORE_BASE64` 에 있고 CI 가 복원해 서명한다. Doppler 에는 `keys/prd` 의 `SIGNKEY_*`(어느 것인지는 `SIGNKEY_INDEX`).
- **새 키스토어를 만들지 말 것**(서명이 바뀌면 앱을 지우고 다시 깔아야 하고 학습 기록이 사라진다). CI 의 `Restore signing key` 단계를 지우거나 release 서명을 debug 로 되돌리지 말 것.
- ⚠ 이 맥(M6)의 `~/.android/debug.keystore` 는 다른 키(SHA-1 `BE:B3:…:0B:81`) — 그것을 `signing-key.jks` 로 복사하면 서명이 바뀐다. 이미 있는 `android/app/signing-key.jks` 를 덮어쓰지 말 것.
- 설치가 `INSTALL_FAILED_UPDATE_INCOMPATIBLE` 로 실패하면 앱을 지우지 말고 `apksigner verify --print-certs <apk> | grep SHA-1` 부터.

**배포** — 기본 브랜치 푸시 → GitHub Actions `Release APK`(`.github/workflows/release.yml`)가 서명된 APK 와 `latest.json` 을 `latest` 릴리스에 올린다. 빌드 번호 = 실행 번호 + 100. `**.md` 만 고친 푸시와 `[skip ci]` 는 빌드 안 함. 이어서 `~/tts_work/vi/ship_1202*.sh` 식으로: `gh run watch` → `gh release download latest -p app-latest.apk` → `bash tools/zealot_push.sh "<변경 한 줄>"` → PC `D:/OneDrive/app project/vietnamese_universe/` 로 scp → `bash tools/ios_release.sh`(TestFlight). M6 로컬 Flutter 빌드는 쓰지 않는다(CI APK 로).
- Zealot 앱 이름: **베트남어유니버스**(바꾸면 다른 앱이 새로 생김). 폰에 보이는 이름: 한국어 기기 「베트남어 유니버스」, 그 외 「Vietnamese Universe」.
- 폰 업데이트: 앱 → 설정 → 「앱 업데이트」. 케이블로 깔 때는 기본 프로필만: `adb -s R3CY20HDN2K install --user 0 -r <apk>`(안 그러면 듀얼 메신저 프로필에도 깔려 아이콘이 둘).
- 서버 원고: `python3 tools/script_publish.py --publish`(편 파일을 지우면 turn_lock 이 막는다 — 숨길 편은 index 에서만 뺀다).

**저장소** — `talkverselab/talkverse-vi`, **공개**(앱이 토큰 없이 APK 를 받으려면 공개여야 함). 그래서: 출처(자막·말뭉치 제공처, 책 이름·쪽수, 작품 제목)를 코드·에셋·문서·파일명·화면 문구에 남기지 않는다. 저작권 있는 원문을 넣지 않는다(낱말·빈도 통계만, 문장은 자체 제작). `corpus/` 는 .gitignore.

**베트남어 회화 규칙** — 공통 원칙 https://talkverse.uk/talkverse/dialogue-rules/ . 기본 변이 = 남부(호치민) 구어(vậy·nha·hông·thiệt·qua, 북부색 종결사 nhé·nhỉ·thế·đấy·cơ 안 씀), 북부판은 별도 파일. 음성: 남부 vbee(`tools/tts/vbee_make.py` → `pack.py --upload`), 북부 MOSS(`tools/tts/run_all.py --lang vin`), 키 Doppler `VBEE_TOKEN`·`VBEE_APP_ID`. 한글 독음 `read` 는 줄마다 필수·낱말 단위 공백·남부 발음(r=ㄹ, d·gi=ㅇ(y), v=ㅂ; `tool/viet_read_south.py`), 성조 표기 없음. 성별판 = 호칭으로 바뀜(남 A=anh·B=em; 여 학습자는 상대 나이 관계로 em↔anh, em↔chị, chị↔em; `tool/expand_address.py` 5종). 한 편에 남자판·여자판 대사를 따로 쓴다(`tl`·`tl_f`, 11-07 결정). 아이콘·로고는 uk 담당.

- 12-02 저녁: 한국 출신 대사 5줄 고침(r1_rand_s1 5·6, r1_rand_s3 6, r1_rand_s8 3, r1_text_s3 7) + 장면 설명 「한국 남자가」→「내가」. 남부 vbee 다시 올림. 북부 MOSS 는 ~/tts_work/vin/run_fix_1202.sh 가 3090 이 8GB 미만이 되면 시작(로그 run_fix_1202.log) — 그때까지 북부는 옛 소리. 한국 드라마 대사 2줄(r1_rand_s9 2, r1_text_s4 2)은 베트남 사람이 보는 것이라 그대로. 리뷰 대기 「언어 공부 제안」 tiếng Hàn → tiếng Anh 은 원고(l1fill2b/parsed.json)만 고침, 리뷰 페이지는 리뷰 중이라 다시 게시 안 함. CLAUDE.md·web/CLAUDE.md 지움(40d4102).

- 출시국 43개국 — ~/talkverse/LAUNCH_COUNTRIES.md (12-03 uk 전달). 첫 출시는 한국 1개국. 베트남어 앱에 걸리는 점: 베트남도 출시국이라 스토어 설명문·등록 문서의 나라는 이 목록대로, 화면 한국어 외 언어는 아직 없음.

## 12-03 밤 멈춤(uk 전달, 사용자 「언어세션에 지금 하던 작업 다 멈추고」) — 다음 지시 전에는 새 작업·에이전트·빌드·올리기 시작 금지
- 끝난 것(모두 푸시): 북부 127편 재검사·미달 32줄 재생성·25편 다시 올림(미달 8줄은 가장 나은 판) · 뜻풀이 en·ja·zh-Hant·id·th 서버 · 술자리 3편(rooftop_s1·office_s6·wedding_s1) 술 없는 장면으로 고침(rev 55, 남부 음성 올림) · written_by 칸(rev 56, 목록 ~/talkverse/train/written_by/vi.tsv) · 한국 출신 대사 21편 글 고침(rev 57) · 북부판 언어감각 S1~S10 영상 올림.
- **멈춘 곳**: 한국 대사 21편의 남부 음성 다시 만들기 도중(`~/tts_work/vi/korea_fix.sh` 의 vbee 단계). 옛 조각은 `~/tts_work/vi_vbee08/<편>_old_1203`, 새 조각은 일부만. 서버의 남부 음성은 아직 옛 것(바뀐 줄만 글과 소리가 다름). 이어서: 그 스크립트의 `W=` 줄부터(mv 줄은 빼고) vbee_make 2회 → pack --upload → data/tts 커밋.
- 북부 24편(술자리 3 + 한국 대사 21)은 글만 바뀌고 음성은 옛 것 — MOSS 가 GB10 으로 옮겨진 뒤 다시.
- 번역: 뜻풀이 나머지 15개 언어는 나중에 Sonnet 으로(사용자). 화면 문구는 처음부터 Fable 판(다시 안 함). es·hi 번역 에이전트는 멈춤(산출물 없음).
- 새 글: Grok 요청 금지 — Claude 가 쓰고 GB10 젬마 바꿔쓰기. 한국 대사 21편은 낱말 치환만(젬마 안 거침).
- 남은 일: 원고 오류(trứng vịt lộn 오타·강아지 이름 봉/Hoa·여자친구/남자친구·홈스테이 제목·내부 메모 「사용자 지시 2026-11-03」) · L2 남은 106낱말 보충 편 · L3 40편 · L2 60편 Gemini 검수 대기열 · 실전연습 9주제 검수 → 챗리쉬.
- 주의: `pkill -f script_publish` 금지 — 같은 이름의 프로세스가 다른 언어 세션 것(ar·fr·hu·pl·ru·tr·zh)이다.

## 12-03 밤 — 새 회화 100편 넣고 빌드 244
- L3 40편을 새로 써서(Claude, `data/review/write/shadow/src_*_L3.py`) L2 60편과 함께 앱 남부 회화에 넣었다(`tools/shadow_to_app_vi.py`, 편 id `r1_l2_*`·`r1_l3_*`, 서버 원고 rev 58). 빌드 244 = https://apps.talkverse.uk/qPapz/958 , TestFlight 2612032033.
- 젬마 바꿔쓰기는 돌리지 않는다(사용자 「하지말랬다」). 「친구」 L3 7편에 받아 둔 para_raw 는 쓰지 않았다.
- 남은 것: ① 새 100편은 북부판이 없다 ② 음성이 없어 기기 음성으로 읽힌다(음성 작업은 멈춤 상태) ③ 독음은 규칙으로 붙인 것(`read_auto.json` 370낱말)이라 검수 필요 ④ 줄 감정은 문장 끝 모양으로만 붙임 ⑤ (성조 연습 옛 대사는 12-03 밤 고침 — 앱에는 다음 빌드부터) — 성조 연습 자료에 옛 대사 「Một hai ba, dô!」가 남음(술자리 편을 고쳐 쓴 뒤 자료를 다시 만들지 않음) ⑥ L2 37편·L3 낱말 282개가 아직 회화에 없음.

## 12-03 밤 2차 — 새 L3 20편 · 빌드 246
- L3 남은 상황 20편 추가(모두 120편), 서버 rev 59, 커밋 6ef21251·18da2f27, 빌드 246(https://apps.talkverse.uk/qPapz/965, TestFlight 2612032219). 커버 L2 85.1% · L3 83.2%.
- 음성 대기 표 `~/talkverse/train/moss_pending/vi.tsv`(새 120편 + 고친 대사 줄, 북부 편은 id 뒤 `@north`). 새 편은 음성 없이 기기 TTS(기기 확인 안 함).
- 남은 것: 새 편 북부판 없음, 독음은 규칙 생성이라 검토 필요, 음성·번역은 멈춤.

## 12-04 00시 — 번역 중지 상태(uk 가 전한 「토큰 없음」)
- ① 화면 문구 번역표 반영 끝(63ba8c05, MENU_DONE.tsv). 서버 원고에는 아직 안 올림.
- ② 뜻풀이: en·ja·zh-Hant·th 11,851문장 완료, id 도 d1·d2 완료, es 는 c1~c3·d1 만. 남음: es c4~c8·d2, ms fil my km lo hi uz kk mn pt de fr it nl 전체. 서버 올리기(`tools/i18n/pack_content.py --upload`, `tools/script_publish.py --publish`)·빌드·TR_DONE.tsv 안 함. 다시 시작은 사용자가 말할 때.
- id 는 c6~c8 몫이 원래 없었는지 pack 결과(문장 수)를 올리기 전에 확인할 것.
- 12-21 18:05 문법 세션(3090 MOSS, 사용자 「모두 진행해」 12-21): 필수 회화 5/5편 음성 만들어 서버에 올림(후처리 2단계). 작업 폴더 ~/tts_work/_moss3090_1221/vin — audio_vin.json 은 vi 세션이 받아쓰기 확인 뒤 커밋
