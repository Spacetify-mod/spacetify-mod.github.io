// The gallery, read live from the list the app itself uses:
// spacetify-mod/gallery, gallery/index.json. Pictures come from the jsDelivr
// mirror of the same repository.

const lang = document.documentElement.lang === "fr" ? "fr" : "en";
const RAW = "https://raw.githubusercontent.com/spacetify-mod/gallery/main/";
const CDN = "https://cdn.jsdelivr.net/gh/spacetify-mod/gallery@main/";

const t = {
  en: {
    theme: "Theme",
    extension: "Extension",
    files: (n) => `${n} ${n === 1 ? "file" : "files"}`,
    checked: "Every file is checked against this SHA-256 before it is installed",
    by: "by",
    updated: "updated",
    none: "No mod matches this search",
    failed: "The gallery could not be loaded. It is also at github.com/spacetify-mod/gallery",
    how: (name) =>
      `In Spotify, with spacetify's mods applied, click the spacetify logo next to the back and forward arrows. The gallery opens: find <strong>${name}</strong> and click <strong>Install</strong>.`,
    fileList: "Files and their SHA-256",
    close: "Close",
  },
  fr: {
    theme: "Thème",
    extension: "Extension",
    files: (n) => `${n} fichier${n > 1 ? "s" : ""}`,
    checked: "Chaque fichier est vérifié avec cette empreinte SHA-256 avant d'être installé",
    by: "par",
    updated: "mis à jour le",
    none: "Aucun mod ne correspond à cette recherche",
    failed: "La galerie n'a pas pu être chargée. Elle est aussi sur github.com/spacetify-mod/gallery",
    how: (name) =>
      `Dans Spotify, une fois les mods de spacetify appliqués, clique sur le logo de spacetify à côté des flèches précédent et suivant. La galerie s'ouvre : cherche <strong>${name}</strong> et clique sur <strong>Installer</strong>.`,
    fileList: "Fichiers et leur empreinte SHA-256",
    close: "Fermer",
  },
}[lang];

const icon = (name) => document.getElementById(`icon-${name}`)?.innerHTML ?? "";

const escape = (s) =>
  String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

async function loadIndex() {
  for (const base of [RAW, CDN]) {
    try {
      const res = await fetch(`${base}gallery/index.json`, { cache: "no-cache" });
      if (res.ok) return (await res.json()).mods ?? [];
    } catch {
      // Try the mirror.
    }
  }
  throw new Error("unreachable");
}

const describe = (mod) => (lang === "fr" && mod.description_fr) || mod.description || "";
const picture = (mod) => (mod.showcase?.images?.[0] ? `${CDN}${mod.path}/${mod.showcase.images[0].path}` : null);

function miniature(p) {
  // A theme without pictures: drawn from its five colours.
  return `<div class="mini" style="background:${escape(p.frame)}">
    <div class="side" style="background:${escape(p.background)}"></div>
    <div class="main" style="background:${escape(p.background)}"><i style="background:${escape(p.highlight)}"></i><i style="background:${escape(p.highlight)}"></i><i style="background:${escape(p.accent)}"></i></div>
    <div class="bar" style="background:${escape(p.highlight)}"></div>
  </div>`;
}

function card(mod) {
  const img = picture(mod);
  const visual = img
    ? `<img src="${escape(img)}" alt="" loading="lazy" decoding="async" width="640" height="360">`
    : mod.preview
      ? miniature(mod.preview)
      : `<div class="card-empty">${(mod.files ?? []).map((f) => `<span>${escape(f.path)}</span>`).join("")}</div>`;
  const hash = mod.files?.[0]?.sha256?.slice(0, 8) ?? "";
  return `<button class="card" type="button" data-id="${escape(mod.id)}">
    <div class="card-image">${visual}</div>
    <div class="card-body">
      <div class="card-title"><span>${escape(mod.name)}</span><span class="kind">${mod.kind === "theme" ? t.theme : t.extension}</span></div>
      <p class="card-desc">${escape(describe(mod))}</p>
      <span class="hash" title="${escape(t.checked)}"><svg class="icon" viewBox="0 0 24 24">${icon("shield")}</svg>${t.files(mod.files?.length ?? 0)} · ${escape(hash)}</span>
    </div>
  </button>`;
}

// Just enough Markdown for the mods' descriptions.
function markdown(text) {
  const inline = (s) =>
    escape(s)
      .replace(/`([^`]+)`/g, "<code>$1</code>")
      .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
      .replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g, '<a href="$2" rel="noopener" target="_blank">$1</a>');
  const out = [];
  for (const block of text.replace(/\r/g, "").split(/\n{2,}/)) {
    const lines = block.split("\n");
    if (lines.every((l) => /^\s*[-*] /.test(l))) {
      out.push(`<ul>${lines.map((l) => `<li>${inline(l.replace(/^\s*[-*] /, ""))}</li>`).join("")}</ul>`);
    } else if (/^#{1,6} /.test(block)) {
      const level = Math.min(block.match(/^#+/)[0].length + 1, 3);
      out.push(`<h${level}>${inline(block.replace(/^#+ /, ""))}</h${level}>`);
    } else {
      out.push(`<p>${inline(block.replace(/\n/g, " "))}</p>`);
    }
  }
  return out.join("");
}

