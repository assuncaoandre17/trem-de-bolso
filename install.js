(function () {
  'use strict';

  var STORAGE_KEY = 'trem-de-bolso-install-dismissed-at';
  var THIRTY_DAYS = 30 * 24 * 60 * 60 * 1000;
  var NINETY_DAYS = 90 * 24 * 60 * 60 * 1000;
  var INSTALLED_KEY = 'trem-de-bolso-install-already-added-at';
  var deferredPrompt = null;
  var banner = null;
  var scheduled = false;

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

  function hideBanner() {
    if (banner && banner.parentNode) banner.parentNode.removeChild(banner);
    banner = null;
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
    if (banner || isStandalone() || dismissedRecently()) return;
    // Fora do iOS (Android/Chrome e desktop), só mostra com beforeinstallprompt:
    // o Chrome não dispara esse evento quando o app já está instalado.
    if (!isIOS && !deferredPrompt) return;
    if (!deferredPrompt && !isPhoneOrTablet) return;

    addStyles();
    banner = document.createElement('div');
    banner.className = 'trem-install-banner';
    banner.setAttribute('role', 'dialog');
    banner.setAttribute('aria-label', 'Instale o Trem de Bolso');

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
    if (isInAppBrowser) {
      subtitle.textContent = 'Para instalar, abra esta página no Chrome ou no Safari pelo menu do aplicativo e adicione o atalho à tela inicial.';
      actionLabel = 'Entendi';
    } else if (isIOS && !deferredPrompt) {
      subtitle.innerHTML = 'Toque em Compartilhar <svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#f97316" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 15V4"/><path d="m7 9 5-5 5 5"/><path d="M5 13v6a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-6"/></svg> e depois em Adicionar à Tela de Início.';
      actionLabel = 'Entendi';
    } else {
      subtitle.textContent = 'Adicione o atalho na tela inicial do seu dispositivo';
    }
    text.appendChild(title);
    text.appendChild(subtitle);
    if (isIOS) {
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
        dismissBanner(isIOS);
        return;
      }
      var promptEvent = deferredPrompt;
      deferredPrompt = null;
      promptEvent.prompt();
      promptEvent.userChoice.then(function (choice) {
        if (choice.outcome === 'accepted') {
          hideBanner();
        } else {
          dismissBanner();
        }
      }).catch(function () {
        dismissBanner();
      });
    });
    banner.appendChild(action);

    var close = document.createElement('button');
    close.type = 'button';
    close.className = 'trem-install-close';
    close.setAttribute('aria-label', 'Fechar aviso de instalação');
    close.textContent = '\u00d7';
    close.addEventListener('click', function () { dismissBanner(isIOS); });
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

  function scheduleBanner() {
    if (scheduled || isStandalone() || dismissedRecently()) return;
    if (!isIOS && !deferredPrompt) return;
    if (!deferredPrompt && !isPhoneOrTablet) return;
    scheduled = true;
    checkInstalledRelatedApps().then(function (alreadyInstalled) {
      if (alreadyInstalled) return;
      // Android/desktop Chrome: mostra assim que o beforeinstallprompt é capturado.
      // iOS: atraso curto, pois não existe evento de instalação.
      window.setTimeout(showBanner, deferredPrompt ? 0 : 1000);
    });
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
