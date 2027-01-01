// The citation of a post (layouts/posts/single.html): the menu chooses the
// format, and the button copies the one shown. Without a clipboard (no HTTPS)
// the button stays hidden.
(() => {
  const section = document.getElementById("citation");
  if (!section) return;
  const menu = section.querySelector("select");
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

  menu.addEventListener("change", () => {
    for (const format of formats) {
      format.hidden = format.dataset.format !== menu.value;
    }
    report(false, "");
  });
  menu.parentElement.hidden = false;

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
