# -*- coding: utf-8 -*-
"""
Grab — 링크 → 학습 콘텐츠 준비기 (모든 언어).

  python tools/prepare_link.py <유튜브 URL | 로컬 mp4> [--lang ja] [--start S] [--end S] [--audio] [--title T]

언어: 기본 자동(영상의 원어 자막 = *-orig, 없으면 yt-dlp language, 없으면 whisper 감지). --lang 으로 강제.
      영어·일본어·중국어·한국어·독/프/스/이/포 … spaCy 모델이 있는 언어는 구문 관절까지, 그 외는 문장경계만.

동작
  유튜브(watch / youtu.be / shorts / embed / live)
    - 영상은 내려받지 않는다. 앱은 유튜브 IFrame Player 로 유튜브에서 직접 재생(저작권 안전).
    - 자막(json3)만 받아 단어 타이밍 → 칼집 분석. 자동자막(en-orig/en)이 있으면 단어 단위,
      수동자막만 있으면 줄 단위를 균등 배분(근사).
    - --audio : 운율(피치 리셋·정확한 길이) 까지 보려면 오디오를 내려받아 faster-whisper+librosa 로 분석.
               (개인 학습용. 유튜브 약관상 미디어 다운로드는 사용자 책임 → 기본 OFF)
  인스타그램 릴스 / 기타
    - 재생 제어 가능한 임베드 API 가 없어 지원 불가 → 안내만 출력.
  로컬 mp4/m4a
    - 오디오 분석(whisper). 앱에는 개인 학습용 번들로만.

출력
  app/content/<id>.json           (앱 플레이어가 읽는 스키마)
  app/content/library.json        (라이브러리 목록, 앱 '영상' 탭)
"""
import argparse, json, os, re, sys, glob, datetime, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CONTENT = os.path.join(ROOT, "app", "content")
CACHE = os.path.join(ROOT, "media", "cache")
sys.path.insert(0, HERE)
import juncture_core as jc

YT_PATTERNS = [
    r"(?:youtube\.com|youtube-nocookie\.com)/(?:watch\?(?:.*&)?v=|shorts/|embed/|live/|v/)([A-Za-z0-9_-]{11})",
    r"youtu\.be/([A-Za-z0-9_-]{11})",
]
def parse_source(s):
    s = s.strip()
    for p in YT_PATTERNS:
        m = re.search(p, s)
        if m: return {"kind": "youtube", "id": m.group(1)}
    if re.search(r"instagram\.com/(reels?|p|tv)/", s):
        return {"kind": "instagram", "id": None}
    if re.search(r"(tiktok\.com|facebook\.com|fb\.watch)", s):
        return {"kind": "unsupported", "id": None}
    if os.path.exists(s):
        return {"kind": "local", "id": re.sub(r"[^A-Za-z0-9_-]", "_", os.path.splitext(os.path.basename(s))[0]), "path": os.path.abspath(s)}
    return {"kind": "unknown", "id": None}

def yt_info_and_caps(vid, want_audio, lang=None):
    """1) 정보만 조회 → 원어 판단  2) 그 언어의 자막(json3)만 다운로드 (+옵션 오디오)."""
    import yt_dlp
    url = "https://www.youtube.com/watch?v=" + vid
    base = {"quiet": True, "no_warnings": True, "noplaylist": True}
    with yt_dlp.YoutubeDL(dict(base, skip_download=True)) as y:
        info = y.extract_info(url, download=False)
    manual = set(info.get("subtitles") or {}); auto = set(info.get("automatic_captions") or {})
    if not lang:
        orig = [k for k in auto if k.endswith("-orig")]
        if orig: lang = jc.base_lang(orig[0][:-5])
        elif info.get("language"): lang = jc.base_lang(info["language"])
        elif manual: lang = jc.base_lang(sorted(manual)[0])
        elif auto: lang = jc.base_lang(sorted(auto)[0])
        else: lang = "en"
    # 필요한 트랙만: 원어 자동자막(-orig, 단어 타이밍) + 같은 언어 수동자막(구두점) + 지역 변형
    want = [k for k in (manual | auto) if jc.base_lang(k) == lang and not k.endswith(("-live_chat",))]
    want = sorted(set(want), key=lambda k: (not k.endswith("-orig"), len(k)))[:4]
    tmp = tempfile.mkdtemp(prefix="grab_")
    opts = dict(base, skip_download=not want_audio, writeautomaticsub=True, writesubtitles=True,
                subtitleslangs=want or [lang], subtitlesformat="json3",
                outtmpl=os.path.join(tmp, "cap.%(ext)s"))
    if want_audio:
        os.makedirs(CACHE, exist_ok=True)
        opts.update({"format": "bestaudio[ext=m4a]/bestaudio/best",
                     "outtmpl": os.path.join(CACHE, vid + ".%(ext)s")})
    caps = {}
    if want or want_audio:
        with yt_dlp.YoutubeDL(opts) as y:
            try: y.download([url])
            except Exception as e: print("      (자막/오디오 다운로드 일부 실패: %s)" % e)
    capdir = CACHE if want_audio else tmp
    for f in glob.glob(os.path.join(capdir, ("%s.*.json3" % vid) if want_audio else "cap.*.json3")):
        lg = f.split(".")[-2]
        try: caps[lg] = json.load(open(f, encoding="utf-8"))
        except Exception: pass
        if want_audio: os.remove(f)
    audio_path = None
    if want_audio:
        for f in glob.glob(os.path.join(CACHE, vid + ".*")):
            if not f.endswith(".json3"): audio_path = f
    info["_lang"] = lang; info["_tracks"] = sorted(manual | auto)
    return info, caps, audio_path