async function openMod(mod, dialog) {
  const images = (mod.showcase?.images ?? []).map((i) => `${CDN}${mod.path}/${i.path}`);
  const date = mod.updated ? new Date(`${mod.updated}T12:00:00`).toLocaleDateString(lang, { day: "numeric", month: "long", year: "numeric" }) : "";
  dialog.innerHTML = `
    <div class="mod-head">
      <div>
        <h2>${escape(mod.name)}</h2>
        <p>${mod.kind === "theme" ? t.theme : t.extension} · ${t.by} ${escape(mod.author)} · ${escape(mod.version)}${date ? ` · ${t.updated} ${escape(date)}` : ""}</p>
      </div>
      <button class="icon-link mod-close" type="button" aria-label="${t.close}"><svg class="icon" viewBox="0 0 24 24">${icon("x")}</svg></button>
    </div>
    ${images.length ? `<div class="mod-images">${images.map((src) => `<img src="${escape(src)}" alt="" width="1600" height="900">`).join("")}</div>` : mod.preview ? `<div class="mod-images"><div class="card-image" style="width:100%;border-radius:12px">${miniature(mod.preview)}</div></div>` : ""}
    <div class="mod-body">
      ${mod.showcase?.tags?.length ? `<div class="tags">${mod.showcase.tags.map((tag) => `<span class="tag">${escape(tag)}</span>`).join("")}</div>` : ""}
      <div class="about"><p>${escape(describe(mod))}</p></div>
      <div class="how">${t.how(escape(mod.name))}</div>
      <div class="files" aria-label="${t.fileList}">${(mod.files ?? []).map((f) => `<div><span>${escape(f.path)}</span><span>${escape(f.sha256)}</span></div>`).join("")}</div>
    </div>`;
  dialog.querySelector(".mod-close").addEventListener("click", () => dialog.close());
  dialog.showModal();

  const about = (lang === "fr" && mod.showcase?.about_fr) || mod.showcase?.about;
  if (about) {
    try {
      const res = await fetch(`${CDN}${mod.path}/${about.path}`);
      if (res.ok) {
        // The title is already above: skip the first heading.
        const text = (await res.text()).replace(/^# .*\n+/, "");
        dialog.querySelector(".about").innerHTML = markdown(text);
      }
    } catch {
      // The short description stays.
    }
  }
}

function setupDialog() {
  let dialog = document.querySelector("dialog.mod");
  if (!dialog) {
    dialog = document.createElement("dialog");
    dialog.className = "mod";
    document.body.append(dialog);
    dialog.addEventListener("click", (e) => {
      if (e.target === dialog) dialog.close();
    });
  }
  return dialog;
}

async function main() {
  const grid = document.querySelector("[data-gallery]");
  const preview = document.querySelector("[data-gallery-preview]");
  if (!grid && !preview) return;

  let mods;
  try {
    mods = await loadIndex();
  } catch {
    (grid ?? preview).innerHTML = `<p class="empty">${t.failed}</p>`;
    return;
  }

  for (const el of document.querySelectorAll("[data-count]")) {
    const kind = el.dataset.count;
    el.textContent = kind === "all" ? mods.length : mods.filter((m) => m.kind === kind).length;
  }

  const dialog = setupDialog();
  const byId = new Map(mods.map((m) => [m.id, m]));
  const onClick = (e) => {
    const target = e.target.closest(".card");
    if (target) openMod(byId.get(target.dataset.id), dialog);
  };

  if (preview) {
    const picks = preview.dataset.galleryPreview.split(",").map((id) => byId.get(id)).filter(Boolean);
    preview.innerHTML = picks.map(card).join("");
    preview.addEventListener("click", onClick);
  }

  if (grid) {
    const search = document.querySelector(".search input");
    const buttons = [...document.querySelectorAll("[data-kind]")];
    const params = new URLSearchParams(location.search);
    let kind = params.get("kind") ?? "all";
    if (search && params.get("q")) search.value = params.get("q");

    const render = () => {
      const q = (search?.value ?? "").trim().toLowerCase();
      const shown = mods
        .filter((m) => kind === "all" || m.kind === kind)
        .filter((m) => !q || [m.name, m.id, m.author, describe(m), ...(m.showcase?.tags ?? [])].join(" ").toLowerCase().includes(q))
        // Extensions first, then themes by name.
        .sort((a, b) => (a.kind === b.kind ? a.name.localeCompare(b.name) : a.kind === "extension" ? -1 : 1));
      grid.innerHTML = shown.length ? shown.map(card).join("") : `<p class="empty">${t.none}</p>`;
      buttons.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.kind === kind)));
    };
    buttons.forEach((b) =>
      b.addEventListener("click", () => {
        kind = b.dataset.kind;
        render();
      }),
    );
    search?.addEventListener("input", render);
    grid.addEventListener("click", onClick);
    render();

    const wanted = params.get("mod");
    if (wanted && byId.has(wanted)) openMod(byId.get(wanted), dialog);
  }
}

main();
