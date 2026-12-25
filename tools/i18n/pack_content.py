#!/usr/bin/env python3
"""학습 자료 뜻풀이 번역 원고 → 서버 묶음.

  python3 tools/i18n/pack_content.py            # 묶음만 만들어 수를 본다(build/i18n_content/<코드>.json)
  python3 tools/i18n/pack_content.py --upload [--only=en,ja]   # 서버 script/vi/i18n_content/<코드>.json 에 올린다

원고 = data/i18n/content_tr/<코드>/*.json {한국어: 번역}. 앱(lib/core/ui_lang.dart)은 고른 언어의 묶음만 받아
화면 문구 묶음 뒤에 얹는다. 그래서 화면 문구와 같은 키는 뺀다(화면 문구가 이긴다).
`{name}` 이 든 문장은 앱이 이름을 넣은 뒤에 그리므로 틀(t)로 보낸다.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HAN = re.compile('[가-힣ㄱ-ㅎㅏ-ㅣ]')
PH = re.compile(r'\{[^{}]*\}')


def ph_key(x):
    # {낱말|번호} 색칠 표시는 안의 낱말이 번역되므로 번호만 견준다
    return '|' + x.rsplit('|', 1)[1] if '|' in x else x


ONLY = next((a.split('=', 1)[1].split(',') for a in sys.argv if a.startswith('--only=')), None)  # 끝난 언어만 올릴 때 --only=en,ja


# 깔린 앱(빌드 268 까지)의 tr() 는 앞의 그림 글자를 떼기 전에 넓은 틀(「{0}일」「{0}개」)을 먼저 봐서, 이런 글자로 끝나거나
# 숫자·따옴표로 시작하는 제목·팁이 깨진다. 그 글만 화면에 나오는 꼴 그대로 열쇠로 실어 준다(2026-12-26, WORDCHECK2 「차」).
WIDE = re.compile(r'개|일|편|점|줄|초|낱말|묶음|단계|끝|회화| · ')


def composed_src():
    titles, tips = set(), set()
    for f in (ROOT / 'assets/data/dialogues').rglob('*.json'):
        j = json.loads(f.read_text(encoding='utf-8'))
        if 'turns' in j and j.get('title'): titles.add(j['title'])

    def dig(o):
        if isinstance(o, dict):
            for k in ('tip', 'note'):
                if isinstance(o.get(k), str) and o[k]: tips.add(o[k])
            for v in o.values(): dig(v)
        elif isinstance(o, list):
            for v in o: dig(v)
    dig(json.loads((ROOT / 'assets/data/grammar/sense_course.json').read_text(encoding='utf-8')))
    bad = lambda x: WIDE.search(x) or not re.match(r'[가-힣A-Za-zÀ-ỹ]', x)
    return sorted(filter(bad, titles)), sorted(filter(bad, tips))


def composed(s, tpl, titles, tips):
    for x in tips:
        if x in s: s['💡 ' + x] = '💡 ' + s[x]
    for x in titles:
        if x not in s: continue
        for e in ('🗣️', '💘', '🌟', '💬'): s[f'{e} {x}'] = f'{e} {s[x]}'
        for i in (1, 2, 3):
            if '{0} · {1}단계' in tpl: s[f'{x} · {i}단계'] = tpl['{0} · {1}단계'].replace('{0}', s[x]).replace('{1}', str(i))


def main():
    ui = set(json.loads((ROOT / 'data/i18n/ui_src.json').read_text(encoding='utf-8'))['s'])
    # 낱말 뜻(절벽 단어·빈도 단어) — 화면 문구와 한국어가 겹치면 "c" 칸에 따로 실어 낱말 화면에서 먼저 쓴다(「이」= Teeth / this)
    words = {'말'}  # 깔린 앱의 옛 낱말표가 아직 찾는 열쇠(2026-12-26 「말 (하는 말)」「말 (동물)」로 가름)
    for f in ('cliff/words_vi.json', 'freq/freq_vi.json', 'freq/conv_words_vi.json', 'words/vi_conv_words.json', 'wordsets/csat_vi.json', 'wordsets/opi_vi.json'):
        j = json.loads((ROOT / 'assets/data' / f).read_text(encoding='utf-8'))
        for w in (j.get('words') or j.get('entries') or [w for u in j.get('units') or [] for w in u['words']]):
            if isinstance(w, dict) and w.get('ko'): words.add(w['ko'])

    def dig(o):  # 글자·성조 연습 낱말
        if isinstance(o, dict):
            if isinstance(o.get('ko'), str) and isinstance(o.get('w') or o.get('vi'), str): words.add(o['ko'])
            for v in o.values(): dig(v)
        elif isinstance(o, list):
            for v in o: dig(v)
    for f in ('alphabet/vi_sounds.json', 'tone_drill.json'):
        dig(json.loads((ROOT / 'assets/data' / f).read_text(encoding='utf-8')))
    titles, tips = composed_src()
    ui_t = {p.stem: dict(json.loads(p.read_text(encoding='utf-8')).get('t') or []) for p in (ROOT / 'assets/data/i18n').glob('*.json')}
    out_dir = ROOT / 'build/i18n_content'
    out_dir.mkdir(parents=True, exist_ok=True)
    for d in sorted((ROOT / 'data/i18n/content_tr').iterdir()):
        if not d.is_dir(): continue
        if ONLY and d.name not in ONLY: continue
        s, t, c, empty, han, ph = {}, [], {}, 0, 0, 0
        for p in sorted(d.glob('*.json')):
            for ko, tr in json.loads(p.read_text(encoding='utf-8')).items():
                if not tr: empty += 1; continue
                if HAN.search(PH.sub('', tr)): han += 1; continue
                if sorted(map(ph_key, PH.findall(ko))) != sorted(map(ph_key, PH.findall(tr))): ph += 1; continue
                if ko in ui:
                    if ko in words: c[ko] = tr
                    continue
                if '{name}' in ko:
                    t.append([ko.replace('{name}', '{0}'), tr.replace('{name}', '{0}')])
                else:
                    s[ko] = tr
        composed(s, ui_t[d.name] if d.name in ui_t else {}, titles, tips)
        f = out_dir / f'{d.name}.json'
        f.write_text(json.dumps({'s': s, 't': t, 'c': c}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
        print(f'{d.name}: 문장 {len(s)} · 겹친 낱말 뜻 {len(c)} · 이름 틀 {len(t)} · 빈 값 {empty} · 한글 남아 뺌 {han} · 자리표 달라 뺌 {ph} · {f.stat().st_size // 1024}KB')
        if '--upload' in sys.argv:
            r = subprocess.run(['npx', '-y', 'wrangler@4', 'r2', 'object', 'put', f'talkverse-art/script/vi/i18n_content/{d.name}.json', '--file', str(f),
                                '--content-type', 'application/json; charset=utf-8', '--remote'], cwd=ROOT, capture_output=True, text=True)
            if r.returncode != 0: sys.exit(f'올리기 실패 {d.name}\n{r.stdout[-300:]}{r.stderr[-300:]}')
            print('  올림')


if __name__ == '__main__':
    main()
