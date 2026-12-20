(function () {
  'use strict';

  var STORAGE_KEY = 'trem-de-bolso-install-dismissed-at';
  var INSTALLED_KEY = 'trem-de-bolso-install-already-added-at';
  var THIRTY_DAYS = 30 * 24 * 60 * 60 * 1000;
  var NINETY_DAYS = 90 * 24 * 60 * 60 * 1000;
  var FALLBACK_DELAY = 4000;
  var deferredPrompt = null;
  var banner = null;
  var bannerIsFallback = false;
  var fallbackTimer = null;
  var fallbackDue = false;
  var introTimer = null;

  function isStandalone() {
    return window.matchMedia('(display-mode: standalone), (display-mode: minimal-ui), (display-mode: fullscreen)').matches ||
      window.navigator.standalone === true;
  }

  function dismissedRecently() {
    try {
      var dismissedAt = Number(window.localStorage.getItem(STORAGE_KEY));
      var alreadyAddedAt = Number(window.localStorage.getItem(INSTALLED_KEY));
      return (dismissedAt > 0 && Date.now() - dismissedAt < THIRTY_DAYS) ||
        (alreadyAddedAt > 0 && Date.now() - alreadyAddedAt < NINETY_DAYS);
    } catch (error) {
      return false;
    }
  }

  function rememberDismissal(alreadyAdded) {
    try {
      window.localStorage.setItem(alreadyAdded ? INSTALLED_KEY : STORAGE_KEY, String(Date.now()));
    } catch (error) {
      // Sem localStorage, o banner apenas fecha nesta visita.
    }
  }

  var userAgent = window.navigator.userAgent || '';
  var isIOS = /iPhone|iPad|iPod/i.test(userAgent) ||
    (window.navigator.platform === 'MacIntel' && window.navigator.maxTouchPoints > 1);
  var isInAppBrowser = /Instagram|FBAN|FBAV|FB_IAB|WhatsApp|Line\/|Twitter/i.test(userAgent);
  var isPhoneOrTablet = /Android|iPhone|iPad|iPod|Mobile/i.test(userAgent) ||
    (window.navigator.maxTouchPoints > 0 && Math.min(window.screen.width, window.screen.height) <= 820);
  var isChromium = /Chrome|Chromium|Edg\/|SamsungBrowser|OPR\/|Vivaldi|YaBrowser/i.test(userAgent);

  function canUseFallback() {
    if (isIOS || isInAppBrowser) return false;
    // Celular/tablet Android: quase todo navegador tem "Adicionar à tela inicial".
    if (isPhoneOrTablet) return /Android/i.test(userAgent) || isChromium;
    // Computador: só navegadores baseados em Chromium instalam PWA.
    return isChromium;
  }

  function hideBanner() {
    if (banner && banner.parentNode) banner.parentNode.removeChild(banner);
    banner = null;
    bannerIsFallback = false;
  }

  function dismissBanner(alreadyAdded) {
    rememberDismissal(alreadyAdded);
    hideBanner();
  }

  function addStyles() {
    if (document.getElementById('trem-install-styles')) return;
    var style = document.createElement('style');
    style.id = 'trem-install-styles';
    style.textContent =
      '.trem-install-banner{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:9999;max-width:520px;margin:0 auto;background:#17171a;color:#fff;border:1px solid #333338;border-radius:16px;box-shadow:0 12px 32px rgba(0,0,0,.45);padding:14px;display:flex;align-items:center;gap:12px;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;animation:trem-install-in .35s ease-out}' +
      '@keyframes trem-install-in{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}' +
      '.trem-install-icon{width:48px;height:48px;border-radius:12px;flex:0 0 auto}' +
      '.trem-install-text{flex:1 1 auto;min-width:0}' +
      '.trem-install-title{font-size:16px;font-weight:700;line-height:1.25}' +
      '.trem-install-subtitle{font-size:13px;line-height:1.4;color:#c9c9ce;margin-top:2px}' +
      '.trem-install-subtitle svg{vertical-align:-2px}' +
      '.trem-install-button{flex:0 0 auto;background:#f97316;color:#fff;border:0;border-radius:999px;padding:10px 16px;font-size:14px;font-weight:700;cursor:pointer}' +
      '.trem-install-button:active{background:#ea580c}' +
      '.trem-install-close{flex:0 0 auto;background:transparent;color:#a1a1aa;border:0;width:32px;height:32px;font-size:20px;line-height:1;cursor:pointer;padding:0}' +
      '.trem-install-already{display:block;background:transparent;color:#f97316;border:0;padding:4px 0 0;font-size:13px;font-weight:600;text-decoration:underline;cursor:pointer}';
    document.head.appendChild(style);
  }

  function showBanner() {
    if (isStandalone() || dismissedRecently() || !document.body) return;
    if (banner) {
      // O prompt chegou depois do banner de reserva: troca pela versão com Instalar.
      if (bannerIsFallback && deferredPrompt) {
        hideBanner();
      } else {
        return;
      }
    }

    var mode;
    if (isInAppBrowser) mode = 'inapp';
    else if (isIOS) mode = 'ios';
    else if (deferredPrompt) mode = 'prompt';
    else if (fallbackDue && canUseFallback()) mode = 'fallback';
    else return;

    addStyles();
    banner = document.createElement('div');
    banner.className = 'trem-install-banner';
    banner.setAttribute('role', 'dialog');
    banner.setAttribute('aria-label', 'Instale o Trem de Bolso');
    bannerIsFallback = mode === 'fallback';

    var icon = document.createElement('img');
    icon.className = 'trem-install-icon';
    icon.src = 'icon-192.png';
    icon.alt = '';
    banner.appendChild(icon);

    var text = document.createElement('div');
    text.className = 'trem-install-text';
    var title = document.createElement('div');
    title.className = 'trem-install-title';
    title.textContent = 'Instale o Trem de Bolso';
    var subtitle = document.createElement('div');
    subtitle.className = 'trem-install-subtitle';

    var actionLabel = 'Instalar';
    var showAlready = false;
    if (mode === 'inapp') {
      subtitle.textContent = 'Para instalar, abra esta página no Chrome ou no Safari pelo menu do aplicativo e adicione o atalho à tela inicial do seu dispositivo.';
      actionLabel = 'Entendi';
      showAlready = true;
    } else if (mode === 'ios') {
      subtitle.innerHTML = 'Toque em Compartilhar <svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#f97316" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 15V4"/><path d="m7 9 5-5 5 5"/><path d="M5 13v6a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-6"/></svg> e depois em Adicionar à Tela de Início.';
      actionLabel = 'Entendi';
      showAlready = true;
    } else if (mode === 'fallback' && isPhoneOrTablet) {
      subtitle.textContent = 'Adicione o atalho na tela inicial do seu dispositivo: toque no menu \u22ee do navegador e escolha Instalar app ou Adicionar à tela inicial.';
      actionLabel = 'Entendi';
      showAlready = true;
    } else if (mode === 'fallback') {
      subtitle.textContent = 'Adicione o atalho ao seu dispositivo: clique no ícone de instalar na barra de endereço ou abra o menu do navegador e escolha Instalar Trem de Bolso.';
      actionLabel = 'Entendi';
      showAlready = true;
    } else {
      subtitle.textContent = 'Adicione o atalho na tela inicial do seu dispositivo';
    }
    text.appendChild(title);
    text.appendChild(subtitle);
    if (showAlready) {
      var already = document.createElement('button');
      already.type = 'button';
      already.className = 'trem-install-already';
      already.textContent = 'Já adicionei';
      already.addEventListener('click', function () { dismissBanner(true); });
      text.appendChild(already);
    }
    banner.appendChild(text);

    var action = document.createElement('button');
    action.type = 'button';
    action.className = 'trem-install-button';
    action.textContent = actionLabel;
    action.addEventListener('click', function () {
      if (!deferredPrompt) {
        dismissBanner(mode === 'ios');
        return;
      }
      var promptEvent = deferredPrompt;
      deferredPrompt = null;
      promptEvent.prompt();
      promptEvent.userChoice.then(function (choice) {
        if (choice.outcome === 'accepted') {
          hideBanner();
        } else {
          dismissBanner(false);
        }
      }).catch(function () {
        dismissBanner(false);
      });
    });
    banner.appendChild(action);

    var close = document.createElement('button');
    close.type = 'button';
    close.className = 'trem-install-close';
    close.setAttribute('aria-label', 'Fechar aviso de instalação');
    close.textContent = '\u00d7';
    close.addEventListener('click', function () { dismissBanner(mode === 'ios'); });
    banner.appendChild(close);

    document.body.appendChild(banner);
  }

  function checkInstalledRelatedApps() {
    if (!window.navigator.getInstalledRelatedApps) return Promise.resolve(false);
    return window.navigator.getInstalledRelatedApps().then(function (apps) {
      return !!(apps && apps.length > 0);
    }).catch(function () {
      return false;
    });
  }

  function showIfNotInstalled() {
    checkInstalledRelatedApps().then(function (alreadyInstalled) {
      if (!alreadyInstalled) showBanner();
    });
  }

  function scheduleBanner() {
    if (isStandalone() || dismissedRecently()) return;
    if (deferredPrompt) {
      // Android/desktop Chrome: mostra assim que o beforeinstallprompt é capturado.
      showIfNotInstalled();
      return;
    }
    if (isIOS || isInAppBrowser) {
      if (introTimer) return;
      introTimer = window.setTimeout(showIfNotInstalled, 1000);
      return;
    }
    if (!canUseFallback() || fallbackTimer || banner) return;
    // Reserva: o Chrome nem sempre dispara o beforeinstallprompt.
    // Se ele não chegar em ~4s, mostra as instruções manuais.
    fallbackTimer = window.setTimeout(function () {
      fallbackDue = true;
      if (!deferredPrompt) showIfNotInstalled();
    }, FALLBACK_DELAY);
  }

  window.addEventListener('beforeinstallprompt', function (event) {
    event.preventDefault();
    deferredPrompt = event;
    scheduleBanner();
  });

  window.addEventListener('appinstalled', function () {
    deferredPrompt = null;
    try {
      window.localStorage.removeItem(STORAGE_KEY);
      window.localStorage.removeItem(INSTALLED_KEY);
    } catch (error) {
      // Nada a limpar sem localStorage.
    }
    hideBanner();
  });

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', scheduleBanner);
  } else {
    scheduleBanner();
  }
})();
