// The copy buttons of a post's citation (layouts/posts/single.html): each copies
// the text next to it. Without a clipboard (no HTTPS) the buttons stay hidden.
(() => {
  const section = document.getElementById("citation");
  if (!section || !navigator.clipboard) return;
  const status = section.querySelector("[role=status]");

  // BibTeX keeps its lines, the formatted citation is a single line.
  const plainText = (element) =>
    element.tagName === "PRE"
      ? `${element.textContent.trim()}\n`
      : element.textContent.replace(/\s+/g, " ").trim();

  for (const button of section.querySelectorAll("button")) {
    const source = button.parentElement.querySelector("[data-copy]");
    const [copy, check] = button.querySelectorAll("svg");
    let timer;

    const show = (copied, message) => {
      copy.classList.toggle("hidden", copied);
      check.classList.toggle("hidden", !copied);
      status.textContent = message;
    };

    button.addEventListener("click", async () => {
      clearTimeout(timer);
      try {
        await navigator.clipboard.writeText(plainText(source));
        show(true, "Copied");
      } catch (error) {
        console.error("Copying the citation failed:", error);
        show(false, "Copying failed");
      }
      timer = setTimeout(() => show(false, ""), 2000);
    });

    button.hidden = false;
  }
})();
