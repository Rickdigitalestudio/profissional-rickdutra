# 🚀 Estúdio Rick Digital — Portfólio Profissional

Portfólio de **Henrique Luiz Dutra**, web designer e desenvolvedor front-end.
Site estático (HTML + CSS + JavaScript puro), hospedado no GitHub Pages.

🔗 **Site no ar:** <https://rickdigitalestudio.github.io/profissional-rickdutra/>

> 🆕 **Atualizado em 13/12/2026 (noite):** a **Casa Lago Arquitetura** também foi refeita como diorama 3D 360° de casa de lago ao entardecer, com câmera guiada pelo scroll, tour automático e hotspots — <https://rickdigitalestudio.github.io/casa-lago-arquitetura/>.
>
> 🆕 **Atualizado em 13/12/2026:** a **Barbearia Gui Leiros** foi refeita como diorama 3D 360° com câmera guiada pelo scroll (arraste para girar, role para explorar), tour automático, hotspots e mapa do endereço completo — <https://rickdigitalestudio.github.io/barbearia-gui-leiros/> · case em `case-barbearia-gui-leiros.html`.

---

## 📁 O que tem aqui

| Pasta/arquivo | Para que serve |
|---|---|
| `index.html` | Home: hero, prova social, resultados, cases, FAQ e CTA |
| `projetos.html` | Os projetos publicados (52 sites no ar), com filtro por tipo |
| `cases.html` + `case-*.html` | Case studies (problema → solução → resultado) |
| `sobre.html` | Perfil, formação e números |
| `servicos-adicionais.html` | Serviços complementares |
| `*-profissionais.html`, `fanpage-*.html`… | Páginas de serviço por palavra-chave (SEO) |
| `orcamento.html` | Montador de orçamento em 30s |
| `privacidade.html` | Política de Privacidade e Cookies (LGPD) |
| `termos.html` | Termos de Serviço |
| `midia.html` | Kit de mídia |
| `divulgacoes.html` | Central de divulgações: 20 anúncios prontos (legenda, Stories e hashtags) |
| `404.html` | Página de erro personalizada |
| `cv-henrique-dutra.pdf` | Currículo pronto para enviar a clientes |
| `css/`, `js/`, `img/` | Estilos, scripts e imagens |
| `automacao/` | Scripts Python que geram e checam o site |

---

## ⚙️ Comandos úteis

```powershell
# servidor local (porta 8899)
python automacao\servidor-local.py

# QA: links quebrados, numeros que nao batem, placeholders, imagens
python automacao\checar_site.py

# gera as paginas de case (a partir de automacao/conteudo/cases/*.json)
python automacao\gerar_cases.py

# injeta os blocos de prova social na home (a partir de prova-social.json)
python automacao\gerar_prova_social.py

# gera as paginas de servico (a partir de automacao/conteudo/*.json)
python automacao\gerar_paginas_servico.py

# gera o sitemap.xml
python automacao\gerar_sitemap.py

# regenera a pagina divulgacoes.html (a partir de divulgacao/anuncios/*.md)
node divulgacao\gerar-divulgacoes.js

# otimiza as imagens para WebP (-90% de peso)
python automacao\otimizar_imagens.py

# aplica <picture> + width/height + lazy nas <img> das paginas
python automacao\otimizar_html.py

# gera o PDF do curriculo (usa o Chrome headless)
python automacao\gerar_cv_pdf.py

# migra tudo para o dominio proprio
python automacao\migrar_dominio.py https://rickdigital.com.br
```

> ⚠️ Depois de editar `automacao/conteudo/*.json`, rode o gerador
> correspondente — as páginas `.html` são geradas a partir deles.

---

## 📊 Estado atual (medição real)

| Métrica | Antes | Depois |
|---|---|---|
| Peso total da home | 1.114 KB | **372 KB** (−67%) |
| Peso só de imagens | 923 KB | **88 KB** (−90%) |
| First Contentful Paint | 1.944 ms | **932 ms** (−52%) |
| Lighthouse Acessibilidade | — | **100** |
| Lighthouse Best Practices | — | **100** |
| Lighthouse SEO | — | **100** |

---

## 🔐 O que ainda depende de você

1. **Depoimentos reais** — `automacao/conteudo/prova-social.json`
   (guia: `divulgacao/COMO-PREENCHER-PROVA-SOCIAL.md`).
2. **Códigos de verificação** — Google Search Console e Bing
   (ver `divulgacao/COMO-ATIVAR-GOOGLE.md`).
3. **ID do GA4** — trocar `G-H6CS8VRB52` pelo seu (ou confirmar que é seu).
4. **Domínio próprio** — `rickdigital.com.br` (guia: `divulgacao/DOMINIO.md`).
5. **Perfil do Google Business** — para gerar as avaliações.

---

© 2026 Estúdio Rick Digital — Henrique Luiz Dutra. Todos os direitos reservados.

## Atualização 15/12/2026 — 17 sites em 3D 360° + cursos

Lotes 1 e 2 do portfólio transformados em sites 3D 360° com scroll (diorama em corte, câmera guiada pelo scroll, hotspots e Tour 3D), divulgados na home em "Novidades · Sites 3D 360°": Construtora Fortes, Clínica Vida Sã, Academia Força Total, Bar do Zé, Auto Center Veloz, Pousada do Adão, Nepofit Performance, CrescerBem, ArenaPlay, Essência Serena Beleza, Brilho Eterno Joias, Oferta Boa Marketplace, Morada Horizonte Imóveis, Lar Vivo Casa Inteligente, Prisma Habitat Arquitetura, Veloce Coleção Autos e MediPainel Clínica.

### Cursos (Hotmart)

- Ebook Sites que Vendem — R$27 lançamento/R$47: https://pay.hotmart.com/S108866475N
- Pack Lite 3 Sites Prontos — R$37: https://pay.hotmart.com/O108936790R
- Pack 10 Sites Prontos — R$97: https://pay.hotmart.com/O108866571J
- Escritório 3D — R$97 lançamento/R$147: https://pay.hotmart.com/K108936832I
- Bundle Ebook + Pack + Escritório 3D — R$197: https://pay.hotmart.com/Q108936862L
