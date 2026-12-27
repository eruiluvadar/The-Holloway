# The Holloway
# Copyright (C) 2026 Ilúvatar
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

import json, pathlib, time, urllib.parse, urllib.request, re, sys, html
D = pathlib.Path(__file__).resolve().parent.parent; OUT = D / "data/assets/events"; REC = D / "data/event_picture_credits.json"; UA = {"User-Agent": "EventPictureFetcher/1.0 (generic script)"}
def get(u, n=0):
    try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read()
    except urllib.error.HTTPError as e:
        if e.code in (429, 503) and n < 40: k = min(60, max(5, int(e.headers.get("Retry-After") or 0))); print("asked to wait", k, "s", e.code, u[:60], flush=True); time.sleep(k); return get(u, n + 1)
        raise
    except OSError as z:
        if n < 12: time.sleep(4 * (n + 1)); return get(u, n + 1)
        raise
MEM = D / "work/pic_answers.json"; mem = json.load(open(MEM)) if MEM.exists() else {}
def api(host, **q):
    k = json.dumps(q, sort_keys=True)
    if k not in mem: mem[k] = json.loads(get(f"https://{host}/w/api.php?" + urllib.parse.urlencode(dict(format="json", formatversion=2, **q)))); MEM.write_text(json.dumps(mem)); print("asked", len(mem), flush=True); time.sleep(6)
    return mem[k]
E = [e for f in sorted(D.glob("events_*/*.json")) for e in json.load(open(f, encoding="utf-8"))]; import ww1_offensives, ww1_campaigns, ww1_rails, ww1_endings; E += [dict(id=e['id'], article=e['article']) for q in (ww1_campaigns, ww1_rails, ww1_endings) for e in q.build({x['who'] for x in q.build({'GER','AUH','FRA','GBR','RUS','OTT','ITA','SER','BEL','ROM','BUL','GRE','USA'})})]; E += [dict(id=o[0], article=o[-1]) for o in ww1_offensives.O]; rec = json.load(open(REC)) if REC.exists() else {}
T = sorted({e["article"] for e in E}); img = {}
for i in range(0, len(T), 50):
    r = api("en.wikipedia.org", action="query", prop="pageimages", piprop="name", pilicense="free", pilimit=50, redirects=1, titles="|".join(T[i:i + 50])).get("query", {}); back = {}
    for k in ("normalized", "redirects"):
        for x in r.get(k, []): back[x["to"]] = back.get(x["from"], x["from"]);
    for p in r.get("pages", []):
        if p.get("pageimage"): img[back.get(p["title"], p["title"])] = img[p["title"]] = "File:" + p["pageimage"].replace("_", " ")
    time.sleep(1)
print("articles", len(T), "with a free picture", sum(t in img for t in T), flush=True); F = sorted({img[t] for t in T if t in img}); info = {}
for i in range(0, len(F), 40):
    for p in api("en.wikipedia.org", action="query", prop="imageinfo", iiprop="url|extmetadata|mime", iiurlwidth=500, titles="|".join(F[i:i + 40]))["query"]["pages"]:
        if p.get("imageinfo"): info[p["title"]] = p["imageinfo"][0]
    time.sleep(1)
from concurrent.futures import ThreadPoolExecutor
for n_, t_ in (("kerensky", "Alexander Kerensky"), ("ebert", "Friedrich Ebert"), ("charles", "Charles I of Austria"), ("renner", "Karl Renner"), ("mehmed_vi", "Mehmed VI"), ("obregon", "Álvaro Obregón"), ("hussein_kamel", "Hussein Kamel of Egypt"), ("fuad", "Fuad I of Egypt"), ("harding", "Warren G. Harding"), ("coolidge", "Calvin Coolidge"), ("deschanel", "Paul Deschanel"), ("millerand", "Alexandre Millerand"), ("ferdinand_romania", "Ferdinand I of Romania"), ("alexander_greece", "Alexander of Greece"), ("constantine_i_greece", "Constantine I of Greece"), ("george_ii_greece", "George II of Greece"), ("boris", "Boris III of Bulgaria"), ("alexander_serbia", "Alexander I of Yugoslavia"), ("li_yuanhong", "Li Yuanhong"), ("li_yuanhong2", "Li Yuanhong"), ("feng_guozhang", "Feng Guozhang"), ("xu_shichang", "Xu Shichang"), ("cao_kun", "Cao Kun"), ("amanullah", "Amanullah Khan"), ("zewditu", "Zewditu"), ("fisher", "Andrew Fisher"), ("hughes", "Billy Hughes"), ("bruce", "Stanley Bruce"), ("meighen", "Arthur Meighen"), ("king_canada", "William Lyon Mackenzie King")):
    if not (D / f"data/assets/portraits/{n_}.jpg").exists():
        try:
            f_ = api("en.wikipedia.org", action="query", prop="pageimages", piprop="thumbnail|name", pilicense="free", pithumbsize=500, titles=t_)["query"]["pages"][0]; (D / f"data/assets/portraits/{n_}.jpg").write_bytes(get(f_["thumbnail"]["source"])); rec["leader_" + n_] = dict(file=f_["pageimage"])
        except Exception as z: print("leader photo", n_, z, flush=True)
tidy = lambda t: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", t or ""))).strip()[:160]; use = {}
for e in E:
    x = info.get(img.get(e["article"]))
    if (OUT / f"{e['id']}.jpg").exists(): continue
    if x and x.get("thumburl") and x["mime"].startswith("image/"): use.setdefault(img[e["article"]], []).append(e["id"])
def one(f):
    x = info[f]
    try: b = get(x["thumburl"])
    except Exception as z: return print("missed", f, z, flush=True)
    m = x.get("extmetadata", {}); time.sleep(1)
    for i in use[f]: (OUT / f"{i}.jpg").write_bytes(b); rec[i] = dict(file=f, author=tidy(m.get("Artist", {}).get("value")), licence=tidy(m.get("LicenseShortName", {}).get("value")), page=x.get("descriptionurl"))
with ThreadPoolExecutor(1) as P:
    for n, _ in enumerate(P.map(one, use), 1):
        if n % 50 == 0: print("pictures", n, "of", len(use), flush=True); REC.write_text(json.dumps(dict(rec), ensure_ascii=False, indent=1))
REC.write_text(json.dumps(rec, ensure_ascii=False, indent=1)); print("done", len(rec), "events have a credited picture", flush=True)
