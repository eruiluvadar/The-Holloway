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

import json, sys, time, fcntl, pathlib, datetime, hashlib, urllib.request, urllib.parse, urllib.error
D = pathlib.Path(__file__).resolve().parent.parent; C = D / "tmp/articles"; UA = {"User-Agent": "DateChecker/1.0 (generic script)"}; T0 = time.time(); key = lambda t: C / hashlib.md5(t.encode()).hexdigest()
def text(t):
    f = key(t)
    if f.exists(): return f.read_text("utf-8")
    with open(C / "lock", "w") as k:
        fcntl.flock(k, fcntl.LOCK_EX)
        for n in range(4):
            try:
                p = json.loads(urllib.request.urlopen(urllib.request.Request("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(format="json", formatversion=2, action="query", prop="extracts", explaintext=1, redirects=1, titles=t)), headers=UA), timeout=20).read())["query"]["pages"][0]; s = "MISSING" if p.get("missing") else p.get("extract", ""); f.write_text(s, "utf-8"); time.sleep(1.1); return s
            except urllib.error.HTTPError as e: time.sleep(min(60, int(e.headers.get("Retry-After") or 10)))
            except OSError: time.sleep(5)
    return None
ok = soft = wait = 0; bad = []
for e in json.load(open(sys.argv[1], encoding="utf-8")):
    if time.time() - T0 > 100 and not key(e["article"]).exists(): wait += 1; continue
    p = text(e["article"]); d = datetime.date.fromisoformat(e["date"])
    if p is None: wait += 1; continue
    if p == "MISSING": bad.append(f"{e['id']}: no such article: {e['article']}"); continue
    p = p.replace("\xa0", " "); has = lambda q: any(s in p for s in (f"{q.day} {q.strftime('%B')}", f"{q.strftime('%B')} {q.day},", f"{q.strftime('%B')} {q.day} ", f"{q.strftime('%B')} {q.day}."))
    if has(d): ok += 1
    elif f"{d.strftime('%B')} {d.year}" in p or d.strftime("%B") in p and str(d.year) in p: soft += 1
    else:
        near = [str(d + datetime.timedelta(i)) for i in range(-6, 7) if i and has(d + datetime.timedelta(i))]; bad.append(f"{e['id']} {e['date']}: date not in '{e['article']}'" + (f", it mentions {near}" if near else ""))
print("exact", ok, "| only the month", soft, "| not looked up yet", wait, "(run again)" if wait else "", "| flagged", len(bad)); print("\n".join(bad))
