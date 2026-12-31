(function () {
  var bars = document.querySelectorAll("[data-share]");
  if (!bars.length) return;

  var toast = document.getElementById("share-toast");
  var toastTimer = 0;

  function lang() {
    return document.documentElement.lang === "en" ? "en" : "ne";
  }

  function titleFor(bar) {
    return bar.getAttribute(lang() === "en" ? "data-title-en" : "data-title-ne") || "";
  }

  function pageUrl(bar) {
    var canonical = document.querySelector('link[rel="canonical"]');
    var href = canonical && canonical.getAttribute("href");
    return href || bar.getAttribute("data-url");
  }

  function shareText(bar) {
    return titleFor(bar) + " " + pageUrl(bar);
  }

  function setHref(bar, selector, href) {
    var link = bar.querySelector(selector);
    if (link) link.setAttribute("href", href);
  }

  function refreshLinks() {
    bars.forEach(function (bar) {
      var url = pageUrl(bar);
      bar.setAttribute("data-url", url);
      var title = titleFor(bar);
      var text = shareText(bar);
      setHref(bar, "[data-share-whatsapp]", "https://wa.me/?text=" + encodeURIComponent(text));
      setHref(bar, "[data-share-facebook]", "https://www.facebook.com/sharer/sharer.php?u=" + encodeURIComponent(url));
      setHref(bar, "[data-share-viber]", "viber://forward?text=" + encodeURIComponent(text));
      setHref(
        bar,
        "[data-share-x]",
        "https://twitter.com/intent/tweet?text=" + encodeURIComponent(title) + "&url=" + encodeURIComponent(url)
      );
    });
  }

  function showToast() {
    if (!toast) return;
    toast.hidden = false;
    toast.textContent = lang() === "en" ? "Link copied" : "लिंक कपी भयो";
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(function () {
      toast.hidden = true;
    }, 2200);
  }

  function copyWithField(url) {
    return new Promise(function (resolve, reject) {
      var field = document.createElement("textarea");
      field.value = url;
      field.setAttribute("readonly", "");
      field.style.position = "fixed";
      field.style.left = "-9999px";
      document.body.appendChild(field);
      field.select();
      try {
        if (document.execCommand("copy")) resolve();
        else reject(new Error("copy failed"));
      } catch (err) {
        reject(err);
      }
      document.body.removeChild(field);
    });
  }

  function copyUrl(url) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(url).catch(function () {
        return copyWithField(url);
      });
    }
    return copyWithField(url);
  }

  bars.forEach(function (bar) {
    var copyBtn = bar.querySelector("[data-share-copy]");
    if (copyBtn) {
      copyBtn.addEventListener("click", function () {
        copyUrl(pageUrl(bar)).then(showToast).catch(function () {
          if (!toast) return;
          toast.hidden = false;
          toast.textContent = lang() === "en" ? "Copy the link from the address bar" : "लिंक ठेगाना पट्टीबाट कपी गर्नुहोस्";
        });
      });
    }

    var nativeBtn = bar.querySelector("[data-share-native]");
    if (nativeBtn && typeof navigator.share === "function") {
      nativeBtn.hidden = false;
      nativeBtn.addEventListener("click", function () {
        navigator.share({
          title: titleFor(bar),
          text: titleFor(bar),
          url: pageUrl(bar)
        }).catch(function () {});
      });
    }
  });

  var toggle = document.getElementById("lang-toggle");
  if (toggle) toggle.addEventListener("click", function () { setTimeout(refreshLinks, 0); });
  refreshLinks();
})();
