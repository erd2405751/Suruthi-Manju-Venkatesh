/**
 * Festive B.Des Product Design Portfolio — Interactive Script
 * Includes:
 * 1. Continuous gentle snowfall effect (with Snow On/Off toggle)
 * 2. Interactive gift boxes under the Christmas tree
 * 3. Snow White <-> Pine Night theme toggle
 * 4. Mobile drawer, scroll progress, reveal animations, category filters
 */

(function () {
  "use strict";

  const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // 1. Toast Notification Helper
  const toastEl = document.getElementById("toast");
  let toastTimer = null;

  function showToast(text) {
    if (!toastEl) return;
    toastEl.textContent = text;
    toastEl.classList.add("is-visible");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      toastEl.classList.remove("is-visible");
    }, 2400);
  }

  // 2. Gentle Falling Snow Canvas Effect
  const snowCanvas = document.getElementById("snowCanvas");
  const snowToggle = document.getElementById("snowToggle");
  let snowEnabled = !prefersReducedMotion;
  let snowFrame = null;

  if (snowCanvas && snowCanvas.getContext) {
    const ctx = snowCanvas.getContext("2d");
    let width = 0;
    let height = 0;
    let flakes = [];

    function resizeCanvas() {
      width = snowCanvas.width = window.innerWidth;
      height = snowCanvas.height = window.innerHeight;
      const targetCount = Math.min(75, Math.max(28, Math.floor(width / 20)));
      flakes = Array.from({ length: targetCount }, () => ({
        x: Math.random() * width,
        y: Math.random() * height,
        r: Math.random() * 3.1 + 1.4,
        speedY: Math.random() * 1.05 + 0.45,
        driftX: (Math.random() - 0.5) * 0.65,
        phase: Math.random() * Math.PI * 2,
        opacity: Math.random() * 0.45 + 0.42,
      }));
    }

    function drawSnow() {
      ctx.clearRect(0, 0, width, height);
      if (!snowEnabled) return;

      const isDark = document.documentElement.getAttribute("data-theme") === "dark";
      flakes.forEach((f) => {
        f.phase += 0.015;
        f.y += f.speedY;
        f.x += f.driftX + Math.sin(f.phase) * 0.35;

        if (f.y > height + 10) {
          f.y = -10;
          f.x = Math.random() * width;
        }
        if (f.x > width + 10) f.x = -10;
        if (f.x < -10) f.x = width + 10;

        ctx.beginPath();
        ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
        // Subtle crisp winter sparkle on light mode, glowing white on pine night
        ctx.fillStyle = isDark
          ? `rgba(255, 255, 255, ${f.opacity})`
          : `rgba(186, 224, 211, ${f.opacity + 0.15})`;
        ctx.fill();

        if (!isDark && f.r > 3.2) {
          ctx.strokeStyle = `rgba(255, 255, 255, 0.9)`;
          ctx.lineWidth = 0.8;
          ctx.stroke();
        }
      });

      snowFrame = window.requestAnimationFrame(drawSnow);
    }

    function startSnow() {
      if (snowFrame) window.cancelAnimationFrame(snowFrame);
      if (snowEnabled) {
        snowFrame = window.requestAnimationFrame(drawSnow);
      } else {
        ctx.clearRect(0, 0, width, height);
      }
    }

    resizeCanvas();
    window.addEventListener("resize", resizeCanvas);

    if (snowToggle) {
      snowToggle.setAttribute("aria-pressed", String(snowEnabled));
      snowToggle.addEventListener("click", () => {
        snowEnabled = !snowEnabled;
        snowToggle.setAttribute("aria-pressed", String(snowEnabled));
        startSnow();
        showToast(snowEnabled ? "Let it snow!" : "Snowfall paused");
      });
    }

    startSnow();
  }

  // 3. Interactive Gift Boxes Under the Christmas Tree
  const giftButtons = document.querySelectorAll(".gift-btn");
  const giftTitleEl = document.getElementById("giftRevealTitle");
  const giftMsgEl = document.getElementById("giftRevealMsg");

  if (giftButtons.length > 0 && giftTitleEl && giftMsgEl) {
    giftButtons.forEach((btn) => {
      btn.addEventListener("click", () => {
        giftButtons.forEach((b) => {
          b.classList.remove("is-open");
          b.setAttribute("aria-pressed", "false");
        });
        btn.classList.add("is-open");
        btn.setAttribute("aria-pressed", "true");
        giftTitleEl.textContent = btn.dataset.giftTitle || "";
        giftMsgEl.textContent = btn.dataset.giftMessage || "";
        showToast(`Opened: ${btn.dataset.giftTitle}`);
      });
    });
  }

  // 4. Theme Toggle (Snow White <-> Cozy Pine Night)
  const themeToggle = document.getElementById("themeToggle");
  if (themeToggle) {
    themeToggle.addEventListener("click", () => {
      const current = document.documentElement.getAttribute("data-theme") || "light";
      const next = current === "light" ? "dark" : "light";
      document.documentElement.setAttribute("data-theme", next);
      try {
        localStorage.setItem("portfolio-theme", next);
      } catch (err) {}
      showToast(next === "dark" ? "Cozy Pine Night mode" : "Crisp Snow White mode");
    });
  }

  // 5. Mobile Navigation Drawer
  const mobileMenuBtn = document.getElementById("mobileMenuBtn");
  const mobileDrawer = document.getElementById("mobileDrawer");

  function closeMobileMenu() {
    if (!mobileMenuBtn || !mobileDrawer) return;
    mobileMenuBtn.setAttribute("aria-expanded", "false");
    mobileDrawer.hidden = true;
  }

  if (mobileMenuBtn && mobileDrawer) {
    mobileMenuBtn.addEventListener("click", () => {
      const isOpen = mobileMenuBtn.getAttribute("aria-expanded") === "true";
      mobileMenuBtn.setAttribute("aria-expanded", String(!isOpen));
      mobileDrawer.hidden = isOpen;
    });

    mobileDrawer.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", closeMobileMenu);
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") closeMobileMenu();
    });
  }

  // 6. Scroll Progress Bar & Active Nav Link Highlighting
  const scrollProgress = document.getElementById("scrollProgress");
  const navLinks = document.querySelectorAll(".nav-desktop .nav-link[data-section]");
  const trackedSections = Array.from(navLinks)
    .map((link) => document.getElementById(link.dataset.section))
    .filter(Boolean);

  function onScroll() {
    const scrollTop = window.scrollY || document.documentElement.scrollTop;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    if (scrollProgress && docHeight > 0) {
      const percent = Math.min(100, Math.max(0, (scrollTop / docHeight) * 100));
      scrollProgress.style.width = `${percent}%`;
    }

    if (trackedSections.length > 0) {
      let currentId = "";
      trackedSections.forEach((section) => {
        if (scrollTop >= section.offsetTop - 180) {
          currentId = section.id;
        }
      });
      navLinks.forEach((link) => {
        link.classList.toggle("is-active", link.dataset.section === currentId);
      });
    }
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // 7. Scroll Reveal Animations
  const revealItems = document.querySelectorAll(".reveal");
  if (revealItems.length > 0) {
    if ("IntersectionObserver" in window && !prefersReducedMotion) {
      const observer = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-visible");
              observer.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.08, rootMargin: "0px 0px -24px 0px" }
      );
      revealItems.forEach((item) => observer.observe(item));
    } else {
      revealItems.forEach((item) => item.classList.add("is-visible"));
    }
  }

  // 8. Interactive Project Category Filter
  const filterButtons = document.querySelectorAll(".filter-btn");
  const projectCards = document.querySelectorAll("#projectsGrid .project-card");

  if (filterButtons.length > 0 && projectCards.length > 0) {
    filterButtons.forEach((btn) => {
      btn.addEventListener("click", () => {
        const selected = btn.dataset.filter;
        filterButtons.forEach((b) => b.classList.remove("is-active"));
        btn.classList.add("is-active");

        projectCards.forEach((card) => {
          const match = selected === "all" || card.dataset.category === selected;
          card.classList.toggle("is-hidden", !match);
          if (match) card.classList.add("is-visible");
        });
      });
    });
  }

  // 9. Contact Form Character Counter
  const messageInput = document.getElementById("message");
  const charCount = document.getElementById("charCount");
  if (messageInput && charCount) {
    const updateCount = () => {
      charCount.textContent = `${messageInput.value.length} / ${messageInput.maxLength || 1200}`;
    };
    messageInput.addEventListener("input", updateCount);
    updateCount();
  }

  // 10. Copy Email Button
  document.querySelectorAll(".copy-email-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const email = btn.dataset.email;
      if (!email) return;
      try {
        await navigator.clipboard.writeText(email);
        showToast("Email copied to clipboard!");
      } catch (err) {
        showToast(email);
      }
    });
  });

  // 11. Print Resume Button
  const printBtn = document.getElementById("printResumeBtn");
  if (printBtn) {
    printBtn.addEventListener("click", () => window.print());
  }
})();
