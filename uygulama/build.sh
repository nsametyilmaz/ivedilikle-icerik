#!/bin/bash
# AGP/Gradle olmadan APK derleme: aapt2 + javac + d8 + zipalign + apksigner.
# Kullanım: ./build.sh <versionName> <versionCode> [contentBaseUrl]
set -euo pipefail
cd "$(dirname "$0")"
VER=${1:-1.0.0}; CODE=${2:-1}; BASE=${3:-}
SDK=${ANDROID_SDK:-/opt/android-sdk}
BT=$SDK/build-tools/35.0.1
AJ=$SDK/platforms/android-35/android.jar
SIGN=${SIGN_PROPS:-/mnt/project-files/aciltip-app/imza/signing.properties}
OUT=build
rm -rf $OUT && mkdir -p $OUT/{res,gen,classes,assets,dex}

# Assets: arayüz + gömülü içerik
cp -r www $OUT/assets/www
cp -r ../site/content $OUT/assets/content

# Sürüm ve içerik adresi
sed -e "s/android:versionCode=\"[0-9]*\"/android:versionCode=\"$CODE\"/" -e "s/android:versionName=\"[^\"]*\"/android:versionName=\"$VER\"/" AndroidManifest.xml > $OUT/AndroidManifest.xml
mkdir -p $OUT/gen/com/samet/aciltip
cat > $OUT/gen/com/samet/aciltip/Config.java <<JAVA
package com.samet.aciltip;
public final class Config {
    public static final String VERSION_NAME = "$VER";
    public static final int VERSION_CODE = $CODE;
    public static final String CONTENT_BASE_URL = "$BASE";
}
JAVA

$BT/aapt2 compile --dir res -o $OUT/res/compiled.zip
$BT/aapt2 link -o $OUT/base.apk -I $AJ --manifest $OUT/AndroidManifest.xml -A $OUT/assets \
  --java $OUT/gen --min-sdk-version 26 --target-sdk-version 35 $OUT/res/compiled.zip

javac -nowarn -encoding UTF-8 --release 11 -classpath $AJ -d $OUT/classes $(find src $OUT/gen -name '*.java') 2>&1 | grep -v "bootstrap\|^1 warning\|^warning" || true
# --release 11 android.jar'ı görmezden gelebilir; sınıflar oluştu mu kontrol et
test -f $OUT/classes/com/samet/aciltip/MainActivity.class

java -cp $BT/lib/d8.jar com.android.tools.r8.D8 --release --min-api 26 --lib $AJ --output $OUT/dex $(find $OUT/classes -name '*.class')
cp $OUT/base.apk $OUT/unsigned.apk
(cd $OUT/dex && zip -q -j ../unsigned.apk classes.dex)
$BT/zipalign -f -p 4 $OUT/unsigned.apk $OUT/aligned.apk

if [ -f "$SIGN" ]; then
  KS=$(grep '^storeFile=' $SIGN | cut -d= -f2); PW=$(grep '^storePassword=' $SIGN | cut -d= -f2); AL=$(grep '^keyAlias=' $SIGN | cut -d= -f2)
  $BT/apksigner sign --ks "$KS" --ks-pass pass:$PW --ks-key-alias $AL --out $OUT/AcilTip-$VER.apk $OUT/aligned.apk
  $BT/apksigner verify $OUT/AcilTip-$VER.apk && echo "OK: $OUT/AcilTip-$VER.apk"
else
  echo "İmza dosyası yok: $SIGN"; exit 1
fi
