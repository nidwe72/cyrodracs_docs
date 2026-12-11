// Formatted tooltips for typed names (docs/_ext/notation.py) and diagram markers.
// Sources: a hidden child <span class="cy-tip"> with HTML, or (in SVG) the
// attributes data-tip-head, data-tip-rows (JSON [[key, value], …]) and data-tip-note.
// The box lives in <body>, so tables with overflow do not clip it.
(function () {
  let box;
  function esc(t) { const d = document.createElement("span"); d.textContent = t; return d.innerHTML; }
  // Same styling as _value() in docs/_ext/notation.py.
  function fmtValue(v, kind) {
    if (kind === "cfg") {
      const [code, type] = v.split(" : ");
      return '<code class="cy-v-cfg">' + esc(code) + "</code>" +
        (type ? '<span class="cy-type-sep"> : </span><code class="cy-v-framework">' + esc(type) + "</code>" : "");
    }
    if (kind === "filter") {  // 'producer.name EQUALS Nikon': attribute, fixed operator, free value
      return v.replace(/(\S+) ([A-Z_]+) (.*?)(?= (?:AND|OR) |$)/g, "\u0000$1\u0001$2\u0001$3\u0000").split("\u0000")
        .filter((p) => p.trim()).map((p) => {
          const [a, op, val] = p.split("\u0001");
          if (op === undefined) return fmtValue(p.trim(), "code");
          return fmtValue(a, "attr") + " " + fmtValue(op, "code") + " " + fmtValue(val, "val");
        }).join(" ");
    }
    if (kind === "parts") return v.map(([k, t]) => fmtValue(t, k)).join("");
    if (kind === "field") return '<code class="cy-v-field">' + esc(v) + "</code>";
    if (kind === "attr") return '<code class="cy-v-attr">' + esc(v) + "</code>";
    if (kind === "val") return "<code class=\"cy-v-val\">'" + esc(v) + "'</code>";
    if (kind === "ui") return '<code class="cy-v-ui">' + esc(v) + "</code>";
    if (["framework", "application", "code"].includes(kind)) return '<code class="cy-v-' + kind + '">' + esc(v) + "</code>";
    return '<span class="cy-v-' + (kind || "text") + '">' + esc(v) + "</span>";
  }
  // A diagram marker (<a href="#marker-N">) shows the table row it points to: one source,
  // and the row's names are checked by the build. Columns: #, on the screen, comes from, example.
  function rowTip(el) {
    const target = document.getElementById(el.getAttribute("href").slice(1));
    const row = target && target.closest("tr");
    if (!row) return null;
    const cells = [...row.cells].map((c) => {
      const copy = c.cloneNode(true);
      copy.querySelectorAll(".cy-tip").forEach((t) => t.remove());  // nested tooltips
      copy.querySelectorAll("p").forEach((p) => p.replaceWith(...p.childNodes));  // inline only
      return copy.innerHTML.trim();
    });
    const [num, screen, source, example] = cells;
    return '<span class="cy-tip-head cy-marker">' + num.replace(/<[^>]+>/g, "") + " · " + screen + "</span>" +
      '<span class="cy-tip-body">' + example + "</span>" +
      '<span class="cy-tip-note">Comes from: ' + source + "</span>";
  }
  function html(el) {
    if (el.matches && el.matches("a.cy-marker-link")) return rowTip(el);
    const child = el.querySelector(":scope > .cy-tip");
    if (child) return child.innerHTML;
    const head = el.getAttribute("data-tip-head");
    if (!head) return null;
    let out = '<span class="cy-tip-head ' + (el.getAttribute("data-tip-kind") || "") + '">' + esc(head) + "</span>";
    for (const [k, v, kind] of JSON.parse(el.getAttribute("data-tip-rows") || "[]")) {
      out += '<span class="cy-tip-row"><span class="cy-tip-key">' + esc(k) + '</span><span class="cy-tip-val">' + fmtValue(v, kind) + "</span></span>";
    }
    const note = el.getAttribute("data-tip-note");
    if (note) out += '<span class="cy-tip-note">' + esc(note) + "</span>";
    return out;
  }
  function show(el) {
    const content = html(el);
    if (!content) return;
    box = box || Object.assign(document.createElement("div"), { className: "cy-tipbox" });
    box.innerHTML = content;
    document.body.appendChild(box);
    const r = el.getBoundingClientRect(), b = box.getBoundingClientRect();
    let left = Math.min(Math.max(8, r.left), window.innerWidth - b.width - 8);
    let top = r.bottom + 6;
    if (top + b.height > window.innerHeight - 8) top = r.top - b.height - 6;
    box.style.left = left + window.scrollX + "px";
    box.style.top = top + window.scrollY + "px";
  }
  function hide() { if (box && box.parentNode) box.parentNode.removeChild(box); }
  document.addEventListener("mouseover", (e) => {
    const el = e.target.closest && e.target.closest(".cy-has-tip, [data-tip-head], a.cy-marker-link");
    if (el) show(el); else hide();
  });
  document.addEventListener("scroll", hide, true);
})();
