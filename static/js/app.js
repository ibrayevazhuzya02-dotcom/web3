(() => {
  const body = document.body;
  const themeButton = document.querySelector(".theme-toggle");
  const menuButton = document.querySelector(".menu-toggle");
  const nav = document.querySelector("#primary-navigation");

  // Restore the user's saved theme; default follows the system preference.
  let savedTheme = null;
  try { savedTheme = localStorage.getItem("tourkz-theme"); } catch (_) {}
  const prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  const setTheme = (dark) => {
    body.classList.toggle("dark", dark);
    if (themeButton) {
      themeButton.setAttribute("aria-pressed", String(dark));
      themeButton.setAttribute("aria-label", dark ? "Жарық тақырыпты қосу" : "Қараңғы тақырыпты қосу");
      const icon = themeButton.querySelector(".theme-icon");
      if (icon) icon.textContent = dark ? "☀" : "☾";
    }
  };
  setTheme(savedTheme ? savedTheme === "dark" : prefersDark);
  themeButton?.addEventListener("click", () => {
    const dark = !body.classList.contains("dark");
    setTheme(dark);
    try { localStorage.setItem("tourkz-theme", dark ? "dark" : "light"); } catch (_) {}
  });

  const closeMenu = () => {
    nav?.classList.remove("is-open");
    menuButton?.setAttribute("aria-expanded", "false");
    menuButton?.setAttribute("aria-label", "Мәзірді ашу");
  };
  menuButton?.addEventListener("click", () => {
    const isOpen = menuButton.getAttribute("aria-expanded") !== "true";
    nav?.classList.toggle("is-open", isOpen);
    menuButton.setAttribute("aria-expanded", String(isOpen));
    menuButton.setAttribute("aria-label", isOpen ? "Мәзірді жабу" : "Мәзірді ашу");
  });
  nav?.querySelectorAll("a").forEach(link => link.addEventListener("click", closeMenu));
  document.addEventListener("keydown", event => { if (event.key === "Escape") closeMenu(); });
  window.addEventListener("resize", () => { if (window.innerWidth >= 768) closeMenu(); });
})();
