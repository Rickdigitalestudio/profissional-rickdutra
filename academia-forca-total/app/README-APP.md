# Academia Força Total — App para celular

## O que é
Aplicativo Android da Academia Força Total.
Ele abre o site publicado no GitHub Pages dentro do celular, com ícone próprio
na tela inicial — treinos, calculadora de IMC, grade de aulas, coaches, planos
e formulário de aula experimental de 7 dias grátis.

- **Site (PWA):** `academia-forca-total/index.html` + `app/manifest.webmanifest` + `app/sw.js`
  - No Chrome do celular: abrir o site → menu ⋮ → **"Adicionar à tela inicial"**
    (ou "Instalar app"). Funciona como aplicativo, em tela cheia.
- **APK (Android):** wrapper WebView em `app/android/` (`MainActivity.kt`)
  - Pacote: `com.rickdigitalestudio.academiaforcatotal` — versão 1.0
  - URL carregada: https://rickdigitalestudio.github.io/profissional-rickdutra/academia-forca-total/
  - O APK final é gerado com JDK + Gradle + Android SDK (API 34/35) e publicado
    aqui, na pasta `app/`, como `AcademiaForcaTotal-v1.0.apk`, junto com o SHA256.

## Instalar pelo site (recomendado, sem baixar nada)
1. Abra https://rickdigitalestudio.github.io/profissional-rickdutra/academia-forca-total/ no Chrome do celular.
2. Toque em ⋮ → **Adicionar à tela inicial** → **Instalar**.
3. O ícone "Força Total" aparece na tela inicial e abre em tela cheia.

## Instalar o APK
1. Baixe `AcademiaForcaTotal-v1.0.apk` desta pasta.
2. No celular, permita instalar de fontes desconhecidas quando o Android pedir.
3. Abra o APK e instale. O app precisa de internet para carregar o site.
