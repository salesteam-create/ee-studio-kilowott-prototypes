/* EE Studio v4, interactions. Pages read fine without JS; this adds motion,
   filters, galleries, the contact drawer and the project pages. */
(() => {
  "use strict";
  const doc = document.documentElement, body = document.body;
  doc.classList.add("js");
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
  const params = new URLSearchParams(location.search);
  const EN = doc.lang === "en";
  const BASE = doc.dataset.base || "";
  const T = (no, en) => (EN ? en : no);
  const P = window.EE_PROJECTS || [];
  const L = (p, k) => (EN && p[k + "_en"]) || p[k];
  const U = (src) => BASE + src;
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const pad = (n) => String(n).padStart(2, "0");
  const bySlug = (s) => P.find((p) => p.slug === s);
  const worldName = (w) => (w === "design" ? "Design" : T("Foto", "Photo"));
  const store = { get: (k) => { try { return localStorage.getItem(k); } catch (e) { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) { /* private mode */ } } };

  /* ---------- Reveal + pop-up text ---------- */
  const io = new IntersectionObserver((ents) => ents.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); } }), { rootMargin: "0px 0px -8% 0px" });
  const reveal = (scope) => $$("[data-reveal]:not(.is-in), [data-gs]:not(.is-in), .pop:not(.is-in)", scope || document).forEach((el) => io.observe(el));
  $$("[data-pop]").forEach((el) => {
    let i = 0;
    const walk = (node) => Array.from(node.childNodes).forEach((n) => {
      if (n.nodeType === 3) {
        const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach((t) => {
          if (!t) return;
          if (!t.trim()) { frag.appendChild(document.createTextNode(" ")); return; }
          const w = document.createElement("span"); w.className = "w";
          const s = document.createElement("span"); s.style.setProperty("--i", i++); s.textContent = t;
          w.appendChild(s); frag.appendChild(w);
        });
        n.replaceWith(frag);
      } else if (n.nodeType === 1 && n.tagName !== "BR") {
        const w = document.createElement("span"); w.className = "w";
        const s = document.createElement("span"); s.style.setProperty("--i", i++);
        n.replaceWith(w); s.appendChild(n); w.appendChild(s);
      }
    });
    walk(el);
  });

  /* ---------- Smooth scroll ---------- */
  let lenis = null;
  if (!reduced && window.Lenis) { lenis = new Lenis({ lerp: 0.1 }); const raf = (t) => { lenis.raf(t); requestAnimationFrame(raf); }; requestAnimationFrame(raf); }
  const scrollToEl = (el) => { if (!el) return; lenis ? lenis.scrollTo(el, { offset: -90, duration: 1.1 }) : el.scrollIntoView({ behavior: reduced ? "auto" : "smooth" }); };
  document.addEventListener("click", (e) => {
    const a = e.target.closest('a[href^="#"]'); if (!a || a.getAttribute("href").length < 2) return;
    const t = $(a.getAttribute("href")); if (!t) return; e.preventDefault(); scrollToEl(t);
  });

  /* ---------- Header ---------- */
  const hdr = $("header.hdr"); let lastY = 0;
  const onScroll = () => {
    const y = scrollY;
    hdr.classList.toggle("is-solid", y > 30);
    if (y > lastY + 6 && y > 500 && !body.classList.contains("menu-open")) hdr.classList.add("is-hidden");
    else if (y < lastY - 6 || y < 500) hdr.classList.remove("is-hidden");
    lastY = y;
  };
  let seenY = -1; const tick = () => { if (scrollY !== seenY) { seenY = scrollY; onScroll(); } requestAnimationFrame(tick); }; tick();

  /* ---------- Mobile menu ---------- */
  const burger = $(".burger"), menu = $("#menu");
  const closeMenu = () => { body.classList.remove("menu-open"); burger.setAttribute("aria-expanded", "false"); menu.setAttribute("aria-hidden", "true"); lenis && lenis.start(); };
  burger.addEventListener("click", () => {
    if (body.classList.contains("menu-open")) return closeMenu();
    body.classList.add("menu-open"); burger.setAttribute("aria-expanded", "true"); menu.setAttribute("aria-hidden", "false"); lenis && lenis.stop();
  });
  $$("a", menu).forEach((a) => a.addEventListener("click", closeMenu));

  /* ---------- Contact drawer ---------- */
  const drawer = $("[data-drawer]");
  const openDrawer = () => { closeMenu(); drawer.classList.add("is-open"); drawer.setAttribute("aria-hidden", "false"); lenis && lenis.stop(); setTimeout(() => $(".drawer__close", drawer).focus(), 50); };
  const closeDrawer = () => { if (!drawer.classList.contains("is-open")) return; drawer.classList.remove("is-open"); drawer.setAttribute("aria-hidden", "true"); lenis && lenis.start(); };
  $$("[data-drawer-open]").forEach((b) => b.addEventListener("click", openDrawer));
  $$("[data-drawer-close]", drawer).forEach((b) => b.addEventListener("click", closeDrawer));
  addEventListener("keydown", (e) => { if (e.key === "Escape") { closeMenu(); closeDrawer(); closeLb(); } });

  /* ---------- Back + language ---------- */
  $$("[data-back]").forEach((a) => a.addEventListener("click", (e) => {
    let same = false; try { same = !!document.referrer && new URL(document.referrer).origin === location.origin; } catch (err) { same = false; }
    if (same && history.length > 1) { e.preventDefault(); history.back(); }
  }));
  $$("[data-lang]").forEach((a) => { if (location.search) a.href = a.getAttribute("href") + location.search; });

  /* ---------- Remember the chosen path (design / foto) ---------- */
  if (body.dataset.page === "tjenester") store.set("ee-path", body.dataset.theme === "foto" ? "foto" : "design");
  const path = () => params.get("spor") || store.get("ee-path") || "";

  /* ---------- Hero: sliding images ---------- */
  const hero = $("[data-hero]");
  if (hero) {
    const slides = $$(".hero__slide", hero), cap = $("[data-hero-cap]", hero), bars = $("[data-hero-bars]", hero);
    const DUR = 5000; let set = "all", i = -1, timer = 0;
    const pool = () => slides.filter((s) => set === "all" || s.dataset.set === set);
    const show = (k) => {
      const list = pool(); i = (k + list.length) % list.length;
      const prev = slides.find((s) => s.classList.contains("is-on"));
      slides.forEach((s) => s.classList.remove("is-on", "is-prev"));
      if (prev && prev !== list[i]) prev.classList.add("is-prev");
      list[i].classList.add("is-on");
      if (cap) cap.textContent = list[i].dataset.name;
      bars.innerHTML = list.map((_, j) => `<i class="${j < i ? "is-done" : j === i ? "is-on" : ""}" style="--dur:${DUR}ms"></i>`).join("");
    };
    const play = () => { clearInterval(timer); if (!reduced) timer = setInterval(() => show(i + 1), DUR); };
    $$("[data-hero-set]", hero).forEach((a) => {
      const on = () => { if (set === a.dataset.heroSet) return; set = a.dataset.heroSet; show(0); play(); };
      a.addEventListener("mouseenter", on); a.addEventListener("focus", on);
      a.addEventListener("click", () => store.set("ee-path", a.dataset.heroSet));
    });
    $(".hero__btns", hero).addEventListener("mouseleave", () => { set = "all"; play(); });
    show(0); play();
    document.addEventListener("visibilitychange", () => (document.hidden ? clearInterval(timer) : play()));
  }

  /* ---------- Rotating word (fast) ---------- */
  $$("[data-swap]").forEach((w) => {
    const items = $$(":scope > span", w); let k = 0;
    items[0].classList.add("is-on");
    if (!reduced) setInterval(() => {
      const n = (k + 1) % items.length;
      items.forEach((s, j) => { s.classList.toggle("is-on", j === n); s.classList.toggle("is-up", j === k); });
      k = n;
    }, 4200);
  });

  /* ---------- What I do: hover / click a service ---------- */
  $$("[data-wid]").forEach((w) => {
    const media = $("[data-wid-media]", w);
    const fit = (img) => { const f = () => img.classList.toggle("is-tall", img.naturalHeight > img.naturalWidth); img.complete ? f() : img.addEventListener("load", f, { once: true }); };
    $$("img", media).forEach(fit);
    const setImg = (src) => {
      let img = $$("img", media).find((x) => x.getAttribute("src") === U(src) || x.dataset.src === src);
      if (!img) { img = document.createElement("img"); img.src = U(src); img.dataset.src = src; img.alt = ""; media.appendChild(img); fit(img); }
      $$("img", media).forEach((x) => x.classList.toggle("is-on", x === img));
    };
    // Progress line: fills under the open service, then moves on to the next. Hover pauses it.
    const auto = !reduced;
    const bar = (row) => {
      $$(".wid__prog", w).forEach((x) => x.parentNode.removeChild(x));
      if (!auto) return;
      const pr = document.createElement("span"); pr.className = "wid__prog"; pr.setAttribute("aria-hidden", "true");
      const i = document.createElement("i"); pr.appendChild(i); row.appendChild(pr);
      i.addEventListener("animationend", () => {
        const rows = $$(".wid__row", row.parentElement);
        select(rows[(rows.indexOf(row) + 1) % rows.length]);
      });
    };
    const select = (row) => {
      const list = row.parentElement;
      $$(".wid__row", list).forEach((r) => { r.classList.toggle("is-on", r === row); $(".wid__btn", r).setAttribute("aria-expanded", String(r === row)); });
      setImg(row.dataset.img);
      bar(row);
    };
    if (auto) {
      w.classList.add("wid--auto");
      $$(".wid__list", w).forEach((l) => {
        l.addEventListener("mouseenter", () => w.classList.add("is-paused"));
        l.addEventListener("mouseleave", () => w.classList.remove("is-paused"));
        l.addEventListener("focusin", () => w.classList.add("is-paused"));
        l.addEventListener("focusout", () => w.classList.remove("is-paused"));
      });
      new IntersectionObserver((es) => es.forEach((e) => w.classList.toggle("is-away", !e.isIntersecting)), { threshold: 0.25 }).observe(w);
      const first = $$(".wid__list", w).find((l) => !l.hidden) || w;
      const on = $(".wid__row.is-on", first) || $(".wid__row", first);
      if (on) bar(on);
    }
    $$(".wid__row", w).forEach((r) => {
      $(".wid__btn", r).addEventListener("click", () => select(r));
      if (fine) r.addEventListener("mouseenter", () => select(r));
    });
    $$("[data-wid-grp]", w).forEach((b) => b.addEventListener("click", () => {
      $$("[data-wid-grp]", w).forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
      $$(".wid__list", w).forEach((l) => { l.hidden = l.dataset.grp !== b.dataset.widGrp; });
      const l = $(`.wid__list[data-grp='${b.dataset.widGrp}']`, w); select($(".wid__row", l));
    }));
    const k = params.get("kunde"); const kb = k && $(`[data-wid-grp='${k}']`, w); if (kb) kb.click();
  });

  /* ---------- Sliding segmented control ---------- */
  const seg = (scope) => $$(".seg3", scope).forEach((g) => {
    const a = $("[aria-pressed='true']", g), pill = $(".seg3__pill", g);
    if (a && pill) { pill.style.width = a.offsetWidth + "px"; pill.style.transform = `translateX(${a.offsetLeft}px)`; }
  });
  addEventListener("resize", () => seg(document));
  document.fonts && document.fonts.ready.then(() => seg(document));

  /* ---------- Roud-style hover: images keep changing while hovered ---------- */
  const cyc = (scope) => $$("[data-cyc]", scope).forEach((t) => {
    const ims = $$("img", t); if (ims.length < 2) return;
    let k = 0, iv = 0;
    const step = () => { ims[k].classList.remove("is-on"); k = (k + 1) % ims.length; ims[k].classList.add("is-on"); };
    const card = t.closest(".rcard");
    card.addEventListener("mouseenter", () => { if (reduced) return; iv = setInterval(step, 1000); });
    card.addEventListener("mouseleave", () => { clearInterval(iv); ims[k].classList.remove("is-on"); k = 0; ims[0].classList.add("is-on"); });
  });

  /* ---------- Project cards ---------- */
  const realSiblings = (p) => P.filter((q) => q.client === p.client && q.slug !== p.slug && q.cat !== p.cat);
  const services = (p) => [p, ...realSiblings(p)].map((q) => L(q, "cat")).filter((v, i, a) => a.indexOf(v) === i);
  const NOT_CO = /^(Bryllup|Utstilling|Bacheloroppgave|Materialstudie|Parportrett|Universitetet i Bergen|Equinor, Inspirit365 m\.fl\.)$/;
  const cname = (p) => (p.kunde === "privat" || NOT_CO.test(p.client) ? L(p, "title") : L(p, "client"));
  /* Colour code: one colour per service, so visitors learn to read it */
  const SVC = ["Identitet og logo", "Emballasje", "Utstilling og stand", "Trykksaker", "Konsept og materialer", "Merkevarebygging"];
  const SVC_EN = ["Identity and logo", "Packaging", "Exhibitions and stands", "Print", "Concept and materials", "Branding"];
  const TONE = ["id", "pack", "exhib", "print", "concept", "id"];
  const toneOfCat = (c) => { let i = SVC.indexOf(c); if (i < 0) i = SVC_EN.indexOf(c); return i < 0 ? "" : TONE[i]; };
  /* Photo cards get their own earthy colour per photo type */
  const FTONE = { Situasjonsbilder: "f-work", Produktbilder: "f-prod", Eventfoto: "f-event", "Interiørbilder": "f-int", Portretter: "f-port", Bryllup: "f-wed",
    Workplace: "f-work", Product: "f-prod", Events: "f-event", Interiors: "f-int", Portraits: "f-port", Wedding: "f-wed" };
  const toneOf = (p, world, cat) => {
    if (world === "foto" || (!world && p.world === "foto")) {
      const ft = (p.tags && p.tags.foto) || [];
      return FTONE[cat] || FTONE[p.world === "foto" ? p.cat : ft[0]] || FTONE[ft[0]] || "f-work";
    }
    if (cat && toneOfCat(cat)) return toneOfCat(cat);
    const t = (p.tags && p.tags.design) || [];
    return (t.length && toneOfCat(t[0])) || (p.world === "foto" ? "foto" : "print");
  };
  const rcard = (p, n, sub, tone) => {
    const imgs = p.images.slice(0, 6).map((im, k) => `<img src="${U(im.s)}" alt="${k ? "" : esc(L(p, "title"))}" class="${k ? "" : "is-on"}" loading="lazy" decoding="async">`).join("");
    const svc = services(p).map((v) => `<span>[${esc(v.toLowerCase())}]</span>`).join(" ");
    return `<a class="rcard" href="prosjekt.html?p=${p.slug}" data-reveal style="--d:${(n % 3) * 90}ms">
      <div class="rcard__tile" data-tone="${tone || "print"}" data-cyc><div class="rcard__frame">${imgs}</div></div>
      <span class="rcard__name"><span class="roll" data-t="${esc(cname(p))}">${esc(cname(p))}</span></span>
      <span class="rcard__svc">${svc}</span>${sub ? `<span class="rcard__sub">${services(p).map(esc).join(" · ")}</span>` : ""}</a>`;
  };
  const card = (p) => {
    const second = p.images[1] ? `<img src="${U(p.images[1].s)}" alt="" loading="lazy" decoding="async">` : "";
    return `<a class="wcard" href="prosjekt.html?p=${p.slug}" data-world="${p.world}" data-kunde="${p.kunde}" data-reveal>
      <div class="wcard__img"><span class="wcard__badge">${worldName(p.world)}</span><img src="${U(p.images[0].s)}" alt="${esc(L(p, "title"))}" loading="lazy" decoding="async">${second}<span class="wcard__go"><span class="arw arw--up"></span></span></div>
      <span class="wcard__name"><span class="roll" data-t="${esc(cname(p))}">${esc(cname(p))}</span></span><span class="wcard__svc">${services(p).map(esc).join(" · ")}</span></a>`;
  };
  const inW = (p, w) => !w || p.world === w || !!(p.tags && p.tags[w]);
  const tagsIn = (p, w) => { const t = (EN ? p.tags_en : p.tags) || {}; return t[w || p.world] || [L(p, "cat")]; };
  $$("[data-wg]").forEach((box) => {
    const track = $("[data-track]", box), count = $("[data-count]", box);
    const limit = +box.dataset.limit || 0, step = +box.dataset.step || 0;
    let world = box.dataset.world || "", kunde = "", shown = step;
    const picks = {};
    (box.dataset.pick || "").split(";").filter(Boolean).forEach((x) => { const [w, s] = x.split(":"); picks[w] = s.split(","); });
    if (box.hasAttribute("data-all")) { world = params.get("spor") || ""; kunde = params.get("kunde") || ""; }
    if (box.hasAttribute("data-world-from-path")) world = path();
    let exclude = "";
    if (box.hasAttribute("data-related")) { const p = bySlug(params.get("p")) || P[0]; world = p.world; exclude = p.slug; }
    const all = $("[data-rel-all]", box); if (all && world) all.href = `arbeid.html?spor=${world}`;
    let moreBtn = null;
    if (step) { moreBtn = document.createElement("button"); moreBtn.type = "button"; moreBtn.className = "pill pill--lg more"; track.after(moreBtn); moreBtn.addEventListener("click", () => { if (moreBtn.dataset.mode === "less") { shown = step; render(); scrollToEl(box); } else { shown += step; render(); } }); }
    const catbar = $("[data-catbar]", box); let cat = "";
    function render() {
      let list = picks[world] ? picks[world].map(bySlug).filter(Boolean) : P.filter((p) => inW(p, world) && (!kunde || p.kunde === kunde) && p.slug !== exclude);
      if (catbar) {
        const G = (p) => tagsIn(p, world);
        const ORDER = ["Identitet og logo", "Identity and logo", "Emballasje", "Packaging", "Utstilling og stand", "Exhibitions and stands", "Trykksaker", "Print", "Konsept og materialer", "Concept and materials", "Merkevarebygging", "Branding"];
        const rank = (c) => { const i = ORDER.indexOf(c); return i < 0 ? 99 : i; };
        const cats = list.flatMap(G).filter((v, i, a) => a.indexOf(v) === i).sort((x, y) => rank(x) - rank(y));
        if (!cats.includes(cat)) cat = cats[0] || "";
        catbar.innerHTML = cats.map((c) => `<button type="button" class="catbar__b" data-tone="${world === "foto" ? "foto" : toneOfCat(c)}" aria-pressed="${c === cat}">${esc(c)}</button>`).join("");
        $$("button", catbar).forEach((b, i) => b.addEventListener("click", () => { cat = cats[i]; render(); }));
        list = list.filter((p) => G(p).includes(cat));
        if (all) all.href = `arbeid.html?spor=${world}`;
      }
      if (limit) list = list.slice(0, limit);
      const total = list.length;
      if (step) list = list.slice(0, shown);
      const roud = box.hasAttribute("data-roud"), mk = (q, n) => rcard(q, n, !roud, toneOf(q, world, catbar ? cat : ""));
      track.classList.add("wg--roud");
      track.innerHTML = list.length ? list.map((q, n) => mk(q, n)).join("") : `<p class="empty">${T("Ingen prosjekter her ennå.", "No projects here yet.")}</p>`;
      cyc(track);
      if (count) count.textContent = `${T("Viser", "Showing")} ${list.length} ${T("av", "of")} ${total} ${T("prosjekter", "projects")}`;
      if (moreBtn) {
        const all = shown >= total, less = all && total > step;
        moreBtn.hidden = total <= step;
        moreBtn.dataset.mode = less ? "less" : "more";
        moreBtn.innerHTML = less ? `${T("Vis færre", "Show fewer")} <span class="arw arw--up" aria-hidden="true"></span>` : `${T("Vis 3 til", "Show 3 more")} <span class="arw arw--down" aria-hidden="true"></span>`;
      }
      $$("[data-w]", box).forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.w === world)));
      $$("[data-k]", box).forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.k === kunde)));
      seg(box);
      reveal(track);
    }
    const sync = () => { if (!box.hasAttribute("data-all")) return; const url = new URL(location.href); world ? url.searchParams.set("spor", world) : url.searchParams.delete("spor"); kunde ? url.searchParams.set("kunde", kunde) : url.searchParams.delete("kunde"); history.replaceState(null, "", url); };
    $$("[data-w]", box).forEach((b) => b.addEventListener("click", () => { world = b.dataset.w; shown = step; render(); sync(); }));
    $$("[data-k]", box).forEach((b) => b.addEventListener("click", () => { kunde = b.dataset.k; shown = step; render(); sync(); }));
    render();
  });

  /* ---------- Process (Stodio-style): pinned stage, cards rise into place one by one ---------- */
  $$("[data-pstage]").forEach((st) => {
    const cards = $$(".pc", st);
    const wide = matchMedia("(min-width: 1001px)");
    const ease = (x) => 1 - Math.pow(1 - x, 3);
    const run = () => {
      if (!wide.matches || reduced) { cards.forEach((c) => { c.style.transform = ""; c.style.opacity = ""; }); return; }
      const r = st.getBoundingClientRect(), range = st.offsetHeight - innerHeight;
      const p = Math.min(1, Math.max(0, -r.top / Math.max(1, range)));
      cards.forEach((c, k) => {
        const start = k === 0 ? -1 : (k - 1) / (cards.length - 1) * 0.8;
        const t = ease(Math.min(1, Math.max(0, (p - start) / (0.8 / (cards.length - 1)))));
        c.style.transform = `translate3d(0, ${(1 - t) * 75}vh, 0)`;
        c.style.opacity = String(0.4 + 0.6 * t);
      });
    };
    /* Pin the content-height card centred in the space below the header */
    const pin = $(".pstage__pin", st);
    const place = () => { const hh = ($(".hdr") || {}).offsetHeight || 0; st.style.setProperty("--pt", Math.max(hh + 12, (innerHeight + hh) / 2 - pin.offsetHeight / 2) + "px"); };
    place();
    let seen = -1; const tick = () => { if (scrollY !== seen) { seen = scrollY; run(); } requestAnimationFrame(tick); }; tick();
    addEventListener("resize", () => { place(); run(); });
  });

  /* ---------- Image that opens up to full width as it scrolls into view ---------- */
  $$("[data-expand]").forEach((el) => {
    if (reduced) { el.style.setProperty("--p", "1"); return; }
    const run = () => {
      const r = el.getBoundingClientRect();
      const t = Math.min(1, Math.max(0, (innerHeight - r.top) / (innerHeight * 0.8)));
      el.style.setProperty("--p", (t * t * (3 - 2 * t)).toFixed(4));
    };
    let seen = -1; const tick = () => { if (scrollY !== seen) { seen = scrollY; run(); } requestAnimationFrame(tick); }; tick();
    addEventListener("resize", run);
  });

  /* ---------- Rotating framed images (service heroes) ---------- */
  $$("[data-cycle]").forEach((f) => {
    const ims = $$("img", f); let k = 0;
    if (!reduced && ims.length > 1) setInterval(() => { ims[k].classList.remove("is-on"); k = (k + 1) % ims.length; ims[k].classList.add("is-on"); }, 3200);
  });

  /* ---------- Image marquee in service heroes ---------- */
  $$("[data-imq]").forEach((m) => {
    const isP = (im) => im.h > im.w * 1.05;
    const pool = P.filter((p) => p.world === m.dataset.imq);
    const tallQ = pool.filter((p) => p.images.some(isP)), wideQ = pool.filter((p) => !p.images.some(isP));
    const list = [];
    for (let i = 0; i < 12 && (tallQ.length || wideQ.length); i++) {
      const want = i % 3 === 1 ? tallQ : wideQ, alt = want === tallQ ? wideQ : tallQ;
      list.push((want.length ? want : alt).shift());
    }
    /* Mixed rhythm: landscape, portrait, landscape, landscape, portrait ... Each slot prefers a real image of that shape from the project */
    const html = list.map((p, i) => {
      const tall = i % 3 === 1, fit = (im) => (tall ? isP(im) : im.w >= im.h);
      const im = p.images.find(fit) || p.images[0];
      return `<a class="${tall ? "imq__p" : "imq__l"}" href="prosjekt.html?p=${p.slug}" tabindex="-1"><img src="${U(im.s)}" alt="" loading="lazy"></a>`;
    }).join("");
    $(".imq__row", m).innerHTML = html + html;
  });

  /* ---------- Testimonials: fade, auto-advance, arrows, swipe/drag, keyboard ---------- */
  $$("[data-slider]").forEach((sl) => {
    const track = $("[data-track]", sl), dots = $("[data-dots]", sl), items = Array.from(track.children);
    /* Short quotes get a narrower measure; long ones keep the full width */
    items.forEach((q) => { const b = $("blockquote", q); if (b && b.textContent.trim().length < 160) q.classList.add("quote--short"); });
    const DUR = 7000;
    dots.innerHTML = items.map((_, j) => `<button type="button" aria-label="${T("Omtale", "Review")} ${j + 1}"><i></i></button>`).join("");
    let i = 0, t = 0, paused = false;
    const sync = () => {
      items.forEach((q, j) => { q.classList.toggle("is-on", j === i); q.setAttribute("aria-hidden", String(j !== i)); });
      $$("button", dots).forEach((b, j) => { b.classList.toggle("is-on", j === i); b.classList.toggle("is-done", j < i); b.style.setProperty("--dur", DUR + "ms"); });
      dots.classList.remove("run"); void dots.offsetWidth; if (!paused && !reduced) dots.classList.add("run");
    };
    const auto = () => { clearTimeout(t); if (!reduced && !paused) t = setTimeout(() => go(i + 1), DUR); };
    const go = (n) => { i = (n + items.length) % items.length; sync(); auto(); };
    $$("button", dots).forEach((b, j) => b.addEventListener("click", () => go(j)));
    $("[data-prev]", sl).addEventListener("click", () => go(i - 1));
    $("[data-next]", sl).addEventListener("click", () => go(i + 1));
    track.addEventListener("keydown", (e) => { if (e.key === "ArrowRight") go(i + 1); if (e.key === "ArrowLeft") go(i - 1); });
    let x0 = null;
    track.addEventListener("pointerdown", (e) => { x0 = e.clientX; });
    track.addEventListener("pointerup", (e) => { if (x0 === null) return; const dx = e.clientX - x0; x0 = null; if (Math.abs(dx) > 40) go(dx < 0 ? i + 1 : i - 1); });
    track.addEventListener("pointercancel", () => { x0 = null; });
    track.addEventListener("dragstart", (e) => e.preventDefault());
    const pause = (v) => { paused = v; if (v) { clearTimeout(t); dots.classList.remove("run"); } else { sync(); auto(); } };
    sl.addEventListener("mouseenter", () => pause(true)); sl.addEventListener("mouseleave", () => pause(false));
    sync(); auto();
  });

  /* ---------- Pricing toggles ---------- */
  $$("[data-pricing]").forEach((pr) => {
    let type = params.get("spor") === "design" ? "design" : (params.get("spor") === "foto" ? "foto" : (path() || "foto"));
    let kunde = params.get("kunde") === "privat" ? "privat" : "bedrift";
    let pcat = params.get("kategori") || "familie";
    const apply = () => {
      const key = type === "design" ? `design-${kunde}` : kunde === "privat" ? `foto-privat-${pcat}` : "foto-bedrift";
      const scope = `${type}-${kunde}`;
      $$("[data-type]", pr).forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.type === type)));
      $$("[data-kunde]", pr).forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.kunde === kunde)));
      $$("[data-pcat]", pr).forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.pcat === pcat)));
      $$("[data-panel]", pr).forEach((p) => { p.hidden = p.dataset.panel !== key; });
      $$("[data-only]", pr).forEach((el) => { el.hidden = !(el.dataset.only === scope || el.dataset.only === type); });
      reveal(pr); seg(pr);
    };
    $$("[data-type]", pr).forEach((b) => b.addEventListener("click", () => { type = b.dataset.type; apply(); }));
    $$("[data-kunde]", pr).forEach((b) => b.addEventListener("click", () => { kunde = b.dataset.kunde; apply(); }));
    $$("[data-pcat]", pr).forEach((b) => b.addEventListener("click", () => { pcat = b.dataset.pcat; apply(); }));
    apply();
  });

  /* ---------- FAQ ---------- */
  $$("[data-faq]").forEach((f) => f.addEventListener("click", (e) => {
    const q = e.target.closest(".faq__q"); if (!q) return;
    const it = q.parentElement, open = !it.classList.contains("is-open");
    $$(".faq__item", f).forEach((x) => { x.classList.remove("is-open"); $(".faq__q", x).setAttribute("aria-expanded", "false"); });
    if (open) { it.classList.add("is-open"); q.setAttribute("aria-expanded", "true"); }
  }));

  /* ---------- About: show the chosen path; tabs only if none chosen ---------- */
  $$("[data-bio]").forEach((w) => {
    const tabs = $("[data-bio-tabs]", w), btns = $$("[data-v]", tabs), line = $("[data-bio-line]");
    const select = (v) => {
      btns.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.v === v)));
      $$("[data-bio-v]").forEach((el) => { el.hidden = el.dataset.bioV !== v; });
      if (line) line.textContent = v === "design" ? T("En god identitet handler om mer enn en logo. Den skal vise hvem du er, overalt.", "A good identity is about more than a logo. It should show who you are, everywhere.") : T("Et godt portrett handler om mer enn et fint smil. Det skal formidle personlighet, profesjonalitet og skape tillit.", "A good portrait is about more than a nice smile. It should show personality and professionalism and build trust.");
    };
    btns.forEach((b) => b.addEventListener("click", () => select(b.dataset.v)));
    const p = path();
    if (p) select(p); else { tabs.hidden = false; select("foto"); }
  });

  /* ---------- Lightbox ---------- */
  let lbList = [], lbI = 0;
  const lb = $("[data-lb]");
  let lbKey = "";
  const lbThumbs = () => {
    const box = $("[data-lb-thumbs]", lb); if (!box) return;
    const key = lbList.join("|");
    if (key !== lbKey) {
      lbKey = key;
      box.innerHTML = lbList.length > 1 ? lbList.map((src, k) => `<button type="button" class="lb__thumb" data-k="${k}" aria-label="${k + 1} / ${lbList.length}"><img src="${src}" alt="" loading="lazy" decoding="async"></button>`).join("") : "";
    }
    box.hidden = lbList.length < 2;
    $$(".lb__thumb", box).forEach((b, k) => { const on = k === lbI; b.classList.toggle("is-on", on); b.setAttribute("aria-current", on ? "true" : "false"); if (on) { const l = b.offsetLeft - (box.clientWidth - b.offsetWidth) / 2; box.scrollTo({ left: l, behavior: lb.classList.contains("is-on") ? "smooth" : "auto" }); } });
  };
  const openLb = (i) => { lbI = i; $(".lb__img", lb).src = lbList[i]; $("[data-lb-count]", lb).textContent = `${i + 1} / ${lbList.length}`; lb.classList.add("is-on"); lb.setAttribute("aria-hidden", "false"); lbThumbs(); lenis && lenis.stop(); $("[data-lb-close]", lb).focus(); };
  function closeLb() { if (!lb || !lb.classList.contains("is-on")) return; lb.classList.remove("is-on"); lb.setAttribute("aria-hidden", "true"); lenis && lenis.start(); }
  if (lb) {
    $("[data-lb-close]", lb).addEventListener("click", closeLb);
    $("[data-lb-prev]", lb).addEventListener("click", () => openLb((lbI - 1 + lbList.length) % lbList.length));
    $("[data-lb-next]", lb).addEventListener("click", () => openLb((lbI + 1) % lbList.length));
    lb.addEventListener("click", (e) => { if (e.target === lb) closeLb(); });
    const tb = $("[data-lb-thumbs]", lb);
    tb && tb.addEventListener("click", (e) => { const b = e.target.closest(".lb__thumb"); if (b) openLb(+b.dataset.k); });
    addEventListener("keydown", (e) => { if (!lb.classList.contains("is-on")) return; if (e.key === "ArrowRight") openLb((lbI + 1) % lbList.length); if (e.key === "ArrowLeft") openLb((lbI - 1 + lbList.length) % lbList.length); });
  }

  /* ---------- Project page ---------- */
  const pj = $("[data-proj]");
  if (pj) {
    const p = bySlug(params.get("p")) || P[0];
    const sib = realSiblings(p);
    document.title = `${L(p, "title")} | EE Studio`;
    $$("[data-crumb-cur]").forEach((el) => { el.textContent = L(p, "title"); });
    body.dataset.theme = p.world === "foto" ? "foto" : "design";
    const set = (k, v) => $$(`[data-p='${k}']`, pj).forEach((el) => { el.innerHTML = v; });
    set("title", esc(L(p, "title"))); set("desc", esc(L(p, "desc"))); set("client", esc(L(p, "client")));
    set("world", worldName(p.world));
    /* Overview: project type falls back to the category; rows without data stay hidden */
    set("oppdrag", esc(L(p, "oppdrag") || services(p).join(", ")));
    $("[data-p-bruk-lbl]", pj).textContent = p.world === "foto" ? T("Bildebruk", "Image usage") : T("Brukes til", "Used for");
    ["bruk", "sted"].forEach((k) => { const v = L(p, k); $$(`[data-pm='${k}']`, pj).forEach((el) => { el.hidden = !v; }); if (v) set(k, esc(v)); });
    const url = p.url || "";
    $$("[data-pm='url']", pj).forEach((el) => { el.hidden = !url; });
    if (url) set("url", `<a class="pj__url" href="${esc(url)}" target="_blank" rel="noopener">${esc(url.replace(/^https?:\/\/(www\.)?/, "").replace(/\/$/, ""))} <span class="arw arw--up" aria-hidden="true"></span></a>`);
    const long = L(p, "long");
    if (long) { $("[data-p-long] > div", pj).innerHTML = long.split(/\n\n+/).map((x) => `<p>${esc(x)}</p>`).join(""); const mb = $("[data-p-more]", pj); mb.hidden = false; mb.addEventListener("click", () => { const box = $("[data-p-long]", pj); const o = box.classList.toggle("is-open"); $("span", mb).textContent = o ? T("Les mindre", "Read less") : T("Les mer", "Read more"); const ar = $(".arw", mb); ar.classList.toggle("arw--up", o); ar.classList.toggle("arw--down", !o); }); }
    const contact = `kontakt.html?tema=${p.world}`;
    $("[data-p-cta]", pj).href = contact; $$("[data-p-cta2]").forEach((a) => { a.href = contact; });

    /* One part per service: this project plus its sister projects for the same client */
    const parts = [p, ...sib].map((q, k) => ({ q, id: `del-${k + 1}`, cat: L(q, "cat"), tone: toneOf(q, q.world, ""), imgs: q.images.slice() }));
    const hero = parts[0].imgs.shift();
    const chip = (pt, tag) => `<${tag} class="pj__chip" data-tone="${pt.tone}" href="#${pt.id}">${esc(pt.cat)}</${tag}>`;
    /* Services row: every service tag of each part, coloured by the colour code, linking to that part */
    const svcList = [];
    parts.forEach((pt) => {
      const tg = pt.q.tags || {}, te = pt.q.tags_en || {};
      ["design", "foto"].forEach((w) => (tg[w] || []).forEach((t, i) => {
        const label = (EN && te[w] && te[w][i]) || t;
        const tone = w === "foto" ? (FTONE[t] || "f-work") : (toneOfCat(t) || "print");
        if (!svcList.some((x) => x.label === label)) svcList.push({ label, tone, id: pt.id });
      }));
      if (!svcList.some((x) => x.id === pt.id)) svcList.push({ label: pt.cat, tone: pt.tone, id: pt.id });
    });
    $("[data-p-svc]", pj).innerHTML = svcList.map((x) => `<a class="pj__chip" data-tone="${x.tone}" href="#${x.id}">${esc(x.label)}</a>`).join("");
    const heroBox = $("[data-p-hero]", pj);
    heroBox.innerHTML = `<img src="${U(hero.src)}" width="${hero.w}" height="${hero.h}" alt="${esc(L(p, "title"))}" fetchpriority="high" decoding="async">`;

    /* Gallery rows: 1, 2, 3, 2 ... images per row, sized by aspect ratio so each row shares one height.
       A single row is only used for a wide image; a lone tall image joins the row before it. */
    const ar = (im) => (im.w && im.h ? im.w / im.h : 1.5);
    const rowsOf = (list) => {
      const rows = [], pat = [1, 2, 3, 2]; let i = 0, k = 0;
      while (i < list.length) {
        let n = pat[k++ % pat.length];
        if (n === 1 && ar(list[i]) < 1.3) n = 2;
        rows.push(list.slice(i, i + n)); i += n;
      }
      const last = rows[rows.length - 1];
      if (rows.length > 1 && last.length === 1 && ar(last[0]) < 1.3) rows[rows.length - 2].push(rows.pop()[0]);
      return rows;
    };
    let n = 0;
    const fig = (im, d) => `<figure data-reveal style="--ar:${ar(im).toFixed(3)};--d:${d}ms"><img src="${U(im.src)}" width="${im.w}" height="${im.h}" alt="${esc(L(p, "title"))}, ${T("bilde", "image")} ${++n + 1}" loading="lazy" decoding="async"></figure>`;
    const gal = $("[data-p-gal]");
    const one = parts.length === 1;
    gal.innerHTML = parts.filter((pt) => pt.imgs.length).map((pt) => `<section class="wrap pjs" id="${pt.id}">
        <header class="pjs__head"><div><p class="eyebrow">${one ? T("Galleri", "Gallery") : worldName(pt.q.world)}</p><h2 class="h-lg">${esc(pt.cat)}</h2></div></header>
        ${rowsOf(pt.imgs).map((r) => `<div class="pjr">${r.map((im, j) => fig(im, j * 90)).join("")}</div>`).join("")}
      </section>`).join("");
    reveal(gal);

    /* Lightbox over the hero and every gallery image */
    const allImgs = () => [$("img", heroBox), ...$$("figure img", gal)];
    const openAt = (img) => { const list = allImgs(); lbList = list.map((x) => x.currentSrc || x.src); openLb(Math.max(0, list.indexOf(img))); };
    heroBox.addEventListener("click", () => openAt($("img", heroBox)));
    gal.addEventListener("click", (e) => { const f = e.target.closest("figure"); if (f) openAt($("img", f)); });

    /* Sub-menu: jump between the parts, highlight the one in view */
    const sub = $("[data-p-sub]");
    if (!one && sub) {
      sub.hidden = false;
      $("[data-p-subin]", sub).innerHTML = parts.map((pt) => chip(pt, "a")).join("");
      const links = $$("a", sub);
      const sio = new IntersectionObserver((ents) => ents.forEach((en) => { if (en.isIntersecting) links.forEach((a) => a.classList.toggle("is-on", a.getAttribute("href") === `#${en.target.id}`)); }), { rootMargin: "-45% 0px -50% 0px" });
      $$(".pjs", gal).forEach((x) => sio.observe(x));
    }
    $$("a.pj__chip").forEach((a) => a.addEventListener("click", (e) => { const t = $(a.getAttribute("href")); if (!t) return; e.preventDefault(); scrollToEl(t); }));

    /* Next project in the same world */
    const at = P.indexOf(p), next = P.slice(at + 1).concat(P.slice(0, at)).find((q) => q.world === p.world && q.client !== p.client);
    const nx = $("[data-p-next]");
    if (next && nx) {
      nx.href = `prosjekt.html?p=${next.slug}`;
      nx.innerHTML = `<span class="pj__next-t"><span class="eyebrow">${T("Neste prosjekt", "Next project")}</span><span class="h-lg">${esc(L(next, "title"))} <span class="arw" aria-hidden="true"></span></span></span><img src="${U(next.images[0].s)}" alt="" loading="lazy">`;
    } else if (nx) nx.hidden = true;
  }

  /* ---------- Blog: listing + single post ---------- */
  const POSTS = (window.EE_POSTS || []).slice().sort((a, b) => b.date.localeCompare(a.date));
  const PL = (v) => (EN ? v[1] : v[0]);
  const accent = (t) => esc(t).replace(/\*(.+?)\*/g, '<span class="s">$1</span>');
  const plain = (t) => t.replace(/\*/g, "");
  const CATS = { foto: ["Foto", "Photo"], design: ["Design", "Design"], tips: ["Tips og råd", "Tips"] };
  const fdate = (d) => new Date(d + "T12:00:00").toLocaleDateString(EN ? "en-GB" : "nb-NO", { day: "numeric", month: "short", year: "numeric" });
  const mins = (p) => Math.max(2, Math.round(p.body.reduce((n, b) => n + PL(b.p || b.h || b.q).split(/\s+/).length, 0) / 200));
  const meta = (p) => `${PL(CATS[p.cat])} · ${fdate(p.date)} · ${mins(p)} ${T("min lesing", "min read")}`;
  const pimg = (p, i, small) => U(`assets/work/${p.img}-${i}${small ? "-s" : ""}.webp`);
  const postCard = (p) => `<a class="wcard post" href="innlegg.html?p=${p.slug}" data-reveal>
      <div class="wcard__img"><span class="wcard__badge">${PL(CATS[p.cat])}</span><img src="${pimg(p, 1, 1)}" alt="" loading="lazy" decoding="async"><img src="${pimg(p, 2, 1)}" alt="" loading="lazy" decoding="async"><span class="wcard__go"><span class="arw arw--up"></span></span></div>
      <small class="post__meta">${fdate(p.date)} · ${mins(p)} ${T("min lesing", "min read")}</small>
      <span class="wcard__name">${esc(plain(PL(p.title)))}</span>
      <span class="post__ex">${esc(PL(p.lead))}</span></a>`;

  $$("[data-blog]").forEach((box) => {
    const feat = $("[data-feat]", box), track = $("[data-track]", box);
    let cat = "";
    const f = POSTS[0];
    if (f && feat) {
      feat.href = `innlegg.html?p=${f.slug}`;
      feat.innerHTML = `<div class="feat__img"><img src="${pimg(f, 1)}" alt="" fetchpriority="high"></div>
        <div class="feat__body"><p class="eyebrow">${T("Siste innlegg", "Latest post")}</p><small class="post__meta">${meta(f)}</small>
        <h2 class="h-lg">${accent(PL(f.title))}</h2><p class="body">${esc(PL(f.lead))}</p>
        <span class="textlink">${T("Les innlegget", "Read the post")} <span class="circ"><span class="arw"></span></span></span></div>`;
    }
    const render = () => {
      const list = POSTS.filter((p) => !cat || p.cat === cat);
      track.innerHTML = list.length ? list.map(postCard).join("") : `<p class="empty">${T("Ingen innlegg her ennå.", "No posts here yet.")}</p>`;
      $$("[data-bc]", box).forEach((b) => { b.setAttribute("aria-pressed", String(b.dataset.bc === cat)); });
      if (feat) feat.hidden = !!cat;
      reveal(box);
    };
    $$("[data-bc]", box).forEach((b) => b.addEventListener("click", () => {
      cat = b.dataset.bc; render();
      const url = new URL(location.href); cat ? url.searchParams.set("kategori", cat) : url.searchParams.delete("kategori"); history.replaceState(null, "", url);
    }));
    render();
  });

  const art = $("[data-post]");
  if (art && POSTS.length) {
    const i = Math.max(0, POSTS.findIndex((p) => p.slug === params.get("p")));
    const p = POSTS[i];
    document.title = `${plain(PL(p.title))} | EE Studio`;
    $$("[data-crumb-cur]").forEach((el) => { el.textContent = plain(PL(p.title)); });
    const alt = (k) => `${esc(plain(PL(p.title)))}, ${T("bilde", "image")} ${k}`;
    const img = (k, lazy = true) => `<img src="${pimg(p, k)}" alt="${alt(k)}"${lazy ? ' loading="lazy"' : ""} decoding="async">`;
    $("[data-post-cat]", art).textContent = PL(CATS[p.cat]);
    $("[data-post-title]", art).textContent = plain(PL(p.title));
    $("[data-post-lead]", art).textContent = PL(p.lead);
    $$("figure[data-k]", art).forEach((f) => { f.innerHTML = img(+f.dataset.k, f.dataset.k !== "1"); });
    const blocks = p.body.filter((b) => !b.q), q = p.body.find((b) => b.q);
    const first = [], secs = [];
    blocks.forEach((b) => { if (b.h) secs.push({ h: PL(b.h), ps: [] }); else (secs.length ? secs[secs.length - 1].ps : first).push(PL(b.p)); });
    $("[data-post-first]", art).innerHTML = first.map((t) => `<p>${esc(t)}</p>`).join("");
    const keyFor = (n) => (p.n > 2 ? 3 + (n % (p.n - 2)) : 1);
    const qAt = Math.min(1, secs.length);
    $("[data-post-body]", art).innerHTML = secs.map((s, n) =>
      (q && n === qAt ? `<blockquote class="pst__quote">${esc(PL(q.q))}</blockquote>` : "") +
      `<section class="pst__sec" data-sec="${keyFor(n)}"><h2>${esc(s.h)}</h2><div>${s.ps.map((t) => `<p>${esc(t)}</p>`).join("")}${n < p.n - 2 ? `<figure class="pst__inl" data-k="${keyFor(n)}">${img(keyFor(n))}</figure>` : ""}</div></section>`).join("") +
      (q && qAt >= secs.length ? `<blockquote class="pst__quote">${esc(PL(q.q))}</blockquote>` : "");
    $("[data-post-facts]", art).innerHTML = [[T("Kategori", "Category"), PL(CATS[p.cat])], [T("Publisert", "Published"), fdate(p.date)], [T("Lesetid", "Reading time"), `${mins(p)} min`], [T("Skrevet av", "Written by"), "Elisabet Edvardsen"]]
      .map(([k, v]) => `<div><dt>${k}</dt><dd>${esc(v)}</dd></div>`).join("");
    const stage = $("[data-post-stage]", art);
    stage.innerHTML = Array.from({ length: p.n }, (_, k) => `<figure data-k="${k + 1}"${k ? "" : ' class="is-on"'}>${img(k + 1, k > 0)}</figure>`).join("");
    const show = (k) => $$("figure", stage).forEach((f) => f.classList.toggle("is-on", f.dataset.k === String(k)));
    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) show(e.target.dataset.sec); }), { rootMargin: "-45% 0px -45% 0px" });
      $$("[data-sec]", art).forEach((el) => io.observe(el));
    }
    const prev = POSTS[i + 1], next = POSTS[i - 1];
    $("[data-post-nav]", art).innerHTML =
      (prev ? `<a class="pnav__a" href="innlegg.html?p=${prev.slug}"><small><span class="arw arw--back"></span> ${T("Forrige innlegg", "Previous post")}</small><b>${esc(plain(PL(prev.title)))}</b></a>` : "<span></span>") +
      (next ? `<a class="pnav__a pnav__a--next" href="innlegg.html?p=${next.slug}"><small>${T("Neste innlegg", "Next post")} <span class="arw"></span></small><b>${esc(plain(PL(next.title)))}</b></a>` : "<span></span>");
    const rel = POSTS.filter((q) => q !== p).sort((a, b) => (b.cat === p.cat) - (a.cat === p.cat)).slice(0, 3);
    $("[data-post-related]").innerHTML = rel.map(postCard).join("");
    art.addEventListener("click", (e) => { const f = e.target.closest("figure[data-k]"); if (!f) return; lbList = Array.from({ length: p.n }, (_, k) => pimg(p, k + 1)); openLb(+f.dataset.k - 1); });
    reveal(document);
  }

  /* ---------- Blog gallery arrows ---------- */
  $$("[data-bgal]").forEach((g) => {
    const t = $("[data-track]", g), step = () => Math.max(300, t.clientWidth * 0.6);
    $("[data-prev]", g).addEventListener("click", () => t.scrollBy({ left: -step(), behavior: "smooth" }));
    $("[data-next]", g).addEventListener("click", () => t.scrollBy({ left: step(), behavior: "smooth" }));
  });

  /* ---------- Forms (prototype: no backend yet) ---------- */
  $$("form[data-form]").forEach((f) => {
    const tm = params.get("tema"); if (tm) { const r = $(`input[name='tema'][value='${tm}']`, f); if (r) r.checked = true; }
    f.addEventListener("submit", (e) => {
      e.preventDefault();
      if (!f.checkValidity()) { f.reportValidity(); return; }
      const nm = ((f.elements.navn && f.elements.navn.value) || "").trim().split(" ")[0];
      $$("[data-thanks]", f).forEach((el) => { el.textContent = nm ? `, ${nm}` : ""; });
      f.classList.add("is-sent"); $(".form__ok", f).focus();
    });
  });

  /* Two-tone ornament: cut exactly along the slanted panel edge; below the edge turns brand green */
  $$(".diag__orn").forEach((o) => {
    const host = o.closest(".diag:not(.aflow)") || (o.parentElement.classList.contains("aflow") ? o.previousElementSibling : null);
    if (!host) return;
    const four = "<span></span><span></span><span></span><span></span>";
    o.insertAdjacentHTML("beforeend", `<i class="orn__l orn__hi">${four}</i><i class="orn__l orn__lo">${four}</i>`);
    o.classList.add("orn--split");
    const hi = $(".orn__hi", o), lo = $(".orn__lo", o);
    const cut = () => {
      if (!o.offsetWidth) return;
      const a = getComputedStyle(host, "::after"), m = a.transform.match(/matrix\(([^)]+)\)/);
      const k = m ? parseFloat(m[1].split(",")[1]) : 0;
      const hr = host.getBoundingClientRect(), r = o.getBoundingClientRect();
      const base = hr.bottom - (parseFloat(a.bottom) || 0);
      const y = (x) => base + (x - hr.right) * k - r.top;
      const pad = 20, w = r.width, y0 = y(r.left - pad).toFixed(2), y1 = y(r.right + pad).toFixed(2);
      hi.style.clipPath = `polygon(-${pad}px -${pad}px, ${w + pad}px -${pad}px, ${w + pad}px ${y1}px, -${pad}px ${y0}px)`;
      lo.style.clipPath = `polygon(-${pad}px ${y0}px, ${w + pad}px ${y1}px, ${w + pad}px calc(100% + ${pad}px), -${pad}px calc(100% + ${pad}px))`;
    };
    cut();
    o.addEventListener("animationend", cut);
    addEventListener("resize", cut, { passive: true });
    addEventListener("load", cut);
    if (document.fonts) document.fonts.ready.then(cut);
  });

  reveal();
  $$("[data-year]").forEach((el) => { el.textContent = new Date().getFullYear(); });
})();
