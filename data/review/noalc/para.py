import json, urllib.request, sys
D = json.load(open('data/review/noalc/draft.json')); out = {}
for k, e in D.items():
    nums = e.get('only') or list(range(1, len(e['turns']) + 1))
    lines = '\n'.join(f"{n}. {t[0]}: {t[1]}" for n, t in zip(nums, e['turns']))
    msg = ("Đây là một đoạn hội thoại tiếng Việt giọng miền Nam (Sài Gòn) cho người học. Tình huống: " + e['scene'] + " (tiếng Hàn).\n"
           "Với MỖI câu, hãy viết 2 cách nói khác: cùng nghĩa, cùng giọng thân mật miền Nam, cùng cách xưng hô, độ dài và độ khó tương đương. Chỉ dùng tiếng Việt. Nếu câu gốc có chỗ sai hoặc không tự nhiên thì sửa trong cách nói mới.\n"
           'Chỉ trả về JSON, không giải thích: [{"n":1,"v":["…","…"]}, …]\n\n' + lines)
    body = json.dumps({'model': 'gemma4:31b-it-qat', 'stream': False, 'think': False, 'options': {'temperature': 0.7, 'num_ctx': 4096}, 'messages': [{'role': 'user', 'content': msg}]}).encode()
    r = json.loads(urllib.request.urlopen(urllib.request.Request('http://100.84.94.23:11434/api/chat', body, {'Content-Type': 'application/json'}), timeout=1800).read())
    c = r['message']['content']; out[k] = json.loads(c[c.index('['):c.rindex(']') + 1]); print(k, len(out[k]), flush=True)
    json.dump(out, open('data/review/noalc/para.json', 'w'), ensure_ascii=False, indent=1)
