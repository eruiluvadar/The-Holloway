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

import json, math, random, collections, pathlib, numpy as np
from shapely.geometry import Polygon, LineString, Point
D = pathlib.Path(__file__).resolve().parent.parent; random.seed(1914)
P = [json.loads(l) for l in open(D / "work/map/provinces.jsonl")]; N = len(P); J = json.load(open(D / "work/map/proj.json"))
M = {o["id"]: o for o in json.load(open(D / "work/match1914_original.json" if (D / "work/match1914_original.json").exists() else D / "work/match1914.json"))}
C = [(o["lon"], o["lat"], np.mean([min(P[i]["lPointsX"]), max(P[i]["lPointsX"])]), np.mean([min(P[i]["lPointsY"]), max(P[i]["lPointsY"])])) for i, o in M.items() if o["terrain"] and o["area"] < 3000]
C = np.array([c for c in C if abs(c[0] * 11.8941 + 2100 - c[2]) < 40]); AX = np.polyfit(C[:, 0], C[:, 2], 1); lats = np.unique(np.round(C[:, 1])); YM = [(a, np.median(C[np.abs(C[:, 1] - a) < .75][:, 3] )) for a in lats if (np.abs(C[:, 1] - a) < .75).sum() > 2]; la, ly = map(np.array, zip(*YM))
def xy(lon, lat):
    if lat > la[-1]: k = np.polyfit(np.log(np.tan(np.pi / 4 + np.radians(la[-25:]) / 2)), ly[-25:], 1); y = np.polyval(k, math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))
    else: y = np.interp(lat, la, ly)
    return AX[0] * lon + AX[1], y
