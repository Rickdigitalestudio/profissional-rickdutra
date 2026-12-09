# 📱 Bar do Zé — App para celular

> **Chope gelado, petisco de respeito — agora no bolso.**
> O app do Bar do Zé: cervejas artesanais, cardápio, pedido pelo WhatsApp,
> happy hour, agenda da semana e reserva de mesa, tudo mobile-first e
> instalável como aplicativo.

[![App no ar](https://img.shields.io/badge/app-no%20ar-brightgreen)](https://rickdigitalestudio.github.io/profissional-rickdutra/bar-do-ze/app/)
[![PWA](https://img.shields.io/badge/PWA-instal%C3%A1vel-5A0FC8)](https://web.dev/progressive-web-apps/)
[![HTML5](https://img.shields.io/badge/HTML5-sem%C3%A2ntico-E34F26)](https://developer.mozilla.org/pt-BR/docs/Web/HTML)
[![JavaScript](https://img.shields.io/badge/JavaScript-puro-F7DF1E)](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript)

🔗 **App no ar:** https://rickdigitalestudio.github.io/profissional-rickdutra/bar-do-ze/app/
🌐 **Site (versão completa):** https://rickdigitalestudio.github.io/profissional-rickdutra/bar-do-ze/
📁 **Site no repositório:** [`../`](../) — `bar-do-ze/index.html` + `bar-do-ze/README.md`

---

## O que o app faz

O app tem o mesmo conteúdo e a mesma identidade do site (verde profundo,
dourado, creme), mas repensado para o celular: telas em vez de rolagem
infinita e navegação inferior, como um app de verdade.

| Tela | O que tem |
|---|---|
| 🏠 **Início** | Hero, selo **aberto/fechado em tempo real**, happy hour com contagem regressiva ao vivo, endereço, horários e botões de WhatsApp / como chegar |
| 🍺 **Cervejas** | Explorador das 4 cervejas da casa, com copo que muda de cor, medidores de ABV/IBU, harmonização e botão “Pedir chope” |
| 🍖 **Cardápio** | Abas por categoria, busca e botão “+” em cada item |
| 🧾 **Pedido** | Comanda montável (quantidades, subtotal, serviço de 10% opcional e total), envio pelo WhatsApp, copiar pedido e limpar — **o pedido fica salvo no aparelho** (localStorage) |
| 📅 **Reserva** | Formulário com validação que vira mensagem de reserva no WhatsApp + agenda da semana, com o dia de hoje já marcado |

### As 4 cervejas da casa

| Cerveja | Estilo | ABV | IBU | 473 ml |
|---|---|---:|---:|---:|
| Zé Pilsen | Pilsen | 4,8% | 22 | R$ 14 |
| Zé IPA da Vila | American IPA | 6,2% | 65 | R$ 19 |
| Zé Weiss da Rita | Weissbier | 5,4% | 14 | R$ 17 |
| Zé Stout Café | Dry Stout c/ café | 5,8% | 38 | R$ 18 |

### Horários (modelo)

Segunda a quinta 16h–0h · sexta e sábado 12h–2h · domingo 12h–22h.
Cozinha fecha 1h antes do bar. Happy hour: segunda a sexta, das 17h às 20h —
pediu um chope da casa e o segundo é por conta da casa.

---

## 📲 Como instalar no celular (PWA — recomendado)

Não precisa de loja de aplicativos. O app é um **PWA**: instala na tela
inicial e funciona até offline (o shell do app fica em cache).

### Android (Chrome)

1. Abra o link do app no **Chrome**:
   https://rickdigitalestudio.github.io/profissional-rickdutra/bar-do-ze/app/
2. Toque em **“Instalar”** no topo do app (ou no menu ⋮ → **“Instalar app”** /
   **“Adicionar à tela inicial”**).
3. Pronto: o ícone do Bar do Zé aparece na tela inicial e abre em tela cheia,
   como aplicativo.

### iPhone (Safari)

1. Abra o link do app no **Safari**.
2. Toque em **Compartilhar** (o quadrado com a seta para cima).
3. Toque em **“Adicionar à Tela de Início”** → **Adicionar**.
4. O app aparece na tela inicial com o ícone do Bar do Zé.

> Dica: no iPhone, o botão “Instalar” do topo não aparece — a instalação é
> sempre pelo Compartilhar do Safari, e o app mostra esse passo a passo na
> tela inicial.

### Como funciona offline

O `sw.js` (service worker) guarda em cache o shell do app (`index.html`,
`manifest.json` e ícones) na primeira visita. Depois disso, o app abre
mesmo sem internet. O pedido salvo continua no aparelho; o envio pelo
WhatsApp e o mapa precisam de conexão, como em qualquer app.

---

## 🤖 Gerar o APK (Android Studio)

Além do PWA, esta pasta traz um projeto **Android WebView** completo em
[`android/`](android/), que abre o app publicado. É o caminho para ter um
APK instalável (`.apk`) e, depois, publicar na Google Play.

- **Pacote:** `com.rickdigitalestudio.bardoze`
- **App:** `MainActivity.kt` — WebView que carrega o app no ar; links
  externos (WhatsApp, Maps) abrem fora do app; o botão Voltar navega no
  histórico do WebView antes de sair.
- **Ícone:** vetor (`ic_launcher_foreground.xml`, copo de chope dourado) —
  sem PNGs, o projeto compila direto.

### Passo a passo

```bash
# 1. Abra a pasta android/ no Android Studio
#    File → Open → bar-do-ze/app/android
#    (na primeira abertura, o Android Studio baixa o Gradle e gera o
#    gradle-wrapper.jar — ele não vai versionado porque é binário)

# 2. Aguarde o sync do Gradle terminar

# 3. Gere o APK de release:
#    Build → Build App Bundle(s) / APK(s) → Build APK(s)
#    ou, no terminal, dentro de android/:
./gradlew assembleRelease

# 4. O APK sai em:
#    android/app/build/outputs/apk/release/app-release.apk
```

### Assinar o APK (para instalar fora da Play)

Um APK de release precisa ser assinado. No Android Studio:
**Build → Generate Signed App Bundle / APK → APK**, crie ou escolha um
keystore e guarde a senha e o arquivo `.jks` com cuidado — sem ele não dá
para atualizar o app depois. Para testes no próprio aparelho, o APK de
debug (`./gradlew assembleDebug`) já instala direto.

> **APK pronto?** Veja a seção “Status do APK” abaixo — ela registra se um
> APK já foi gerado e verificado ou se só o projeto está pronto.

---

## 📁 Estrutura

```text
bar-do-ze/app/
├── index.html                  # app completo (HTML + CSS + JS, sem build)
├── manifest.json               # PWA: nome, cores, ícones, tela cheia
├── sw.js                       # service worker — cache offline
├── icon-192.svg / icon-512.svg # ícones do app (SVG)
├── README.md                   # este arquivo
├── tools/
│   └── generate-icons.py       # gera icon-192.png / icon-512.png (Pillow)
└── android/                    # projeto Android WebView (APK)
    ├── build.gradle.kts
    ├── settings.gradle.kts
    ├── gradlew / gradle/wrapper/gradle-wrapper.properties
    └── app/
        ├── build.gradle.kts
        ├── proguard-rules.pro
        └── src/main/
            ├── AndroidManifest.xml
            ├── java/com/rickdigitalestudio/bardoze/MainActivity.kt
            └── res/{layout/activity_main.xml, values/{strings, themes}.xml,
                    drawable/ic_launcher_foreground.xml}
```

## 🛠️ Tecnologias

- **HTML5 + CSS puro + JavaScript puro** — sem framework e sem build: o
  `index.html` é o app inteiro.
- **PWA** — `manifest.json` + service worker, `display: standalone`,
  tema verde `#0b3d2e`, navegação inferior (bottom nav) e telas (SPA).
- **Kotlin + Android WebView** — projeto Android com Gradle 8.7,
  `compileSdk 35`, `minSdk 24`.

## ▶️ Como rodar localmente

```bash
cd bar-do-ze/app
python3 -m http.server 8000
# abrir http://localhost:8000
# (o service worker só funciona em localhost ou HTTPS — abrir o arquivo
#  direto também funciona, mas sem o cache offline)
```

Para testar a instalação no celular antes de publicar, use o
**Live Server** do VS Code ou o `http.server` acima com o celular na mesma
rede Wi-Fi (`http://IP-DO-PC:8000`).

## ✏️ Como personalizar

Tudo que é dado do bar está no próprio `index.html`, no `<script>` final:

| O que mudar | Onde |
|---|---|
| Telefone/WhatsApp | constante `WA` (`5511989426415`) |
| Endereço, e-mail e horários | tela Início (`.info-line`) e função `openStatus()` |
| Cervejas (ABV, IBU, preço, harmonização) | array `BEERS` |
| Cardápio e preços | array `MENU` |
| Happy hour | função `tick()` (17h–20h, seg–sex) |
| Agenda da semana | array `AGENDA` |
| Ícones PNG (prompt de instalação do Chrome) | `python3 tools/generate-icons.py` e adicione as entradas PNG no `manifest.json` |

## 📦 Status do APK

- **APK v1.0 gerado e verificado (09/12 01h47):** `BarDoZe-v1.0.apk`,
  39.564 bytes, SHA256
  `6f6bbac314f1d1d719194f390cc8578b0b479a2f8bb47de4c3fd864df733a72e`,
  pacote `com.rickdigitalestudio.bardoze`, v1.0 (versionCode 1),
  minSdk 24 / targetSdk 35, com o app completo embutido
  (`assets/www/index.html`, 32.765 bytes — funciona offline).
  Assinatura **DEBUG** (keystore compartilhado do Estúdio, alias
  `androiddebugkey`, certificado CN=Estudio Rick Digital) — não é chave
  de release da Play Store; apksigner v2/v3 OK, zipalign OK. Não testado
  num aparelho real, só verificação estrutural.
- **Como foi gerado:** o build pelo Gradle falhou neste ambiente
  (o daemon do Gradle não consegue se comunicar no sandbox e, sem o
  proxy, o plugin do Android não resolve). O APK foi gerado pelo
  pipeline manual (aapt2 → javac → d8 → zipalign → apksigner), o mesmo
  usado no CRM v1.3 e na Academia Força Total — script em
  `~/workspace/bardoze-apk-build/build-manual.sh`.
- **O APK binário NÃO está no GitHub:** o envio ao GitHub por aqui é só
  em texto, então o `.apk` não cabe num push — ele é entregue como
  arquivo ao usuário. Para gerar de novo, siga “Gerar o APK” acima
  (Android Studio) ou o pipeline manual.
- **PWA:** publicado e instalável pelo link do app no ar.

## ⚠️ Aviso

Endereço (Rua Girassol, 123 — Vila Madalena, São Paulo/SP), preços,
horários, e-mail e o WhatsApp atual (número do Estúdio Rick Digital) são
**conteúdo-modelo do layout** — o dono do bar deve confirmar os dados
reais antes de divulgar o app como oficial. **Beba com moderação.
Proibida a venda para menores de 18 anos.**

## 👨‍💻 Créditos

App criado pelo **Estúdio Rick Digital** — *Sites que Vendem*.

- 🌐 Portfólio: https://rickdigitalestudio.github.io/profissional-rickdutra/
- 📸 Instagram: [@estudiorickdigital](https://www.instagram.com/estudiorickdigital)
- 💬 WhatsApp: [(11) 98942-6415](https://wa.me/5511989426415)
- 💻 GitHub: [@Rickdigitalestudio](https://github.com/Rickdigitalestudio)

© 2026 Bar do Zé · Estúdio Rick Digital. Todos os direitos reservados.
