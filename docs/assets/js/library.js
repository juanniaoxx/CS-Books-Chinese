/* 计算机书库 · 书架筛选与搜索 */
(function () {
  "use strict";

  function init() {
    var search = document.getElementById("shelf-search");
    var empty = document.getElementById("shelf-empty");
    var chips = Array.prototype.slice.call(document.querySelectorAll(".shelf-chip"));
    var cards = Array.prototype.slice.call(document.querySelectorAll(".book-card"));
    var sections = Array.prototype.slice.call(document.querySelectorAll(".shelf-section"));
    if (!cards.length) {
      return;
    }

    var activeCategory = "all";
    var query = "";

    function applyFilter() {
      var visible = 0;
      cards.forEach(function (card) {
        var categoryOk = activeCategory === "all" || card.dataset.cat === activeCategory;
        var textOk = !query || (card.dataset.search || "").indexOf(query) !== -1;
        var show = categoryOk && textOk;
        card.hidden = !show;
        if (show) {
          visible += 1;
        }
      });

      sections.forEach(function (section) {
        section.hidden = !section.querySelector(".book-card:not([hidden])");
      });

      if (empty) {
        empty.hidden = visible !== 0;
      }
    }

    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        activeCategory = chip.dataset.filter || "all";
        chips.forEach(function (item) {
          item.classList.toggle("is-on", item === chip);
          item.setAttribute("aria-pressed", item === chip ? "true" : "false");
        });
        applyFilter();
      });
      chip.setAttribute("aria-pressed", chip.classList.contains("is-on") ? "true" : "false");
    });

    if (search) {
      search.addEventListener("input", function () {
        query = search.value.trim().toLowerCase();
        applyFilter();
      });
      search.addEventListener("keydown", function (event) {
        if (event.key === "Escape") {
          search.value = "";
          query = "";
          applyFilter();
          search.blur();
        }
      });
    }
  }

  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(init);
  } else if (document.readyState !== "loading") {
    init();
  } else {
    document.addEventListener("DOMContentLoaded", init);
  }
})();
