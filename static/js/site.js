// Small things every page needs: copy buttons, the install tabs, the theme
// switcher of the home page, the phone menu, the language choice and the docs
// table of contents. No framework, nothing loaded from elsewhere.

const lang = document.documentElement.lang === "fr" ? "fr" : "en";

function remember(key, value) {
  try {
    localStorage.setItem(key, value);
  } catch {
    // Private window or blocked storage: the site works the same.
  }
}

function recall(key) {
  try {
    return localStorage.getItem(key);
  } catch {
    return null;
  }
}

// Copy buttons: the text to copy is the one of the <pre> next to them.
async function copyText(text) {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    const area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.opacity = "0";
    document.body.append(area);
    area.select();
    const ok = document.execCommand("copy");
    area.remove();
    return ok;
  }
}

document.addEventListener("click", async (event) => {
  const button = event.target.closest(".copy");
  if (!button) return;
  const source = button.dataset.copy ?? button.parentElement.querySelector("pre, code")?.innerText ?? "";
  if (await copyText(source.trim())) {
    button.classList.add("copied");
    button.setAttribute("aria-label", lang === "fr" ? "Copié" : "Copied");
    setTimeout(() => {
      button.classList.remove("copied");
      button.setAttribute("aria-label", lang === "fr" ? "Copier" : "Copy");
    }, 1600);
  }
});

// Install tabs: open the one of this computer.
for (const install of document.querySelectorAll(".install")) {
  const tabs = [...install.querySelectorAll("[role=tab]")];
  const show = (tab) => {
    for (const other of tabs) {
      const on = other === tab;
      other.setAttribute("aria-selected", String(on));
      other.tabIndex = on ? 0 : -1;
      document.getElementById(other.getAttribute("aria-controls")).hidden = !on;
    }
  };
  for (const tab of tabs) {
    tab.addEventListener("click", () => show(tab));
    tab.addEventListener("keydown", (event) => {
      const step = { ArrowRight: 1, ArrowLeft: -1 }[event.key];
      if (!step) return;
      const next = tabs[(tabs.indexOf(tab) + step + tabs.length) % tabs.length];
      next.focus();
      show(next);
    });
  }
  const platform = (navigator.userAgentData?.platform || navigator.platform || navigator.userAgent).toLowerCase();
  const unix = /mac|linux|x11|cros/.test(platform) && !/android|iphone|ipad/.test(navigator.userAgent.toLowerCase());
  const wanted = tabs.find((tab) => tab.dataset.os === (unix ? "unix" : "windows"));
  if (wanted) show(wanted);
}

// The theme switcher: real previews from the gallery.
const switcher = document.querySelector(".switcher");
if (switcher) {
  const images = [...switcher.querySelectorAll(".screen img")];
  const swatches = [...switcher.querySelectorAll(".swatch")];
  const name = switcher.querySelector(".theme-name");
  let current = 0;
  let timer = null;
  const pick = (index) => {
    current = index;
    images.forEach((img, i) => img.classList.toggle("on", i === index));
    swatches.forEach((s, i) => s.setAttribute("aria-pressed", String(i === index)));
    name.textContent = swatches[index].dataset.name;
    const next = images[(index + 1) % images.length];
    if (next.loading === "lazy") next.loading = "eager";
  };
  swatches.forEach((swatch, i) =>
    swatch.addEventListener("click", () => {
      clearInterval(timer);
      timer = null;
      pick(i);
    }),
  );
  // It changes on its own until someone picks a theme, unless motion is reduced.
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
    timer = setInterval(() => {
      if (!document.hidden) pick((current + 1) % images.length);
    }, 4200);
  }
}

// Phone menu.
const header = document.querySelector(".top");
const menu = document.querySelector(".menu-button");
if (header && menu) {
  menu.addEventListener("click", () => {
    const open = header.classList.toggle("open");
    menu.setAttribute("aria-expanded", String(open));
  });
}

// Language: remember a choice made with the link; on the first visit to the
// English home page, a French browser goes to the French one.
for (const link of document.querySelectorAll("[data-lang-switch]")) {
  link.addEventListener("click", () => remember("spacetify-lang", link.dataset.langSwitch));
}
if (document.body.dataset.page === "home" && lang === "en" && !recall("spacetify-lang")) {
  const browser = (navigator.languages?.[0] || navigator.language || "").toLowerCase();
  if (browser.startsWith("fr")) {
    remember("spacetify-lang", "fr");
    location.replace(document.querySelector("[data-lang-switch=fr]").href);
  }
}

// Docs on a phone: the page list becomes a menu.
const picker = document.querySelector(".docs-picker select");
if (picker) picker.addEventListener("change", () => (location.href = picker.value));

// Docs: copy buttons on every code block, and the table of contents follows the reading.
for (const pre of document.querySelectorAll(".prose pre")) {
  const button = document.createElement("button");
  button.className = "copy";
  button.type = "button";
  button.setAttribute("aria-label", lang === "fr" ? "Copier" : "Copy");
  button.innerHTML = document.getElementById("copy-icons").innerHTML;
  // Shell lines lose their trailing "# comment", so they paste as they run.
  const code = pre.querySelector("code");
  const shell = /language-(sh|bash|shell|powershell|ps1)/.test(code?.className ?? "");
  const text = code ? code.innerText : pre.innerText;
  button.dataset.copy = shell ? text.replace(/[ \t]+#[^\n]*$/gm, "") : text;
  // The button sits in a wrapper, so it stays put while a long line scrolls.
  const wrapper = document.createElement("div");
  wrapper.className = "code";
  pre.replaceWith(wrapper);
  wrapper.append(pre, button);
}

const tocLinks = [...document.querySelectorAll(".toc a")];
if (tocLinks.length) {
  const targets = tocLinks.map((a) => document.getElementById(decodeURIComponent(a.hash.slice(1)))).filter(Boolean);
  const update = () => {
    let here = targets[0];
    for (const t of targets) if (t.getBoundingClientRect().top < 120) here = t;
    tocLinks.forEach((a) => a.classList.toggle("here", a.hash.slice(1) === here?.id));
  };
  addEventListener("scroll", update, { passive: true });
  update();
}
