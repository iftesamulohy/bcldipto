/* RangsClone — front-end behaviour (vanilla JS + GSAP + Swiper) */
(function () {
  "use strict";

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---- Preloader -------------------------------------------------------- */
  window.addEventListener("load", () => {
    const pre = document.querySelector(".preloader");
    if (pre) setTimeout(() => pre.classList.add("hidden"), 350);
  });

  /* ---- Header transparent → solid on scroll ----------------------------- */
  const header = document.querySelector(".site-header");
  const hasHero = document.body.dataset.hero === "true";

  function updateHeader() {
    if (!header) return;
    const solid = window.scrollY > 40 || !hasHero;
    header.classList.toggle("is-solid", solid);
    header.classList.toggle("is-transparent", !solid);
  }
  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });

  /* ---- Back-to-top ------------------------------------------------------ */
  const backTop = document.querySelector(".back-top");
  if (backTop) {
    window.addEventListener("scroll", () => {
      backTop.classList.toggle("show", window.scrollY > 600);
    }, { passive: true });
    backTop.addEventListener("click", () =>
      window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" })
    );
  }

  /* ---- Reveal + directional scroll animations (IntersectionObserver) ----- */
  const animEls = document.querySelectorAll(
    ".reveal, .anim-left, .anim-right, .anim-up, .anim-zoom, .wipe, .phil-h"
  );
  if (animEls.length && !reduceMotion) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add("in");
            io.unobserve(e.target);
          }
        });
      },
      // fire a touch before fully in view (like the live site's 1.5x trigger)
      { threshold: 0, rootMargin: "0px 0px -12% 0px" }
    );
    animEls.forEach((el) => io.observe(el));
  } else {
    animEls.forEach((el) => el.classList.add("in"));
  }

  /* ---- Stat counters ---------------------------------------------------- */
  const counters = document.querySelectorAll("[data-count]");
  if (counters.length) {
    const co = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (!e.isIntersecting) return;
          const el = e.target;
          const target = parseInt(el.dataset.count, 10) || 0;
          const dur = 1600;
          const start = performance.now();
          function tick(now) {
            const p = Math.min((now - start) / dur, 1);
            const eased = 1 - Math.pow(1 - p, 3);
            el.textContent = Math.round(target * eased).toLocaleString();
            if (p < 1) requestAnimationFrame(tick);
          }
          requestAnimationFrame(tick);
          co.unobserve(el);
        });
      },
      { threshold: 0.5 }
    );
    counters.forEach((el) => co.observe(el));
  }

  /* ---- Swiper sliders --------------------------------------------------- */
  if (window.Swiper) {
    const heroEl = document.querySelector(".hero-swiper");
    if (heroEl) {
      new Swiper(heroEl, {
        effect: "fade",
        fadeEffect: { crossFade: true },
        speed: 1100,
        loop: heroEl.querySelectorAll(".swiper-slide").length > 1,
        autoplay: { delay: 5500, disableOnInteraction: false },
        pagination: { el: ".hero-pagination", clickable: true },
      });
    }

    document.querySelectorAll(".testimonial-swiper").forEach((el) => {
      new Swiper(el, {
        slidesPerView: 1,
        spaceBetween: 24,
        speed: 700,
        navigation: { nextEl: ".t-next", prevEl: ".t-prev" },
        pagination: { el: ".t-pagination", clickable: true },
      });
    });

    document.querySelectorAll(".timeline-swiper").forEach((el) => {
      new Swiper(el, {
        slidesPerView: 1.15,
        spaceBetween: 24,
        speed: 700,
        navigation: { nextEl: ".tl-next", prevEl: ".tl-prev" },
        breakpoints: { 768: { slidesPerView: 2.2 }, 1200: { slidesPerView: 3.2 } },
      });
    });
  }

  /* ---- GLightbox -------------------------------------------------------- */
  if (window.GLightbox) {
    window.GLightbox({ selector: ".glightbox" });
  }

  /* ---- Re-init GLightbox after HTMX swaps ------------------------------- */
  document.body.addEventListener("htmx:afterSwap", () => {
    if (window.GLightbox) window.GLightbox({ selector: ".glightbox" });
  });
})();
