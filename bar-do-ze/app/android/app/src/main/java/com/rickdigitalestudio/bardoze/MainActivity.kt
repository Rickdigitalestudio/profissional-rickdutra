package com.rickdigitalestudio.bardoze

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.webkit.WebResourceRequest
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.activity.OnBackPressedCallback
import androidx.appcompat.app.AppCompatActivity

/**
 * Bar do Zé — app Android (WebView).
 * Abre o app PWA publicado em:
 * https://rickdigitalestudio.github.io/profissional-rickdutra/bar-do-ze/app/
 * Links externos (WhatsApp, Maps) abrem no navegador/app correspondente.
 * O botão voltar do Android navega no histórico do WebView antes de sair.
 */
class MainActivity : AppCompatActivity() {

    private lateinit var webView: WebView

    companion object {
        const val APP_URL = "https://rickdigitalestudio.github.io/profissional-rickdutra/bar-do-ze/app/"
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        webView = findViewById(R.id.webview)
        webView.settings.apply {
            javaScriptEnabled = true
            domStorageEnabled = true
            databaseEnabled = true
            cacheMode = WebSettings.LOAD_DEFAULT
            mixedContentMode = WebSettings.MIXED_CONTENT_NEVER_ALLOW
        }
        webView.webViewClient = object : WebViewClient() {
            override fun shouldOverrideUrlLoading(view: WebView, request: WebResourceRequest): Boolean {
                val url = request.url.toString()
                return if (url.startsWith(APP_URL) || url.startsWith("https://rickdigitalestudio.github.io/profissional-rickdutra/bar-do-ze/")) {
                    false // navega dentro do WebView
                } else {
                    startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url)))
                    true // WhatsApp, Maps etc. abrem fora do app
                }
            }
        }
        if (savedInstanceState == null) webView.loadUrl(APP_URL)

        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                if (webView.canGoBack()) webView.goBack() else finish()
            }
        })
    }

    override fun onSaveInstanceState(outState: Bundle) {
        super.onSaveInstanceState(outState)
        webView.saveState(outState)
    }

    override fun onRestoreInstanceState(savedInstanceState: Bundle) {
        super.onRestoreInstanceState(savedInstanceState)
        webView.restoreState(savedInstanceState)
    }
}
