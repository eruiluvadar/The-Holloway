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

import json, pathlib
D = pathlib.Path(__file__).resolve().parent.parent; own = {}; tag = {l.split("\t")[2].strip(): l.split("\t")[0] for l in open(D / "work/ww1_tags.tsv")}
for l in open(D / "work/ww1.txt", encoding="utf-8"):
    w = l.rstrip("\n").split("\t")
    if w[0] == "OWN": own[int(w[1])] = tag.get(w[2], "-")
m = json.load(open(D / "work/match1914.json")); (D / "game/holloway/fronts_1914.txt").write_text("\n".join(f"{o['id']} {o['lon']:.2f} {o['lat']:.2f} {own.get(o['id'], '-')}" for o in m)); (D / "game/holloway/tags_1914.txt").write_text("\n".join(" ".join(l.split("\t")[:2]) for l in open(D / "work/ww1_tags.tsv").read().splitlines()))
(D / "game/holloway/numbers_1914.txt").write_text("\n".join(" ".join(l.split("\t")[::2]) for l in open(D / "work/ww1_tags.tsv").read().splitlines())); import collections; print("front positions", len(m), collections.Counter(own.values()).most_common(6))