PLACES = """Khatanga 102.5 71.98;Cape Chelyuskin 104.3 77.4;Taymyr 99 74.6;Nordvik 111 73.9;Pyasina 90 73.6;Dudinka 86.2 69.4;Dikson 80.6 73.4;Golchikha 83.6 71.7;Gyda 78.5 70.9;Volochanka 94.5 70.97;Putorana 94 69;Khantayka 88.6 68.2;Yessey 102.2 68.5;Tura 100.2 64.3;Olenyok 112.5 68.5;Kotuy 102.5 66.6;Obdorsk 66.7 66.5;Nyda 72.9 66.6;Tambey 71.8 71.4;Yamal 69.5 69.3;Taz 78.7 67.4;Turukhansk 87.9 65.8;Yanov Stan 83.5 65.9;Verkhneimbatsk 87.9 63.2;Tolka 82 63.9;Pustozersk 52.6 67.6;Ust-Tsilma 52.2 65.5;Khabarovo 60.4 69.5;Khorey-Ver 58 67.3;Ust-Usa 57 65.97;Beryozovo 65.1 63.9;Muzhi 64.7 65.3;Saranpaul 61 64.3;Surgut 73.4 61.3;Samarovo 69 61;Kazym 67.3 63.7;Nizhnevartovsk 76.6 60.9;Laryak 80.2 61.1;Vorogovo 89.6 61;Sym 87.9 60.4;Yerbogachen 108 61.3;Vanavara 102.3 60.4;Podkamennaya Tunguska 90.2 61.6;Baykit 96.4 61.7;Uchami 96.5 63.8;Yeniseysk 92.2 58.5;Boguchany 97.5 58.4;Kuyumba 97 61;Preobrazhenka 108 60;Ust-Kut 105.8 56.8;Kirensk 108.1 57.8;Bodaybo 114.2 57.9;Vitim 112.6 59.5;Aldan 125.4 58.6;Nelkan 136.1 57.7;Uchur 131 57.6;Suntar 117.6 62.2;Nyurba 118.3 63.3;Mukhtuya 114.9 60.7;Chona 110.5 62.3;Vilyuysk 121.6 63.8;Yakutsk 129.7 62;Namtsy 129.6 62.7;Ust-Olenyok 119.9 72.9;Bulun 127 70.7;Saskylakh 114.1 71.9;Zhigansk 123.4 66.8;Tyung 119 65;Markha 114.5 65.4;Zhilinda 114 70.1;Siktyakh 125 69.8;Kazachye 136.2 70.7;Omoloy 131.8 70.4;Verkhoyansk 133.4 67.5;Russkoye Ustye 149.2 71;Khroma 143.5 71.2;Abyy 145 68.4;Zashiversk 142.6 67.4;Moma 143.1 66.4;Verkhnekolymsk 150.9 65.7;Srednekolymsk 153.7 67.4;Nizhnekolymsk 160.8 68.5;Alazeya 153.5 69.9;Oymyakon 142.8 63.4;Tompo 137 63.9;Amga 132 60.9;Ust-Maya 134.5 60.4;Anyuysk 161.8 68.2;Markovo 170.3 64.8;Pevek 170.3 69.6;Chaun 171 68.4;Novo-Mariinsk 177.3 64.8;Uelen 189.8 66.1;Providence Bay 186.8 64.6;Vankarem 184 67.7;Amguema 180.5 67.5;Gizhiga 160.4 62.2;Penzhino 166 63.4;Omolon 160.4 65.2;Seymchan 152.4 62.9;Korkodon 154.3 64.7;Ola 151.2 59.8;Kolyma 148.2 62.4;Taskan 150 63;Okhotsk 143.1 59.5;Ayan 138 56.6;Tommot 126.3 59;Olyokminsk 120.4 60.4;Nagorny 124.9 56.1;Narym 81.6 58.9;Ket 86 59;Losinoborskoye 89.2 58.5;Chara 118.3 56.9;Kalakan 117 55.2;Tungir 120.4 55.3;Ust-Shchugor 57.7 64.2;Troitsko-Pechorsk 56.2 62.8;Belushya Guba 52.9 71.6;Matochkin Shar 55.6 73.2;Krestovaya Guba 57 74.4;Cape Zhelaniya 67 76.6;Pinega 43.4 64.7;Mezen 44.3 65.8;Leshukonskoye 45.8 64.9
Baker Lake -96 64.3;Chesterfield Inlet -91.5 63.5;Repulse Bay -87 66.5;Back River -96.5 66.8;Garry Lake -100 66;Fort Good Hope -128.6 66.3;Fort Norman -125.6 64.9;Fort Franklin -122.5 65.3;Fort McPherson -134.8 67.4;Dease Arm -120 67.3;Fort Rae -116.5 63.3;Pangnirtung -66.2 66.2;Cape Dorset -75.5 64.5;Lake Harbour -70 62.9;Pond Inlet -78 72.5;Nettilling -71 66.5;Clyde River -70 70.3;Point Barrow -156.5 71.1;Kotzebue -161.5 66.9;Fort Yukon -145.3 66.6;Nulato -158 64.8;Wiseman -150.1 67.5;Nome -164.8 64.8;Point Hope -166 68.4;Fort Reliance -109 62.8;Dubawnt -101.5 63.1;Ennadai -101 61.1;Coppermine -115 67.9;Cambridge Bay -105.5 69.3;Prince Albert Sound -113 70.6;Holman -117 71;St. Michael -161.8 63.3;Holy Cross -159.7 62.2;Bethel -161.7 60.9;McGrath -155.6 63;Fairbanks -147.7 64.8;Valdez -146.2 61.3;Eagle -141.6 64.7;Copper Center -145.3 62;Fort Simpson -121.4 61.9;Fort Liard -123.5 60.3;Fort Providence -117.7 61.4;Fort Chipewyan -111.3 58.6;Fort McMurray -111.5 56.7;Fort Vermilion -116 58.4;Peace River -117.2 56.4;Dawson -139.4 64.1;Old Crow -139.7 67.5;Mayo -135.9 63.7;Dillingham -158.4 59.2;Iliamna -154.9 59.8;Fort Nelson -122.7 58.8;Fort St. John -121 56.4;Dease Lake -129.9 58.5;Cree Lake -106.6 57.5;Brochet -102 57.8;Fort Chimo -68.5 58;George River -66 58;Port Harrison -77.9 58.5;Wakeham Bay -72 61.4
Charchan 85.5 38.2;Keriya 81.8 36.9;Kucha 82.9 41.6;Khotan River 80.8 39;Charkhlik 88.2 39.1;Lop Nur 90.5 40.2;Korla 86.3 41.6;Birjand 59.2 32.8;Qaen 59.2 33.7;Tabas 56.9 33.6;Robat-e Khan 55.9 33.3;Ravar 56.8 32.3;Ardestan 52.4 33.4;Nain 53.1 32.9;Khur 55 33.8;Anarak 53.8 33.4;Yazd 54.4 31.9;Abarkuh 53.4 31.2;Bafq 55.3 31.6;Rafsanjan 56 30.4;Shahr-e Babak 55.1 30.1;Zarand 56.5 30.8;Neyriz 54.3 29.2;Arsanjan 53.3 29.9;Zabol 61.5 31;Khash 61.2 28.2;Nosratabad 60 29.9;Iranshahr 60.7 27.2;Bent 59.5 26.3;Thamud 49.9 17.4;Sanaw 51 18;Shibam 48.6 15.9;Al Abr 47.4 16.2;Tarim 49 16.2;Mukalla 49.1 14.7;Sayhut 51.1 15.4;Afif 42.9 23.9;Dawadimi 44.3 24.4;Haradh 49.1 24.2;Yabrin 49 23.3;Al Kharj 47.3 24;Layla 46.7 22.4;Hautat Bani Tamim 46.8 23.5;Sakaka 40.2 30;Dumat al-Jandal 39.8 29.9;Sirhan 38.8 30.9;Lina 43.7 28.8;Rafha 43.4 29.5;Baqaa 42.4 28.1;Hafar al-Batin 46 28.4;Qaryat al-Ulya 47.6 27.6;Al Ha'it 40.6 26;Samira 42.1 26.4;Mawqaq 41.2 27.4;Ash Shamli 40.4 26.9;Jubbah 40.9 28;Herat 62.2 34.4;Sabzawar 62.1 33.4;Obeh 63.1 34.4;Farah 62.1 32.4;Anar Dara 61.7 32.8;Merv 61.8 37.6;Takhta-Bazar 62.9 36;Kushka 62.3 35.4;Yolotan 62.4 37.2;Bakharden 57.4 38.5;Darvaza 58.4 40.1;Tejen 60.5 37.4;Serakhs 61 36.7;Tayma 38.6 27.6;Al-Ula 38 26.8;Khaybar 39.2 25.8;Al Wajh 36.7 26.3;Umluj 37.4 25.2;Rutba 40.3 33;Al Qaim 41 34.2;Nukhayb 42 32.1;Sinjar 41.9 36.3;Tal Afar 42.5 36.4;Hatra 42.7 35.7;Ibri 56.4 23.2;Adam 57.2 22.4;Marib 45.4 15.6;Al Hazm 45.2 16.3;Barat 45 16.8;Thumrait 53.9 17.8;Shisr 53.7 18.4;Hayma 53 18.6"""
PLACES = [(" ".join(q.split()[:-2]), float(q.split()[-2]), float(q.split()[-1])) for l in PLACES.split("\n") for q in l.split(";")]
B = lambda p: p["lProvinceBorder"] or []
ring = lambda p: list(zip(p["lPointsX"], p["lPointsY"]))
def loops(r):
    seen, st, off = {}, [], []
    for q in r:
        if q in seen:
            k = seen[q]; lp = st[k:]; off.append((q, lp)); [seen.pop(z, None) for z in lp[1:]]; st = st[:k + 1]
        else: seen[q] = len(st); st.append(q)
    cand = [st] + [l for _, l in off]; big = max(range(len(cand)), key=lambda k: Polygon(cand[k]).area if len(cand[k]) > 2 else 0)
    if big: return None, None
    return st, off
