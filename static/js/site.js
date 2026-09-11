// Small, dependency-free helpers for the home page photo carousel and the
// gallery grid lightbox. No build step required.
(function () {
  "use strict";

  function initCarousels() {
    document.querySelectorAll("[data-carousel]").forEach(function (root) {
      var slides = Array.prototype.slice.call(root.querySelectorAll(".carousel__slide"));
      if (slides.length === 0) return;
      var index = 0;
      var timer = null;

      function show(i) {
        slides[index].classList.remove("is-active");
        index = (i + slides.length) % slides.length;
        slides[index].classList.add("is-active");
      }

      root.querySelectorAll(".carousel__btn--prev").forEach(function (btn) {
        btn.addEventListener("click", function () {
          show(index - 1);
          restart();
        });
      });
      root.querySelectorAll(".carousel__btn--next").forEach(function (btn) {
        btn.addEventListener("click", function () {
          show(index + 1);
          restart();
        });
      });

      function restart() {
        if (timer) clearInterval(timer);
        timer = setInterval(function () {
          show(index + 1);
        }, 6000);
      }

      show(0);
      restart();
    });
  }

  function initLightboxes() {
    document.querySelectorAll("[data-lightbox-group]").forEach(function (grid) {
      var items = Array.prototype.slice.call(grid.querySelectorAll("[data-lightbox-item]"));
      if (items.length === 0) return;

      var lightbox = document.createElement("div");
      lightbox.className = "lightbox";
      lightbox.innerHTML =
        '<button class="lightbox__close" aria-label="Close">&times;</button>' +
        '<button class="lightbox__prev" aria-label="Previous">&#8249;</button>' +
        '<figure class="lightbox__figure"><img alt=""><figcaption class="lightbox__caption"></figcaption></figure>' +
        '<button class="lightbox__next" aria-label="Next">&#8250;</button>';
      document.body.appendChild(lightbox);

      var imgEl = lightbox.querySelector("img");
      var captionEl = lightbox.querySelector(".lightbox__caption");
      var current = 0;

      function open(i) {
        current = (i + items.length) % items.length;
        var item = items[current];
        imgEl.src = item.getAttribute("href") || item.querySelector("img").src;
        var caption = item.getAttribute("data-caption") || "";
        captionEl.textContent = caption;
        captionEl.style.display = caption ? "block" : "none";
        lightbox.classList.add("is-open");
      }

      function close() {
        lightbox.classList.remove("is-open");
      }

      items.forEach(function (item, i) {
        item.addEventListener("click", function (e) {
          e.preventDefault();
          open(i);
        });
      });

      lightbox.querySelector(".lightbox__close").addEventListener("click", close);
      lightbox.querySelector(".lightbox__prev").addEventListener("click", function () {
        open(current - 1);
      });
      lightbox.querySelector(".lightbox__next").addEventListener("click", function () {
        open(current + 1);
      });
      lightbox.addEventListener("click", function (e) {
        if (e.target === lightbox) close();
      });
      document.addEventListener("keydown", function (e) {
        if (!lightbox.classList.contains("is-open")) return;
        if (e.key === "Escape") close();
        if (e.key === "ArrowLeft") open(current - 1);
        if (e.key === "ArrowRight") open(current + 1);
      });
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initCarousels();
    initLightboxes();
  });
})();
