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

import json, sys, re, datetime, pathlib
D = pathlib.Path(__file__).resolve().parent; TAGS = {l.split("\t")[0] for l in open(D.parent / "tmp/ww1_tags.tsv")}; old = [l.strip().split(" | ") for l in open(D / "existing.txt", encoding="utf-8")]; ids = {o[2] for o in old}; titles = {o[3].lower() for o in old}; every = set(ids)
LIM = dict(stability=(-.12, .08), money=(-250, 250), prestige=(-12, 10), manpower=(-80000, 0)); bad = []; n = 0
for f in sys.argv[1:]:
    try: every |= {e.get('id') for e in json.load(open(f, encoding='utf-8'))}
    except Exception: pass
for f in sys.argv[1:]:
    try: L = json.load(open(f, encoding="utf-8"))
    except Exception as e: bad.append(f"{f}: not valid JSON: {e}"); continue
    for e in L:
        n += 1; i = e.get("id", "?"); p = lambda m: bad.append(f"{pathlib.Path(f).name} {i}: {m}")
        if set(e) - {"id", "date", "who", "title", "text", "article", "source", "disputed", "choices", "need", "after"}: p("unknown key")
        if not re.fullmatch(r"[a-z0-9_]{4,48}", i): p("bad id")
        if i in ids: p("id already used")
        ids.add(i); t = e.get("title", "").strip()
        if t.lower() in titles: p("title already used")
        titles.add(t.lower())
        if not 3 <= len(t) <= 45: p("title length")
        try:
            if not datetime.date(1914, 1, 1) <= datetime.date.fromisoformat(e["date"]) <= datetime.date(1923, 12, 31): p("date out of range")
        except Exception: p("bad date")
        if e.get("who") not in TAGS: p(f"unknown country {e.get('who')}")
        if not 90 <= len(e.get("text", "")) <= 320: p(f"text length {len(e.get('text', ''))}")
        if re.search(r"[—–!]", e.get("text", "") + t): p("dash or exclamation mark")
        if len(e.get("source") or "") < 8 or len(e.get("article") or "") < 3: p("source or article missing")
        c = e.get("choices", [])
        if not 1 <= len(c) <= 3 or sum(bool(x.get("real")) for x in c) != 1: p("choices")
        for x in c:
            if not 2 <= len(x.get("label", "")) <= 48: p("choice label length")
            for k, v in x.get("fx", {}).items():
                if k == "troops":
                    for t in v:
                        if t.get("who") not in TAGS or not 1 <= t.get("n", 0) <= 12 or not 500 <= t.get("men", 0) <= 6500 or len(t.get("at", [])) != 2 or not (-180 <= t["at"][0] <= 180 and -60 <= t["at"][1] <= 80): p(f"troops {t}")
                elif k == "occupy":
                    if v.get("who") not in TAGS or v.get("from") not in TAGS or not 1 <= v.get("n", 0) <= 3 or len(v.get("at", [])) != 2: p("occupy")
                elif k == "opinion":
                    if any(t not in TAGS or abs(q) > 60 for t, q in v.items()): p("opinion")
                elif k not in LIM or not LIM[k][0] <= v <= LIM[k][1]: p(f"effect {k}={v}")
        for q in e.get("after") or []:
            if len(q) != 2 or q[0] not in every or not isinstance(q[1], int): p(f"after {q}")
        for q in e.get("need") or []:
            z = q.split(":")
            if len(z) != 3 or z[0] != "war" or z[1] not in TAGS or z[2] not in TAGS: p("need")
print("events", n, "|", "OK" if not bad else f"{len(bad)} problems\n" + "\n".join(bad[:60])); sys.exit(bool(bad))
