package com.rickdigitalestudio.construtorafortes;


import android.app.Activity;

import android.content.Intent;

import android.net.Uri;

import android.os.Bundle;

import android.view.KeyEvent;

import android.webkit.WebChromeClient;

import android.webkit.WebResourceRequest;

import android.webkit.WebSettings;

import android.webkit.WebView;

import android.webkit.WebViewClient;


public class MainActivity extends Activity {

    private WebView webView;


    @Override

    protected void onCreate(Bundle savedInstanceState) {

        super.onCreate(savedInstanceState);


        webView = new WebView(this);

        setContentView(webView);


        WebSettings s = webView.getSettings();

        s.setJavaScriptEnabled(true);

        s.setDomStorageEnabled(true);

        s.setDatabaseEnabled(true);

        s.setAllowFileAccess(true);

        s.setAllowContentAccess(true);

        s.setAllowFileAccessFromFileURLs(true);

        s.setAllowUniversalAccessFromFileURLs(true);

        s.setMixedContentMode(WebSettings.MIXED_CONTENT_ALWAYS_ALLOW);

        s.setLoadWithOverviewMode(true);

        s.setUseWideViewPort(true);

        s.setBuiltInZoomControls(false);


        webView.setWebChromeClient(new WebChromeClient());

        webView.setWebViewClient(new WebViewClient() {

            @Override

            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {

                Uri uri = request.getUrl();

                String scheme = uri.getScheme();

                // Mantém as páginas locais da Construtora Fortes dentro do app;
                // links externos (WhatsApp etc.) abrem no navegador.

                if ("file".equals(scheme)) return false;

                Intent i = new Intent(Intent.ACTION_VIEW, uri);

                startActivity(i);

                return true;

            }

        });


        if (savedInstanceState == null) {

            webView.loadUrl("file:///android_asset/www/index.html");

        } else {

            webView.restoreState(savedInstanceState);

        }

    }


    @Override

    protected void onSaveInstanceState(Bundle outState) {

        super.onSaveInstanceState(outState);

        webView.saveState(outState);

    }


    @Override

    public boolean onKeyDown(int keyCode, KeyEvent event) {

        if (keyCode == KeyEvent.KEYCODE_BACK && webView.canGoBack()) {

            webView.goBack();

            return true;

        }

        return super.onKeyDown(keyCode, event);

    }


}
