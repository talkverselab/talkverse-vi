# Longform — 영어, 길게 말하기

영어 문장을 자연스럽게 길게 늘리는 6가지 확장 장치를 가르치는 학습 사이트.
연구(Coupé et al. 2019) 기반 + 한·영 어순 차이(right-branching) 중심.

## 구조

```
en/
├── public/
│   └── index.html  ← 홈페이지 (빌드 불필요, 단일 파일)
├── wrangler.jsonc  ← Cloudflare 정적 서빙 설정
├── .gitignore
└── README.md
```

## 배포 (Cloudflare Worker · assets-only)

git push → Cloudflare Workers Build 가 `wrangler deploy` 실행 → 자동 배포.
- Deploy command: `npx wrangler deploy`
- 서빙 폴더: `public/` (wrangler.jsonc 의 `assets.directory`)

## 로컬 미리보기

`public/index.html`을 브라우저로 바로 열면 됩니다.
