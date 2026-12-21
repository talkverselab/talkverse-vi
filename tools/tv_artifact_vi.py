#!/usr/bin/env python3
"""「베트남어 필수 회화」 한 장짜리 보기 페이지를 만든다(아티팩트용).
  ~/.venvs/vi/bin/python tools/tv_artifact_vi.py <나갈 index.html>
tv_01~05 = 앱 원고(assets/data/dialogues/{south,north}/R1/essential), tv_06~ = data/newdlg/TV/new_20261221.json(아직 앱에 안 넣은 새 편).
한 화면 한 편, 채팅형. 위에서 남부/북부, 남자/여자 판을 바꾼다. 서버에 올리거나 앱 원고를 고치지 않는다."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'tools'))

WHY = {  # 있던 5편의 「고른 까닭」
    'tv_01': '숫자 một~mười 은 값·시간·번호·나이에 다 쓰여서 가장 먼저 입에 붙어야 합니다.',
    'tv_02': '약속을 잡으려면 시(giờ)·분(phút)·반(rưỡi)·몇 분 전(thiếu/kém)을 바로 알아들어야 합니다.',
    'tv_03': '베트남어 요일은 이름이 아니라 번호(thứ hai = 둘째 날)라서 한국어 화자가 하루씩 밀려 헷갈립니다.',
    'tv_04': '값은 ngàn/nghìn·chục·k 로 줄여 말하고 동 단위가 커서, 첫 계산에서 누구나 놀랍니다.',
    'tv_05': '큰 숫자는 세 자리씩(ngàn·triệu·tỷ) 끊어서, 네 자리씩(만·억) 끊는 한국어 화자가 꼭 틀립니다.',
}


def readers():
    try:
        import finalize_vi as F
        from tv_to_app_vi import READ
        D, miss = F.build_dict(), set(); D.update(READ)

        def rd(s, side):
            r = F.reading(s, D, miss)
            return F.north_read(s, r) if side == 'north' else r
        return rd
    except Exception as e:  # 독음 도구가 없으면 독음 없이 만든다
        print('독음 없음:', e); return lambda s, side: ''


def main():
    out = Path(sys.argv[1]); rd = readers(); eps = []
    for n in range(1, 6):
        ep = f'tv_{n:02d}'; S = {}
        for side in ('south', 'north'):
            S[side] = json.load(open(R / f'assets/data/dialogues/{side}/R1/essential/{ep}.json', encoding='utf-8'))
        d = S['south']; turns = []
        for ts, tn in zip(S['south']['turns'], S['north']['turns']):
            t = {'n': ts['num'], 'sp': ts['speaker'], 'ko': ts['ko'], 'note': ts.get('note') or '', 'tw': ts['num'] == d.get('twist')}
            for side, x in (('south', ts), ('north', tn)):
                t[side] = [x['tl'], x.get('rd', '')]
                if x.get('tl_f'): t[side + '_f'] = [x['tl_f'], x.get('rd_f', '')]
            turns.append(t)
        eps.append({'id': ep, 'title': d['title'], 'emoji': d.get('emoji', ''), 'scene': d['scene'].replace('하노이 ', ''), 'why': WHY[ep],
                    'level': d.get('cliff', ''), 'speakers': d['speakers'], 'state': '앱에 있음', 'turns': turns})
    new = json.load(open(R / 'data/newdlg/TV/new_20261221.json', encoding='utf-8'))
    for ep in sorted(k for k in new if k.startswith('tv_')):
        d = new[ep]; turns = []
        for x in d['turns']:
            t = {'n': x['num'], 'sp': x['speaker'], 'ko': x['ko'], 'note': x.get('note') or '', 'tw': x['num'] == d.get('twist')}
            if x.get('ko_f'): t['ko_f'] = x['ko_f']
            for side in ('south', 'north'):
                t[side] = [x[side], rd(x[side].replace('{name}', 'Alex'), side)]
                f = x.get(side + '_f')
                if f and f != x[side]: t[side + '_f'] = [f, rd(f.replace('{name}', 'Stella'), side)]
            turns.append(t)
        eps.append({'id': ep, 'title': d['title'], 'emoji': d.get('emoji', ''), 'scene': d['scene'], 'why': d['why'], 'level': d.get('cliff', ''),
                    'speakers': d['speakers'], 'state': '새로 씀 · ' + ('제미나이 검수 마침' if d.get('reviewed') else '검수 전'), 'turns': turns})
    fix = new.get('_fix_01_05', [])
    data = json.dumps({'eps': eps, 'fix': fix}, ensure_ascii=False).replace('<', '\\u003c')
    out.write_text(PAGE.replace('/*DATA*/', data), encoding='utf-8')
    print('OK', out, len(eps), '편', sum(len(e['turns']) for e in eps), '줄')


PAGE = r'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>베트남어 필수 회화</title>
<meta name="claude:search" content="베트남어 학습 앱의 필수 회화 10편을 한 화면에 한 편씩 채팅 모양으로 보여 주는 검토용 페이지입니다. 편 번호를 눌러 넘기고, 남부·북부 말과 남자·여자 판을 바꿔 가며 베트남어 원문, 한글 독음, 한국어 뜻, 설명을 읽습니다. 편 머리에 주제와 그 주제를 고른 까닭이 있습니다.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;700;800&family=Noto+Sans+KR:wght@400;500;700&display=swap">
<style>
:root{ /* 한 화면 한 편: 위에 편 번호 띠와 판 바꾸개, 아래에 채팅. 학습자 말풍선은 오른쪽 */
  --paper:#f2f6f4; --card:#ffffff; --ink:#15221d; --soft:#5d6f68; --line:#d5dfda;
  --me:#0f6b54; --me-ink:#f3fbf8; --lotus:#b02d63; --note:#fff3d6; --note-ink:#5a4300;
  --vi:"Be Vietnam Pro","Noto Sans KR",system-ui,sans-serif; --ko:"Noto Sans KR","Apple SD Gothic Neo",system-ui,sans-serif;
}
@media (prefers-color-scheme: dark){ :root:not([data-theme="light"]){ color-scheme:dark;
  --paper:#101815; --card:#18231f; --ink:#e6efeb; --soft:#93a69e; --line:#2a3832;
  --me:#1c8a6d; --me-ink:#f3fbf8; --lotus:#ef7fa9; --note:#3a3214; --note-ink:#f2dc9a; } }
:root[data-theme="dark"]{ color-scheme:dark;
  --paper:#101815; --card:#18231f; --ink:#e6efeb; --soft:#93a69e; --line:#2a3832;
  --me:#1c8a6d; --me-ink:#f3fbf8; --lotus:#ef7fa9; --note:#3a3214; --note-ink:#f2dc9a; }
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--paper);color:var(--ink);font-family:var(--ko);font-size:16px;line-height:1.55}
.wrap{max-width:720px;margin:0 auto;padding:16px 16px 48px;display:flex;flex-direction:column;gap:14px}
h1{font-size:22px;margin:4px 0 0;font-weight:700}
.lead{color:var(--soft);font-size:14px;margin:0}
.bar{position:sticky;top:0;z-index:2;background:var(--paper);padding:8px 0;display:flex;flex-direction:column;gap:8px;border-bottom:1px solid var(--line)}
.eps{display:flex;gap:6px;overflow-x:auto;padding-bottom:2px}
.eps button{flex:0 0 auto;min-width:40px;height:40px;border-radius:20px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:700 15px var(--ko);cursor:pointer}
.eps button.new{border-color:var(--lotus)}
.eps button[aria-current="true"]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.sw{display:flex;gap:10px;flex-wrap:wrap}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:var(--card)}
.seg button{border:0;background:none;color:var(--soft);font:500 14px var(--ko);padding:7px 14px;cursor:pointer}
.seg button[aria-pressed="true"]{background:var(--me);color:var(--me-ink)}
button:focus-visible{outline:3px solid var(--lotus);outline-offset:2px}
.head{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;display:flex;flex-direction:column;gap:8px}
.head h2{margin:0;font-size:20px;text-wrap:balance}
.tags{display:flex;gap:6px;flex-wrap:wrap;font-size:12px}
.tag{border:1px solid var(--line);border-radius:999px;padding:2px 10px;color:var(--soft)}
.tag.new{color:var(--lotus);border-color:var(--lotus)}
.head p{margin:0;font-size:14px}
.head .k{color:var(--soft);font-weight:700;margin-right:6px}
.cast{font-size:13px;color:var(--soft)}
.chat{display:flex;flex-direction:column;gap:10px}
.row{display:flex;flex-direction:column;align-items:flex-start;gap:3px;max-width:88%}
.row.me{align-self:flex-end;align-items:flex-end}
.who{font-size:12px;color:var(--soft)}
.bub{background:var(--card);border:1px solid var(--line);border-radius:4px 16px 16px 16px;padding:10px 13px;overflow-wrap:anywhere}
.row.me .bub{background:var(--me);border-color:var(--me);color:var(--me-ink);border-radius:16px 4px 16px 16px}
.row.tw .bub{box-shadow:0 0 0 2px var(--lotus)}
.tl{font:500 17px/1.45 var(--vi)}
.rd{font-size:13px;opacity:.72;margin-top:2px}
.ko{font-size:14px;margin-top:5px;padding-top:5px;border-top:1px dashed color-mix(in srgb,currentColor 28%,transparent)}
.note{background:var(--note);color:var(--note-ink);font-size:13px;border-radius:10px;padding:6px 10px}
.twl{font-size:12px;color:var(--lotus);font-weight:700}
.nav{display:flex;justify-content:space-between;gap:10px}
.nav button{flex:1;padding:12px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:700 15px var(--ko);cursor:pointer}
.nav button:disabled{opacity:.35;cursor:default}
details{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 16px;font-size:14px}
summary{cursor:pointer;font-weight:700}
details li{margin:6px 0}
</style>
</head>
<body>
<div class="wrap">
  <h1>베트남어 필수 회화</h1>
  <p class="lead">베트남어를 배울 때 꼭 걸리는 열 가지를 한 편에 하나씩 담았습니다. 1~5편은 앱에 있는 편이고, 6~10편은 새로 쓴 편입니다.</p>
  <div class="bar">
    <div class="eps" id="eps" role="tablist" aria-label="편 고르기"></div>
    <div class="sw">
      <div class="seg" role="group" aria-label="말씨"><button id="s-south" data-k="side" data-v="south">남부</button><button id="s-north" data-k="side" data-v="north">북부</button></div>
      <div class="seg" role="group" aria-label="학습자"><button id="g-m" data-k="sex" data-v="m">남자 Alex</button><button id="g-f" data-k="sex" data-v="f">여자 Stella</button></div>
      <div class="seg" role="group" aria-label="독음"><button id="r-on" data-k="rd" data-v="1">독음 보기</button><button id="r-off" data-k="rd" data-v="0">숨기기</button></div>
    </div>
  </div>
  <div id="ep"></div>
  <div class="nav"><button id="prev">이전 편</button><button id="next">다음 편</button></div>
  <details><summary>있던 1~5편에서 고칠 곳</summary><ul id="fix"></ul></details>
</div>
<script id="data" type="application/json">/*DATA*/</script>
<script>
const D = JSON.parse(document.getElementById('data').textContent);
const st = {i: 0, side: 'south', sex: 'm', rd: '1'};
const el = (t, c, s) => { const e = document.createElement(t); if (c) e.className = c; if (s != null) e.textContent = s; return e; };
const nm = s => s.replaceAll('{name}', st.sex === 'f' ? 'Stella' : 'Alex');
function hashIndex(){ const m = /^#ep-(\d+)$/.exec(location.hash); const n = m ? +m[1] - 1 : 0; return n >= 0 && n < D.eps.length ? n : 0; }
function draw(){
  const e = D.eps[st.i], box = document.getElementById('ep'); box.replaceChildren();
  const isNew = e.state.startsWith('새로');
  const head = el('section', 'head');
  head.append(el('h2', '', (e.emoji ? e.emoji + ' ' : '') + (st.i + 1) + '편 · ' + e.title));
  const tags = el('div', 'tags'); tags.append(el('span', 'tag' + (isNew ? ' new' : ''), e.state)); if (e.level) tags.append(el('span', 'tag', e.level)); tags.append(el('span', 'tag', e.turns.length + '줄')); head.append(tags);
  const p1 = el('p'); p1.append(el('span', 'k', '고른 까닭'), document.createTextNode(e.why)); head.append(p1);
  const p2 = el('p'); p2.append(el('span', 'k', '장면'), document.createTextNode(e.scene)); head.append(p2);
  head.append(el('div', 'cast', Object.entries(e.speakers).map(([k, v]) => k + ' = ' + (k === 'A' ? '나(' + nm('{name}') + ')' : v)).join(' · ')));
  box.append(head);
  const chat = el('section', 'chat');
  for (const t of e.turns){
    const v = (st.sex === 'f' && t[st.side + '_f']) || t[st.side];
    const row = el('div', 'row' + (t.sp === 'A' ? ' me' : '') + (t.tw ? ' tw' : ''));
    row.append(el('div', 'who', t.n + ' · ' + (t.sp === 'A' ? '나' : (e.speakers[t.sp] || t.sp))));
    const b = el('div', 'bub'); b.append(el('div', 'tl', nm(v[0])));
    if (st.rd === '1' && v[1]) b.append(el('div', 'rd', nm(v[1])));
    b.append(el('div', 'ko', nm((st.sex === 'f' && t.ko_f) || t.ko))); row.append(b);
    if (t.tw) row.append(el('div', 'twl', '반전'));
    if (t.note) row.append(el('div', 'note', t.note));
    chat.append(row);
  }
  box.append(chat);
  document.querySelectorAll('#eps button').forEach((b, i) => b.setAttribute('aria-current', i === st.i));
  document.querySelectorAll('.seg button').forEach(b => b.setAttribute('aria-pressed', st[b.dataset.k] === b.dataset.v));
  document.getElementById('prev').disabled = st.i === 0; document.getElementById('next').disabled = st.i === D.eps.length - 1;
}
function go(i){ if (i < 0 || i >= D.eps.length) return; st.i = i; if (location.hash !== '#ep-' + (i + 1)) location.hash = 'ep-' + (i + 1); draw(); window.scrollTo(0, 0); }
D.eps.forEach((e, i) => { const b = el('button', e.state.startsWith('새로') ? 'new' : '', String(i + 1)); b.title = e.title; b.setAttribute('aria-label', (i + 1) + '편 ' + e.title); b.onclick = () => go(i); document.getElementById('eps').append(b); });
document.querySelectorAll('.seg button').forEach(b => b.onclick = () => { st[b.dataset.k] = b.dataset.v; draw(); });
document.getElementById('prev').onclick = () => go(st.i - 1); document.getElementById('next').onclick = () => go(st.i + 1);
addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(st.i - 1); if (e.key === 'ArrowRight') go(st.i + 1); });
addEventListener('hashchange', () => { st.i = hashIndex(); draw(); });
for (const f of D.fix) document.getElementById('fix').append(el('li', '', f));
if (!D.fix.length) document.querySelector('details').remove();
st.i = hashIndex(); draw();
</script>
</body>
</html>
'''

if __name__ == '__main__':
    main()
