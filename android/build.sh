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

set -e; [ -d "$1/holloway" ] && [ -f "$2/build/phone/game.jar" ] || { echo 'Usage: android/build.sh "/path/to/the Holloway game folder" "/path/to/Holloway-Engine"'; echo 'Run setup.sh and then phone.sh in the engine folder first.'; exit 1; }
G="${1:A}"; E="${2:A}"; cd "${0:A:h}"; B=$PWD/../build/android; D=$B/downloads; mkdir -p $D; J=$(/usr/libexec/java_home -v 25+)/bin; K=${HOLLOWAY_KEY:-$HOME/.holloway}
while read -r sum url; do f=$D/${url##*/}; [ -f $f ] || curl -fsSL --retry 3 -o $f "$url" & done < downloads.txt; wait
while read -r sum url; do f=$D/${url##*/}; [ "$(shasum -a 256 $f | cut -d' ' -f1)" = "$sum" ] || { rm -f $f; echo "${url##*/} could not be downloaded correctly, run this again"; exit 1; }; done < downloads.txt
rm -rf $B/work; mkdir -p $B/work/{aar,classes,dex,res,apk,sign}; W=$B/work; A=$(echo $D/android-all-*.jar); unzip -qo $D/gdx-backend-android-*.aar -d $W/aar; unzip -qo $D/aapt2-*.jar -d $W; chmod +x $W/aapt2
$J/javac --release 17 -nowarn -cp "$E/build/phone/game.jar:$E/build/phone/gdx.jar:$W/aar/classes.jar:$A" -d $W/classes $(find src -name '*.java'); $J/jar cf $W/launcher.jar -C $W/classes .
$J/java -Xmx1800m -cp $(echo $D/r8-*.jar) com.android.tools.r8.D8 --release --min-api 26 --lib $A --output $W/apk $W/launcher.jar $E/build/phone/{game,gdx,gdx-freetype-1.14.2,gdx-jnigen-loader-2.5.2}.jar $W/aar/classes.jar > $W/d8.log 2>&1 || { tail -20 $W/d8.log; exit 1; }
$W/aapt2 compile --dir res -o $W/res.zip; $W/aapt2 link -o $W/base.apk -I $A --manifest AndroidManifest.xml $W/res.zip
for a in armeabi-v7a arm64-v8a x86_64; do mkdir -p $W/apk/lib/$a; for n in gdx-platform gdx-freetype-platform; do unzip -qjo $D/$n-*-natives-$a.jar '*.so' -d $W/apk/lib/$a; done; done
cp -Rc "$G" $W/apk/assets; rm -rf $W/apk/assets/{USGW-072.jar,saves,ic_32x32.ico} $W/apk/assets/holloway/*.bin(N) $W/apk/assets/holloway/globe_places.txt $W/apk/assets/*.log(N); find $W/apk -name .DS_Store -delete
(cd $W/apk/assets; zip -qrD1 ../map.pack map/Earth/data; rm -rf map/Earth/data; mv ../map.pack .)
(cd $W/apk; zip -qr1 -n .png:.ogg:.mp3:.wav:.jpg:.pack:.arsc ../base.apk .)
if [ ! -f "$K/android.p12" ]; then mkdir -p "$K"; chmod 700 "$K"; LC_ALL=C tr -dc 'A-Za-z0-9' < /dev/urandom | head -c 32 > "$K/android.txt" || true; $J/keytool -genkeypair -alias holloway -keyalg RSA -keysize 3072 -validity 12000 -storetype PKCS12 -keystore "$K/android.p12" -storepass:file "$K/android.txt" -dname "CN=The Holloway" 2>/dev/null; chmod 600 "$K"/android.*; echo "A signing key was made in $K. Keep it: updates only install over the old version with the same key."; fi
$J/javac -nowarn -cp $(echo $D/apksig-*.jar) -d $W/sign Sign.java; $J/java -Xmx1200m -cp "$(echo $D/apksig-*.jar):$W/sign" Sign "$K/android.p12" "$K/android.txt" $W/base.apk "$B/The Holloway.apk"
rm -rf $W/apk/assets $W/base.apk; ls -lh "$B/The Holloway.apk" | awk '{print $5}'; echo "ready: $B/The Holloway.apk"
