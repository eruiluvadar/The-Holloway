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

import json, pathlib, datetime
SKIP = {"egy_protectorate", "gb_somme", "it_vittorio", "ru_warsaw_lost", "ru_april_theses"}
SAME = {'fr_nivelle': 'off_nivelle', 'de_michael': 'off_michael', 'au_caporetto': 'off_caporetto', 'au_piave': 'off_piave', 'eu_gr_skra': 'bal_skra', 'eu_au_lovcen': 'bal_lovcen', 'eu_be_antwerp': 'west_antwerp', 'am2_saf_khorab': 'eu_af_swa_surrender', 'me_afg_constitution': 'afg_constitution', 'me_afg_soviet': 'afg_soviet_treaty', 'hai_emir_shot': 'me_hai_murder', 'se_kolubara': 'west_kolubara'}
SKIP |= set(SAME)
RUSSIA = ("rus_october", 0, "RUS"); day = datetime.date.fromisoformat
def later(e):
    d = e["date"]
    if e["who"] == "RUS" and d >= "1917-11-08": return [RUSSIA]
    if e["who"] == "GER" and d >= "1918-11-10": return [("ger_november", 0, "GER")]
    if e["who"] == "OTT" and d >= "1919-06-01": return [("tr_samsun", 0, "OTT")]
    return []
WHO = {}; WHEN = {}
def build(live, old=()):
    o = []; done = set(); R = pathlib.Path(__file__).resolve().parent.parent
    for l in (R / 'events_v2/existing.txt').read_text('utf-8').splitlines(): q = l.split(' | '); WHO[q[2]] = q[0]; WHEN[q[2]] = q[1]
    for f in R.glob('events_*/*.json'):
        for e in json.load(open(f, encoding='utf-8')): WHO[e['id']] = e['who']; WHEN[e['id']] = e['date']
    for f in sorted((pathlib.Path(__file__).resolve().parent.parent).glob("events_*/*.json")):
        for e in json.load(open(f, encoding="utf-8")):
            if e["who"] not in live or e["id"] in SKIP or e["id"] in done: continue
            done.add(e["id"])
            o.append(dict(id=e["id"], date=e["date"], who=e["who"], title=e["title"], text=e["text"], article=e["article"], need=e.get("need") or [], after=[(SAME.get(a, a), 0 if a in SAME else i, WHO.get(SAME.get(a, a), WHO.get(a, e["who"]))) for a, i in e.get("after") or [] if WHEN.get(a, '') <= e['date']] + later(e), disputed=e.get("disputed"), choices=[dict(label=c["label"], result="", historical=bool(c["real"]), effects=c.get("fx") or {}) for c in e["choices"]]))
    return o
