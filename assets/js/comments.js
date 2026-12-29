// Shows the public replies to a Mastodon post as comments, see
// layouts/_partials/comments.html.
(() => {
  const section = document.getElementById("mastodon-comments");
  if (!section) return;
  const { host, id } = section.dataset;
  const button = section.querySelector("button");
  const status = section.querySelector("[data-status]");
  const list = section.querySelector("[data-list]");
  const template = section.querySelector("template");

  // Replies come from any server, so only these elements are kept, without
  // attributes other than the address of a link. Others are replaced by their
  // content, and DROP is removed altogether.
  const KEEP = new Set("P BR B STRONG I EM DEL U CODE PRE BLOCKQUOTE UL OL LI".split(" "));
  const DROP = new Set("SCRIPT STYLE TEMPLATE IFRAME OBJECT EMBED SVG MATH NOSCRIPT TEXTAREA TITLE".split(" "));

  const webUrl = (value) => {
    try {
      const url = new URL(value);
      return url.protocol === "https:" || url.protocol === "http:" ? url.href : null;
    } catch {
      return null;
    }
  };

  const copy = (from, to) => {
    for (const node of from.childNodes) {
      if (node.nodeType === Node.TEXT_NODE) {
        to.append(node.data);
        continue;
      }
      if (node.nodeType !== Node.ELEMENT_NODE) continue;
      const name = node.nodeName.toUpperCase();
      // Mastodon shortens links with these two classes.
      if (DROP.has(name) || node.classList.contains("invisible")) continue;
      let target = to;
      const href = name === "A" && webUrl(node.getAttribute("href"));
      if (href) {
        target = document.createElement("a");
        target.href = href;
        target.rel = "nofollow noopener ugc";
      } else if (KEEP.has(name)) {
        target = document.createElement(name);
      }
      copy(node, target);
      if (node.classList.contains("ellipsis")) target.append("…");
      if (target !== to) to.append(target);
    }
  };

  // DOMParser doesn't run scripts or load images.
  const sanitize = (html) => {
    const fragment = document.createDocumentFragment();
    copy(new DOMParser().parseFromString(html, "text/html").body, fragment);
    return fragment;
  };

  const setLink = (element, value) => {
    const url = webUrl(value);
    if (url) element.href = url;
  };

  const render = (reply) => {
    const item = template.content.cloneNode(true).firstElementChild;
    const find = (name) => item.querySelector(`[data-${name}]`);
    const { account } = reply;

    const avatar = webUrl(account.avatar_static);
    if (avatar) find("avatar").src = avatar;
    else find("avatar").remove();
    find("author").textContent = account.display_name || account.username;
    setLink(find("author"), account.url);
    find("acct").textContent = `@${account.acct.includes("@") ? account.acct : `${account.acct}@${host}`}`;
    setLink(find("date"), reply.url || reply.uri);
    const time = item.querySelector("time");
    time.dateTime = reply.created_at;
    time.textContent = new Date(reply.created_at).toLocaleDateString("en-US", { dateStyle: "long" });

    const content = sanitize(reply.content);
    if (reply.spoiler_text) {
      const details = document.createElement("details");
      const summary = document.createElement("summary");
      summary.textContent = `Content warning: ${reply.spoiler_text}`;
      details.append(summary, content);
      find("content").append(details);
    } else {
      find("content").append(content);
    }

    const count = reply.media_attachments.length;
    if (count) {
      const media = find("media");
      setLink(media, reply.url || reply.uri);
      media.textContent = `View ${count} ${count === 1 ? "attachment" : "attachments"} on Mastodon`;
      media.hidden = false;
    }
    return item;
  };

  const load = async () => {
    button.disabled = true;
    status.textContent = "Loading comments…";
    try {
      const response = await fetch(`https://${host}/api/v1/statuses/${id}/context`, {
        credentials: "omit",
        referrerPolicy: "no-referrer",
        signal: AbortSignal.timeout(15000),
      });
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const replies = (await response.json()).descendants.filter(
        ({ visibility }) => visibility === "public" || visibility === "unlisted",
      );
      // Replies are listed below the one they answer, or at the top level if
      // that isn't shown. A parent always comes before its replies.
      const items = new Map();
      const comments = document.createDocumentFragment();
      for (const reply of replies) {
        const item = render(reply);
        const parent = items.get(reply.in_reply_to_id);
        (parent ? parent.querySelector("[data-replies]") : comments).append(item);
        items.set(reply.id, item);
      }
      list.replaceChildren(comments);
      const count = replies.length;
      status.textContent = count ? `${count} ${count === 1 ? "comment" : "comments"}` : "No comments yet.";
      button.hidden = true;
    } catch (error) {
      console.error("Loading comments:", error);
      status.textContent = "The comments couldn't be loaded. Please try again later, or read them on Mastodon.";
      button.disabled = false;
    }
  };

  button.addEventListener("click", load);
  button.hidden = false;
})();
