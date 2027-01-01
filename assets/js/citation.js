// The citation of a post (layouts/posts/single.html): the menus choose the
// format and the style, and the buttons download or copy the citation shown.
// Without a clipboard (no HTTPS) the copy button stays hidden.
(() => {
  const section = document.getElementById("citation");
  if (!section) return;
  const formatMenu = document.getElementById("citation-format");
  const styleMenu = document.getElementById("citation-style");
  const exportButton = document.getElementById("citation-export");
  const copyButton = document.getElementById("citation-copy");
  const [copyIcon, checkIcon] = copyButton.querySelectorAll("svg");
  const copyLabel = copyButton.querySelector("span");
  const formats = [...section.querySelectorAll("[data-format]")];
  const status = section.querySelector("[role=status]");
  let timer;

  const report = (copied, message) => {
    clearTimeout(timer);
    copyIcon.classList.toggle("hidden", copied);
    checkIcon.classList.toggle("hidden", !copied);
    copyLabel.textContent = copied ? "Copied" : "Copy";
    status.textContent = message;
  };

  const shown = () => formats.find((format) => !format.hidden);

  // The formatted citation is a single line, the other formats keep their lines.
  const plainText = (element) =>
    element.tagName === "PRE"
      ? `${element.textContent}\n`
      : element.textContent.replace(/\s+/g, " ").trim();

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

  exportButton.addEventListener("click", () => {
    const citation = shown();
    const text = plainText(citation).trimEnd();
    // Not text/plain, or browsers may add .txt to the name.
    const file = new Blob([`${text}\n`], { type: "application/octet-stream" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(file);
    link.download = `${section.dataset.filename}.${citation.dataset.extension}`;
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
  });

  copyButton.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(plainText(shown()));
      report(true, "Copied");
    } catch (error) {
      console.error("Copying the citation failed:", error);
      report(false, "Copying failed");
    }
    timer = setTimeout(() => report(false, ""), 2000);
  });

  copyButton.hidden = !navigator.clipboard;
  formatMenu.closest("[hidden]").hidden = false;
})();
