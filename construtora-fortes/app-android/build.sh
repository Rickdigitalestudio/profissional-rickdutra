#!/usr/bin/env bash

# Construtora Fortes — compila o APK sem Gradle, só com as ferramentas do Android SDK.
#
# Uso:
#
#   export ANDROID_HOME="$HOME/Android/sdk"
#   export JAVA_HOME="$HOME/jdk17"
#
#   ./build.sh            # gera ConstrutoraFortes-v1.0.apk nesta pasta
#
# O site embutido (assets/www/index.html) é copiado do index.html da pasta
# construtora-fortes/ — ou seja, o APK sempre sai com a versão publicada.
# Os ícones (res/mipmap-*) são gerados por scripts/make_icon.py antes do
# 1º build e NÃO são versionados no GitHub.

set -euo pipefail

cd "$(dirname "$0")"


ANDROID_HOME="${ANDROID_HOME:-$HOME/Android/sdk}"

JAVA_HOME="${JAVA_HOME:-$HOME/jdk17}"

BT="$ANDROID_HOME/build-tools/34.0.0"

ANDROID_JAR="$ANDROID_HOME/platforms/android-35/android.jar"

PKG="com.rickdigitalestudio.construtorafortes"


# 0. site embutido: copia a versão publicada do site para dentro do app
mkdir -p assets/www
cp ../index.html assets/www/index.html
cp ../icons/icon.svg assets/www/icon.svg 2>/dev/null || true


mkdir -p build/dex build/classes


# 1. recursos (ícones, strings, cores, tema)
"$BT/aapt2" compile --dir res -o build/compiled.zip

"$BT/aapt2" link -o build/app-unaligned.apk \
  --manifest AndroidManifest.xml \
  -I "$ANDROID_JAR" -R build/compiled.zip \
  -A assets --auto-add-overlay


# 2. código (WebView que carrega o site)
"$JAVA_HOME/bin/javac" -encoding UTF-8 -source 8 -target 8 \
  -bootclasspath "$ANDROID_JAR" \
  -d build/classes \
  "java/com/rickdigitalestudio/construtorafortes/MainActivity.java"


# 3. dex
"$BT/d8" --release --min-api 23 \
  --output build/dex --lib "$ANDROID_JAR" \
  "build/classes/com/rickdigitalestudio/construtorafortes/MainActivity.class"


# 4. junta o dex no APK
cp build/app-unaligned.apk build/app.apk

python3 - "$PWD/build/app.apk" "$PWD/build/dex/classes.dex" <<'EOF'
import sys, zipfile

with zipfile.ZipFile(sys.argv[1], "a", zipfile.ZIP_DEFLATED) as z:
    z.write(sys.argv[2], "classes.dex")

EOF


# 5. alinha e assina (chave de depuração local — não versionada)
if [ ! -f debug.keystore ]; then
  "$JAVA_HOME/bin/keytool" -genkeypair -v \
    -keystore debug.keystore -storepass android -keypass android \
    -alias androiddebugkey -keyalg RSA -keysize 2048 -validity 10000 \
    -dname "CN=Estudio Rick Digital, OU=Apps, O=Rick Digital Estudio, C=BR"
fi

"$BT/zipalign" -f 4 build/app.apk build/app-aligned.apk

"$BT/apksigner" sign \
  --ks debug.keystore --ks-pass pass:android \
  --ks-key-alias androiddebugkey --key-pass pass:android \
  --out ConstrutoraFortes-v1.0.apk build/app-aligned.apk


# 6. verificação
"$BT/apksigner" verify --verbose ConstrutoraFortes-v1.0.apk

"$BT/zipalign" -c -v 4 ConstrutoraFortes-v1.0.apk >/dev/null

"$BT/aapt2" dump badging ConstrutoraFortes-v1.0.apk | head -n 6

ls -lh ConstrutoraFortes-v1.0.apk
