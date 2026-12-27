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

import json, pathlib, collections, math
from PIL import Image, ImageOps, ImageFilter
D = pathlib.Path(__file__).resolve().parent.parent; era = {e["key"]: e for e in json.load(open(D / "data/build/periods.json"))}["1914"]
m = json.load(open(D / "work/match1914.json")); pair = json.load(open(D / "work/pairs.json"))
pair.update(CHI="chi", HAI="jsh", RUS="rus_m", FMS="max", PER="ira_9")
LAND36 = {int(x) for x in (D / "work/owned1936.txt").read_text().split()}
INTO = dict(ANN="FRA", LUA="FRA", BEC="GBR", BST="GBR", TRU="GBR", NMS="FMS", TVC="IND", KHV="RUS", IDR="YEM")
for o in m: o["owner"] = INTO.get(o["owner"], o["owner"]) if o["terrain"] not in ("", "null", "none") or o["id"] in LAND36 else None

pair.update(FEN="feng", SIC="sqq_p", GDC="guan", GAN="gans", SON="sono", FEZ="fezz", DRV="som")
SPLIT = [("FEN", "CHN", "Liaoning|Jilin|Heilongjiang"), ("SIC", "CHN", "Sichuan|Chongqing"), ("GDC", "CHN", "Guangdong|Hainan"), ("GAN", "CHN", "Gansu"), ("SON", "MEX", "Sonora|Sinaloa|Chihuahua|Durango|Coahuila"), ("FEZ", "LBY", "Murzuq|Ghat|Ash Shati'|Al Jufrah")]
for o in m:
    for t, c, r in SPLIT:
        if o["owner"] in ("CHI", "MEX", "ITA") and o["modern"] == c and o["region"] in r.split("|"): o["owner"] = t

en = {}
for l in open(D / "game/game/languages/civilizations/Bundle.properties", encoding="utf-8", errors="replace"):
    if "=" in l: k, v = l.split("=", 1); en[k.strip()] = v.strip()
GOV = dict(m="GER GBR AUH ITA SER BEL ROM BUL GRE NED SPA SWE NOR DEN LUX JAP CAN AST NZL SAF NFL EGY OTT RUS MNT ALB", r="BOL PRU PRY HND SLV ECU LBR COL PAN CUB CRI BRA POR", p="CHI MEX VEN GTM NIC HTI DOM FEN SIC GDC GAN GZH YUN GXC SHX XIN MAC SON", **{"9": "NEJ HAI HEJ YEM OMN ETH SIA AFG MOR TUN BUK NPL BTN HYD MYS RAJ KSH SKM JOH KUW BHR QTR HDR DAR SOK BUG RWN URU SWA TNG CAM PER SWK", "g": "TIB MON OMI SNU DRV", "0": "IND FMS FIN LEB COK NIU"})
FL = {f.stem for f in (D / "game/game/flags").iterdir()}; old = dict(pair)
for g, ts in GOV.items():
    for t in ts.split():
        if t in pair and not pair[t].endswith("_" + g): pair[t] = pair[t].split("_")[0] + "_" + g
odd = [(t, old[t], pair[t], en.get(old[t]), en[pair[t]]) for t in pair if pair[t] != old[t] and pair[t] in en and en[pair[t]].split()[-1] != en.get(old[t], "x").split()[-1]]; print("names that change:", odd)
for o in m:
    if o["owner"] is None and (o["id"] in LAND36 or o["terrain"] not in ("", "null", "none")) and abs(o["lat"]) < 75: o["owner"] = min((p for p in m if p["owner"]), key=lambda p: math.hypot((p["lon"] - o["lon"]) * math.cos(math.radians(o["lat"])), p["lat"] - o["lat"]))["owner"]
import re; low = lambda x: re.sub(r"[^a-z]", "", x.lower()); name2 = collections.defaultdict(list)
for k, v in en.items():
    if k in FL or (D / "game/game/civilizations" / k).exists(): name2[low(v)].append(k)
STATES = [("Baroda",73.2,22.3,1),("Gwalior",78.2,26.2,2),("Indore",75.9,22.7,1),("Bhopal",77.4,23.25,1),("Jaipur",75.8,26.9,2),("Jodhpur|Marwar",73,26.3,3),("Bikaner",73.3,28,2),("Udaipur|Mewar",73.7,24.6,1),("Jaisalmer",70.9,26.9,1),("Patiala",76.4,30.3,1),("Bahawalpur",71.7,29.4,2),("Kalat",66.6,28.5,3),("Khairpur",68.8,27.5,1),("Manipur",93.9,24.8,1),("Tripura|Twipra",91.3,23.8,1),("Cooch Behar|Koch",89.4,26.3,1),("Kolhapur",74.2,16.7,1),("Travancore",76.9,8.7,1),("Cochin",76.3,10,1),("Kutch|Cutch",69.7,23.3,1),("Rewa",81.3,24.5,1),("Bastar",82,19.1,1),("Chitral",71.8,35.9,1),("Junagadh",70.5,21.5,1),("Nawanagar",70,22.4,1),("Alwar",76.6,27.6,1),("Bharatpur",77.5,27.2,1),("Kota",75.8,25.2,1),("Garhwal",78.5,30.4,1),("Rampur",79,28.8,1)]
made, nomatch = [], []; busy = {pair[t].split("_")[0] for t in {o["owner"] for o in m if o["owner"]}}
for names, lo, la, k in STATES:
    g = next((x for q in names.split("|") for x in name2.get(low(q), []) if x.split("_")[0] not in busy), None)
    if not g: nomatch.append(names); continue
    near = sorted((o for o in m if o["owner"] in ("IND", "RAJ") and math.hypot(o["lon"] - lo, o["lat"] - la) < 2.6), key=lambda o: math.hypot(o["lon"] - lo, o["lat"] - la))[:k]
    if not near: nomatch.append(names + " (no land)"); continue
    t = "S_" + low(names.split("|")[0]).upper(); pair[t] = g.split("_")[0] + "_9"; busy.add(g.split("_")[0]); made.append(t)
    for o in near: o["owner"] = t
