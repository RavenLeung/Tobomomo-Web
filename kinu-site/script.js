(() => {
  "use strict";

  const doc = document.documentElement;
  const body = document.body;
  const header = document.getElementById("siteHeader");
  const progress = document.querySelector(".read-progress");
  const menu = document.getElementById("menu");
  const menuToggle = document.querySelector(".menu-toggle");
  const menuClose = document.querySelector(".menu__close");
  const menuLinks = menu ? [...menu.querySelectorAll("a[href^='#']")] : [];
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Header state + reading progress ------------------------- */
  let ticking = false;

  function updateScrollUI() {
    const y = window.scrollY || window.pageYOffset;
    if (header) header.classList.toggle("is-scrolled", y > 32);

    if (progress) {
      const scrollable = doc.scrollHeight - window.innerHeight;
      const ratio = scrollable > 0 ? Math.min(1, Math.max(0, y / scrollable)) : 0;
      progress.style.transform = `scaleX(${ratio})`;
    }

    ticking = false;
  }

  function onScroll() {
    if (!ticking) {
      requestAnimationFrame(updateScrollUI);
      ticking = true;
    }
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll, { passive: true });
  updateScrollUI();

  /* Reveal on scroll ---------------------------------------- */
  const revealItems = document.querySelectorAll(".reveal");
  const canObserve = "IntersectionObserver" in window && !reduceMotion;

  if (canObserve) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.12 }
    );

    revealItems.forEach((item) => observer.observe(item));
  } else {
    revealItems.forEach((item) => item.classList.add("is-visible"));
  }

  // A gentle fallback for very fast scrolling or browsers that skip observer callbacks.
  let revealTicking = false;
  function revealInView() {
    document.querySelectorAll(".reveal:not(.is-visible)").forEach((item) => {
      const rect = item.getBoundingClientRect();
      if (rect.top < window.innerHeight * 0.96 && rect.bottom > 0) {
        item.classList.add("is-visible");
      }
    });
    revealTicking = false;
  }

  window.addEventListener(
    "scroll",
    () => {
      if (!revealTicking) {
        requestAnimationFrame(revealInView);
        revealTicking = true;
      }
    },
    { passive: true }
  );

  /* Mobile menu --------------------------------------------- */
  let lastFocused = null;

  function openMenu() {
    if (!menu || !menuToggle) return;
    lastFocused = document.activeElement;
    menu.classList.add("is-open");
    menu.setAttribute("aria-hidden", "false");
    menuToggle.setAttribute("aria-expanded", "true");
    body.classList.add("menu-open");
    window.setTimeout(() => menuClose?.focus(), 80);
  }

  function closeMenu(restoreFocus = true) {
    if (!menu || !menuToggle) return;
    menu.classList.remove("is-open");
    menu.setAttribute("aria-hidden", "true");
    menuToggle.setAttribute("aria-expanded", "false");
    body.classList.remove("menu-open");
    if (restoreFocus && lastFocused instanceof HTMLElement) lastFocused.focus();
  }

  menuToggle?.addEventListener("click", openMenu);
  menuClose?.addEventListener("click", () => closeMenu());

  menuLinks.forEach((link) => {
    link.addEventListener("click", () => closeMenu(true));
  });

  document.addEventListener("keydown", (event) => {
    if (!menu?.classList.contains("is-open")) return;

    if (event.key === "Escape") {
      closeMenu();
      return;
    }

    if (event.key !== "Tab") return;

    const focusable = [menuClose, ...menuLinks].filter(Boolean);
    if (!focusable.length) return;

    const first = focusable[0];
    const last = focusable[focusable.length - 1];

    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  });

  window.addEventListener("resize", () => {
    if (window.innerWidth > 900 && menu?.classList.contains("is-open")) {
      closeMenu(false);
    }
  });

  /* Active navigation --------------------------------------- */
  const sectionIds = ["about", "gelato", "matcha", "next"];
  const sections = sectionIds
    .map((id) => document.getElementById(id))
    .filter(Boolean);

  const navLinks = [...document.querySelectorAll(".main-nav a[href^='#']")];

  if ("IntersectionObserver" in window && sections.length) {
    const navObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          const id = entry.target.id;
          navLinks.forEach((link) => {
            if (link.getAttribute("href") === `#${id}`) {
              link.setAttribute("aria-current", "location");
            } else {
              link.removeAttribute("aria-current");
            }
          });
        });
      },
      { rootMargin: "-35% 0px -55% 0px", threshold: 0 }
    );

    sections.forEach((section) => navObserver.observe(section));
  }

  /* Anchor focus without a large visual jump ---------------- */
  document.querySelectorAll("a[href^='#']:not(.skip-link)").forEach((anchor) => {
    anchor.addEventListener("click", (event) => {
      const id = anchor.getAttribute("href");
      if (!id || id === "#") return;
      const target = document.querySelector(id);
      if (!target) return;
      if (id === "#top") return;

      event.preventDefault();
      target.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "start" });
      history.replaceState(null, "", id);
    });
  });
})();
