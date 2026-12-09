# 🏡 Construtora Fortes — Sua visão de morar sustentável

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![PWA](https://img.shields.io/badge/PWA-5A0FC8?style=for-the-badge&logo=pwa&logoColor=white)
![Android](https://img.shields.io/badge/Android-3DDC84?style=for-the-badge&logo=android&logoColor=white)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222222?style=for-the-badge&logo=githubpages&logoColor=white)
![WhatsApp](https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)

> **Casas que respiram.** Arquitetura orgânica, energia solar, reaproveitamento de
> água e acabamento premium — do projeto à chave na mão, com prazo por escrito.

🔗 **Site no ar:** https://rickdigitalestudio.github.io/profissional-rickdutra/construtora-fortes/
📱 **App Android:** [`app-android/`](app-android/) — APK gerado a partir deste site
🧩 **Portfólio:** https://rickdigitalestudio.github.io/profissional-rickdutra/

---

## ✨ O que o site faz

Site premium de construtora, **totalmente interativo e dinâmico**, em arquivo único
(`index.html`, sem build, sem dependência de servidor). Tudo o que o visitante
toca responde na hora — nada aqui é imagem estática de decoração.

| Recurso | Como funciona |
|---|---|
| 🌅 **Hero animado** | Contadores que sobem sozinhos ao entrar na tela (180 obras entregues · 17 anos · 98% indicam) + marquee infinito |
| 🏘️ **Portfólio de obras** | 6 projetos com foto, filtros por tipo (Sustentável, Residencial, Comercial…) e **modal de detalhes** ao tocar |
| 🧮 **Simulador de orçamento** | Arraste a área (m²), escolha o padrão (Essencial, Premium, Luxo, Sustentável) e o tipo de obra (casa térrea, sobrado, casa + piscina) — **estimativa e prazo mudam na hora** e o botão envia tudo pronto no WhatsApp |
| 🗂️ **Processo em 4 etapas** | Do briefing à chave: clique em cada etapa para ver o que acontece — sem surpresa, sem obra parada |
| ↔️ **Comparador Antes / Depois** | Arraste o controle e veja a transformação da obra |
| 💬 **Depoimentos em carrossel** | Histórias de quem construiu, com navegação anterior/próximo |
| ❓ **FAQ interativo** | Perguntas e respostas em acordeão |
| 📩 **Formulário → WhatsApp** | Nome, cidade e tipo de obra montam a mensagem e abrem o WhatsApp — sem cadastro, sem compromisso |
| 🌙 **Modo claro / escuro automático** | O tema segue o sistema do visitante (`prefers-color-scheme`) |
| 📱 **PWA instalável** | `manifest.webmanifest` + service worker: instala na tela inicial e abre offline |

### As 6 obras do portfólio

1. **Residência Aurora** — sustentável, energia solar
2. **Casa Vista Serena** — vista + eficiência energética
3. **Refúgio Interior** — arquitetura orgânica
4. **Casa Horizonte** — alto padrão
5. **Villa Horizonte II** — alto padrão
6. **Casa Essencial** — entrada inteligente

---

## 🧭 Seções da página

1. Hero — proposta, contadores animados e CTA para o simulador
2. Obras que viram referência — filtros + modal de detalhes
3. Simulador interativo — quanto custa construir?
4. Processo em 4 etapas — do briefing à chave
5. Antes × Depois — comparador deslizante
6. Depoimentos — quem construiu, recomenda
7. Perguntas & respostas — FAQ
8. Peça seu orçamento gratuito — formulário → WhatsApp
9. Rodapé — contatos e aviso de conteúdo demonstrativo

---

## 🎨 Identidade visual

| Elemento | Valor |
|---|---|
| Terracota (destaque) | `#C25E1E` |
| Verde profundo | `#2F4A3A` |
| Dourado | `#D9A441` |
| Fundo claro | `#F3EDE3` / `#FFFDF8` |
| Texto | `#1C1710` |
| Tipografia | **Outfit** (títulos) + **Manrope** (texto) — Google Fonts |

O tema escuro automático troca fundo, cartões e textos para uma paleta noturna
(`#14110E` / `#211C16` / `#F5EFE3`) sem perder o terracota e o dourado.

---

## 🗂️ Estrutura de arquivos

```text
construtora-fortes/
├── index.html            # site completo (HTML + CSS + JS, imagens embutidas)
├── manifest.webmanifest  # PWA — nome, cores, ícones, tela inicial
├── sw.js                 # service worker — cache + offline
├── icons/
│   ├── icon.svg          # monograma "F" (terracota + dourado)
│   └── icon-maskable.svg # versão maskable p/ Android
└── app-android/          # aplicativo Android (WebView, sem Gradle)
    ├── AndroidManifest.xml
    ├── build.sh          # compila o APK com as ferramentas do SDK
    ├── java/.../MainActivity.java
    ├── res/              # ícones mipmap (gerados por scripts/make_icon.py)
    ├── assets/www/       # site embutido no APK (copiado do index.html)
    ├── scripts/make_icon.py
    └── README.md
```

---

## 🚀 Como usar

**Ver no navegador:** abra o `index.html` ou acesse a URL do GitHub Pages acima.
Não precisa de servidor — mas o service worker da PWA só ativa em HTTPS ou
`localhost`.

**Instalar como app (PWA):** no celular, abra o site no Chrome → menu →
*Instalar app* (ou *Adicionar à tela inicial*). O ícone “F” da Fortes aparece
na tela inicial e o site abre em tela cheia, inclusive offline.

**Gerar o APK Android:** dentro de `app-android/` (ver `app-android/README.md`):

```bash
export ANDROID_HOME="$HOME/Android/sdk"
export JAVA_HOME="$HOME/jdk17"
./build.sh   # gera ConstrutoraFortes-v1.0.apk
```

O APK é assinado com chave de depuração local (não versionada) e abre o site
embutido, sem depender de internet. Links externos (WhatsApp etc.) abrem no
navegador.

---

## ✏️ Como personalizar

| O que trocar | Onde |
|---|---|
| Número do WhatsApp | variável `WA` no `<script>` do `index.html` (hoje `5511989426415`, do Estúdio) |
| Obras, fotos e descrições | array `projects` no `<script>` do `index.html` |
| Preços do simulador | tabela de valores no `<script>` do `index.html` |
| Depoimentos e FAQ | arrays `testis` e de perguntas no `<script>` |
| Cores e fontes | bloco `:root` no `<style>` do `index.html` |
| Nome do app / pacote Android | `app-android/AndroidManifest.xml` e `build.sh` (`com.rickdigitalestudio.construtorafortes`) |

---

## ⚠️ Aviso importante — conteúdo demonstrativo

> **Todos os números, preços, prazos, depoimentos e nomes de obras deste site são
> conteúdo-modelo (demonstrativo), criados para apresentar o layout e as
> interações.** Nada aqui é dado real da construtora: antes de divulgar o site
> como oficial, confirme endereço, preços, prazos e depoimentos verdadeiros e
> troque os textos no `index.html`. O rodapé do próprio site já traz esse aviso.

---

## 🛠️ Tecnologias

- **HTML5 + CSS3 + JavaScript puro** — zero framework, zero build
- **PWA** — manifest + service worker (cache-first, offline)
- **Android WebView** — APK compilado direto com `aapt2`/`d8` do Android SDK, sem Gradle
- **Hospedagem** — GitHub Pages, HTTPS gratuito

---

Feito com 💛 pelo **[Estúdio Rick Digital](https://rickdigitalestudio.github.io/profissional-rickdutra/)** —
*sites que vendem*. Portfólio, WhatsApp e Instagram no rodapé do site.
