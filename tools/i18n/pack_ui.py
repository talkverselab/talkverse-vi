#!/usr/bin/env python3
"""화면 문구 번역 묶음 만들기 — data/i18n/tr/<코드>.json(번역 원고) → assets/data/i18n/<코드>.json(앱·서버 원고).

  python3 tools/i18n/pack_ui.py          # 검사하고 묶음을 쓴다

검사: 원본(data/i18n/ui_src.json)에 없는 키는 버리고, 자리표가 원문과 다른 틀·한글이 남은 번역은 빼고 알린다(앱에서는 한국어로 나온다).
묶음 형식 {"s": {한국어: 번역}, "t": [[한국어 틀, 번역 틀]]} — 틀은 긴 것부터(먼저 맞는 것을 쓴다).
새 문구가 생기면 tools/i18n/extract_ui.py → 빠진 키만 번역해 tr/<코드>.json 에 더함 → 이 도구 → tools/script_publish.py --publish.
"""
import glob
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HAN = re.compile('[가-힣]')
PH = re.compile(r'\{\d+\}')

# 지금 코드에는 없지만 이미 깔린 앱(안드로이드 268·아이폰 2612251922 까지)이 쓰는 문구 — 묶음은 서버에서 받으므로 빼면 그 앱에 한국어가 나온다
OLD_S = {'그림 내려받는 중', '처음 한 번만 그림을 내려받습니다. 다음부터는 바로 열립니다.', '나중에 — 앱 먼저 열기(뒤에서 계속 받음)'}
OLD_T = {'{0} / {1}   ·   그림 {2}장 · 약 {3}MB'}


def name_templates(code):
    """이름이 든 회화 문장 틀 — 깔린 앱(268·2612251922 까지)은 영어 뜻풀이 틀을 고른 언어 틀보다 먼저 써서 영어로 나온다.
    화면 문구 묶음은 그보다 먼저 읽으므로 고른 언어 틀을 여기에도 싣는다(2026-12-26)."""
    out = {}
    for p in sorted((ROOT / 'data/i18n/content_tr' / code).glob('*.json')):
        for ko, tr in json.loads(p.read_text(encoding='utf-8')).items():
            if '{name}' in ko and tr and '{name}' in tr and not HAN.search(tr):
                out[ko.replace('{name}', '{0}')] = tr.replace('{name}', '{0}')
    return [[k, v] for k, v in out.items()]


def main():
    DAYS = json.loads((ROOT / 'data/i18n/extra_days.json').read_text(encoding='utf-8'))
    src = json.loads((ROOT / 'data/i18n/ui_src.json').read_text(encoding='utf-8'))
    S, T = set(src['s']) | OLD_S, set(src['t']) | OLD_T
    out_dir = ROOT / 'assets/data/i18n'
    out_dir.mkdir(parents=True, exist_ok=True)
    for p in sorted(glob.glob(str(ROOT / 'data/i18n/tr/*.json'))):
        code = Path(p).stem
        d = json.loads(Path(p).read_text(encoding='utf-8'))
        s = {k: v for k, v in d.get('s', {}).items() if k in S and v and not HAN.search(v) and v != k}
        # 코드 식 안에 있어 뽑히지 않는 문구·뒤에 고친 문구(번역 원고는 옛 키)
        if code in DAYS: s['일(날)'] = DAYS[code]
        old = d.get('s', {}).get('예: Minsu')
        if old and '예: Alex' not in s: s['예: Alex'] = re.sub(r'\S+$', 'Alex', old)
        t, bad = [], 0
        for k, v in d.get('t', {}).items():
            if k not in T or not v: continue
            if sorted(PH.findall(k)) != sorted(PH.findall(v)) or HAN.search(v):
                bad += 1; continue
            t.append([k, v])
        t.sort(key=lambda x: -len(PH.sub('', x[0])))
        t += name_templates(code)
        han = sum(1 for k, v in d.get('s', {}).items() if k in S and v and HAN.search(v))
        (out_dir / f'{code}.json').write_text(json.dumps({'s': s, 't': t}, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
        print(f'{code}: 문장 {len(s)}/{len(S)} · 틀 {len(t)}/{len(T)} · 뺀 틀 {bad} · 한글 남아 뺀 문장 {han}')


if __name__ == '__main__':
    main()
