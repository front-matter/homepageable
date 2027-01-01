// Shows the archived PDF of a post (layouts/_partials/post-pdf.html) with pdf.js's
// PDFViewer component, adapted from dernek's viewer. pdf.js and the PDF are only
// loaded when the visitor presses "View PDF".
(() => {
  const section = document.getElementById("pdf");
  if (!section) return;
  const $ = (selector) => section.querySelector(selector);
  const { src, pdfjs: base } = section.dataset;
  const openButton = $("[data-open]");
  const status = $("[data-status]");
  const frame = $("[data-viewer]");
  const container = $("[data-container]");
  const pageNumber = $("[data-page-number]");
  const scaleSelect = $("[data-scale]");
  const customScale = $("[data-custom]");

  const loadStyles = () =>
    new Promise((resolve, reject) => {
      const link = document.createElement("link");
      link.rel = "stylesheet";
      link.href = `${base}pdf_viewer.css`;
      link.onload = resolve;
      link.onerror = () => reject(new Error(`can't load ${link.href}`));
      document.head.append(link);
    });

  const load = async () => {
    // pdf_viewer.mjs needs globalThis.pdfjsLib, which pdf.min.mjs sets. This isn't a
    // const, as Hugo's minifier would move the const with the viewer before it.
    await import(new URL(`${base}pdf.min.mjs`, location.href));
    const [viewer] = await Promise.all([
      import(new URL(`${base}pdf_viewer.mjs`, location.href)),
      loadStyles(),
    ]);
    const pdfjs = globalThis.pdfjsLib;
    pdfjs.GlobalWorkerOptions.workerSrc = `${base}pdf.worker.min.mjs`;
    // A single request: the PDFs are small, and each one goes through the API.
    const pdf = await pdfjs.getDocument({
      url: src,
      standardFontDataUrl: new URL(`${base}standard_fonts/`, location.href).href,
      disableRange: true,
      useWasm: false,
      enableXfa: false,
      isEvalSupported: false,
    }).promise;
    return { viewer, pdf };
  };

  const show = ({ viewer, pdf }) => {
    // PDFViewer measures its container, so it has to be visible.
    frame.hidden = false;
    const eventBus = new viewer.EventBus();
    const linkService = new viewer.PDFLinkService({
      eventBus,
      externalLinkTarget: viewer.LinkTarget.BLANK,
      externalLinkRel: "noopener noreferrer nofollow",
    });
    const pdfViewer = new viewer.PDFViewer({ container, eventBus, linkService });
    linkService.setViewer(pdfViewer);

    const actions = {
      previous: () => pdfViewer.previousPage(),
      next: () => pdfViewer.nextPage(),
      "zoom-in": () => pdfViewer.increaseScale(),
      "zoom-out": () => pdfViewer.decreaseScale(),
      fullscreen: () =>
        document.fullscreenElement ? document.exitFullscreen() : frame.requestFullscreen(),
    };
    frame.addEventListener("click", (event) => {
      actions[event.target.closest("[data-action]")?.dataset.action]?.();
    });
    // iPhones have no full screen for elements.
    $("[data-action=fullscreen]").hidden = !document.fullscreenEnabled;
    pageNumber.addEventListener("change", () => {
      const page = Math.min(Math.max(parseInt(pageNumber.value, 10) || 1, 1), pdf.numPages);
      pdfViewer.currentPageNumber = page;
      pageNumber.value = String(page);
    });
    scaleSelect.addEventListener("change", () => {
      pdfViewer.currentScaleValue = scaleSelect.value;
    });

    eventBus.on("pagesinit", () => {
      pdfViewer.currentScaleValue = "auto";
      pageNumber.max = String(pdf.numPages);
      $("[data-pages-count]").textContent = `of ${pdf.numPages}`;
    });
    eventBus.on("pagechanging", (event) => {
      pageNumber.value = String(event.pageNumber);
    });
    // Other scales than those in the menu show in a hidden option.
    eventBus.on("scalechanging", ({ presetValue, scale }) => {
      const match = [...scaleSelect.options].find(
        ({ hidden, value }) => !hidden && (value === presetValue || Number(value) === scale),
      );
      customScale.hidden = Boolean(match);
      if (!match) customScale.textContent = `${Math.round(scale * 100)}%`;
      scaleSelect.value = match ? match.value : "custom";
    });
    // Refit when the size changes, such as in full screen.
    new ResizeObserver(() => {
      const value = pdfViewer.currentScaleValue;
      if (pdfViewer.pagesCount && ["auto", "page-fit", "page-width"].includes(value)) {
        pdfViewer.currentScaleValue = value;
      }
    }).observe(container);

    pdfViewer.setDocument(pdf);
    linkService.setDocument(pdf, null);
  };

  openButton.addEventListener("click", async () => {
    openButton.disabled = true;
    status.textContent = "Loading the PDF…";
    try {
      show(await load());
      openButton.hidden = true;
      status.textContent = "";
      container.focus({ preventScroll: true });
    } catch (error) {
      console.error("Showing the PDF failed:", error);
      frame.hidden = true;
      openButton.disabled = false;
      status.textContent = "The PDF can't be shown here. Please use the link above to download it.";
    }
  });

  openButton.hidden = false;
  $("[data-note]").hidden = false;
})();
