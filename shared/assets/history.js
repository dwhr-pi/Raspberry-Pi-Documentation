(() => {
  function addHistoryControls() {
    const theme = document.querySelector('.md-header__inner [data-md-component="palette"], .bar #day-mode');
    if (!theme) return;

    const english = document.documentElement.lang.startsWith("en") || /^\/(?:docs\/)?en(?:\/|$)/.test(location.pathname);
    const controls = document.createElement("div");
    controls.className = "docs-history";
    controls.setAttribute("role", "group");
    controls.setAttribute("aria-label", english ? "Browser history" : "Browserverlauf");

    const svgNamespace = "http://www.w3.org/2000/svg";
    const actions = [
      ["back", english ? "Back in browser history" : "Im Browserverlauf zurück", "M20 12H4m7-7-7 7 7 7"],
      ["forward", english ? "Forward in browser history" : "Im Browserverlauf vor", "M4 12h16m-7-7 7 7-7 7"]
    ];
    for (const [action, label, arrow] of actions) {
      const button = document.createElement("button");
      button.type = "button";
      button.title = label;
      button.setAttribute("aria-label", label);
      button.addEventListener("click", () => window.history[action]());

      const svg = document.createElementNS(svgNamespace, "svg");
      svg.setAttribute("viewBox", "0 0 24 24");
      svg.setAttribute("aria-hidden", "true");
      const path = document.createElementNS(svgNamespace, "path");
      path.setAttribute("d", arrow);
      svg.appendChild(path);
      button.appendChild(svg);
      controls.appendChild(button);
    }

    theme.parentElement.classList.add("has-history");
    theme.before(controls);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", addHistoryControls, { once: true });
  } else {
    addHistoryControls();
  }
})();
