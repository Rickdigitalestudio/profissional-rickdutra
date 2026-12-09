# 🍞 Padaria Pão Quente — Site Interativo 3D

> **A vida fica mais gostosa aqui.**
> Loja de padaria artesanal com vitrine 3D em Three.js, sacola real e pedido
> pelo WhatsApp — do layout ao código, sem framework de build.

[![Site no ar](https://img.shields.io/badge/site-no%20ar-brightgreen)](https://rickdigitalestudio.github.io/profissional-rickdutra/padaria-pao-quente/)
[![Three.js](https://img.shields.io/badge/Three.js-r158-049ef4)](https://threejs.org/)
[![HTML5](https://img.shields.io/badge/HTML5-sem%C3%A2ntico-E34F26)](https://developer.mozilla.org/pt-BR/docs/Web/HTML)
[![JavaScript](https://img.shields.io/badge/JavaScript-puro-F7DF1E)](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-publicado-181717)](https://rickdigitalestudio.github.io/profissional-rickdutra/)

🔗 **Site no ar:** https://rickdigitalestudio.github.io/profissional-rickdutra/padaria-pao-quente/

![Padaria Pão Quente — bolo de chocolate com frutas vermelhas, croissants e pães artesanais](https://rickdigitalestudio.github.io/profissional-rickdutra/img/padaria-pao-quente.svg)

---

## O que é

A **Padaria Pão Quente** é a reconstrução em português da referência
*HoneyCrumb Bakery*, feita com o método de engenharia reversa de landing
page do Estúdio Rick Digital: mesma estrutura, mesma hierarquia visual e
mesmo design system da referência — hero, categorias, produtos em destaque,
coleção da estação, presentes, depoimentos e rodapé — mas com identidade,
copy e produtos de uma padaria artesanal brasileira, e com uma camada a
mais que a referência não tinha: **tudo interativo e em 3D**.

Feito por **Estúdio Rick Digital** — *Sites que Vendem*.

## ✨ Destaques

### 🎂 Vitrine 3D — Three.js r158

- Cena procedural em WebGL: bolo de chocolate com calda e frutas vermelhas,
  croissants folhados, pães artesanais e cupcakes sobre mesa de madeira
- Iluminação PBR com `RoomEnvironment` + PMREM, sombras suaves e
  *tone mapping* ACES — o mesmo visual quente da foto da referência
- Vapor subindo e poeira de farinha flutuando na cena
- **Arraste para girar, roda do mouse para zoom**, giro automático
- Botões para **focar cada produto** (bolo, croissants, pães, cupcakes),
  **pausar o giro** e mudar a luz para o **entardecer**
- As categorias da loja filtram a vitrine: clicar numa categoria move o
  foco 3D para o produto correspondente

### 🛒 Sacola de verdade

- Adicionar, remover e mudar quantidades — com total atualizado na hora
- **Frete grátis a partir de R$ 75**, com barra de progresso mostrando
  quanto falta para ganhar o frete
- Favoritos (coração) em cada produto e modal com detalhes
- **Finalização pelo WhatsApp** — o pedido vai montado na mensagem, pronto
  para enviar: [(11) 98942-6415](https://wa.me/5511989426415)

### 🔥 Fornada ao vivo

- Contagem regressiva real para a próxima fornada, **a cada 30 minutos**
- Reserva da fornada direto pelo WhatsApp

### 🧁 O resto da loja

- **Compre por categoria:** bolos, cupcakes, doces, cookies, pães, tortas,
  brownies, sazonal e presentes — com carrossel e filtros
- **Coleção da estação** e seção de presentes para aniversários, casamentos
  e agradecimentos
- **Depoimentos** em carrossel e **Clube do Pão Quentinho** (newsletter)
- Cards com efeito 3D ao passar o mouse, animações ao rolar, modo escuro
  automático e layout responsivo (PC e celular)

## 🧁 Produtos

| Produto | Preço | Unidade |
|---|---:|---|
| Bolo de Chocolate | R$ 48,00 | un. |
| Torta de Frutas Vermelhas | R$ 42,00 | un. |
| Cinnamon Rolls | R$ 28,00 | cx. c/ 2 |
| Cupcakes de Baunilha | R$ 24,00 | cx. c/ 4 |
| Pão Artesanal de Fermentação Natural | R$ 22,00 | un. 500 g |
| Croissant Clássico | R$ 18,00 | un. |
| Cookies de Chocolate | R$ 16,00 | pct. c/ 6 |
| Brownie de Chocolate | R$ 14,00 | un. |
| Pão Doce da Casa | R$ 9,00 | un. |

> Preços em real (BRL), conferidos com a referência. Frete grátis em
> pedidos a partir de R$ 75,00.

## 📱 Aplicativo para celular (PWA)

A padaria também tem aplicativo para celular, instalável na tela
inicial — sem loja de aplicativos, sem APK:

🔗 **App:** https://rickdigitalestudio.github.io/profissional-rickdutra/padaria-pao-quente/app/

- **Cardápio leve para o celular:** os mesmos 9 produtos com fotos,
  busca e filtro por categoria (Bolos, Pães, Doces) — sem o 3D pesado,
  para abrir rápido até com internet fraca
- **Sacola no app:** quantidades, frete grátis a partir de R$ 75 e
  pedido montado no WhatsApp; a sacola fica salva no celular
- **Fornada ao vivo:** contagem regressiva para a próxima fornada
- **Instalável:** no Android, “Instalar app” no menu do navegador;
  no iPhone, Compartilhar → “Adicionar à Tela de Início”. Funciona
  em tela cheia, com ícone próprio
- **Offline:** o app shell fica em cache pelo service worker
  (`sw.js`); o site com a vitrine 3D continua no link dentro do app

Arquivos: `app/index.html`, `app/manifest.webmanifest`, `app/sw.js` e
`app/icon.svg`.

## 🧱 Tecnologias

| Camada | Tecnologia |
|---|---|
| 3D | Three.js r158 (WebGL, PMREM + `RoomEnvironment`, ACES) |
| Estrutura | HTML semântico, arquivo único |
| Estilo | CSS moderno (Grid, Flexbox, variáveis, modo escuro) |
| Interação | JavaScript puro — sem framework, sem build |
| Imagens | Fotos dos produtos embutidas (base64) na versão local |
| Publicação | GitHub Pages |

Nenhuma dependência para instalar. Nenhum build para rodar.

## 📁 Estrutura

```
padaria-pao-quente/
├── index.html                  ← o site inteiro
├── padaria-pao-quente.html     ← cópia idêntica do index.html (versão local)
├── padaria-pao-quente.jpg      ← miniatura da vitrine (versão local)
├── padaria-pao-quente.webp     ← miniatura em WebP (versão local)
└── README.md                   ← este arquivo
```

No repositório do portfólio, o site vive em
`profissional-rickdutra/padaria-pao-quente/index.html`, e a miniatura
usada nos cards do portfólio é `profissional-rickdutra/img/padaria-pao-quente.svg`.

## 🚀 Como rodar

### Opção 1 — abrir direto (versão local)

```bash
xdg-open index.html
```

Ou duplo clique no `index.html`. A versão local é **totalmente
autocontida** — CSS, JavaScript, Three.js e imagens embutidos — e funciona
até sem internet.

### Opção 2 — no PC do projeto

```bash
mkdir -p /home/rickl/Documentos/Projetos/padaria-pao-quente
cp index.html /home/rickl/Documentos/Projetos/padaria-pao-quente/
xdg-open /home/rickl/Documentos/Projetos/padaria-pao-quente/index.html
```

### Opção 3 — GitHub Pages (versão publicada)

A versão no ar é uma versão **otimizada** do mesmo arquivo (2,3 MB em vez
de 5,5 MB): o Three.js é carregado via CDN (jsDelivr, com `importmap`) e
as fotos foram comprimidas para 800 px. Ela precisa de internet para
carregar o Three.js — o restante do site é o mesmo.

## ✏️ Como personalizar

Tudo fica no `index.html`, sem arquivo de configuração separado:

| Quero mudar… | Onde |
|---|---|
| Preços, nomes e descrições dos produtos | Array `PRODUCTS`, no início do `<script>` |
| Número do WhatsApp da sacola | Links `wa.me/5511989426415` |
| Valor do frete grátis | O `75` na regra da sacola (`BRL(75 - sub)`) |
| Intervalo da fornada ao vivo | O temporizador de 30 minutos da seção Fornada |
| Cores da loja | Variáveis CSS no topo do `<style>` |

## 🌐 No portfólio

O projeto também está no portfólio do Estúdio Rick Digital como card em
destaque — carrossel e grade **“Todos os projetos”** — e na página de
projetos:

- Portfólio: https://rickdigitalestudio.github.io/profissional-rickdutra/
- Projetos: https://rickdigitalestudio.github.io/profissional-rickdutra/projetos.html

Contagem atual do portfólio com este projeto: **16 projetos no ar,
3 lojas**.

## 📜 Histórico

| Data | O que aconteceu |
|---|---|
| 08/12/2026 | Site criado a partir da referência HoneyCrumb Bakery, com vitrine 3D, sacola e fornada ao vivo |
| 08/12/2026 | Projeto salvo na pasta local `/home/rickl/Documentos/Projetos/padaria-pao-quente/` |
| 08/12/2026 | Publicado no GitHub Pages e adicionado ao portfólio (commits `52a067b5` e `a5d168fe`) |
| 09/12/2026 | README completo, à altura do site |

---

**Padaria Pão Quente** · feito com ♥ e código próprio pelo
**Estúdio Rick Digital** — *Sites que Vendem* ·
[Portfólio](https://rickdigitalestudio.github.io/profissional-rickdutra/) ·
[WhatsApp (11) 98942-6415](https://wa.me/5511989426415) ·
[Instagram @estudiorickdigital](https://instagram.com/estudiorickdigital)
