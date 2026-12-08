# Client name strip. Drop assets/clients/<slug>.svg|png|webp to swap a name for its logo (build.py does it).
import pathlib, re
names = ["Neodrill", "Xait", "SKF", "Phoenix Rental", "NorSea", "Scan Tech", "Experis", "Electrocompaniet",
         "Sandnes Havneterminal", "FOMO Works", "Kompaniet", "Fjord Xplore", "Private Cruise",
         "Bøndenes Innkjøpslag", "Jæren Kaffi Glede", "Mossiges Minde", "InterPadel", "Objektsikring"]
slug = lambda n: re.sub(r"[^a-z0-9]+", "-", n.lower().replace("ø", "o").replace("æ", "ae").replace("å", "a")).strip("-")
row = "".join(f'<span class="cl" data-logo="{slug(n)}">{n}</span>' for n in names)
html = f'''<section class="clients" aria-label="[[Kunder||Clients]]">
  <div class="clients__in">
    <div class="clients__lead"><div class="orn clients__orn" aria-hidden="true"><span></span><span></span><span></span><span></span></div><p>[[Noen av bedriftene<br>jeg har jobbet med||Some of the companies<br>I&#39;ve worked with]]</p></div>
    <div class="clients__mq"><div class="clients__row">{row}<span style="display:contents" aria-hidden="true">{row}</span></div></div>
  </div>
</section>
'''
(pathlib.Path(__file__).resolve().parent.parent / "src/partials/clients.html").write_text(html, encoding="utf-8")
(pathlib.Path(__file__).resolve().parent.parent / "assets/clients").mkdir(exist_ok=True)
(pathlib.Path(__file__).resolve().parent.parent / "assets/clients/README.txt").write_text(
    "Client logos: save as <slug>.svg (or .png/.webp) here, then run python3 build.py.\nSlugs: " + " ".join(slug(n) for n in names) + "\n")
print("ok")
