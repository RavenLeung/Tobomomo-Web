(() => {
  "use strict";

  const bar = document.getElementById("ok-bar");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  /* Header state ------------------------------------------------ */
  const onScroll = () => {
    if (bar) bar.classList.toggle("is-scrolled", window.scrollY > 8);
  };

  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* Reveal on scroll -------------------------------------------- */
  const reveal = Array.from(document.querySelectorAll(".ok-reveal"));

  if (reduceMotion.matches || !("IntersectionObserver" in window)) {
    reveal.forEach((el) => el.classList.add("is-in"));
  } else {
    const revealObserver = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          entry.target.classList.add("is-in");
          revealObserver.unobserve(entry.target);
        }
      },
      { rootMargin: "0px 0px -9% 0px", threshold: 0.08 }
    );

    reveal.forEach((el) => revealObserver.observe(el));
  }

  /* Can cake layer markers -------------------------------------- */
  const canSection = document.getElementById("can-cake");

  if (canSection) {
    if (reduceMotion.matches || !("IntersectionObserver" in window)) {
      canSection.classList.add("is-visible");
    } else {
      const canObserver = new IntersectionObserver(
        (entries) => {
          if (!entries[0].isIntersecting) return;
          canSection.classList.add("is-visible");
          canObserver.disconnect();
        },
        { threshold: 0.18 }
      );

      canObserver.observe(canSection);
    }
  }

  /* Active section navigation ----------------------------------- */
  const navLinks = Array.from(document.querySelectorAll(".ok-nav a"));
  const targets = navLinks
    .map((link) => {
      const id = link.getAttribute("href");
      return id && id.startsWith("#") ? document.querySelector(id) : null;
    })
    .filter(Boolean);

  if (targets.length) {
    let ticking = false;

    const setActive = () => {
      ticking = false;
      const marker = window.scrollY + Math.min(window.innerHeight * 0.28, 220);
      let current = null;

      for (const section of targets) {
        if (section.offsetTop <= marker) current = `#${section.id}`;
      }

      for (const link of navLinks) {
        const active = link.getAttribute("href") === current;
        link.classList.toggle("is-active", active);
        if (active) link.setAttribute("aria-current", "true");
        else link.removeAttribute("aria-current");
      }
    };

    const requestActive = () => {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(setActive);
    };

    window.addEventListener("scroll", requestActive, { passive: true });
    window.addEventListener("resize", requestActive);
    setActive();
  }

  /* Footer year -------------------------------------------------- */
  const year = document.getElementById("ok-year");
  if (year) year.textContent = String(new Date().getFullYear());
})();
