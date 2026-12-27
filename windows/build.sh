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

set -e; [ -d "$1/holloway" ] && [ -f "$2/build/game-classes.jar" ] || { echo 'Usage: windows/build.sh "/path/to/the Holloway game folder" "/path/to/Holloway-Engine"'; echo 'Run setup.sh in the engine folder first.'; exit 1; }
G="${1:A}"; E="${2:A}"; cd "${0:A:h}"; B=$PWD/../build/windows; O="$B/The Holloway"; mkdir -p $B/downloads; J=$(/usr/libexec/java_home -v 25+)/bin; W=x86_64-w64-mingw32
command -v $W-gcc >/dev/null || { echo "mingw-w64 is needed:  brew install mingw-w64"; exit 1; }
while read -r sum url; do f=$B/downloads/${url##*/}; [ -f $f ] || curl -fsSL --retry 3 -o $f "$url" & done < downloads.txt; wait
while read -r sum url; do f=$B/downloads/${url##*/}; [ "$(shasum -a 256 $f | cut -d' ' -f1)" = "$sum" ] || { rm -f $f; echo "${url##*/} could not be downloaded correctly, run this again"; exit 1; }; done < downloads.txt
rm -rf "$O"; mkdir -p "$O/engine/lib"
$J/jar cf "$O/engine/a-engine.jar" -C $E/build/classes . ; $J/jar cf "$O/engine/b-patch.jar" -C $E/build/patch . ; $J/jar cf "$O/engine/c-shim.jar" -C $E/build/engine/shim . ; cp $E/build/game-classes.jar "$O/engine/d-game.jar"
cp $(ls $E/build/lib/*.jar | grep -v macos) $B/downloads/*natives-windows.jar "$O/engine/lib/"
rm -rf $B/java; mkdir $B/java; unzip -qo $B/downloads/*jre_x64_windows*.zip -d $B/java; mv $B/java/*(/) "$O/java"
$W-windres launcher.rc -O coff -o $B/launcher.o; $W-gcc -O2 -Wall -mwindows -static launcher.c $B/launcher.o -o "$O/The Holloway.exe" -lgdi32 -lshell32; $W-strip "$O/The Holloway.exe"
cp -Rc "$G" "$O/game"; rm -rf "$O"/game/USGW-072.jar "$O"/game/saves/*(N) "$O"/game/holloway/*.bin(N) "$O"/game/holloway/globe_places.txt "$O"/game/*.log(N); find "$O" -name .DS_Store -delete; cp ../LICENSE ../CREDITS.md "$O/"
if [ "$3" != folder ]; then rm -f "$B/The Holloway Windows.zip"; (cd $B; zip -qr1 "The Holloway Windows.zip" "The Holloway"); ls -lh "$B/The Holloway Windows.zip" | awk '{print $5}'; fi; echo "ready: $O"
