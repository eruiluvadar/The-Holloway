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

import json, math, pathlib
D = pathlib.Path(__file__).resolve().parent.parent
DEV = dict(x.split(":") for x in "GBR:1 USA:1 DEU:.95 BEL:.95 CHE:.8 LUX:.9 FRA:.7 SWE:.6 NLD:.65 DNK:.6 NOR:.5 CZE:.65 AUT:.6 CAN:.5 AUS:.5 NZL:.5 ITA:.45 POL:.45 HUN:.4 IRL:.4 ESP:.35 FIN:.32 EST:.32 LVA:.35 SVN:.35 SVK:.32 PRT:.25 RUS:.28 UKR:.32 BLR:.2 LTU:.22 JPN:.42 ARG:.38 URY:.33 CHL:.28 CUB:.28 ROU:.25 SRB:.2 HRV:.22 BIH:.16 BGR:.2 GRC:.22 TUR:.17 BRA:.18 MEX:.18 ZAF:.25 EGY:.14 DZA:.1 TUN:.08 CHN:.11 IND:.12 PAK:.1 BGD:.1 MMR:.09 IDN:.12 MYS:.18 VNM:.09 THA:.09 PHL:.12 KOR:.13 PRK:.13 TWN:.18 IRN:.08 IRQ:.08 SYR:.1 LBN:.13 ISR:.11 GEO:.18 ARM:.13 AZE:.25 KAZ:.07 UZB:.09".split())
AFR = "DZA AGO BEN BWA BFA BDI CMR CAF TCD COG COD CIV DJI EGY GNQ ERI ETH GAB GMB GHA GIN GNB KEN LSO LBR LBY MDG MWI MLI MRT MAR MOZ NAM NER NGA RWA SEN SLE SOM SOL ZAF SDN SDS SWZ TZA TGO TUN UGA ZMB ZWE SAH".split()
HUB = [(7.2,51.4,2.4),(-2.3,53.6,2.1),(-1.7,52.5,1.8),(-.1,51.5,2),(-4.2,55.9,1.7),(13.4,52.5,1.9),(12.9,50.9,1.6),(18.9,50.3,1.9),(2.35,48.85,2.2),(3.1,50.6,1.9),(4.85,45.75,1.5),(4.5,50.5,1.6),(16.4,48.2,1.8),(14.4,50.1,1.6),(19.05,47.5,1.6),(9.2,45.5,1.9),(7.7,45.05,1.7),(30.3,59.9,2.6),(37.6,55.75,2.4),(37.9,48.2,2.1),(19.4,51.8,1.8),(49.4,40.1,2),(-74,40.7,2.2),(-80,40.5,2.2),(-87.7,41.8,2),(-71,42.3,1.7),(139.7,35.7,1.9),(135.5,34.7,1.9),(121.5,31.2,2),(28.05,-26.2,3.5),(24.75,-28.7,1.8),(18.4,-33.9,1.5),(31.2,30.05,1.6),(29.9,31.2,1.5),(3.05,36.75,1.7),(2.2,41.4,2),(-2.9,43.3,1.8),(29,41,2),(27.1,38.4,1.6),(88.4,22.6,2),(72.8,18.95,2),(-58.4,-34.6,1.9),(-46.6,-23.5,1.9)]
PORTS = [(121.5, 31.2), (113.3, 23.1), (117.2, 39.1), (114.3, 30.6), (116.4, 39.9), (121.6, 38.9), (120.4, 36.1), (118.8, 32.05), (120.2, 30.3)]
def rich(c, b):
    if c == "ISL_COLONY": return .05
    if c in AFR: return dict(ZAF=.45, EGY=.35, DZA=.2, TUN=.2, ETH=.25, LBR=.3).get(c, .03)
    if c in ("IND", "PAK", "BGD", "MMR"): return .18
    if c == "CHN": return .6 if b >= .1 else .4 if b >= .06 else .25
    return 1.0
def worth(o, c):
    if c == "ISL_COLONY": return .01
    if c in AFR: return dict(ZAF=.16, EGY=.07, DZA=.04, TUN=.03).get(c, .003)
    if c in ("IND", "PAK", "BGD", "MMR"): return .035
    if c == "CHN": return .10 if min(math.hypot(o["lon"] - x, o["lat"] - y) for x, y in PORTS) < 1.3 else .06 if 121 < o["lon"] < 129 and 40 < o["lat"] < 46.5 else .03 if o["lon"] > 105 else .008
    return float(DEV.get(c, .09))
out = []; parts = {int(k): len(v) for k, v in json.load(open(D / 'work/map/kids.json')).items()}
for o in json.load(open(D / "work/match1914.json")):
    c = o["modern"]
    if not c: continue
    if c in "COM MUS CPV STP SYC MYT REU MDV".split(): c = "ISL_COLONY"
    if c in ("FRA", "GBR", "NLD", "DNK", "NOR", "PRT") and (o["lat"] < 30 or o["lon"] < -32): c = "ISL_COLONY"
    base = worth(o, c); near = max([1] + [k * max(0, 1 - math.hypot((o["lon"] - x) * math.cos(math.radians(y)), o["lat"] - y) / 1.6) for x, y, k in HUB]); out.append(f"{o['id']} {base * near:.4f} {min(.75, .15 + .45 * (base * near) ** .7):.3f} {rich(c, base) / parts.get(o.get('parent', o['id']), 1):.3f}")
(D / "game/holloway").mkdir(exist_ok=True); (D / "game/holloway/values_1914.txt").write_text("\n".join(out)); print("province values", len(out))
