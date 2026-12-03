# 젬마 바꿔쓰기 지시문 (vi · 남부)

모델 gemma4:31b-it-qat · temperature 0.7 · 한 요청 = 한 편 · 사용자 메시지 하나(시스템 지시 없음).

```
Đây là một đoạn hội thoại tiếng Việt giọng miền Nam (Sài Gòn) cho người học. Tình huống: <편 제목(한국어)>title (tiếng Hàn).
Với MỖI câu, hãy viết 2 cách nói khác: cùng nghĩa, cùng giọng thân mật miền Nam, cùng cách xưng hô, độ dài và độ khó tương đương. Chỉ dùng tiếng Việt.
Chỉ trả về JSON, không giải thích: [{"n":1,"v":["…","…"]}, …]

1. A: <밑글 1>
2. B: <밑글 2>
…
```

보내는 곳은 tools/shadow_build_vi.py `para_one`. 검토 규칙(버린 까닭)은 같은 파일 `bad()` — 다른 글자·북부 말·호칭 다름·인용 빠짐·길이·밑글과 같음·익힐 표현 빠짐, 그리고 사람이 읽고 버린 것(para_drop.json 의 `-조각`)과 고쳐 쓴 것(`=문장`).
