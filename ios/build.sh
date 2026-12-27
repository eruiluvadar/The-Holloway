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

set -e; [ -d "$1/holloway" ] && [ -f "$2/build/phone/game.jar" ] || { echo 'Usage: ios/build.sh "/path/to/the Holloway game folder" "/path/to/Holloway-Engine" [simulator]'; echo 'Run setup.sh and then phone.sh in the engine folder first. Xcode and ffmpeg are needed.'; exit 1; }
G="${1:A}"; E="${2:A}"; cd "${0:A:h}"; B=$PWD/../build/ios; B=${B:A}; D=$B/downloads; W=$B/work; mkdir -p $D; J=$(/usr/libexec/java_home -v 25+)/bin
while read -r sum url; do f=$D/${url##*/}; [ -f $f ] || curl -fsSL --retry 3 -o $f "$url" & done < downloads.txt; wait
while read -r sum url; do f=$D/${url##*/}; [ "$(shasum -a 256 $f | cut -d' ' -f1)" = "$sum" ] || { rm -f $f; echo "${url##*/} could not be downloaded correctly, run this again"; exit 1; }; done < downloads.txt
rm -rf $W; mkdir -p $W/{classes,extra/sounds,extra/music}; tar xzf $D/robovm-dist-*.tar.gz -C $W; R=$(echo $W/robovm-*(/))
for f in $G/sounds/*.ogg $G/music/*.ogg; do ffmpeg -loglevel error -y -i "$f" -b:a 128k "$W/extra/${f:h:t}/${f:t:r}.mp3"; done
sips -z 120 120 $G/logo.png --out $W/extra/Icon60@2x.png >/dev/null; sips -z 180 180 $G/logo.png --out $W/extra/Icon60@3x.png >/dev/null; sips -z 152 152 $G/logo.png --out $W/extra/Icon76@2x~ipad.png >/dev/null; sips -z 167 167 $G/logo.png --out $W/extra/Icon83.5@2x~ipad.png >/dev/null
$J/java -Xmx1200m -cp $(echo $D/r8-*.jar) com.android.tools.r8.D8 --classfile --release --min-api 21 --lib $(echo $D/android-all-*.jar) --classpath $E/build/phone/gdx.jar --classpath $E/build/phone/gdx-freetype-1.14.2.jar --output $W/game.jar $E/build/phone/game.jar > $W/d8.log 2>&1 || { tail -20 $W/d8.log; exit 1; }
CP="$W/game.jar:$E/build/phone/gdx.jar:$(echo $D/gdx-backend-robovm-*.jar):$(ls $D/gdx-*natives-ios.jar | paste -sd: -):$E/build/phone/gdx-freetype-1.14.2.jar:$E/build/phone/gdx-jnigen-loader-2.5.2.jar:$R/lib/robovm-cocoatouch.jar:$R/lib/robovm-objc.jar"
$J/javac -source 8 -target 8 -Xlint:-options -nowarn -bootclasspath $R/lib/robovm-rt.jar -cp "$CP" -d $W/classes $(find src -name '*.java')
sed "s#@GAME@#$G#; s#@EXTRA@#$W/extra#" robovm.xml > $W/robovm.xml; cp Info.plist.xml $W/; cp robovm.properties $W/
A=(-arch arm64 -skipsign); [ "$3" = simulator ] && A=(-arch arm64-simulator)
cd $W; $J/java --enable-native-access=ALL-UNNAMED -Xmx${HOLLOWAY_MEM:-3g} -cp $(echo $D/robovm-dist-compiler-*.jar) org.robovm.compiler.AppCompiler -home $R -properties robovm.properties -config robovm.xml -cp "$W/classes:$CP" -os ios $A -threads ${HOLLOWAY_THREADS:-4} -d $W/app
[ "$3" = simulator ] && { echo "ready: $W/app"; exit 0; }
rm -rf app/_CodeSignature; mkdir Payload; mv app "Payload/The Holloway.app"; rm -f "$B/The Holloway unsigned.ipa"; zip -qry "$B/The Holloway unsigned.ipa" Payload; ls -lh "$B/The Holloway unsigned.ipa" | awk '{print $5}'; echo "ready: $B/The Holloway unsigned.ipa"
