(function () {
  var LANG_KEY = "kaligandaki-lang";
  var toggle = document.getElementById("lang-toggle");
  var gallery = document.getElementById("gallery");
  var galleryGrid = document.getElementById("gallery-grid");
  var navGallery = document.getElementById("nav-gallery");
  var printBtn = document.getElementById("print-btn");
  var isGuide = /guide\.html$/i.test(location.pathname);
  var isBlog = /\/blog(?:\/|$)/i.test(location.pathname);

  var titles = {
    home: {
      ne: "कालिगण्डकी जडिबुटी | कमलपित्त र जडिबुटी बागलुङ",
      en: "Kaligandaki Jadibuti | jaundice herbal Baglung"
    },
    guide: {
      ne: "औषधि सेवन विधि | कालिगण्डकी जडिबुटी",
      en: "Medicine guide | Kaligandaki Jadibuti"
    }
  };

  var descriptions = {
    ne: "ढोडेनी, बागलुङको कालिगण्डकी जडिबुटी। टिकाराम आचार्यको पारिवारिक जडिबुटी व्यवसाय, सन् २००५ देखि। कमलपित्तका लागि परम्परागत जडिबुटी औषधि र सेवन विधि।",
    en: "Kaligandaki Jadibuti in Dhodeni, Baglung. A family herbal business of Tikaram Acharya since 2005. Traditional herbal remedy for jaundice, with the family's medicine guide."
  };

  function siteUrl() {
    if (typeof SITE_URL === "string" && SITE_URL.trim()) {
      return SITE_URL.trim().replace(/\/?$/, "/");
    }
    return "";
  }

  function applySiteUrl() {
    var base = siteUrl();
    if (!base) return;
    var page = isGuide ? base + "guide.html" : base;
    if (isBlog) {
      var blogMatch = location.pathname.match(/\/blog\/([^/]+)\/?$/i);
      page = blogMatch ? base + "blog/" + blogMatch[1] + "/" : base + "blog/";
    }
    var canonical = document.querySelector('link[rel="canonical"]');
    if (canonical) canonical.setAttribute("href", page);
    var ogUrl = document.querySelector('meta[property="og:url"]');
    if (ogUrl) ogUrl.setAttribute("content", page);
    var image = base + "og.jpg";
    if (isBlog) {
      var imageMatch = location.pathname.match(/\/blog\/([^/]+)\/?$/i);
      image = imageMatch ? base + "blog/share/" + imageMatch[1] + ".jpg" : base + "blog/share/index.jpg";
    }
    var ogImage = document.querySelector('meta[property="og:image"]');
    if (ogImage) ogImage.setAttribute("content", image);
    var twitterImage = document.querySelector('meta[name="twitter:image"]');
    if (twitterImage) twitterImage.setAttribute("content", image);
  }

  function currentLang() {
    return document.documentElement.lang === "en" ? "en" : "ne";
  }

  function setLang(lang) {
    var next = lang === "en" ? "en" : "ne";
    document.documentElement.lang = next;
    var customTitle = document.documentElement.getAttribute(next === "en" ? "data-title-en" : "data-title-ne");
    document.title = customTitle || titles[isGuide ? "guide" : "home"][next];
    if (!isGuide) {
      var meta = document.querySelector('meta[name="description"]');
      var customDesc = document.documentElement.getAttribute(next === "en" ? "data-desc-en" : "data-desc-ne");
      if (meta) meta.setAttribute("content", customDesc || descriptions[next]);
    }
    try {
      localStorage.setItem(LANG_KEY, next);
    } catch (err) {}
  }

  function localNepalMobile(value) {
    var digits = String(value || "").replace(/\D/g, "");
    if (digits.indexOf("977") === 0 && digits.length === 13) {
      digits = digits.slice(3);
    }
    return digits;
  }

  function internationalDigits(value) {
    var local = localNepalMobile(value);
    if (local.length === 10 && local.charAt(0) === "9") {
      return "977" + local;
    }
    return String(value || "").replace(/\D/g, "");
  }

  function whatsappHref(international) {
    var message = typeof WHATSAPP_MESSAGE === "string" ? WHATSAPP_MESSAGE : "";
    var href = "https://wa.me/" + international;
    if (message) href += "?text=" + encodeURIComponent(message);
    return href;
  }

  function setupPhone() {
    var phone = typeof PHONE === "string" ? PHONE.trim() : "";
    var callLinks = document.querySelectorAll(".call-link, .phone-link");
    var whatsappLinks = document.querySelectorAll(".whatsapp-link");
    var floatBtn = document.querySelector(".float-whatsapp");
    var heroActions = document.getElementById("hero-actions");
    var contactActions = document.getElementById("contact-actions");
    var heroPhone = document.getElementById("hero-phone");
    var phoneDisplay = document.getElementById("phone-display");

    if (!phone) {
      callLinks.forEach(function (link) { link.hidden = true; });
      whatsappLinks.forEach(function (link) { link.hidden = true; });
      if (floatBtn) floatBtn.hidden = true;
      if (heroActions) heroActions.hidden = true;
      if (contactActions) contactActions.hidden = true;
      if (heroPhone) heroPhone.hidden = true;
      if (phoneDisplay) phoneDisplay.hidden = true;
      return;
    }

    if (floatBtn) {
      var syncFloat = function () {
        floatBtn.hidden = window.scrollY < 480;
      };
      syncFloat();
      window.addEventListener("scroll", syncFloat, { passive: true });
    }

    var international = internationalDigits(phone);
    var telHref = "tel:+" + international;
    var waHref = whatsappHref(international);
    callLinks.forEach(function (link) { link.href = telHref; });
    whatsappLinks.forEach(function (link) { link.href = waHref; });
  }

  function setupGreens() {
    var ne = typeof GREENS_NE === "string" ? GREENS_NE : "";
    var en = typeof GREENS_EN === "string" ? GREENS_EN : "";
    document.querySelectorAll(".greens-ne").forEach(function (node) {
      if (ne) node.textContent = ne;
    });
    document.querySelectorAll(".greens-en").forEach(function (node) {
      if (en) node.textContent = en;
    });
  }

  function mapHref() {
    if (typeof MAP_LAT !== "number" || typeof MAP_LON !== "number") return "";
    return "https://www.google.com/maps/dir/?api=1&destination=" + MAP_LAT + "," + MAP_LON;
  }

  function setupMap() {
    var href = mapHref();
    if (!href) return;
    var link = document.getElementById("directions-link");
    var footer = document.getElementById("footer-map-link");
    if (link) link.href = href;
    if (footer) footer.href = href;
  }

  function setupGallery() {
    if (!gallery || !galleryGrid || !navGallery) return;
    var items = Array.isArray(GALLERY) ? GALLERY.filter(Boolean) : [];
    if (!items.length) {
      gallery.hidden = true;
      navGallery.hidden = true;
      return;
    }

    galleryGrid.innerHTML = "";
    items.forEach(function (src, index) {
      var img = document.createElement("img");
      img.src = src;
      img.alt = currentLang() === "en"
        ? "Photo from Kaligandaki Jadibuti Sankalan Udyog"
        : "कालिगण्डकी जडिबुटी संकलन उद्योगको तस्बिर";
      img.loading = index === 0 ? "eager" : "lazy";
      img.decoding = "async";
      galleryGrid.appendChild(img);
    });

    gallery.hidden = false;
    navGallery.hidden = false;
  }

  var saved = "ne";
  try {
    saved = localStorage.getItem(LANG_KEY) || "ne";
  } catch (err) {}
  setLang(saved);

  if (toggle) {
    toggle.addEventListener("click", function () {
      setLang(currentLang() === "ne" ? "en" : "ne");
      setupGallery();
    });
  }

  if (printBtn) {
    printBtn.addEventListener("click", function () {
      window.print();
    });
  }

  applySiteUrl();
  setupGreens();
  setupPhone();
  setupMap();
  setupGallery();
})();