def is_wordlevel(j):
    return any(len(e.get("segs", [])) > 1 for e in j.get("events", []))

def detect_lang(caps, info, forced=None):
    return jc.base_lang(forced) if forced else info.get("_lang", "en")

def pick_caption(caps, lang):
    """해당 언어의 자막 중 단어 타이밍이 있는 자동자막 우선. returns (key, json, wordlevel, manual_json)"""
    keys = [k for k in caps if jc.base_lang(k) == lang]
    keys.sort(key=lambda k: (not k.endswith("-orig"), not is_wordlevel(caps[k]), len(k)))
    word = next((k for k in keys if is_wordlevel(caps[k])), None)
    line = next((k for k in keys if not is_wordlevel(caps[k])), None)
    if word: return word, caps[word], True, (caps[line] if line else None)
    if line: return line, caps[line], False, None
    return None, None, False, None

def load_audio(path, t0=0.0, t1=None):
    from faster_whisper.audio import decode_audio
    a = decode_audio(path, sampling_rate=jc.SR)
    dur = len(a)/jc.SR
    a0 = int(t0*jc.SR); a1 = int(t1*jc.SR) if t1 else len(a)
    return a[a0:a1], dur

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src", help="유튜브 URL 또는 로컬 미디어 파일")
    ap.add_argument("--start", type=float, default=0.0, help="분석 시작(초)")
    ap.add_argument("--end", type=float, default=None, help="분석 끝(초)")
    ap.add_argument("--audio", action="store_true", help="오디오까지 받아 운율(피치) 분석")
    ap.add_argument("--title", default=None)
    ap.add_argument("--lang", default=None, help="언어 강제 (en, ja, zh, ko, ...) — 기본 자동")
    ap.add_argument("--model", default=None, help="faster-whisper 모델 (기본: en=base.en, 그 외 base)")
    a = ap.parse_args()

    src = parse_source(a.src)
    if src["kind"] == "instagram":
        print("[x] 인스타그램 릴스는 앱 안에서 재생 제어(정지/이동)가 가능한 공개 임베드 API 가 없어 지원하지 않습니다.\n"
              "    같은 영상이 유튜브 Shorts 에도 올라와 있으면 그 링크를 넣어 주세요.")
        sys.exit(2)
    if src["kind"] in ("unsupported", "unknown"):
        print("[x] 지원하지 않는 링크입니다. 유튜브(watch/shorts/youtu.be) 링크나 로컬 mp4 를 넣어 주세요.")
        sys.exit(2)

    os.makedirs(CONTENT, exist_ok=True)
    item = {"id": src["id"], "kind": src["kind"], "prepared_at": datetime.datetime.now().isoformat(timespec="seconds")}
    words = None; audio = None; total = None; lang = a.lang and jc.base_lang(a.lang)

    if src["kind"] == "youtube":
        print(f"[1/3] 유튜브 정보·자막 가져오기 (id={src['id']}, audio={'on' if a.audio else 'off'})", flush=True)
        info, caps, audio_path = yt_info_and_caps(src["id"], a.audio, lang)
        lang = detect_lang(caps, info, a.lang)
        print(f"      언어: {lang}  (받은 자막: {', '.join(sorted(caps)) or '없음'} / 영상 트랙 {len(info.get('_tracks', []))}개)", flush=True)
        item.update({"title": a.title or info.get("title"), "channel": info.get("uploader") or info.get("channel"),
                     "thumb": f"https://i.ytimg.com/vi/{src['id']}/hqdefault.jpg",
                     "url": f"https://www.youtube.com/watch?v={src['id']}",
                     "duration": info.get("duration")})
        total = info.get("duration")
        ckey, cap, wordlevel, manual = pick_caption(caps, lang)
        if a.audio and audio_path:
            print("[2/3] 오디오 디코드 + 전사(faster-whisper)…", flush=True)
            audio, dur = load_audio(audio_path, a.start, a.end)
            words, lang = jc.words_from_audio(audio, a.model, lang)
            for w in words: w["start"] = round(w["start"]+a.start, 3); w["end"] = round(w["end"]+a.start, 3)
            item["words_from"] = "whisper"
        elif cap is not None:
            print(f"[2/3] 자막({ckey}, {'단어' if wordlevel else '줄'} 단위) → 단어 타이밍", flush=True)
            words = jc.words_from_json3(cap, a.start, a.end, lang)
            item["words_from"] = f"captions:{ckey}:{'word' if wordlevel else 'line'}"
            # 자동자막엔 구두점이 없어 문장경계를 못 잡음 → 같은 언어 수동자막이 있으면 구두점을 옮긴다
            if wordlevel and manual is not None:
                jc.transfer_punct(words, jc.json3_text(manual), lang); item["words_from"] += "+punct"
        else:
            print(f"[x] '{lang}' 자막이 없는 영상입니다. --audio 로 전사하거나 --lang 으로 다른 언어를 지정해 주세요.")
            sys.exit(3)
    else:  # local
        print(f"[1/3] 로컬 오디오 디코드: {src['path']}", flush=True)
        audio, dur = load_audio(src["path"], a.start, a.end); total = dur
        rel = os.path.relpath(src["path"], os.path.join(ROOT, "app")).replace("\\", "/")
        item.update({"title": a.title or os.path.basename(src["path"]), "src": rel, "duration": round(dur, 3)})
        print("[2/3] 전사(faster-whisper)…", flush=True)
        words, lang = jc.words_from_audio(audio, a.model, lang)
        print(f"      언어: {lang}", flush=True)
        for w in words: w["start"] = round(w["start"]+a.start, 3); w["end"] = round(w["end"]+a.start, 3)
        item["words_from"] = "whisper"

    if not words:
        print("[x] 단어를 얻지 못했습니다."); sys.exit(3)
    print(f"[3/3] 칼집 분석 ({len(words)} 단어, lang={lang})…", flush=True)
    item["lang"] = lang
    # 오디오 컨투어는 절대시간이 되도록 t 에 start 오프셋
    out = jc.analyze(words, audio, duration=total, lang=lang)
    if out.get("contour") and a.start:
        out["contour"]["t"] = [round(t + a.start, 3) for t in out["contour"]["t"]]
    out["source"] = {k: item[k] for k in item if k in ("kind", "id", "title", "channel", "thumb", "url", "src", "lang")}
    out["range"] = [a.start, a.end if a.end is not None else out["duration"]]
    if src["kind"] == "local": out["video"] = item["src"]

    path = os.path.join(CONTENT, item["id"] + ".json")
    with open(path, "w", encoding="utf-8") as f: json.dump(out, f, ensure_ascii=False, indent=1)
    item.update({"file": f"content/{item['id']}.json", "range": out["range"],
                 "seams": len(out["seams"]), "chunks": len(out["chunks"]),
                 "prosody": "audio" if audio is not None else "timing"})

    libp = os.path.join(CONTENT, "library.json")
    lib = json.load(open(libp, encoding="utf-8")) if os.path.exists(libp) else {"items": []}
    lib["items"] = [x for x in lib["items"] if x["id"] != item["id"]]
    lib["items"].insert(0, item)
    with open(libp, "w", encoding="utf-8") as f: json.dump(lib, f, ensure_ascii=False, indent=1)

    print(f"\n[ok] {os.path.relpath(path, ROOT)}  (library: {len(lib['items'])} items)")
    jc.report(out)
    print("\n  --- 청크 ---")
    for ch in out["chunks"]: print(f"   [{ch['start']:6.2f}-{ch['end']:6.2f}] {ch['text']}")

if __name__ == "__main__":
    main()
