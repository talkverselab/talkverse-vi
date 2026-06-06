# Longform — 앱 정보구조(IA) 설계

> 영어를 **길게 만들고(Embedding)** **끊어 듣는(Juncture Signal)** 두 축으로 훈련하는 앱.
> 톤앤매너·구조 레퍼런스: withdaydream.com

---

## 0. 핵심 모델 (모든 화면의 근거)

| 축 | 용어 | 무엇 | 하위 요소 |
|---|---|---|---|
| 만들기 Production | **Embedding** | 명사 뒤로 정보를 이어 붙여 문장을 늘림 | 관계절 · 분사 · 전치사구 · 동격 |
| 듣기 Reception | **Juncture Signal** | 끊어 듣게 하는 운율 신호 | ① Pause ② Lengthening ③ Pitch reset |

제품 루프: **도메인 고정 → Jargon 선학습(RAM 비우기) → Juncture Signal 듣기 → Embedding 재조립**

---

## 1. 사이트맵 (daydream 구조 매핑)

```
/                 Home  — 랜딩 (문제→advantage→방법론→고민질문→결과→라이브러리→저널)
/method           Method — 방법론 상세 (Embedding + Juncture Signal + 연구 근거)
/practice         Practice — 도메인·Playbook 라이브러리 (= daydream "Browse the library")
/practice/:domain/:talk   연습 화면 (현재 practice.html을 일반화)
/library          Library — 연구 노트 / 저널 글
/diagnose         진단 — 레벨 테스트(어느 칼집을 못 듣는지 측정)
/journal          Journal — 구독
```

**Nav**: Method · Practice · Library · 진단 · [CTA: 무료 체험]

---

## 2. 페이지별 구성

### / (Home) — daydream 아크 그대로
1. **Hero** — 문제 선언: "긴 영어는 안 들린다" + 한 줄 advantage("Embedding으로 잇고 Juncture Signal로 끊어 듣는다") + CTA(체험)
2. **근거 띠 (social proof)** — Gibson·Futrell·Coupé·Christiansen 연구 인용 (로고 대신 연구)
3. **Operating model** — 방법론 2축 카드
4. **"이게 안 되시죠?" 고민 질문 리스트** ← daydream의 킬러 패턴
   - "원어민은 왜 안 끊고 계속 말하지?"
   - "that·who가 생략되면 어디서 끊을지 모르겠어요"
   - "단어는 아는데 문장이 길어지면 무너져요"
   - "전문용어(jargon) 때문에 정신없어서 구조가 안 들려요"
   - 각 질문 → 우리 기능으로 연결
5. **The results** — 학습 성과 수치 (듣기 정확도, 한 호흡 문장 길이↑) *(프로토타입 단계엔 가설/목표치)*
6. **CTA 밴드** — 무료 레벨 진단 / 연습 체험
7. **Browse the library** — 도메인 Playbook 카드 (책등 모티프)
8. **Join the journal** — 구독

### /method
- Embedding 4도구 (홈의 "6가지 장치" 흡수·정리)
- Juncture Signal 3신호 + 강세박자 사각지대
- DLM · right-branching · 작업기억 근거
- (현재 홈의 why/devices/dlm/signals/glossary 섹션이 여기로 이동·정리)

### /practice (라이브러리)
- 도메인 그리드: 🌱 자기계발(첫 출시) · 💼 비즈니스 · 🔬 과학 · 🧠 심리 …
- 도메인 클릭 → Playbook(talk) 목록 → 연습 화면

### /practice/:domain/:talk (연습 화면 — 핵심)
**4단계 루프** (현재 practice.html을 정식화):
1. **Jargon 선학습** — 이 talk의 핵심어 카드 (RAM 비우기)
2. **Listen** — 영상 재생, Juncture Signal마다 자동 정지 → 신호·embedding 주석 → 계속
3. **Reassemble** — 전체 문장에서 청크가 어떤 embedding으로 이어졌는지 복기 (회상 퀴즈)
4. **한 호흡 듣기** — 정지 없이 통으로 다시 듣기 (유창성 체크) + 점수

### /diagnose
- 짧은 청취 → "어느 신호(Pause/Lengthening/Pitch reset)·어느 embedding을 못 잡는가" 진단 → 추천 Playbook

---

## 3. 콘텐츠 데이터 모델 (앱 백본)

```
Domain { slug, name, emoji, desc, talks[] }
 └ Talk { title, speaker, source, youtubeId, licenseNote,
          jargon[ {term, ko, note} ],
          sentences[] }
     └ Sentence { en, ko,
                  chunks[] }                 // = 칼집 단위
         └ Chunk { en, ko, role,
                   tEnd,                      // 정지 시각(초)
                   signals[ Pause|Lengthening|PitchReset ],
                   embed: 관계절|분사|전치사구|동격|null,
                   note, next }
```

→ practice.html의 `MARKS` 배열이 곧 `Sentence.chunks`. 콘텐츠 = 이 JSON을 채우는 일.

---

## 4. daydream → Longform 매핑 요약

| daydream | Longform |
|---|---|
| SEO is hard to win | 긴 영어는 안 들린다 |
| methodology + agents + experts | Embedding + Juncture Signal + 연구 |
| Trusted by 로고 | 연구 근거 띠 |
| Operating model | 방법론 2축 |
| "See how we get it done" 고민질문 | 학습자 페인포인트 질문 |
| The results (트래픽) | 듣기 성과 수치 |
| strategy audit | 무료 레벨 진단 |
| Browse the library (Playbooks) | 도메인 Playbook |
| Join the journal | 구독 |

---

## 5. 빌드 로드맵

1. **(지금) IA 확정** ← 이 문서
2. 디자인 시스템 토큰화 (daydream 톤: paper #FFFFFB, ink, sky, Raleway, pill, button-primary)
3. Home 리디자인 (아크 적용) + Method로 개념 섹션 이동
4. Practice 라이브러리 + 연습 화면 정식화 (콘텐츠 JSON 분리)
5. 자기계발 도메인 콘텐츠 채우기 (Grit 외 2~3개 talk)
6. 진단 / 저널 / 구독
