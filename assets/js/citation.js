// The citation of a post (layouts/posts/single.html): the menus choose the
// format and the style, and the button copies the citation shown. Without a clipboard (no HTTPS)
// the button stays hidden.
(() => {
  const section = document.getElementById("citation");
  if (!section) return;
  const formatMenu = document.getElementById("citation-format");
  const styleMenu = document.getElementById("citation-style");
  const formats = [...section.querySelectorAll("[data-format]")];
  const button = section.querySelector("button");
  const [copy, check] = button.querySelectorAll("svg");
  const status = section.querySelector("[role=status]");
  let timer;

  const report = (copied, message) => {
    clearTimeout(timer);
    copy.classList.toggle("hidden", copied);
    check.classList.toggle("hidden", !copied);
    status.textContent = message;
  };

  // Only the formatted citation has styles.
  const show = () => {
    for (const format of formats) {
      const { format: name, style } = format.dataset;
      format.hidden =
        name !== formatMenu.value || (style !== undefined && style !== styleMenu.value);
    }
    styleMenu.parentElement.hidden = formatMenu.value !== "citation";
    report(false, "");
  };
  formatMenu.addEventListener("change", show);
  styleMenu.addEventListener("change", show);
  formatMenu.closest("[hidden]").hidden = false;

  if (!navigator.clipboard) return;

  // The formatted citation is a single line, the other formats keep their lines.
  const plainText = (element) =>
    element.tagName === "PRE"
      ? `${element.textContent}\n`
      : element.textContent.replace(/\s+/g, " ").trim();

  button.addEventListener("click", async () => {
    try {
      const shown = formats.find((format) => !format.hidden);
      await navigator.clipboard.writeText(plainText(shown));
      report(true, "Copied");
    } catch (error) {
      console.error("Copying the citation failed:", error);
      report(false, "Copying failed");
    }
    timer = setTimeout(() => report(false, ""), 2000);
  });
  button.hidden = false;
})();
