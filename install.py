#!/usr/bin/env python3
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

import hashlib, json, pathlib, shutil, subprocess, sys, zlib
R = pathlib.Path(__file__).resolve().parent; sha = lambda b: hashlib.sha256(b).hexdigest()[:16]
def main():
    if len(sys.argv) != 3: sys.exit('Usage: python3 install.py "/path/to/USGW 0.7.2" "/path/for/the new folder"')
    old, new = (pathlib.Path(x).expanduser().resolve() for x in sys.argv[1:]); q = json.loads((R / "changes/index.json").read_text()); data = (R / "changes/data.bin").read_bytes()
    if not (old / "USGW-072.jar").is_file(): sys.exit(f"USGW-072.jar was not found in {old}")
    if new.exists(): sys.exit(f"{new} already exists. Choose a new folder, so nothing gets overwritten.")
    if old == new or old in new.parents: sys.exit("The new folder must be outside the USGW folder.")
    wrong = [k for k, v in q["changed"].items() if not (old / k).is_file() or k != "config.ini" and sha((old / k).read_bytes()) != v[0]]
    if wrong: sys.exit(f"This is not an unchanged USGW 0.7.2: {len(wrong)} files differ, for example {wrong[0]}")
    new.parent.mkdir(parents=True, exist_ok=True)
    if sys.platform != "darwin" or subprocess.run(["/bin/cp", "-Rc", str(old), str(new)]).returncode: shutil.copytree(old, new, dirs_exist_ok=True)
    for k in q["left_out"]: shutil.rmtree(new / k)
    shutil.copytree(R / "files", new, dirs_exist_ok=True)
    for k, (a, b, s, e, at, size) in q["changed"].items():
        x = (old / k).read_bytes()
        if sha(x) != a: continue
        y = x[:s] + zlib.decompressobj(zdict=x[s:][:32000] or b"-").decompress(data[at:at + size]) + (x[len(x) - e:] if e else b"")
        if sha(y) != b: sys.exit(f"{k} did not come out right, please report this")
        (new / k).write_bytes(y)
    print(f"The Holloway is ready in {new}\nNext: open the Holloway Engine folder and run  ./setup.sh \"{new}\"")
main()
