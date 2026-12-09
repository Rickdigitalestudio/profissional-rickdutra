#!/usr/bin/env bash
# Auto Center Veloz — compila o APK sem Gradle, só com as ferramentas do Android SDK.
# Uso:
#   export ANDROID_HOME="$HOME/Android/sdk"
#   export JAVA_HOME="$HOME/jdk17"
#   ./build.sh            # gera AutoCenterVeloz-v1.0.apk nesta pasta
set -euo pipefail
cd "$(dirname "$0")"

ANDROID_HOME="${ANDROID_HOME:-$HOME/Android/sdk}"
JAVA_HOME="${JAVA_HOME:-$HOME/jdk17}"
BT="$ANDROID_HOME/build-tools/34.0.0"
ANDROID_JAR="$ANDROID_HOME/platforms/android-35/android.jar"
PKG="com.rickdigitalestudio.autocenterveloz"

mkdir -p build/dex build/classes

# 1. recursos (ícones, strings, cores, tema)
"$BT/aapt2" compile --dir res -o build/compiled.zip
"$BT/aapt2" link -o build/app-unaligned.apk \
  --manifest AndroidManifest.xml \
  -I "$ANDROID_JAR" -R build/compiled.zip \
  -A assets --auto-add-overlay

# 2. código (WebView que carrega o site)
"$JAVA_HOME/bin/javac" -source 8 -target 8 \
  -bootclasspath "$ANDROID_JAR" \
  -d build/classes \
  "java/com/rickdigitalestudio/autocenterveloz/MainActivity.java"

# 3. dex
"$BT/d8" --release --min-api 23 \
  --output build/dex --lib "$ANDROID_JAR" \
  "build/classes/com/rickdigitalestudio/autocenterveloz/MainActivity.class"

# 4. junta o dex no APK
cp build/app-unaligned.apk build/app.apk
python3 - "$PWD/build/app.apk" "$PWD/build/dex/classes.dex" <<'EOF'
import sys, zipfile
with zipfile.ZipFile(sys.argv[1], "a", zipfile.ZIP_DEFLATED) as z:
    z.write(sys.argv[2], "classes.dex")
EOF

# 5. alinha e assina (chave de depuração local — não versionada)
"$BT/zipalign" -f 4 build/app.apk build/app-aligned.apk
"$BT/apksigner" sign \
  --ks debug.keystore --ks-pass pass:android \
  --ks-key-alias androiddebugkey --key-pass pass:android \
  --out AutoCenterVeloz-v1.0.apk build/app-aligned.apk

# 6. verificação
"$BT/apksigner" verify --verbose AutoCenterVeloz-v1.0.apk
"$BT/zipalign" -c -v 4 AutoCenterVeloz-v1.0.apk >/dev/null
"$BT/aapt2" dump badging AutoCenterVeloz-v1.0.apk | head -n 6
ls -lh AutoCenterVeloz-v1.0.apk
