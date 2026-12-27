#!/bin/zsh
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

set -e; O="${1:A}"; G="${2:A}"; cd "${0:A:h}"; [ -f "$O/USGW-072.jar" ] && [ -d "$G/holloway" ] || { echo 'Usage: ./rebuild.sh "/path/to/USGW 0.7.2" "/path/to/the installed Holloway game folder"'; exit 1; }; PY=${PYTHON:-python3}; B=$(/usr/libexec/java_home -v 25+)/bin; ln -sfn "$G" game; J=game/USGW-072.jar; S=game/map/Earth/scenarios; mkdir -p work/pics
cp "$O/game/Ages.json" work/Ages_original.json; cp "$O/game/leaders/Age_of_Civilizations" work/leaders_index_original; cp "$O/music/Age_of_Civilizations" work/music_original; cp "$O/game/languages/Bundle.properties" work/Bundle_original.properties
for f in game/UI/events/ww1_*.png; do [ -f work/pics/${f:t} ] || cp $f work/pics/; done
(cd tools; $PY pair.py >/dev/null; $PY ww1_spec.py | cut -c1-900; $PY content.py | cut -c1-200; $PY ww1_spec.py >/dev/null); $PY tools/fronts.py
mkdir -p work/java; $B/javac -nowarn -cp $J -d work/java tools/{BuildScenario,MakeLeaders,WhoLeads}.java; cp work/pics/*.png game/UI/events/
$B/java -cp work/java:$J MakeLeaders work/leaders.tsv game/game/leaders
for k in historical free; do $B/java -cp work/java:$J BuildScenario work/ww1.txt $S/worldwar2i $S ww1_$k $k; done
$PY -c '
import json, pathlib, re
esc = lambda t: "".join(c if ord(c) < 128 else f"\\u{ord(c):04x}" for c in t); t = json.load(open("work/ww1_text.json")); o = json.load(open("data/usgw_texts.json")); b = pathlib.Path("work/Bundle_original.properties").read_bytes(); b = re.sub(rb"(?m)^(\w+) = [^\r\n]*", lambda m: m[0] if m[1].decode() not in o else (m[1].decode() + " = " + esc(o[m[1].decode()])).encode(), b); pathlib.Path("game/game/languages/Bundle.properties").write_bytes(b.rstrip() + ("\n" + "\n".join(f"{k} = {esc(v)}" for k, v in t.items()) + "\n").encode())'
$B/java -cp work/java:$J WhoLeads game/game/leaders $(cut -f2 work/ww1_tags.tsv | paste -sd, -)
