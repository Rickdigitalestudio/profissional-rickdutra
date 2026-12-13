/* Prévia ao vivo nos cards de projeto — Estúdio Rick Digital
   Desktop: passar o mouse carrega o site real em miniatura (iframe 1280x800
   escalado), só no hover e só 1 por vez. Mobile: botão "Prévia ao vivo".
   Projetos externos (fora do github.io) usam fallback: capa + efeitos. */
(function () {
  "use strict";
  var fine = window.matchMedia("(hover:hover) and (pointer:fine)").matches;
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var active = null; // único card com prévia carregada

  function hueFrom(str) {
    var h = 0;
    for (var i = 0; i < str.length; i++) h = (h * 31 + str.charCodeAt(i)) % 360;
    return h;
  }
  function isPreviewable(url) {
    try {
      var u = new URL(url, location.href);
      return u.hostname === location.hostname || /\.github\.io$/.test(u.hostname);
    } catch (e) { return false; }
  }
  function prettyUrl(url) {
    try {
      var u = new URL(url, location.href);
      return (u.hostname + u.pathname).replace(/\/index\.html$/, "/");
    } catch (e) { return url; }
  }

  function deactivate(card) {
    if (!card) return;
    clearTimeout(card._cpTimer); clearTimeout(card._cpTimeout);
    card.classList.remove("cp-active", "cp-loaded", "cp-tilting");
    card.style.transform = "";
    var frame = card.querySelector(".cp-frame");
    if (frame) setTimeout(function () { frame.remove(); }, reduced ? 0 : 260);
    var btn = card.querySelector(".cp-btn");
    if (btn) btn.innerHTML = "👁 Prévia ao vivo";
    if (active === card) active = null;
  }

  function activate(card) {
    if (active && active !== card) deactivate(active);
    active = card;
    card.classList.add("cp-active");
    if (!card._cpUrl || card.querySelector(".cp-frame")) return; // fallback: só efeitos
    var media = card._cpMedia;
    var frame = document.createElement("div");
    frame.className = "cp-frame";
    frame.setAttribute("aria-hidden", "true");
    frame.innerHTML =
      '<div class="cp-chrome"><i></i><i></i><i></i><span class="cp-url">🔒 ' +
      prettyUrl(card._cpUrl) + "</span></div>" +
      '<div class="cp-viewport"><div class="cp-loading">Carregando prévia…</div></div>';
    media.appendChild(frame);
    var vp = frame.querySelector(".cp-viewport");
    var iframe = document.createElement("iframe");
    iframe.title = "Prévia ao vivo do projeto";
    iframe.setAttribute("sandbox", "allow-scripts allow-same-origin");
    iframe.setAttribute("scrolling", "no");
    iframe.setAttribute("tabindex", "-1");
    function fit() {
      var w = vp.clientWidth || media.clientWidth || 320;
      iframe.style.transform = "scale(" + (w / 1280) + ")";
    }
    fit();
    iframe.addEventListener("load", function () {
      clearTimeout(card._cpTimeout);
      fit();
      if (active === card) card.classList.add("cp-loaded");
    });
    card._cpTimeout = setTimeout(function () { // bloqueado/lento: volta pra capa
      if (!card.classList.contains("cp-loaded")) {
        frame.remove(); card._cpUrl = null;
      }
    }, 7000);
    iframe.src = card._cpUrl;
    vp.appendChild(iframe);
  }

  function setup(card, media, url) {
    if (!media || !url) return;
    card.classList.add("cp-card");
    media.classList.add("cp-media");
    card._cpMedia = media;
    card._cpUrl = isPreviewable(url) ? url : null;
    card.style.setProperty("--cp-hue", hueFrom(url));
    var shine = document.createElement("span"); shine.className = "cp-shine";
    media.appendChild(shine);
    var live = document.createElement("span"); live.className = "cp-live";
    live.innerHTML = "<b></b> Prévia ao vivo";
    media.appendChild(live);

    if (fine) {
      card.addEventListener("mouseenter", function () {
        card._cpTimer = setTimeout(function () { activate(card); }, 180);
      });
      card.addEventListener("mouseleave", function () { deactivate(card); });
      card.addEventListener("focusin", function () { activate(card); });
      card.addEventListener("focusout", function () {
        if (!card.contains(document.activeElement)) deactivate(card);
      });
      if (!reduced) {
        card.addEventListener("mousemove", function (e) {
          var r = card.getBoundingClientRect();
          var x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
          card.style.setProperty("--mx", (x * 100) + "%");
          card.style.setProperty("--my", (y * 100) + "%");
          card.classList.add("cp-tilting");
          card.style.transform =
            "perspective(900px) rotateX(" + ((0.5 - y) * 7).toFixed(2) + "deg)" +
            " rotateY(" + ((x - 0.5) * 9).toFixed(2) + "deg) translateY(-6px) scale(1.015)";
        });
      }
    } else {
      var btn = document.createElement("button");
      btn.type = "button"; btn.className = "cp-btn";
      btn.innerHTML = "👁 Prévia ao vivo";
      btn.setAttribute("aria-label", "Mostrar prévia ao vivo do projeto");
      btn.addEventListener("click", function (e) {
        e.preventDefault(); e.stopPropagation();
        if (active === card && card.classList.contains("cp-active")) deactivate(card);
        else { activate(card); btn.innerHTML = "✕ Fechar prévia"; }
      });
      media.appendChild(btn);
    }
  }

  function init() {
    document.querySelectorAll(".proj-card").forEach(function (card) {
      var a = card.querySelector("a.proj-img");
      if (a) setup(card, a, a.href);
    });
    document.querySelectorAll(".work-card").forEach(function (card) {
      var img = card.querySelector("img"), go = card.querySelector("a.work-go");
      if (!img || !go) return;
      var wrap = document.createElement("div");
      img.parentNode.insertBefore(wrap, img); wrap.appendChild(img);
      setup(card, wrap, go.href);
    });
    document.querySelectorAll(".pj-row").forEach(function (card) {
      var media = card.querySelector(".pj-img");
      var a = card.querySelector(".pj-actions a");
      if (media && a) setup(card, media, a.href);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
