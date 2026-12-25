#!/usr/bin/env python3
"""말하기 시험 실전연습 원고(data/opi/practice_src.py) → assets/data/opi/practice_vi.json.
한국어가 아닌 화면용(practice_world_src.py) → practice_world_vi.json = {countries, topics(바꿔 끼울 주제, replace)}.
  python3 tools/build_opi_practice_vi.py
틀의 칸·꼴이 보기에 다 있는지 검사하고 앱 자료로 쓴다."""
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ns = {}; exec(open(f'{R}/data/opi/practice_src.py', encoding='utf-8').read(), ns)
REF = re.compile(r'\{(\w+)(?::([^}]+))?\}(?:\[([^\]]+)\])?'); JOSA = {'이/가', '은/는', '을/를', '과/와', '으로/로'}
exec(open(f'{R}/data/opi/practice_world_src.py', encoding='utf-8').read(), ns)
bad = []


def build(T):
    out = []
    for t in T:
        slots = {s['id']: s for s in t['slots']}
        for k in ('basic', 'upgraded'):
            for vi, ko in t[k]:
                for m in re.finditer(r'\{(\w+)\}', vi):
                    if m.group(1) not in slots: bad.append(f"{t['id']} 칸 없음 {m.group(0)}")
                for m in REF.finditer(ko):
                    s = slots.get(m.group(1))
                    if not s: bad.append(f"{t['id']} 칸 없음 {m.group(0)}"); continue
                    if m.group(3) and m.group(3) not in JOSA: bad.append(f"{t['id']} 조사 {m.group(3)}")
                    if m.group(2):
                        if s.get('other'): bad.append(f"{t['id']}.{s['id']} 직접 쓰는 칸에는 꼴을 쓸 수 없음")
                        bad.extend(f"{t['id']}.{s['id']} 꼴 {m.group(2)} 없음: {o[0]}" for o in (s['options'] or []) if m.group(2) not in o[2])
        def slot(s):
            r = {'id': s['id'], 'ask': s['ask']}
            if isinstance(s['options'], str): r['from'] = s['options']
            elif s['options']: r['options'] = [{'ko': a, 'vi': b, **({'f': f} if f else {})} for a, b, f in s['options']]
            if s.get('other'): r['other'] = True
            return r
        out.append({**({'replace': t['replace']} if 'replace' in t else {}), 'id': t['id'], 'group': t['group'], 'title': t['title'], 'q': t['q'], 'slots': [slot(s) for s in t['slots']],
                    'basic': [{'vi': a, 'ko': b} for a, b in t['basic']], 'upgraded': [{'vi': a, 'ko': b} for a, b in t['upgraded']]})
    return out


def city(x):
    a, _, b = x.strip().partition('=')
    return {'ko': a, 'vi': b or a}   # 도시는 로마자 그대로 보인다(번역하지 않음)


out, world = build(ns['T']), build(ns['W'])
countries = [{'ko': a, 'vi': b, **({'langs': c.split()} if c else {}), 'cities': [city(x) for x in d.split(',')]} for a, b, c, d in ns['COUNTRIES']]
if bad:
    sys.exit('\n'.join(bad))
os.makedirs(f'{R}/assets/data/opi', exist_ok=True)
json.dump({'topics': out}, open(f'{R}/assets/data/opi/practice_vi.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('주제', len(out), '문장', sum(len(t['basic']) + len(t['upgraded']) for t in out))
json.dump({'countries': countries, 'topics': world}, open(f'{R}/assets/data/opi/practice_world_vi.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('다른 나라 학습자용 주제', len(world), '나라', len(countries))
