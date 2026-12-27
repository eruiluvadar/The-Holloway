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

import json, re, pathlib, collections, unicodedata
D = pathlib.Path(__file__).resolve().parent.parent; H = D / "data"; L = D / "game/game/languages/civilizations"
def props(f):
    o = {}
    for l in f.read_text("utf-8", errors="replace").splitlines():
        if "=" in l and not l.startswith("#"): k, v = l.split("=", 1); o[k.strip()] = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), v).strip()
    return o
en = props(L / "Bundle.properties"); have = {f.name for f in (D / "game/game/civilizations").iterdir()}; flags = {f.stem for f in (D / "game/game/flags").iterdir()}
norm = lambda s: re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower())
by = collections.defaultdict(list)
for t, n in en.items():
    if t in have or t in flags: by[norm(n)].append(t)
names = json.load(open(H / "gamedata/names.json"))["names"]; used = collections.Counter(o["owner"] for o in json.load(open(D / "work/match1914.json")) if o["owner"])
ALIAS = dict(GER=["German Empire"], RUS=["Russian Empire"], AUH=["Austria-Hungary", "Austro-Hungarian Empire"], GBR=["British Empire", "United Kingdom"], JAP=["Empire of Japan", "Japanese Empire"], ITA=["Kingdom of Italy"], FRA=["French Republic", "France"], SER=["Kingdom of Serbia"], BUL=["Kingdom of Bulgaria", "Tsardom of Bulgaria"], ROM=["Kingdom of Romania"], GRE=["Kingdom of Greece"],
  CHI=["Republic of China", "Beiyang Government"], USA=["United States of America", "United States"], PER=["Qajar Empire", "Persia", "Sublime State of Persia", "Iran"], IND=["British Raj", "British India"], AST=["Australia"], SAF=["Union of South Africa", "South Africa"], ETH=["Ethiopian Empire", "Ethiopia", "Abyssinia"], NEJ=["Nejd", "Najd", "Emirate of Nejd"], HAI=["Jabal Shammar", "Rashidi Emirate"], HEJ=["Hejaz"], MAC=["Ma Clique", "Xibei San Ma"], GXC=["Guangxi Clique", "Guangxi", "New Guangxi Clique"], YUN=["Yunnan Clique", "Yunnan"], SHX=["Shanxi Clique", "Shanxi"], XIN=["Xinjiang Clique", "Xinjiang", "Sinkiang"], GZH=["Guizhou", "Guizhou Clique"], MON=["Bogd Khanate", "Mongolia"], TIB=["Kingdom of Tibet", "Tibet"], MOR=["Morocco"], SNU=["Senussi", "Senussi Order", "Cyrenaica"], OMN=["Oman", "Muscat"], SIA=["Siam", "Kingdom of Siam"], NED=["Netherlands", "Kingdom of the Netherlands"], POR=["Portuguese Republic", "Portugal"], IDR=["Asir", "Idrisid Emirate of Asir"], KUW=["Kuwait"], FIN=["Grand Duchy of Finland", "Finland"])
pick, lost = {}, []
for t, n in used.most_common():
    c = [x for a in ALIAS.get(t, []) + [names.get(t, t)] for x in by.get(norm(a), [])]
    if c: pick[t] = c[0]
    else: lost.append((t, names.get(t), n))
json.dump(pick, open(D / "work/pairs.json", "w"), indent=0); print("paired", len(pick), "of", len(used)); print({t: f"{c}={en[c]}" for t, c in pick.items()})
print("NOT FOUND", lost)
for w in ("german", "austr", "ottoman", "russia", "clique", "raj", "nej", "shammar", "senus", "guizhou", "xinjiang", "yunnan", "guangxi", "shanxi", "persia", "malay", "darfur", "dervish", "asir"): print(w, [f"{t}={n}" for t, n in en.items() if w in n.lower() and (t in have or t in flags)][:14])
