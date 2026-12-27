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

import json, zlib, struct, pathlib, re, math, numpy as np
from concurrent.futures import ThreadPoolExecutor
from shapely.geometry import Polygon
D = pathlib.Path(__file__).resolve().parent.parent; E = D / "game/map/Earth"; S = json.load(open(D / "work/map/split.json")); R = {int(k): [tuple(q) for q in v] for k, v in S["rings"].items()}; new = [tuple(x) for x in S["new"]]; par = dict(new); names = {int(k): v for k, v in S["names"].items()}
def scan(r, z):
    x0, y0 = min(x for x, _ in r), min(y for _, y in r); w, h = (max(x for x, _ in r) - x0) * z, (max(y for _, y in r) - y0) * z; q = np.array([((x - x0) * z, (y - y0) * z) for x, y in r], float); n = np.roll(q, -1, 0); yc = np.arange(h, dtype=float); a = np.zeros((h, w + 1), np.int32)
    for (xa, ya), (xb, yb) in zip(q, n):
        if ya == yb: continue
        k = np.where((yc >= min(ya, yb)) & (yc < max(ya, yb)))[0]
        if len(k): np.add.at(a, (k, np.clip(np.ceil(xa + (yc[k] - ya) * (xb - xa) / (yb - ya) - .5), 0, w).astype(int)), 1)
    return w, h, (np.cumsum(a, 1)[:, :w] % 2) == 1
def pic(d):
    for z in (1, 3, 4, 5, 6, 7):
        w, h, m = scan(R[d], z); b = np.zeros((h, w, 2), np.uint8); b[m] = (255, 254); f = E / f"data/scales/provinces/{z}/{d}"
        if f.exists(): f.unlink()
        f.write_bytes(zlib.compress(struct.pack(">iii", w, h, 2) + b.tobytes(), 6))
with ThreadPoolExecutor(4) as T: list(T.map(pic, R))
print("pictures", len(R) * 6)

src = (D / "work/map/cities_original"); have = [(float(x), float(y), n) for f in src.glob("cities*.json") for n, x, y in re.findall(r'Name:\s*"([^"]*)",\s*x:\s*(-?\d+),\s*y:\s*(-?\d+)', f.read_text("utf-8"))]; add = []
for d, (n, (x, y)) in names.items():
    if not any(math.dist((x, y), (a, b)) < 9 or n.lower() == m.lower() for a, b, m in have): add.append((n, round(x), round(y)))
t = (src / "cities_2.json").read_text("utf-8"); k = t.rindex("]"); head = t[:k].rstrip().rstrip(","); (E / "cities/cities_2.json").write_text(head + "".join(f',\n\t\t{{\n\t\t\tName: "{n}",\n\t\t\tx: {x},\n\t\t\ty: {y}\n\t\t}}' for n, x, y in add) + "\n\t" + t[k:], "utf-8")
nl = (D / "work/map/before/province_names/names").read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n"); nl += [""] * (S["old"] + len(new) - len(nl))
for d, (n, _) in names.items():
    if not nl[d].strip(): nl[d] = n
(E / "province_names/names").write_text("\n".join(nl), "utf-8"); print("towns added", len(add), "| names", sum(1 for d, _ in new if nl[d].strip()), "of", len(new), "new provinces")

m = json.load(open(D / "work/match1914_original.json")); by = {o["id"]: o for o in m}; la, ly = np.array(S["la"]), np.array(S["ly"]); o_ = np.argsort(ly); kids = {int(k): v for k, v in S["kids"].items()}
for d, r in R.items():
    p = by[par.get(d, d)]; g = Polygon(r); c = g.representative_point() if not g.is_valid else g.centroid; q = dict(p, id=d, lon=round((c.x - S["lon"][1]) / S["lon"][0], 2), lat=round(float(np.interp(c.y, ly[o_], la[o_])), 2) if c.y > ly.min() else p["lat"], area=round(abs(g.area), 1))
    if d in par: q["parent"] = par[d]; m.append(q)
    else: by[d].update({k: q[k] for k in ("lon", "lat", "area")})
m.sort(key=lambda o: o["id"]); assert [o["id"] for o in m] == list(range(len(m))); json.dump(m, open(D / "work/match1914.json", "w"), ensure_ascii=False); json.dump({str(k): v for k, v in kids.items()}, open(D / "work/map/kids.json", "w"))
L = {int(x) for x in (D / "work/map/owned1936.txt").read_text().split()}; (D / "work/owned1936.txt").write_text(" ".join(map(str, sorted(L | {d for d, i in new if i in L}))))
T = dict(l.split() for l in open(D / "work/map/tags36.txt")); T.update({str(d): T[str(i)] for d, i in new if str(i) in T}); (D / "work/tags36.txt").write_text("\n".join(f"{k} {v}" for k, v in T.items()))
c = (D / "work/map/config_original.json").read_text("utf-8"); c = c.replace("NumberOfProvinces: 4491", f"NumberOfProvinces: {len(m)}").replace('Author: "Łukasz Jakowski"', 'Author: "Ilúvatar"'); (E / "config.json").write_text(c, "utf-8"); print("map provinces", len(m), re.search(r"Author: .*", c)[0])
