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

import hashlib, json, os, pathlib, shutil, sys, zlib
R = pathlib.Path(__file__).resolve().parents[2]; O, G = map(pathlib.Path, sys.argv[1:3]); sha = lambda b: hashlib.sha256(b).hexdigest()
LEAVE = ("saves/", "settings/", "settings_map/", "holloway/globe_", "holloway/mini_"); W = 32000
def files(r): return {p.relative_to(r).as_posix(): p for p in r.rglob("*") if p.is_file() and p.name != ".DS_Store"}
def diff(a, b):
    n = min(len(a), len(b)); s = next((i for i in range(n) if a[i] != b[i]), n); e = next((i for i in range(n - s) if a[-1 - i] != b[-1 - i]), n - s)
    c = zlib.compressobj(9, zdict=a[s:][:W] or b"-"); return s, e, c.compress(b[s:len(b) - e]) + c.flush()
if __name__ == "__main__":
    a, b = files(O), files(G); new = [k for k in b if k not in a and not k.startswith(LEAVE)]; idx = {}; blob = bytearray()
    shutil.rmtree(R / "files", ignore_errors=True); shutil.rmtree(R / "changes", ignore_errors=True); (R / "changes").mkdir()
    for k in new: (R / "files" / k).parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(b[k], R / "files" / k)
    for k in sorted(k for k in b if k in a and not k.startswith(LEAVE)):
        x, y = a[k].read_bytes(), b[k].read_bytes()
        if x != y: s, e, d = diff(x, y); idx[k] = [sha(x)[:16], sha(y)[:16], s, e, len(blob), len(d)]; blob += d
    gone = sorted({"/".join(k.split("/")[:4]) for k in a if k.startswith("map/Earth/scenarios/") and k.count("/") > 3 and not (G / "/".join(k.split("/")[:4])).exists()})
    (R / "changes/data.bin").write_bytes(blob); (R / "changes/index.json").write_text(json.dumps(dict(changed=idx, left_out=gone), indent=0)); print(len(new), "own files,", len(idx), "changed files in", len(blob) // 1024, "KB,", len(gone), "scenarios left out")
