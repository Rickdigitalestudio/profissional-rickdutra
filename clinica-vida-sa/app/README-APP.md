# Clínica Vida Sã — App para celular

## O que é
Aplicativo Android da Clínica Vida Sã (Fisioterapia • Pilates • Reabilitação).
Ele abre o site publicado no GitHub Pages dentro do celular, com ícone próprio
na tela inicial — agendamento, tratamentos, planos, equipe e depoimentos.

- **Site (PWA):** `clinica-vida-sa/index.html` + `manifest.webmanifest` + `sw.js`
  - No Chrome do celular: abrir o site → menu ⋮ → **"Adicionar à tela inicial"**
    (ou "Instalar app"). Funciona como aplicativo, em tela cheia.
- **APK (Android):** wrapper WebView em `app/android/` (`MainActivity.kt`)
  - Pacote: `com.clinicavidas.app` — versão 1.0
  - URL carregada: https://rickdigitalestudio.github.io/profissional-rickdutra/clinica-vida-sa/
  - Para gerar o APK é preciso JDK + Gradle + Android SDK (API 34/35).
    O APK final será publicado aqui, na pasta `app/`, como
    `ClinicaVidaSa-v1.0.apk`, junto com o SHA256 de verificação.

## Instalar pelo site (recomendado, sem baixar nada)
1. Abra https://rickdigitalestudio.github.io/profissional-rickdutra/clinica-vida-sa/ no Chrome do celular.
2. Toque em ⋮ → **Adicionar à tela inicial** → **Instalar**.
3. O ícone "Vida Sã" aparece na tela inicial e abre em tela cheia.
