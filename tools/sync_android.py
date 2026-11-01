# -*- coding: utf-8 -*-
"""
app/ (index.html + content/) → android/app/src/main/assets/web/ 로 동기화.
- 로컬 미디어(media/…)를 참조하는 콘텐츠(kind=local)만 mp4 를 assets/web/media 로 복사하고 경로를 고침.
- 유튜브 콘텐츠는 영상 파일이 없으므로 JSON 만 복사.
"""
import os, shutil, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP  = os.path.join(ROOT, "app")
DST  = os.path.join(ROOT, "android", "app", "src", "main", "assets", "web")

def main():
    os.makedirs(DST, exist_ok=True)
    shutil.copy2(os.path.join(APP, "index.html"), os.path.join(DST, "index.html"))
    cdir = os.path.join(APP, "content"); ddir = os.path.join(DST, "content")
    if os.path.isdir(ddir): shutil.rmtree(ddir)
    os.makedirs(ddir, exist_ok=True)
    n = 0
    for f in glob.glob(os.path.join(cdir, "*.json")):
        j = json.load(open(f, encoding="utf-8"))
        if isinstance(j, dict) and j.get("video", "").startswith("../media/"):
            src = os.path.normpath(os.path.join(APP, j["video"]))
            mdir = os.path.join(DST, "media"); os.makedirs(mdir, exist_ok=True)
            if os.path.exists(src): shutil.copy2(src, os.path.join(mdir, os.path.basename(src)))
            j["video"] = "media/" + os.path.basename(src)
        json.dump(j, open(os.path.join(ddir, os.path.basename(f)), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        n += 1
    # 콘텐츠가 참조하지 않는 번들 영상 정리(유튜브 전환 후 불필요)
    used = {os.path.basename(json.load(open(f, encoding="utf-8")).get("video", "")) for f in glob.glob(os.path.join(ddir, "*.json")) if os.path.basename(f) != "library.json"}
    for v in glob.glob(os.path.join(DST, "media", "*")):
        if os.path.basename(v) not in used: os.remove(v)
    old = os.path.join(DST, "juncture.json")
    if os.path.exists(old): os.remove(old)
    print(f"[ok] synced index.html + {n} content files → {os.path.relpath(DST, ROOT)}")

if __name__ == "__main__":
    main()