STN = {t: t[2:].title() for t in made}; print("princely states", len(made), "| not in the mod:", nomatch)

for o in m:
    if o["id"] == 107: o["owner"] = "GER"
SAME = {l.split()[0]: l.split()[1].split("_")[0] for l in open(D / "work/tags36.txt")}; STILL = dict(net="NED", swi="SWI", lux="LUX", spa="SPA", por="POR", nor="NOR", swe="SWE"); fixed = []
for o in m:
    b = STILL.get(SAME.get(str(o["id"]), "-")); inside = o["owner"] in STILL.values()
    if b and o["owner"] != b and -10 < o["lon"] < 32 and o["lat"] > 35.9: fixed.append((o["id"], o["owner"], b)); o["owner"] = b
    elif inside and not b and SAME.get(str(o["id"]), "-") != "-" and -10 < o["lon"] < 32 and o["lat"] > 35.9: fixed.append((o["id"], o["owner"], "check: 1936 " + SAME[str(o["id"])]))
print("quiet borders corrected:", fixed)
n = collections.Counter(o["owner"] for o in m if o["owner"]); major = "GER AUH FRA GBR RUS OTT ITA SER BEL JAP USA CHI BUL ROM GRE".split(); tags = major + [t for t, _ in n.most_common() if t not in major]
num = {t: i + 1 for i, t in enumerate(tags)}; assert all(t in pair for t in tags), [t for t in tags if t not in pair]; assert len({pair[t] for t in tags}) == len(tags)

EXTRA = dict(POL="pol", UKR="ukr", DZA="alg", IRQ="irq", SYR="syr", ARM="arm", KUR="kur", VNM="vie", IRL="ire", CZE="bohe", SVK="slo", HRV="cro", BIH="bosk", SVN="slv", LTU="lit", LVA="lat", EST="est", BLR="blr", GEO="geo", AZE="aze", KAZ="kaz", UZB="uzb", TKM="trk", IDN="ins", PHL="phi", KOR="jos", LBY="lib", SEN="sen", NGA="nig", KEN="ken", TZA="tan", AGO="ang", MOZ="moz", MDG="mad", SDN="sud", LAO="lao", NAM="nam", CMR="cam", GHA="gha", MLI="mai", NER="nii", TCD="cha", ISR="pal", JOR="jor")
EXTRA.update(CZS="czsl", HUN="hun_d" if "hun_d" in en else "hun"); EXTRA.update(UPR="rukrr", DON="rosobl", SIB="sibb", TCF="transkav")
xt = [k for k in EXTRA if EXTRA[k] not in {pair[t] for t in tags}]; xnum = {k: len(tags) + 1 + i for i, k in enumerate(xt)}; ALSO = dict(PRK="KOR", PSX="ISR", SOL="KEN")
def minority(o):
    c, t, r = o["modern"], o["owner"], o["region"] or ""; c = ALSO.get(c, c)
    if t == "GER" and c == "FRA": return num["FRA"], .15
    if t == "GER" and c == "POL": return xnum["POL"], (.62 if "Greater Poland" in r else .3 if r in ("Silesian", "Pomeranian", "Kuyavian-Pomeranian", "Opole") else .06)
    if t == "AUH" and c == "HUN": return None
    if t == "AUH" and c == "ROU": return num["ROM"], .54
    if t == "AUH" and c == "SRB": return num["SER"], .33
    if t == "AUH" and c == "ITA": return num["ITA"], (.85 if r == "Trento" else .1)
    if t == "OTT" and c == "TUR": return (xnum["ARM"], .22) if o["lon"] > 38.2 and o["lat"] > 38.1 else (xnum["KUR"], .6) if o["lon"] > 38.2 else (num["GRE"], .2) if o["lon"] < 28 else (num["GRE"], .06)
    if t == "RUS" and c == "RUS": return None
    if t in ("SER", "GRE", "BUL", "ROM", "ITA", "USA") and c not in EXTRA: return None
    if c in xnum and t not in ("IND",): return xnum[c], {"IRL": .74, "POL": .74, "DZA": .84, "UKR": .7, "BLR": .7, "BIH": .55}.get(c, .8)
CAP = dict(GER=(13.4, 52.5), AUH=(16.4, 48.2), FRA=(2.35, 48.85), GBR=(-.1, 51.5), RUS=(30.3, 59.9), OTT=(29, 41.05), ITA=(12.5, 41.9), SER=(20.45, 44.8), BEL=(4.35, 50.85), JAP=(139.7, 35.7), USA=(-77, 38.9), CHI=(116.4, 39.9), BUL=(23.3, 42.7), ROM=(26.1, 44.45), GRE=(23.7, 38), IND=(77.2, 28.6), CAN=(-75.7, 45.4), AST=(145, -37.8), SPA=(-3.7, 40.4), POR=(-9.1, 38.7), NED=(4.9, 52.4), SWE=(18.1, 59.3), NOR=(10.75, 59.9), DEN=(12.55, 55.7), SWI=(7.45, 46.95), PER=(51.4, 35.7), EGY=(31.25, 30.05), BRA=(-43.2, -22.9), ARG=(-58.4, -34.6), MEX=(-99.1, 19.4), CHL=(-70.6, -33.45), ETH=(38.75, 9), SIA=(100.5, 13.75), AFG=(69.2, 34.5), TIB=(91.1, 29.65), MON=(106.9, 47.9), YUN=(102.7, 25), GXC=(108.3, 22.8), GZH=(106.6, 26.6), SHX=(112.5, 37.9), XIN=(87.6, 43.8), MAC=(101.8, 36.6), NEJ=(46.7, 24.7), HAI=(41.7, 27.5), HEJ=(39.8, 21.4), YEM=(44.2, 15.35), SAF=(28.2, -25.7), NZL=(174.8, -41.3), FIN=(24.9, 60.2), ALB=(19.45, 41.3), MNT=(18.9, 42.4))
def cap(t):
    own = [o for o in m if o["owner"] == t]; c = CAP.get(t)
    return (min(own, key=lambda o: math.hypot((o["lon"] - c[0]) * math.cos(math.radians(c[1])), o["lat"] - c[1])) if c else max(own, key=lambda o: o["area"]))["id"]
