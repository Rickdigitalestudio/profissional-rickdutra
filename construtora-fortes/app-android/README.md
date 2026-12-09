# 📱 Construtora Fortes — App Android

Aplicativo Android do site da **Construtora Fortes**: abre o site embutido numa
WebView, funciona sem internet e abre links externos (WhatsApp etc.) no navegador.

- **Pacote:** `com.rickdigitalestudio.construtorafortes`
- **Versão:** 1.0 (`versionCode 1`) — Android 8.0 (API 23) ou superior
- **Site:** https://rickdigitalestudio.github.io/profissional-rickdutra/construtora-fortes/

## Como compilar

Sem Gradle — só as ferramentas do Android SDK (mesmo padrão dos outros apps do
Estúdio):

```bash
export ANDROID_HOME="$HOME/Android/sdk"
export JAVA_HOME="$HOME/jdk17"

# 1º build: gera os ícones (não versionados)
python3 scripts/make_icon.py

# compila e assina
./build.sh   # gera ConstrutoraFortes-v1.0.apk
```

O `build.sh` copia o `index.html` publicado (pasta `construtora-fortes/`) para
`assets/www/` antes de compilar — o APK sempre sai com a versão atual do site.

## Arquivos

| Arquivo | O quê |
|---|---|
| `AndroidManifest.xml` | Pacote, permissões (internet), activity principal |
| `java/.../MainActivity.java` | WebView que carrega `file:///android_asset/www/index.html` |
| `res/values/strings.xml` | Nome do app |
| `res/mipmap-*/` | Ícones do launcher (gerados por `scripts/make_icon.py`) |
| `assets/www/` | Site embutido — **ignorado no Git**, copiado no build |
| `build.sh` | Compila com `aapt2` + `javac` + `d8`, alinha e assina |
| `scripts/make_icon.py` | Gera os ícones PNG (terracota + "F" branco) |

## Assinatura

O APK é assinado com uma **chave de depuração local** (`debug.keystore`, gerada
no 1º build e não versionada). Para publicar na Play Store, gere uma chave de
release própria e troque a etapa 5 do `build.sh`.

## Instalar

Transfira o `ConstrutoraFortes-v1.0.apk` para o celular e toque para instalar
(permita “instalar apps desconhecidos” se o Android pedir). Também dá para
instalar o site como **PWA** direto do navegador — ver o `README.md` da pasta
`construtora-fortes/`.
