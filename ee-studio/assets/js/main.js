/* EE Studio v3, interactions. Everything works without JS as plain content;
   this adds carousels, tabs, toggles, teasers, lightbox and smooth scroll. */
(() => {
  "use strict";
  const doc = document.documentElement, body = document.body;
  doc.classList.add("js");
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const params = new URLSearchParams(location.search);
  const EN = doc.lang === "en";
  const BASE = doc.dataset.base || "";
  const T = (no, en) => (EN ? en : no);
  const P = window.EE_PROJECTS || [];
  const L = (p, k) => (EN && p[k + "_en"]) || p[k];
  const U = (src) => BASE + src;
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const bySlug = (s) => P.find((p) => p.slug === s);
  const worldName = (w) => (w === "design" ? "Design" : T("Foto", "Photo"));
  const store = { get: (k) => { try { return localStorage.getItem(k); } catch (e) { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) { /* private mode */ } } };

  /* Reveal on scroll (defined first: renderers below call it) */
  const io = new IntersectionObserver((ents) => ents.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); } }), { rootMargin: "0px 0px -6% 0px" });
  function reveal(scope) { $$("[data-reveal]:not(.is-in)", scope || document).forEach((el) => io.observe(el)); }

  /* Smooth scroll */
  let lenis = null;
  if (!reduced && window.Lenis) { lenis = new Lenis({ lerp: 0.1 }); const raf = (t) => { lenis.raf(t); requestAnimationFrame(raf); }; requestAnimationFrame(raf); }
  const scrollToEl = (el) => { if (!el) return; lenis ? lenis.scrollTo(el, { offset: -80, duration: 1.1 }) : el.scrollIntoView({ behavior: reduced ? "auto" : "smooth" }); };
  document.addEventListener("click", (e) => {
    const a = e.target.closest('a[href^="#"]');
    if (!a || a.getAttribute("href").length < 2) return;
    const t = $(a.getAttribute("href")); if (!t) return;
    e.preventDefault(); scrollToEl(t);
  });

  /* Header: light text over dark heroes, solid after scrolling, hides on scroll down */
  const hdr = $("header.hdr");
  let lastY = 0;
  const onScroll = () => {
    const y = scrollY;
    const solid = y > 30;
    hdr.classList.toggle("is-solid", solid);
    hdr.classList.toggle("is-light", !solid && body.dataset.hdr === "light");
    if (y > lastY + 6 && y > 400 && !body.classList.contains("menu-open")) hdr.classList.add("is-hidden");
    else if (y < lastY - 6 || y < 400) hdr.classList.remove("is-hidden");
    lastY = y;
  };
  let seenY = -1; const tick = () => { if (scrollY !== seenY) { seenY = scrollY; onScroll(); } requestAnimationFrame(tick); }; tick();

  /* Mobile menu */
  const burger = $(".burger"), menu = $("#menu");
  const closeMenu = () => { body.classList.remove("menu-open"); burger.setAttribute("aria-expanded", "false"); burger.setAttribute("aria-label", T("Åpne meny", "Open menu")); menu.setAttribute("aria-hidden", "true"); lenis && lenis.start(); };
  burger.addEventListener("click", () => {
    if (body.classList.contains("menu-open")) return closeMenu();
    body.classList.add("menu-open"); burger.setAttribute("aria-expanded", "true"); burger.setAttribute("aria-label", T("Lukk meny", "Close menu")); menu.setAttribute("aria-hidden", "false"); lenis && lenis.stop();
  });
  $$("a", menu).forEach((a) => a.addEventListener("click", closeMenu));
  addEventListener("keydown", (e) => { if (e.key === "Escape") { closeMenu(); closeLb(); } });

  /* Back: real history when coming from this site, otherwise parent page */
  $$("[data-back]").forEach((a) => a.addEventListener("click", (e) => {
    let same = false; try { same = !!document.referrer && new URL(document.referrer).origin === location.origin; } catch (err) { same = false; }
    if (same && history.length > 1) { e.preventDefault(); history.back(); }
  }));
  /* Language switch keeps project / filters */
  $$("[data-lang]").forEach((a) => { if (location.search) a.href = a.getAttribute("href") + location.search; });

  /* Remember chosen path (About opens on it) */
  if (body.dataset.page === "tjenester") store.set("ee-path", body.dataset.theme === "foto" ? "foto" : "design");

  /* ---------- Hero: hover Design / Foto to preview work ---------- */
  const hero = $("[data-hero]");
  if (hero) {
    const imgs = $$(".hero__bg img", hero), hint = $("[data-hero-hint]", hero), base = hint ? hint.textContent : "";
    let set = "all", i = 0, timer = 0;
    const pool = () => imgs.filter((im) => set === "all" || im.dataset.set === set);
    const show = (k) => { const list = pool(); i = (k + list.length) % list.length; imgs.forEach((im) => im.classList.toggle("is-on", im === list[i])); };
    const play = () => { clearInterval(timer); if (!reduced) timer = setInterval(() => show(i + 1), set === "all" ? 4200 : 1600); };
    $$("[data-hero-set]", hero).forEach((a) => {
      const on = () => { hero.classList.add("is-peek"); set = a.dataset.heroSet; show(0); play(); if (hint) hint.textContent = set === "design" ? T("Visuell identitet, trykk og utstilling", "Visual identity, print and exhibitions") : T("Bedrift, event, portrett og bryllup", "Business, events, portraits and weddings"); };
      a.addEventListener("mouseenter", on); a.addEventListener("focus", on);
      a.addEventListener("mouseleave", () => { hero.classList.remove("is-peek"); set = "all"; play(); if (hint) hint.textContent = base; });
      a.addEventListener("click", () => store.set("ee-path", a.dataset.heroSet));
    });
    play();
  }

  /* ---------- Rotating script word ---------- */
  $$("[data-swap]").forEach((w) => {
    const items = $$("span", w); let k = 0;
    const go = (n) => { items.forEach((s, j) => { s.classList.toggle("is-on", j === n); s.classList.toggle("is-up", j !== n && j === k); }); k = n; };
    items.forEach((s, j) => s.classList.toggle("is-on", j === 0));
    if (!reduced) setInterval(() => go((k + 1) % items.length), 2600);
  });

  /* ---------- Service list (list + text + image) ---------- */
  $$("[data-svc]").forEach((sv) => {
    const img = $("[data-svc-img]", sv), label = $("[data-svc-label]", sv);
    const select = (btn) => {
      const list = btn.closest("[role='tablist']");
      $$("[role='tab']", list).forEach((b) => b.setAttribute("aria-selected", String(b === btn)));
      $$(".svc__copy", sv).forEach((c) => { c.hidden = c.dataset.k !== btn.dataset.k; });
      const c = $(`.svc__copy[data-k='${btn.dataset.k}']`, sv);
      if (c && img && c.dataset.img) { img.style.opacity = 0; setTimeout(() => { img.src = U(c.dataset.img); img.style.opacity = 1; }, 180); }
    };
    const group = (g) => {
      $$("[data-svc-grp]", sv).forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.svcGrp === g)));
      $$(".svc__list", sv).forEach((l) => { l.hidden = l.dataset.grp !== g; });
      const l = $(`.svc__list[data-grp='${g}']`, sv); if (l) select($("[role='tab']", l));
      if (label) label.textContent = g === "design" ? "Design" : T("Foto", "Photo");
    };
    sv.addEventListener("click", (e) => { const b = e.target.closest("[role='tab']"); if (b) select(b); const g = e.target.closest("[data-svc-grp]"); if (g) group(g.dataset.svcGrp); });
    if (matchMedia("(hover: hover)").matches) sv.addEventListener("mouseover", (e) => { const b = e.target.closest("[role='tab']"); if (b && b.getAttribute("aria-selected") !== "true") select(b); });
    $$("[data-grp-link]").forEach((a) => a.addEventListener("click", () => group(a.dataset.grpLink)));
    const k = params.get("kunde"); if (k && $(`[data-svc-grp='${k}']`, sv)) group(k);
  });

  /* ---------- Project cards: carousels and grids with her dot tabs ---------- */
  const card = (p) => {
    const tags = `<span class="tag">${esc(L(p, "cat"))}</span><span class="tag ${p.world === "foto" ? "tag--fill" : ""}">${worldName(p.world)}</span>`;
    return `<a class="card" href="prosjekt.html?p=${p.slug}" data-cat="${esc(L(p, "cat"))}" data-world="${p.world}">
      <div class="card__img"><img src="${U(p.images[0].s)}" alt="${esc(L(p, "title"))}" loading="lazy" decoding="async"></div>
      <span class="card__title">${esc(L(p, "title"))}</span><div class="tags">${tags}</div></a>`;
  };
  $$("[data-car]").forEach((box) => {
    const track = $("[data-track]", box), tabs = $("[data-tabs]", box), dots = $("[data-dots]", box);
    const prev = $("[data-prev]", box), next = $("[data-next]", box), more = $("[data-more]", box), count = $("[data-count]", box);
    const grid = box.dataset.mode === "grid", limit = +box.dataset.limit || 0;
    let world = box.dataset.world || "", cat = params.get("kategori") || "";
    const step = +box.dataset.step || 0; let shown = step;
    let moreBtn = null;
    if (step) { moreBtn = document.createElement("button"); moreBtn.type = "button"; moreBtn.className = "pill more"; track.after(moreBtn); moreBtn.addEventListener("click", () => { shown += step; render(); }); }
    if (box.hasAttribute("data-all")) world = params.get("spor") || "";
    const render = () => {
      const pool = P.filter((p) => !world || p.world === world);
      const freq = {}; pool.forEach((p) => { const c = L(p, "cat"); freq[c] = (freq[c] || 0) + 1; });
      let cats = Object.keys(freq).sort((a, b) => freq[b] - freq[a]);
      const maxT = +box.dataset.maxtabs || 0; if (maxT) cats = cats.slice(0, maxT);
      if (cat && !cats.includes(cat)) cat = "";
      tabs.innerHTML = [`<button class="tab" type="button" data-c="" aria-pressed="${!cat}">${T("Alle", "All")}</button>`].concat(cats.map((c) => `<button class="tab" type="button" data-c="${esc(c)}" aria-pressed="${cat === c}">${esc(c)}</button>`)).join("");
      let list = pool.filter((p) => !cat || L(p, "cat") === cat);
      if (limit) list = list.slice(0, limit);
      const total = list.length;
      if (step) list = list.slice(0, shown);
      track.innerHTML = list.length ? list.map(card).join("") : `<p class="empty">${T("Ingen prosjekter her ennå.", "No projects here yet.")}</p>`;
      if (moreBtn) { moreBtn.hidden = !step || shown >= total; moreBtn.textContent = `${T("Vis flere", "Show more")} (${total - list.length})`; }
      if (count) count.textContent = list.length < total ? `${list.length} ${T("av", "of")} ${total} ${T("prosjekter", "projects")}` : `${total} ${T("prosjekter", "projects")}`;
      if (more) more.href = `arbeid.html?spor=${world}${cat ? "&kategori=" + encodeURIComponent(cat) : ""}`;
      if (!grid) { track.scrollLeft = 0; buildDots(); }
      reveal(track);
    };
    const pages = () => Math.max(1, Math.ceil((track.scrollWidth - 2) / track.clientWidth));
    const buildDots = () => {
      if (!dots) return;
      dots.innerHTML = Array.from({ length: pages() }, (_, j) => `<button type="button" aria-label="${T("Side", "Page")} ${j + 1}"></button>`).join("");
      $$("button", dots).forEach((b, j) => b.addEventListener("click", () => track.scrollTo({ left: j * track.clientWidth, behavior: "smooth" })));
      sync();
    };
    const sync = () => {
      if (grid) return;
      const n = Math.round(track.scrollLeft / track.clientWidth);
      if (dots) $$("button", dots).forEach((b, j) => b.classList.toggle("is-on", j === n));
      if (prev) prev.disabled = track.scrollLeft < 4;
      if (next) next.disabled = track.scrollLeft + track.clientWidth > track.scrollWidth - 4;
    };
    if (!grid) {
      track.addEventListener("scroll", () => requestAnimationFrame(sync), { passive: true });
      prev && prev.addEventListener("click", () => track.scrollBy({ left: -track.clientWidth, behavior: "smooth" }));
      next && next.addEventListener("click", () => track.scrollBy({ left: track.clientWidth, behavior: "smooth" }));
      addEventListener("resize", buildDots);
    }
    tabs.addEventListener("click", (e) => { const b = e.target.closest("[data-c]"); if (!b) return; cat = b.dataset.c; shown = step; render(); });
    const ws = $("[data-worldseg]");
    if (box.hasAttribute("data-all") && ws) {
      const setW = (w) => { world = w; cat = ""; shown = step; $$("[data-w]", ws).forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.w === w))); render();
        const url = new URL(location.href); if (w) url.searchParams.set("spor", w); else url.searchParams.delete("spor"); url.searchParams.delete("kategori"); history.replaceState(null, "", url); };
      $$("[data-w]", ws).forEach((b) => b.addEventListener("click", () => setW(b.dataset.w)));
      $$("[data-w]", ws).forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.w === world)));
    }
    render();
  });

  /* ---------- Testimonial slider ---------- */
  $$("[data-slider]").forEach((sl) => {
    const track = $("[data-track]", sl), dots = $("[data-dots]", sl), items = Array.from(track.children);
    dots.innerHTML = items.map((_, j) => `<button type="button" aria-label="${T("Omtale", "Review")} ${j + 1}"></button>`).join("");
    const go = (n) => track.scrollTo({ left: ((n + items.length) % items.length) * track.clientWidth, behavior: "smooth" });
    const cur = () => Math.round(track.scrollLeft / track.clientWidth);
    const sync = () => $$("button", dots).forEach((b, j) => b.classList.toggle("is-on", j === cur()));
    $$("button", dots).forEach((b, j) => b.addEventListener("click", () => go(j)));
    $("[data-prev]", sl).addEventListener("click", () => go(cur() - 1));
    $("[data-next]", sl).addEventListener("click", () => go(cur() + 1));
    track.addEventListener("scroll", () => requestAnimationFrame(sync), { passive: true });
    let t = 0; const auto = () => { clearInterval(t); if (!reduced) t = setInterval(() => go(cur() + 1), 6500); };
    sl.addEventListener("mouseenter", () => clearInterval(t)); sl.addEventListener("mouseleave", auto);
    sync(); auto();
  });

  /* ---------- Process steps: hover highlights ---------- */
  $$("[data-steps]").forEach((w) => { const s = $$(".step", w); s.forEach((x) => x.addEventListener("mouseenter", () => s.forEach((y) => y.classList.toggle("is-on", y === x)))); });

  /* ---------- Pricing toggles ---------- */
  $$("[data-pricing]").forEach((pr) => {
    let type = params.get("spor") || (body.dataset.theme === "foto" && body.dataset.page !== "tjenester" ? "foto" : (body.dataset.theme === "foto" ? "foto" : "design"));
    if (body.dataset.page === "priser" && !params.get("spor")) type = "foto";
    let kunde = params.get("kunde") === "privat" ? "privat" : "bedrift";
    const apply = () => {
      $$("[data-type]", pr).forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.type === type)));
      $$("[data-kunde]", pr).forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.kunde === kunde)));
      $$("[data-panel]", pr).forEach((p) => { p.hidden = p.dataset.panel !== `${type}-${kunde}`; });
      reveal(pr);
    };
    $$("[data-type]", pr).forEach((b) => b.addEventListener("click", () => { type = b.dataset.type; apply(); }));
    $$("[data-kunde]", pr).forEach((b) => b.addEventListener("click", () => { kunde = b.dataset.kunde; apply(); }));
    apply();
  });

  /* ---------- FAQ ---------- */
  $$("[data-faq]").forEach((f) => f.addEventListener("click", (e) => {
    const q = e.target.closest(".faq__q"); if (!q) return;
    const it = q.parentElement, open = !it.classList.contains("is-open");
    $$(".faq__item", f).forEach((x) => { x.classList.remove("is-open"); $(".faq__q", x).setAttribute("aria-expanded", "false"); });
    if (open) { it.classList.add("is-open"); q.setAttribute("aria-expanded", "true"); }
  }));

  /* ---------- About: photographer / designer ---------- */
  $$("[data-bio]").forEach((w) => {
    const btns = $$(".atabs [data-v]", w);
    const select = (v) => {
      btns.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.v === v)));
      $$("[data-bio-v]").forEach((el) => { el.hidden = el.dataset.bioV !== v; });
      const line = $("[data-bio-line]");
      if (line) line.textContent = v === "design" ? T("En god identitet handler om mer enn en logo. Den skal vise hvem du er, overalt.", "A good identity is about more than a logo. It should show who you are, everywhere.") : T("Et godt portrett handler om mer enn et fint smil. Det skal formidle personlighet, profesjonalitet og skape tillit.", "A good portrait is about more than a nice smile. It should show personality and professionalism and build trust.");
    };
    btns.forEach((b) => b.addEventListener("click", () => select(b.dataset.v)));
    select((params.get("spor") || store.get("ee-path")) === "design" ? "design" : "foto");
  });

  /* ---------- Project page + lightbox ---------- */
  let lbList = [], lbI = 0;
  const lb = $("[data-lb]");
  const openLb = (i) => { lbI = i; $("img", lb).src = lbList[i]; $("[data-lb-count]", lb).textContent = `${i + 1} / ${lbList.length}`; lb.classList.add("is-on"); lb.setAttribute("aria-hidden", "false"); lenis && lenis.stop(); $("[data-lb-close]", lb).focus(); };
  function closeLb() { if (!lb || !lb.classList.contains("is-on")) return; lb.classList.remove("is-on"); lb.setAttribute("aria-hidden", "true"); lenis && lenis.start(); }
  if (lb) {
    $("[data-lb-close]", lb).addEventListener("click", closeLb);
    $("[data-lb-prev]", lb).addEventListener("click", () => openLb((lbI - 1 + lbList.length) % lbList.length));
    $("[data-lb-next]", lb).addEventListener("click", () => openLb((lbI + 1) % lbList.length));
    lb.addEventListener("click", (e) => { if (e.target === lb) closeLb(); });
    addEventListener("keydown", (e) => { if (!lb.classList.contains("is-on")) return; if (e.key === "ArrowRight") openLb((lbI + 1) % lbList.length); if (e.key === "ArrowLeft") openLb((lbI - 1 + lbList.length) % lbList.length); });
  }
  const pj = $("[data-proj]");
  if (pj) {
    const p = bySlug(params.get("p")) || P[0];
    const same = P.filter((q) => q.world === p.world), nx = same[(same.indexOf(p) + 1) % same.length];
    document.title = `${L(p, "title")} | EE Studio`;
    body.dataset.theme = p.world === "foto" ? "foto" : "design";
    const set = (k, v) => $$(`[data-p='${k}']`).forEach((el) => { el.innerHTML = v; });
    set("title", esc(L(p, "title"))); set("desc", esc(L(p, "desc"))); set("client", esc(L(p, "client"))); set("year", esc(p.year));
    set("cat", esc(L(p, "cat"))); set("world", worldName(p.world));
    set("tags", `<span class="tag">${esc(L(p, "cat"))}</span><span class="tag ${p.world === "foto" ? "tag--fill" : ""}">${worldName(p.world)}</span>`);
    lbList = p.images.map((im) => U(im.src));
    $("[data-gal]").innerHTML = p.images.map((im, i) => `<button type="button" data-i="${i}" aria-label="${T("Åpne bilde", "Open image")} ${i + 1}"><img src="${U(im.src)}" alt="${esc(L(p, "title"))}, ${T("bilde", "image")} ${i + 1}" ${i ? 'loading="lazy"' : ""} decoding="async"></button>`).join("");
    $("[data-gal]").addEventListener("click", (e) => { const b = e.target.closest("[data-i]"); if (b) openLb(+b.dataset.i); });
    $("[data-p-cta]").href = `kontakt.html?tema=${p.world}`;
    $("[data-p-next]").href = `prosjekt.html?p=${nx.slug}`; $("[data-p-next-title]").textContent = L(nx, "title");
  }

  /* ---------- Contact form (prototype: no backend yet) ---------- */
  $$("form[data-form]").forEach((f) => {
    const t = params.get("tema"); if (t) { const r = $(`input[name='tema'][value='${t}']`, f); if (r) r.checked = true; }
    f.addEventListener("submit", (e) => {
      e.preventDefault();
      if (!f.checkValidity()) { f.reportValidity(); return; }
      const nm = (f.elements.navn.value || "").trim().split(" ")[0];
      $$("[data-thanks]", f).forEach((el) => { el.textContent = nm ? `, ${nm}` : ""; });
      f.classList.add("is-sent"); $(".form__ok", f).focus();
    });
  });

  /* ---------- Reveal ---------- */
  reveal();
  $$("[data-year]").forEach((el) => { el.textContent = new Date().getFullYear(); });
})();
