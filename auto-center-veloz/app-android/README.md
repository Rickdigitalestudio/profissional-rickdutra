# 📱 Auto Center Veloz — Aplicativo Android

> **O site premium virou aplicativo.** O mesmo site interativo do
> Auto Center Veloz (simulador de orçamento, serviços, equipe,
> campanhas e agendamento pelo WhatsApp) empacotado como app Android
> instalável — funciona offline, abre direto na tela do celular e
> manda os orçamentos e agendamentos para o WhatsApp da oficina.

[![Android](https://img.shields.io/badge/Android-8.0%2B-3DDC84)](https://www.android.com)
[![APK](https://img.shields.io/badge/APK-v1.0-e8290b)](#instalar-o-apk)
[![Site no ar](https://img.shields.io/badge/site-no%20ar-brightgreen)](https://rickdigitalestudio.github.io/profissional-rickdutra/auto-center-veloz/)

## Instalar o APK

1. Baixe o arquivo **`AutoCenterVeloz-v1.0.apk`** (enviado junto com
   a entrega — o APK não fica no repositório, só o código-fonte).
2. No celular, abra o arquivo e permita **“instalar apps de fontes
   desconhecidas”** quando o Android perguntar.
3. Toque em **Instalar**. O ícone vermelho com o “V” aparece na
   tela inicial como **Auto Center Veloz**.

- **Pacote:** `com.rickdigitalestudio.autocenterveloz`
- **Versão:** 1.0 (versionCode 1)
- **Tamanho:** ~2,6 MB
- **Android mínimo:** 8.0 (API 23)
- **Assinatura:** chave de depuração (debug) — mesma usada no app
  do CRM do Estúdio. Para publicar na Play Store, gere uma chave
  de lançamento própria e assine a versão release com ela.
- **Não testado em aparelho físico** — verificação estrutural
  (assinatura v1/v2/v3, zipalign e `aapt2 dump badging`) feita na
  geração.

## O que o app faz

- Abre o site completo dentro do app (WebView nativo), com o
  conteúdo embutido — **não precisa de internet** para navegar.
- Simulador de orçamento, troca de serviços, carrossel de
  depoimentos, campanhas e formulário de agendamento — tudo igual
  ao site.
- Botões de WhatsApp abrem o aplicativo do WhatsApp com a
  mensagem pronta (orçamento ou agendamento).
- Botão “voltar” do celular volta dentro do site antes de sair
  do app.

## Como o app é feito

App **nativo leve, sem Gradle e sem dependências externas**: uma
única `Activity` com `WebView` que carrega o site de
`assets/www/index.html`. A compilação usa só as ferramentas do
Android SDK (`aapt2`, `javac`, `d8`, `zipalign`, `apksigner`) — o
mesmo processo usado no aplicativo do CRM do Estúdio.

```
app-android/
├── AndroidManifest.xml            # pacote, versão, permissões
├── build.sh                       # compila o APK (rode ./build.sh)
├── README.md                      # este arquivo
├── .gitignore
├── java/com/rickdigitalestudio/autocenterveloz/MainActivity.java
├── res/
│   ├── values/strings.xml         # nome do app
│   ├── values/colors.xml          # vermelho/preto da marca
│   ├── values/styles.xml          # tema sem barra de ação
│   ├── mipmap-*/                  # ícone do app (PNG, gerado)
│   └── mipmap-anydpi-v26/         # ícone adaptativo (XML)
├── assets/www/                    # o site embutido
│   ├── index.html                 # site completo autocontido
│   └── manifest.webmanifest
└── scripts/make_icon.py           # gera os ícones (PNG) do zero
```

> **Sobre os ícones:** os PNGs de `res/mipmap-*/` e de
> `assets/www/icon-*.png` são gerados por `scripts/make_icon.py`
> e não ficam versionados aqui (o envio ao GitHub por aqui é só
> texto). Rode o script antes do primeiro build, ou copie os
> PNGs gerados localmente.

## Compilar o APK

Pré-requisitos: **JDK 17** e **Android SDK** (platform `android-35`
+ build-tools `34.0.0`).

```bash
cd app-android
export ANDROID_HOME="$HOME/Android/sdk"   # caminho do seu SDK
export JAVA_HOME="$HOME/jdk17"            # caminho do seu JDK 17
python3 scripts/make_icon.py              # gera os ícones (1ª vez)
./build.sh                                # gera AutoCenterVeloz-v1.0.apk
```

O `build.sh` faz: `aapt2 compile/link` → `javac` → `d8` →
`zipalign` → `apksigner sign` (chave de depuração local
`debug.keystore`, **não versionada** — guarde-a: atualizações
futuras do app precisam ser assinadas com a mesma chave).

## ⚠️ Aviso

Endereço, preços, nomes da equipe e números da oficina são
**conteúdo-modelo do layout** — o dono deve confirmar os dados
reais antes de divulgar o site ou o app como oficial.

## 👨‍💻 Créditos

App criado pelo **Estúdio Rick Digital** — *Sites que Vendem*.

- 🌐 Portfólio: https://rickdigitalestudio.github.io/profissional-rickdutra/
- 📸 Instagram: [@estudiorickdigital](https://www.instagram.com/estudiorickdigital)
- 💬 WhatsApp: [(11) 98942-6415](https://wa.me/5511989426415)
- 💻 GitHub: [@Rickdigitalestudio](https://github.com/Rickdigitalestudio)

© 2026 Auto Center Veloz · Estúdio Rick Digital. Todos os direitos reservados.