caps = {t: cap(t) for t in tags}; TECH = dict(GER=.62, GBR=.62, USA=.60, FRA=.59, BEL=.57, SWI=.58, NED=.55, SWE=.54, AUH=.54, DEN=.54, CAN=.55, AST=.55, NZL=.54, NOR=.52, ITA=.51, JAP=.51, RUS=.48, SPA=.47, ARG=.48, FIN=.49, ROM=.45, SER=.44, BUL=.45, GRE=.45, POR=.44, OTT=.42, CHI=.37)
HAP = dict(RUS=56, OTT=55, CHI=48, AUH=62, IND=55); ARMY = dict(GER=900, FRA=850, RUS=300, AUH=700, GBR=150, OTT=200, SER=800, BEL=500, ITA=350, JAP=250, BUL=400, ROM=380, GRE=330, CHI=80, USA=30)
L = []; w = lambda *a: L.append("\t".join(str(x) for x in a))
PURSE = {t: dict(GER=22000, GBR=26000, FRA=21000, USA=28000, RUS=17000, AUH=15000, ITA=11000, JAP=10000, OTT=6000, CHI=5000).get(t, 1500 + 90 * n[t]) for t in tags}
for t in tags: w("CIV", pair[t], caps[t], TECH.get(t, .38 if n[t] < 200 else .4), HAP.get(t, 68), PURSE[t])
for k in xt: w("CIV", EXTRA[k], -1, .36, 60, 0)
for o in m: w("OWN", o["id"], num.get(o["owner"], 0))
for o in m:
    if o["owner"]: q = minority(o); q = None if q and q[0] in {num[t] for t in num if t not in ("FRA", "ROM", "SER", "ITA", "GRE", "BUL", "GER")} else q; w("CORE", o["id"], num[o["owner"]], round(1 - q[1], 2) if q else 1.0, *(q if q else ()))
for o in m:
    if False and o["owner"] in ARMY: w("ARMY", o["id"], num[o["owner"]], ARMY[o["owner"]])
era["overlord"].update(FEN="CHI", SIC="CHI", GDC="CHI", GAN="CHI"); era["overlord"].pop("DRV", None); era["overlord"].update({t: "GBR" for t in made})
era["overlord"]["EGY"] = "GBR"
lord = {INTO.get(a, a): INTO.get(b, b) for a, b in era["overlord"].items()}
for a, b in lord.items():
    if a in num and b in num and a != b and a != "NEJ": w("VASSAL", num[a], num[b])
KIDS = {int(k): v for k, v in json.load(open(D / 'work/map/kids.json')).items()}; WASTE = [233, 2696, 2699, 3461, 1357, 4211, 2737, 4237, 2636, 1716, 2646, 2807, 2993]; WASTE = sorted({d for x in WASTE for d in KIDS.get(x, [x])})
L[:] = [("OWN\t" + l.split("\t")[1] + "\t0") if l.startswith("OWN\t") and int(l.split("\t")[1]) in WASTE else l for l in L if not (l.startswith("CORE\t") and int(l.split("\t")[1]) in WASTE)]; w("WASTE", *WASTE)
w("ALLY", "Central Powers", num["GER"], num["AUH"]); w("ALLY", "Entente", num["FRA"], num["RUS"])
for a, b, v in (("GBR", "JAP", 40), ("GBR", "POR", 40), ("GER", "ITA", 24)): w("DEFENSE", num[a], num[b], v)
for a, b in (("GBR", "BEL"), ("RUS", "SER")): w("GUARD", num[a], num[b], 60)
for a, b, v in (("GER", "AUH", 80), ("FRA", "RUS", 70), ("GBR", "FRA", 55), ("RUS", "SER", 75), ("AUH", "SER", -90), ("FRA", "GER", -65), ("RUS", "AUH", -55), ("GER", "RUS", -45), ("OTT", "RUS", -45), ("OTT", "GER", 45), ("ITA", "AUH", -20), ("BUL", "SER", -70), ("GRE", "SER", 45), ("ROM", "AUH", -20), ("GBR", "GER", -35), ("CHI", "JAP", -40), ("NEJ", "HAI", -70), ("YUN", "CHI", -25)): w("REL", num[a], num[b], v)

ev = [e for e in json.load(open(D / "data/gamedata/events.json")) if "1914" in e["periods"]]; cred = json.load(open(D / "data/gamedata/names.json"))["pictures"]
start = dict(id="belgrade", date="1914-07-28", who="AUH", need=[], title="One Month After Sarajevo", text="Franz Ferdinand has been dead for a month. Serbia accepted nearly every point of the ultimatum, but not all of them. Berlin has promised support. The declaration of war is on the old emperor's desk.", disputed=None,
  choices=[dict(label="Sign it", result="", historical=True, effects=dict(join=dict(name="", a=["AUH"], b=["SER"]))), dict(label="Accept Serbia's answer", result="", historical=False, effects=dict(prestige=-10, stability=-.05, opinion=dict(SER=30, GER=-15)))])
