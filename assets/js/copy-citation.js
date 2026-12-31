// The copy button of a post's citation (layouts/posts/single.html): copies the
// reference as plain text. Without a clipboard (no HTTPS) the button stays hidden.
(() => {
  const section = document.getElementById("citation");
  const button = section?.querySelector("button");
  if (!button || !navigator.clipboard) return;

  const [copy, check] = button.querySelectorAll("svg");
  const status = section.querySelector("[role=status]");
  let timer;

  const show = (copied, message) => {
    copy.classList.toggle("hidden", copied);
    check.classList.toggle("hidden", !copied);
    status.textContent = message;
  };

  button.addEventListener("click", async () => {
    clearTimeout(timer);
    const text = section.querySelector(".csl-entry").textContent;
    try {
      await navigator.clipboard.writeText(text.replace(/\s+/g, " ").trim());
      show(true, "Citation copied");
    } catch (error) {
      console.error("Copying the citation failed:", error);
      show(false, "Copying the citation failed");
    }
    timer = setTimeout(() => show(false, ""), 2000);
  });

  button.hidden = false;
})();
