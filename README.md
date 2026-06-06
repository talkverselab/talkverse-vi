# Longform — 영어, 길게 말하기

영어 문장을 자연스럽게 길게 늘리는 6가지 확장 장치를 가르치는 학습 사이트.
연구(Coupé et al. 2019) 기반 + 한·영 어순 차이(right-branching) 중심.

## 구조

```
en/
├── index.html      ← 홈페이지 (빌드 불필요, 단일 파일)
├── .gitignore
└── README.md
```

## 배포

정적 사이트. **Cloudflare Pages** 연동 (git push → 자동 배포).
- Build command: 없음
- Output directory: `/` (루트)

## 로컬 미리보기

`index.html`을 브라우저로 바로 열면 됩니다.