(D / "work/ww1_tags.tsv").write_text("\n".join(f"{t}\t{pair[t]}\t{num[t]}" for t in tags)); IN = json.load(open(D / "work/intros.json")) if (D / "work/intros.json").exists() else {}
intros = [dict(id="intro_" + t.lower(), date="1914-01-01", who=t, need=[], title=v["title"], text=v["text"], disputed=None, choices=[dict(label="To work", historical=True, effects={})]) for t, v in IN.items()]
import ww1_more; import surrender, ww1_rails, ww1_campaigns, ww1_bulk, ww1_offensives, ww1_endings, ww1_life, ww1_war, ww1_rest, ww1_mexico; ev = intros + [start] + ev + ww1_more.E + surrender.build(set(tags)) + ww1_life.build(set(tags)) + ww1_war.build(set(tags)) + ww1_rest.build(set(tags)) + ww1_mexico.build(set(tags)) + ww1_bulk.build(set(tags)) + ww1_offensives.build(set(tags)) + ww1_endings.build(set(tags)) + ww1_campaigns.build(set(tags)) + ww1_rails.build(set(tags)); ev = [dict(e, need=[]) if e['id'] in ('ger_november', 'tr_mudros', 'bu_abdication', 'end_dissolve') else e for e in ev if e['id'] != 'rus_brusilov']; num.update({k: v for k, v in xnum.items() if k not in num})
ev.append(dict(id="mex_war", date="1914-01-01", who="SON", need=[], title="The Army of the North", text="Carranza signs the decrees and Villa wins the battles. They already dislike each other, but Huerta comes first.", disputed=None, choices=[dict(label="March south", historical=True, effects=dict(war=["SON", "MEX"]))]))
def land(who, spec): return ",".join(str(o["id"]) for o in m if o["owner"] == who and any(o["modern"] == s.split(":")[0] and (":" not in s or o["region"] == s.split(":")[1]) for s in spec))
G = D / "game/game"; plain = []; RUL = {l.split("\t")[4]: l.split("\t")[0][4:] for l in (D / "work/leaders.tsv").read_text("utf-8").splitlines()} if (D / "work/leaders.tsv").exists() else {}; RUL = {t: RUL.get(pair[t], "") for t in tags}
def framed(im):
    bg = Image.blend(ImageOps.fit(im, (512, 279), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14)), Image.new("RGB", (512, 279), (12, 15, 22)), .5); r = im.width / im.height; w_ = int(min(300, max(84, 106 * r)))
    bg.paste(ImageOps.fit(im, (w_, 106), Image.LANCZOS, centering=(.5, .15)), ((512 - w_) // 2, 89)); return bg
FRONT = {}
LANDS = [o for o in m if o["owner"]]
def front(lon, lat, k): return [o["id"] for o in sorted(LANDS, key=lambda o: math.hypot((o["lon"] - lon) * math.cos(math.radians(lat)), o["lat"] - lat))[:k]]
def dark(im):
    a = Image.new("L", (1, 279)); a.putdata([int(235 * min(1, max(0, (y - 196) / 14))) for y in range(279)]); return Image.composite(Image.new("RGB", im.size, (12, 15, 22)), im, a.resize(im.size))
TG = lambda t: pair.get(t) or EXTRA.get(t) or t
def where(f): return [o["id"] for o in m if o["owner"] and f(o)]
TURK = lambda o: o["owner"] == "RUS" and (o["modern"] in ("GEO", "ARM", "AZE", "TUR") or o["modern"] == "RUS" and 42 < o["lon"] < 48.5 and o["lat"] < 43.6)
OPENING = {
 "germany_west": [("GER", (5.6, 50.2), 10, 5000), ("BEL", (4.6, 50.8), 4, 2000), ("FRA", (4.2, 49.4), 8, 4000)],
 "germany_east": [("GER", (20.8, 53.8), 5, 3000), ("RUS", (22.3, 53.4), 8, 3500)],
 "belgrade": [("AUH", (19.6, 44.9), 6, 3000), ("SER", (20.3, 44.3), 5, 3000)],
 "russia_mobilises": [("RUS", (24.6, 50.3), 8, 3500), ("AUH", (22.8, 49.6), 7, 3000)],
 "britain_enters": [("GBR", (3.4, 50.4), 3, 3500)],
 "ottomans_enter": [("OTT", (41.8, 40), 5, 3000), ("RUS", (42.6, 40.7), 4, 3000), ("GBR", (48.2, 30.1), 2, 2500)],
 "italy_enters": [("ITA", (13, 46), 6, 3000), ("AUH", (13.9, 46), 5, 3000)],
 "bulgaria_enters": [("BUL", (22.4, 43.2), 6, 3000)],
}
CORES = {
 "germany_east": [("GER", where(lambda o: o["owner"] == "RUS" and not TURK(o)))],
 "germany_west": [("GER", where(lambda o: o["owner"] in ("BEL", "FRA", "LUX") and o["lat"] > 45.5 and -5 < o["lon"] < 9)), ("FRA", where(lambda o: o["owner"] == "GER" and o["modern"] in ("FRA", "CMR", "TGO") or o["owner"] == "GER" and o["modern"] == "DEU" and o["lon"] < 8)), ("BEL", where(lambda o: o["owner"] == "GER" and o["modern"] in ("BEL", "RWA", "BDI")))],
 "belgrade": [("AUH", where(lambda o: o["owner"] in ("SER", "MNT") and not (o["owner"] == "SER" and (o["lon"] > 21.7 or o["lat"] < 42.6))))],
 "russia_mobilises": [("RUS", where(lambda o: o["owner"] == "AUH" and o["modern"] in ("UKR", "POL") or o["owner"] == "GER" and o["modern"] in ("POL", "RUS", "LTU")))],
 "ottomans_enter": [("OTT", where(TURK) + where(lambda o: o["owner"] == "PER" and o["lon"] < 47 and o["lat"] > 33.5) + where(lambda o: o["modern"] == "CYP")), ("RUS", where(lambda o: o["owner"] == "OTT" and o["modern"] == "TUR" and o["lon"] > 38.4 and o["lat"] > 38)), ("GBR", where(lambda o: o["owner"] == "OTT" and o["modern"] in ("IRQ", "PSX", "ISR", "JOR"))), ("FRA", where(lambda o: o["owner"] == "OTT" and o["modern"] == "SYR"))],
 "italy_enters": [("ITA", where(lambda o: o["owner"] == "AUH" and (o["modern"] == "ITA" or o["modern"] in ("SVN", "HRV", "AUT") and o["lon"] < 14.6 and o["lat"] < 47.1 and o["modern"] != "AUT"))), ("AUH", where(lambda o: o["owner"] == "ITA" and o["lon"] > 10.6 and o["lat"] > 45.2 and o["lat"] < 47.5))],
 "bulgaria_enters": [("BUL", where(lambda o: o["owner"] == "SER" and (o["lon"] > 21.7 or o["lat"] < 42.6) or o["owner"] == "ROM" and o["lon"] > 27 and o["lat"] < 45 or o["owner"] == "GRE" and o["lat"] > 40.7 and o["lon"] > 23))],
 "romania_enters": [("ROM", where(lambda o: o["owner"] == "AUH" and o["modern"] == "ROU")), ("AUH", where(lambda o: o["owner"] == "ROM" and not (o["lon"] > 27 and o["lat"] < 45)))],
 "japan_enters": [("JAP", where(lambda o: o["owner"] == "GER" and o["lon"] > 110))],
}
NM = lambda t: en.get(TG(t)) or en.get(TG(t).split("_")[0]) or t
def tell(e):
    out = []
    for i, c in enumerate(e["choices"], 1):
        f = c["effects"]; w = []; j = f.get("join")
        if j: side, foe = (j["a"], j["b"]) if e["who"] in j["a"] else (j["b"], j["a"]); w.append("war with " + ", ".join(NM(x) for x in foe))
        if f.get("war"): a, b = f["war"]; w.append("war with " + NM(b) if a == e["who"] else f"{NM(a)} attacks {NM(b)}")
        for k in ("peace_with", "peace_all"):
            if f.get(k): w.append("peace with " + ", ".join(NM(x) for x in f[k]))
        if f.get("peace"): w.append("peace with " + ", ".join(NM(x) for x in f["peace"] if x != e["who"]))
        if f.get("take"): w.append("you gain land from " + NM(f["take"][0]))
        if f.get("give"): w.append("you lose land")
        if f.get("subject"): w.append(NM(f["subject"]) + " becomes your vassal")
        if f.get("form"): w.append("your country becomes " + str(en.get(FORM.get(f["form"], f["form"])) or en.get(FORM.get(f["form"], f["form"]).split("_")[0])))
        if any(k in f for k in ("reserve", "troops", "border")) or (f.get("manpower") or 0) > 0: w.append("new soldiers")
        if f.get("money"): w.append(f"money {round(f['money'] * PURSE[e['who']] / 250, -1):+.0f}")
        if f.get("stability"): w.append(f"happiness {round(f['stability'] * 100):+d}%")
        if f.get("prestige"): w.append(f"diplomacy {int(f['prestige']):+d}")
        if w: out.append(f"{i}: " + "; ".join(w) + ".")
    return ("  [" + "  ".join(out) + "]") if out else ""
few = lambda n: round(n * .35, -1) if n > 0 else round(n * .5, -1)
few = int
text = {}; byid = {o["id"]: o for o in m}
def near_(lon, lat, who, k=1): return [o["id"] for o in sorted((o for o in m if o["owner"] == who), key=lambda o: math.hypot((o["lon"] - lon) * math.cos(math.radians(lat)), o["lat"] - lat))[:k]]
FORM = dict(TURKEY="tur_p", ARABIA=next((x for q in ("United Arab Kingdom", "Arab Kingdom", "Arabia", "Arab Federation", "Arab League", "United Arabia") for x in name2.get(low(q), [])), "hejz_9")); print("becomes:", {k: (v, en.get(v) or en.get(v.split("_")[0])) for k, v in FORM.items()})
(D / "work/pics").mkdir(exist_ok=True)
EV = {e["id"]: e for e in ev}; NUM = {**xnum, **num}
def A_(who, lon, lat, n, men): return dict(who=who, at=(lon, lat), n=n, men=men)

OTHER = {
 "rc_ice_march": dict(troops=[A_("DON", 39.7, 45.2, 5, 2500)]), "rc_ekaterinodar": dict(troops=[A_("DON", 39.8, 45.6, 6, 3000)]),
 "rc_komuch": dict(war=["RUS", "SIB"], troops=[A_("SIB", 50.1, 53.2, 5, 3000)]), "rc_kazan_gold": dict(troops=[A_("SIB", 50, 55, 4, 2500)]), "rc_perm": dict(troops=[A_("SIB", 57.5, 58, 5, 3000)]),
 "rc_kolchak_spring": dict(troops=[A_("SIB", 56, 55, 8, 4000)]), "rc_eastern_counter": dict(troops=[A_("SIB", 56, 54, 4, 2500)]), "rc_omsk": dict(troops=[A_("SIB", 74, 55, 4, 2000)]),
 "rc_kolchak_shot": dict(peace=["RUS", "SIB"], hand=[("RUS", "SIB", "RUS KAZ UKR BLR GEO ARM AZE KGZ UZB TKM TJK MNG")]),
 "rc_tsaritsyn": dict(troops=[A_("DON", 44, 48.4, 5, 3500)]), "rc_moscow_directive": dict(troops=[A_("DON", 38, 50.4, 8, 4000)]), "rc_orel": dict(troops=[A_("DON", 36.4, 51.8, 5, 3000)]), "rc_voronezh": dict(troops=[A_("DON", 39.5, 50.8, 3, 2500)]),
 "rc_novorossiysk": dict(troops=[A_("DON", 38, 44.9, 3, 2500)]), "rc_wrangel": dict(troops=[A_("DON", 34.2, 45.3, 4, 3000)]), "rc_tauride": dict(troops=[A_("DON", 34.6, 46.3, 4, 3000)]), "rc_perekop": dict(troops=[A_("DON", 34, 45.5, 3, 3000)]),
 "rc_crimea_leaves": dict(peace=["RUS", "DON"], hand=[("RUS", "DON", "RUS KAZ UKR BLR GEO ARM AZE")]),
 "rp_kyiv_poles": dict(war=["RUS", "POL"], troops=[A_("POL", 28.4, 50.3, 8, 3500)]), "rp_budyonny": dict(troops=[A_("POL", 27, 50, 4, 2500)]), "rp_tukhachevsky": dict(troops=[A_("POL", 25, 53, 6, 3000)]), "rp_warsaw": dict(troops=[A_("POL", 21.4, 51.9, 8, 4500)]), "rp_niemen": dict(troops=[A_("POL", 24, 53.5, 6, 3500)]),
 "rp_riga": dict(peace=["RUS", "POL"], hand=[("POL", "RUS", "BLR UKR LTU:22.5,48.4,27.2,55.4:RUS")]),
}
ALL_ = "RUS UKR GEO ARM AZE TUR"
OTHER.update({
 "eu_se_kingdom": dict(form="yugo", hand=[("SER", "MNT", "MNE SRB XKX KOS ALB")]), "dar_el_fasher": dict(hand=[("GBR", "DAR", "SDN TCD SSD CAF")]),
 "ru_baku": dict(hand=[("RUS", "TCF", "AZE:0,0,180,90:RUS")]), "rk_armenia_red": dict(hand=[("RUS", "TCF", "ARM:0,0,180,90:RUS")]), "ru_tiflis": dict(peace=["RUS", "TCF"], hand=[("RUS", "TCF", "GEO ARM AZE RUS:0,0,180,90:RUS")]),
 "tr_east": dict(hand=[("OTT", "TCF", "TUR:0,0,180,90:RUS")]), "tr_offensive": dict(hand=[("OTT", "GRE", "TUR:0,0,90,90:OTT"), ("OTT", "FRA", "TUR:0,0,90,90:OTT"), ("OTT", "ITA", "TUR:0,0,90,90:OTT"), ("OTT", "GBR", "TUR:0,0,90,90:OTT")]),
 "ru_ussr": dict(form="rus_c"), "me_nej_hail_siege": dict(peace=["NEJ", "HAI"], hand=[("NEJ", "HAI", "SAU IRQ JOR KWT")]), "jp_leave": dict(peace=["JAP", "RUS"], hand=[("RUS", "JAP", "RUS:0,0,180,90:RUS")]),
})
for i_, x_ in OTHER.items():
    if i_ in EV:
        for z in EV[i_]["choices"]:
            if z["historical"]: z["effects"] = {**z["effects"], **x_, "troops": list(z["effects"].get("troops") or []) + x_.get("troops", [])} if x_.get("troops") else {**z["effects"], **x_}
for w_, l_ in (("SON", "MEX"), ("MEX", "SON")):
    q_ = EV.get(f"fall_{l_}_{w_}_terms".lower())
    if q_:
        for z in q_["choices"]:
            if z["historical"]: z["label"] = "Unite the country"; z["effects"] = dict(peace=[w_, l_], hand=[(w_, l_, "MEX")], stability=.05, prestige=6)
for e in ev:
    pic = f"ww1_{e['id']}.png"; src = next((D / "data/assets/events").glob(e["id"] + ".*"), None); base = e["id"].split("_")
    done = D / "work/pics" / pic; fresh = done.exists() and done.stat().st_mtime > max(1766900000, src.stat().st_mtime if src else 0) and (src is None or done.stat().st_mtime > src.stat().st_mtime)
    if fresh:
        if not src: plain.append(e["id"])
    elif src: dark(framed(Image.open(src).convert("RGB"))).save(D / "work/pics" / pic)
    else:
        cv = Image.new("RGB", (512, 279), (22, 29, 37)); b = pair[e["who"]]; F = [G / f"{d}/{k}.png" for k in (b, b.split("_")[0]) for d in ("flagsH", "flags")]; fl = next((p for p in F if p.exists()), None)
        if fl: cv = Image.blend(ImageOps.fit(Image.open(fl).convert("RGB"), (512, 279), Image.LANCZOS), cv, .55)
        rs = next((p for k in (RUL.get(e["who"], ""), e["who"].lower()) for d in ("portraits", "rulers") for p in (D / "data/assets" / d).glob(f"{k}.*") if k), None)
        if rs: cv.paste(ImageOps.fit(Image.open(rs).convert("RGB"), (92, 104), Image.LANCZOS, centering=(.5, .08)), (210, 90))
        dark(cv).save(D / "work/pics" / pic); plain.append(e["id"])
    if e["id"] in OPENING:
        for z in e["choices"]:
            if z["historical"]: z["effects"] = dict(z["effects"], troops=[dict(who=a_, at=b_, n=c_, men=d_) for a_, b_, c_, d_ in OPENING[e["id"]]])
    if e["id"] in CORES:
        for z in e["choices"]:
            if z["historical"]: z["effects"] = dict(z["effects"], core=[(a_, b_) for a_, b_ in CORES[e["id"]] if a_ in num and b_])
    seen = pic
    if False: pass
    y, mo, d = e["date"].split("-"); who = num[e["who"]]; w("EVENT", e["title"], "ww1_" + e["id"], pic, who, d.lstrip("0"), mo.lstrip("0"), y, e.get("until", int(y) + 1)); text["ww1_" + e["id"]] = e["text"] + (" " + e["disputed"] if e["disputed"] else "")
    for q in [q for q in e["need"] if isinstance(q, tuple)]: w("COND", "OccupyProvinces", num[q[1]], ",".join(str(near_(*x, who=e["who"])[0]) for x in q[2]))
    for q in [q for q in e["need"] if isinstance(q, str)]: k, *t = q.split(":"); (w("COND", "OccupyProvinces", num[t[0]], caps[t[1]]) if k == "holds" else w("COND", "AtWar" if k == "war" else "CivExist", *[num[x] for x in t]))
    for a in e.get("after", []):
        t_ = EV.get(a[0]); q_ = a[1]
        if t_ and any(z["historical"] for z in e["choices"]) and "_terms" not in e["id"] and not (q_ < len(t_["choices"]) and t_["choices"][q_]["historical"]) and e["id"].split("_")[0] in ("me", "eu", "am2", "cn", "yn", "gx", "gd", "sc", "sx", "xj", "fn", "ve", "ru2", "jp2", "mn", "si", "tb"): q_ = next(k for k, z in enumerate(t_["choices"]) if z["historical"])
        w("COND", "DecisionTaken", num[a[2]], f"ww1_{a[0]}_{q_}")
    if not e["need"] and not e.get("after"): w("COND", "CivExist", who)
    for c in e["choices"]:
        w("CHOICE", c["label"], int(c["historical"])); f = c["effects"]; j = f.get("join")
        if j:
            side, foe = (j["a"], j["b"]) if e["who"] in j["a"] else (j["b"], j["a"])
            for x in foe: w("OUT", "DeclareWar", f"iCivID={who}", f"iCivID2={num[x]}")
            lead = "GER" if "GER" in side or side == ["AUH"] else "FRA"
            if e["who"] not in ("GER", "AUH", "FRA", "RUS", "JAP", "USA"): w("OUT", "JoinAlliance", "sName=", f"iCivID={who}", f"iCivID2={num[lead]}")
        g = f.get("give") or []
        for to, spec in ([g] if isinstance(g, tuple) else g): w("OUT", "ChangeOwner", f"iCivID={num[to]}", f"iCivID_ControlledBy={who}", f"lProvinces={land(e['who'], spec)}")
        for x in f.get("peace_with") or []: w("OUT", "WhitePeace", f"iCivID={who}", f"iCivID2={num[x]}")
        if f.get("take"): w("OUT", "ChangeOwner", f"iCivID={who}", f"iCivID_ControlledBy={num[f['take'][0]]}", "lProvinces=" + (land(f['take'][0], f['take'][1]) or str(caps[f['take'][0]])))
        if f.get("subject"): w("OUT", "CreateVassal", f"iCivID={who}", f"iCivID2={num[f['subject']]}", f"lProvinces={caps[f['subject']]}")
        if f.get("subject_to"): w("OUT", "CreateVassal", f"iCivID={num[f['subject_to']]}", f"iCivID2={who}", f"lProvinces={caps[e['who']]}")
        if f.get("liberate"): w("OUT", "LiberateVassal", f"iCivID={num[f['liberate']]}")
        if f.get("reserve"): at, men, k = f["reserve"]; w("OUT", "AddArmy", f"iCivID={who}", f"iValue={few(men)}", "lProvinces=" + ",".join(map(str, near_(*at, who=e["who"], k=k))))
        if f.get("occupy"): q = f["occupy"]; w("OUT", "Occupy", f"iCivID={NUM[q['who']]}", f"iCivID_ControlledBy={NUM[q['from']]}", "lProvinces=" + ",".join(map(str, front(*q["at"], q["n"]))))
        for a_, b_, ids in f.get("zones") or []: w("OUT", "Occupy", f"iCivID={num[a_]}", f"iCivID_ControlledBy={num[b_]}", "lProvinces=" + ",".join(map(str, ids)))
        if f.get("lord"): a_, b_ = f["lord"]; w("OUT", "CreateVassal", f"iCivID={num[a_]}", f"iCivID2={num[b_]}", f"lProvinces={caps[b_]}")
        if f.get("core"):
            for a_, ids in f["core"]: w("OUT", "AddCore", f"iCivID={num[a_]}", "lProvinces=" + ",".join(map(str, ids)))
        if f.get("troops") and isinstance(f["troops"][0], dict):
            for q in f["troops"]:
                if q["who"] not in NUM: continue
                P = front(*q["at"], q["n"]); w("OUT", "AddArmy", f"iCivID={NUM[q['who']]}", f"iValue={int(q['men'])}", "lProvinces=" + ",".join(map(str, P))); FRONT[f"{NUM[q['who']]}:{int(q['men'])}:{P[0]}:{len(P)}"] = [q["n"]] + (front(*q["at"], 45) if q["who"] not in ("SIB", "DON", "POL") else [z_ for z_ in front(*q["at"], 9999) if byid[z_]["owner"] == "RUS" or q["who"] == "POL" and byid[z_]["owner"] in ("GER", "AUH")])
        elif f.get("troops"): men, t_, k = f["troops"]; w("OUT", "AddArmy", f"iCivID={who}", f"iValue={few(men)}", "lProvinces=" + ",".join(map(str, near_(*((32.85, 39.93) if t_ == "OTT" else (39.8, 21.4)), who=e["who"], k=k))))
        if f.get("border"): men, foe, k = f["border"]; z = byid[caps[foe]] if foe else byid[caps[e["who"]]]; w("OUT", "AddArmy", f"iCivID={who}", f"iValue={few(men)}", "lProvinces=" + ",".join(map(str, near_(z["lon"], z["lat"], who=e["who"], k=k))))
        if f.get("war"): a, b = f["war"]; w("OUT", "DeclareWar", f"iCivID={NUM[a]}", f"iCivID2={NUM[b]}")
        if f.get("peace"): a, b = f["peace"]; w("OUT", "WhitePeace", f"iCivID={NUM[a]}", f"iCivID2={NUM[b]}")
        for x in f.get("free") or []: w("OUT", "LiberateVassal", f"iCivID={num[x]}")
        if f.get("money"): w("OUT", "Money", f"iCivID={who}", f"iValue={round(f['money'] * PURSE[e['who']] / 250, -1):.0f}")
        if f.get("stability"): w("OUT", "UpdateHappinessOfCiv", f"iCivID={who}", f"iValue={round(f['stability'] * 100)}")
        for to, frm, codes in f.get("hand", []):
            q = codes.split(":"); box = [float(x) for x in q[1].split(",")] if len(q) > 1 else None; was = q[2] if len(q) > 2 else None; P = [o["id"] for o in m if o["modern"] in q[0].split() and (was is None or o["owner"] == was) and (box is None or box[0] <= o["lon"] <= box[2] and box[1] <= o["lat"] <= box[3]) and (was or o["owner"] in (frm, "RUS"))]
            if P: w("OUT", "ChangeOwner", f"iCivID={NUM[to]}", f"iCivID_ControlledBy={NUM[frm]}", "lProvinces=" + ",".join(map(str, P)))
            if P and frm in ("SIB", "DON", "MEX", "SON"): w("OUT", "ChangeOwner", f"iCivID={NUM[to]}", f"iCivID_ControlledBy={NUM[to]}", "lProvinces=" + ",".join(map(str, P)))
        if f.get("capital"): w("OUT", "MoveCapital", f"iCivID={who}", f"iValue={(front(*f['capital'], 1) if f.get('hand') else near_(*f['capital'], who=e['who']))[0]}")
        if f.get("form"): w("OUT", "FormCivilization", f"iCivID={who}", f"sTag={FORM.get(f['form'], f['form'])}")
        if "ideology" in f: w("OUT", "ChangeIdeology", f"iCivID={who}", f"iValue={f['ideology']}")
        if f.get("manpower"): w("OUT", "AddArmy", f"iCivID={who}", f"iValue={int(f['manpower'] / 60)}", f"lProvinces={caps[e['who']]}")
        for x, v in (f.get("opinion") or {}).items(): w("OUT", "IncreaseRelation" if v > 0 else "DecreaseRelation", f"iCivID={who}", f"iCivID2={num[x]}", f"iValue={abs(int(v))}")
        if f.get("prestige"): w("OUT", "DiplomacyPoints", f"iCivID={who}", f"iValue={int(f['prestige'])}")
has = {e["who"] for e in ev}; print("countries with no event at all:", [t for t in tags if t not in has])
GN = dict(m="Parliamentary Monarchy", p="Dictatorship", r="Republic", g="Theocracy"); GN["9"] = "Absolute Monarchy"; GN["0"] = "Colonial"; gv = collections.defaultdict(list); [gv[GN.get(pair[t].split("_")[1] if "_" in pair[t] else "", "Democracy")].append(t) for t in tags]; print("governments:", dict(gv))
own_ = {o["id"]: o["owner"] for o in m}; print("capitals on foreign land:", [t for t in tags if own_[caps[t]] != t], "| still unclaimed:", [o["id"] for o in m if o["owner"] is None and o["id"] in LAND36], "| events without a photo yet:", len(plain))
json.dump([dict(kind="events", key=e["id"], article=e.get("article") or ww1_life.ART[e["id"]], name=e["title"]) for e in ev if e.get("article") or e["id"] in ww1_life.ART], open(D / "data/data_eventpics.json", "w"), ensure_ascii=False)
(D / "game/holloway/troops_1914.txt").write_text("\n".join(k + " " + ",".join(map(str, v)) for k, v in FRONT.items())); (D / "game/holloway/rails_1914.txt").write_text("\n".join(k + " " + v for k, v in ww1_rails.RULES.items())); print("dynamic fronts", len(FRONT), "guardrails", len(ww1_rails.RULES)); (D / "work/ww1.txt").write_text("\n".join(L), "utf-8"); json.dump(text, open(D / "work/ww1_text.json", "w"), ensure_ascii=False)
print("countries", len(tags), "| land", sum(n.values()), "| events", len(ev), "| capitals", {t: caps[t] for t in major})