def main_shape(r):
    for k in range(0, len(r), max(1, len(r) // 40)):
        st, off = loops(r[k:] + r[:k])
        if st:
            if Polygon(st).is_valid: return st, off
            fixed = [q for z, q in enumerate(st)]
            for _ in range(12):
                break
    return None, None
def hang(r, off):
    for q, lp in reversed(off):
        if q in r: k = r.index(q); r = r[:k] + lp + r[k:]
    return r
def cut(poly, a, b):
    R = list(poly.exterior.coords)[:-1]; R = [(int(x), int(y)) for x, y in R]; mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; best = None
    for tries in range(60):
        t = random.uniform(-.55, .55) if tries else 0; s = random.uniform(-.12, .12) * L if tries else 0; ux, uy = -dy / L, dx / L; ux, uy = ux * math.cos(t) - uy * math.sin(t), ux * math.sin(t) + uy * math.cos(t); ox, oy = mx + s * dx / L, my + s * dy / L
        g = LineString([(ox - ux * 9000, oy - uy * 9000), (ox + ux * 9000, oy + uy * 9000)]).intersection(poly); parts = [g] if g.geom_type == "LineString" else [q for q in getattr(g, "geoms", []) if q.geom_type == "LineString"]
        if not parts: continue
        seg = min(parts, key=lambda q: q.distance(Point(ox, oy))); (x0, y0), (x1, y1) = seg.coords[0], seg.coords[-1]; i = min(range(len(R)), key=lambda k: (R[k][0] - x0) ** 2 + (R[k][1] - y0) ** 2); j = min(range(len(R)), key=lambda k: (R[k][0] - x1) ** 2 + (R[k][1] - y1) ** 2)
        if i == j or abs(i - j) in (1, len(R) - 1): continue
        for amp in (.11, .07, .04, .015):
            pts = [R[i], R[j]]; step = math.dist(*pts); w = step * amp
            while step > 5:
                n = [pts[0]]
                for u, v in zip(pts, pts[1:]): l = math.dist(u, v) or 1; o = random.uniform(-w, w); n += [((u[0] + v[0]) / 2 - (v[1] - u[1]) / l * o, (u[1] + v[1]) / 2 + (v[0] - u[0]) / l * o), v]
                pts = n; step /= 2; w *= .55
            path = [pts[0]]
            for q in pts[1:]:
                q = (round(q[0]), round(q[1]))
                if q != path[-1]: path.append(q)
            if len(set(path)) != len(path) or len(path) < 2 or set(path[1:-1]) & set(R): continue
            ls = LineString(path)
            if not ls.is_simple or len(path) > 2 and not poly.buffer(-.4).covers(LineString(path[1:-1]) if len(path) > 3 else Point(path[1])) or not poly.buffer(.01).covers(ls): continue
            lo, hi = min(i, j), max(i, j); mid = path if R[lo] == path[0] else path[::-1]; r1 = R[lo:hi + 1] + mid[::-1][1:-1]; r2 = R[hi:] + R[:lo + 1] + mid[1:-1]; p1, p2 = Polygon(r1), Polygon(r2)
            if p1.is_valid and p2.is_valid and p1.contains(Point(a)) != p1.contains(Point(b)):
                f = min(p1.area, p2.area) / poly.area
                if best is None or f > best[0]: best = (f, p1, p2)
                break
        if best and best[0] > .3 and tries > 12: break
    return best
def divide(poly, seeds):
    if len(seeds) == 1: return [(poly, seeds[0])]
    A = np.array([s[1] for s in seeds]); c = A - A.mean(0); ax = np.linalg.svd(c)[2][0]; o = np.argsort(c @ ax); h = len(o) // 2; g = [[seeds[k] for k in o[:h]], [seeds[k] for k in o[h:]]]
    a, b = g[0][-1][1], g[1][0][1]; r = cut(poly, a, b)
    if not r or r[0] < .12: return [(poly, seeds[0])]
    out = []
    for q in r[1:]:
        s = [z for z in seeds if q.contains(Point(z[1]))]
        out += divide(q, s) if s else []
    return out if sum(p.area for p, _ in out) > poly.area * .995 else [(poly, seeds[0])]
new, groups, names = [], {}, {}; used = set(); BADS = []
for i, o in M.items():
    p = P[i]
    if i in (180, 909, 910) or p["iLevelOfPort"] < -1 or not o["terrain"] or not p["lPointsX"]: continue
    g = Polygon(ring(p)); off = []
    if not g.is_valid:
        st, off = main_shape(ring(p))
        if not st: BADS.append((i, round(abs(g.area)))); continue
        g = Polygon(st)
    mid = 34 < o["lon"] < 65 and 12 < o["lat"] < 40; small = 235 if mid else 2300 if abs(o["lat"]) > 50 or o["lat"] > 45 else 1500
    if g.area < small * 2.1: continue
    S = []
    for n, lo, la_ in PLACES:
        q = xy(lo, la_)
        if n not in used and g.buffer(-1.5).contains(Point(q)): S.append((n, q))
    if not S: continue
    c = g.representative_point(); k = min(len(S) + (len(S) == 1), int(g.area // small), 5); pick = [S[0]]
    while len(pick) < min(k, len(S)): pick.append(max((s for s in S if s not in pick), key=lambda s: min(math.dist(s[1], q[1]) for q in pick)))
    if len(pick) == 1: far = max(((x, y) for x in np.linspace(*g.bounds[0::2], 25) for y in np.linspace(*g.bounds[1::2], 25) if g.buffer(-3).contains(Point(x, y))), key=lambda q: math.dist(q, pick[0][1]), default=None); pick = pick + [(None, far)] if far else pick
    if len(pick) < 2: continue
    parts = divide(g, pick)
    if len(parts) < 2: continue
    parts.sort(key=lambda z: (z[1][0] is not None, -z[0].area)); ids = []
    for n, (q, s) in enumerate(parts): d = i if n == 0 else N + len(new); ids.append(d); (new.append((d, i)) if n else None); names[d] = s; used.add(s[0])
    todo = list(off); G2 = []
    for d, (q, s) in zip(ids, parts):
        r_ = [(int(x), int(y)) for x, y in list(q.exterior.coords)[:-1]]
        for _ in range(3):
            for z in [z for z in reversed(todo) if z[0] in r_]: r_ = hang(r_, [z]); todo.remove(z)
        G2.append((d, r_))
    groups[i] = G2
print("shapes that cross themselves", sorted(BADS, key=lambda x: -x[1])[:12]); print("split", len(groups), "provinces into", sum(map(len, groups.values())), "| new", len(new), "| total", N + len(new))
import collections; print("by country", collections.Counter(M[i]["owner"] for _, i in new).most_common(20))
E = lambda r: {frozenset((r[k], r[(k + 1) % len(r)])) for k in range(len(r))}
R = {d: r for g in groups.values() for d, r in g}; edges = {d: E(r) for d, r in R.items()}; kids = {i: [d for d, _ in g] for i, g in groups.items()}
info = {d: i for d, i in new}
lines = collections.defaultdict(list)
def owner_of(i, u, v):
    if i not in kids: return i
    e = frozenset((u, v))
    for d in kids[i]:
        if e in edges[d]: return d
    m = ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2); return min(kids[i], key=lambda d: Polygon(R[d]).exterior.distance(Point(m)))
touched = set(); empty = []
for i, p in enumerate(P):
    for b in B(p):
        j = b["withProvinceID"]; q = list(zip(b["lPointsX"], b["lPointsY"]))
        if i not in kids and j not in kids: lines[(i, j)].append(q); continue
        touched |= {i, j}
        if len(q) < 2: empty.append((i, j, q)); continue
        run = None
        for u, v in zip(q, q[1:]):
            k = tuple(sorted((owner_of(i, u, v), owner_of(j, u, v))))
            if run and run[0] == k: run[1].append(v)
            else:
                if run: lines[run[0]].append(run[1])
                run = [k, [u, v]]
        lines[run[0]].append(run[1])
for i, ds in kids.items():
    for x in range(len(ds)):
        for y in range(x + 1, len(ds)):
            sh = edges[ds[x]] & edges[ds[y]]; r = R[ds[x]]; chain = []
            for k in list(range(len(r))) + [0]:
                u, v = r[k], r[(k + 1) % len(r)]
                if frozenset((u, v)) in sh:
                    if chain and chain[-1][-1] == u: chain[-1].append(v)
                    else: chain.append([u, v])
            if len(chain) > 1 and chain[0][0] == chain[-1][-1]: chain[-1] += chain[0][1:]; chain.pop(0)
            seen = set()
            for c_ in chain:
                if tuple(c_) not in seen and len(c_) > 1: seen.add(tuple(c_)); lines[tuple(sorted((ds[x], ds[y])))].append(c_)
sea = lambda i: i < N and P[i]["iLevelOfPort"] < -1
nb = collections.defaultdict(set)
for (a, b), L in lines.items(): nb[a].add(b); nb[b].add(a)
for i, j, q in empty:
    fi, fj = (min(kids[z], key=lambda d: Polygon(R[d]).distance(Polygon(ring(P[w])))) if z in kids else z for z, w in ((i, j), (j, i))); lines[tuple(sorted((fi, fj)))].append([]); nb[fi].add(fj); nb[fj].add(fi)
out = []; change = set(R) | touched
for d in sorted(change):
    par = info.get(d, d); r = R.get(d) or ring(P[d]); old = P[par]
    if d in R or d in touched:
        keep_l = [x for x in old["lNeighboringProvinces"] if x not in kids] if d not in R and d not in kids else []; ln = set(keep_l) | {x for x in nb[d] if not (sea(x) and not sea(par))} if not sea(par) else set(x for x in old["lNeighboringProvinces"] if x not in kids) | {x for x in nb[d]}
        sn = {x for x in nb[d] if sea(x)} | ({x for x in old["lNeighboringSeaProvinces"]} if d not in R else set())
        if not sea(par): ln = {x for x in ln if not sea(x)}
    port = old["iLevelOfPort"] if d not in R else (0 if sn and old["iLevelOfPort"] >= 0 else -1)
    bl = [(b, q) for (a, b), L in lines.items() if a == d for q in L] if d < N + len(new) else []
    out.append("\t".join([str(d), str(par), ",".join(str(x) for x, _ in r), ",".join(str(y) for _, y in r), str(port), ",".join(map(str, sorted(ln))), ",".join(map(str, sorted(sn))), ";".join(f"{b}:" + ",".join(f"{x} {y}" for x, y in q) for b, q in bl), "1" if d in R else "0"]))
(D / "work/map/changes.tsv").write_text("\n".join(out), "utf-8"); json.dump(dict(old=N, new=new, kids=kids, names={str(k): v for k, v in names.items() if v[0]}, rings={str(d): r for d, r in R.items()}, lon=[AX[0], AX[1]], la=list(map(float, la)), ly=list(map(float, ly))), open(D / "work/map/split.json", "w"))
print("files to write", len(out), "| area kept", [(i, round(sum(Polygon(r).area for _, r in g) - Polygon(ring(P[i])).area)) for i, g in groups.items() if abs(sum(Polygon(r).area for _, r in g) - Polygon(ring(P[i])).area) > 2] or True, "| smallest new", round(min(Polygon(R[d]).area for d, _ in new)), "| places not used", sum(n not in used for n, _, _ in PLACES))
