(function () {
  var search = document.getElementById("blog-search");
  var category = document.getElementById("blog-category");
  var buttons = document.querySelectorAll("[data-category]");
  var cards = document.querySelectorAll("[data-article]");
  var empty = document.getElementById("blog-empty");
  var count = document.getElementById("blog-count");

  function lang() {
    return document.documentElement.lang === "en" ? "en" : "ne";
  }

  function apply() {
    if (!cards.length) return;
    var q = (search && search.value ? search.value : "").trim().toLowerCase();
    var cat = category ? category.value : "all";
    var shown = 0;
    cards.forEach(function (card) {
      var hay = (card.getAttribute("data-search-" + lang()) || "").toLowerCase();
      var matchCat = cat === "all" || card.getAttribute("data-cat") === cat;
      var matchText = !q || hay.indexOf(q) !== -1;
      var show = matchCat && matchText;
      var item = card.closest("li") || card;
      item.hidden = !show;
      card.hidden = !show;
      if (show) shown += 1;
    });
    if (empty) empty.hidden = shown !== 0;
    if (count) {
      count.textContent = lang() === "en"
        ? shown + " articles"
        : shown + " लेख";
    }
  }

  if (search) search.addEventListener("input", apply);
  if (category) category.addEventListener("change", apply);
  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      if (category) category.value = button.getAttribute("data-category");
      buttons.forEach(function (other) {
        other.setAttribute("aria-pressed", other === button ? "true" : "false");
      });
      apply();
    });
  });

  var toggle = document.getElementById("lang-toggle");
  if (toggle) toggle.addEventListener("click", function () { setTimeout(apply, 0); });
  apply();
})();
