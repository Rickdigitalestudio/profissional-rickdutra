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
  - **APK v1.0 gerado e verificado em 09/12/2026:** `ClinicaVidaSa-v1.0.apk`,
    147 KB, SHA256 `63096e52b54ff264ab50ce66d143b4e456a38ba93b0403cb9c01868050ca9ecc`,
    minSdk 23 (Android 6.0+) / targetSdk 35, apksigner v1/v2/v3 OK, zipalign OK.
    Assinatura DEBUG (mesma chave do app do CRM) — não é chave de release da
    Play Store; não testado num aparelho real, só verificação estrutural.
    O binário do APK **não está no GitHub** (o envio só aceita texto) —
    arquivo local em `~/workspace/your_files/clinica-vida-sa/app/ClinicaVidaSa-v1.0.apk`.
    Build manual com as ferramentas do SDK (`aapt2` + `javac` + `d8` +
    `zipalign` + `apksigner`), mesmo processo do APK do CRM — script em
    `~/workspace/vida-sa-apk-build/build-manual.sh`.

## Instalar pelo site (recomendado, sem baixar nada)
1. Abra https://rickdigitalestudio.github.io/profissional-rickdutra/clinica-vida-sa/ no Chrome do celular.
2. Toque em ⋮ → **Adicionar à tela inicial** → **Instalar**.
3. O ícone "Vida Sã" aparece na tela inicial e abre em tela cheia.
