(function () {
  var LANG_KEY = "kaligandaki-lang";
  var toggle = document.getElementById("lang-toggle");
  var contactActions = document.getElementById("contact-actions");
  var contactPending = document.getElementById("contact-pending");
  var phoneDisplay = document.getElementById("phone-display");
  var phoneLinkNe = document.getElementById("phone-link-ne");
  var phoneLinkEn = document.getElementById("phone-link-en");
  var callBtn = document.getElementById("call-btn");
  var whatsappBtn = document.getElementById("whatsapp-btn");
  var gallery = document.getElementById("gallery");
  var galleryGrid = document.getElementById("gallery-grid");
  var navGallery = document.getElementById("nav-gallery");

  var titles = {
    ne: "कालिगण्डकी जडिबुटी संकलन उद्योग | ढोडेनी, बागलुङ",
    en: "Kaligandaki Jadibuti Sankalan Udyog | Dhodeni, Baglung"
  };

  var descriptions = {
    ne: "ढोडेनी, बागलुङ नगरपालिका-४ मा कालिगण्डकी जडिबुटी संकलन उद्योग। टिकाराम आचार्यको पारिवारिक जडिबुटी व्यवसाय, सन् २००५ देखि। औषधीय जडिबुटी संकलन र परम्परागत जडिबुटी ज्ञान।",
    en: "Kaligandaki Jadibuti Sankalan Udyog in Dhodeni, Baglung Municipality-4, Baglung. A family herbal business of Tikaram Acharya since 2005. Medicinal herb collection and traditional herbal knowledge."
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
    var canonical = document.querySelector('link[rel="canonical"]');
    if (canonical) canonical.setAttribute("href", base);
    var ogUrl = document.querySelector('meta[property="og:url"]');
    if (ogUrl) ogUrl.setAttribute("content", base);
    var ogImage = document.querySelector('meta[property="og:image"]');
    if (ogImage) ogImage.setAttribute("content", base + "og.jpg");
  }

  function currentLang() {
    return document.documentElement.lang === "en" ? "en" : "ne";
  }

  function setLang(lang) {
    var next = lang === "en" ? "en" : "ne";
    document.documentElement.lang = next;
    document.title = titles[next];
    var meta = document.querySelector('meta[name="description"]:not([lang])');
    if (meta) meta.setAttribute("content", descriptions[next]);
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

  function toNepaliDigits(value) {
    return String(value).replace(/\d/g, function (digit) {
      return "०१२३४५६७८९".charAt(Number(digit));
    });
  }

  function updateJsonLdTelephone(phone) {
    var script = document.querySelector('script[type="application/ld+json"]');
    if (!script) return;
    try {
      var data = JSON.parse(script.textContent);
      if (phone) {
        data.telephone = "+" + internationalDigits(phone);
      } else {
        delete data.telephone;
      }
      script.textContent = JSON.stringify(data, null, 2);
    } catch (err) {}
  }

  function setupPhone() {
    var phone = typeof PHONE === "string" ? PHONE.trim() : "";
    if (!phone) {
      contactActions.hidden = true;
      phoneDisplay.hidden = true;
      contactPending.hidden = false;
      updateJsonLdTelephone("");
      return;
    }

    var local = localNepalMobile(phone);
    var international = internationalDigits(phone);
    var telHref = "tel:+" + international;
    callBtn.href = telHref;
    whatsappBtn.href = "https://wa.me/" + international;
    phoneLinkNe.href = telHref;
    phoneLinkEn.href = telHref;
    phoneLinkNe.textContent = toNepaliDigits(local);
    phoneLinkEn.textContent = local;
    phoneDisplay.hidden = false;
    contactActions.hidden = false;
    contactPending.hidden = true;
    updateJsonLdTelephone(phone);
  }

  function setupGallery() {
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

  toggle.addEventListener("click", function () {
    setLang(currentLang() === "ne" ? "en" : "ne");
    setupGallery();
  });

  applySiteUrl();
  setupPhone();
  setupGallery();
})();
