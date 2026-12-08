# Prices in Ashley's card style (full-colour cards, big Anton price, ✦ bullets, dark pill button),
# with Elisabet's real prices and notes: no "popular" mark, no FAQ here, bigger logo element.
# Run: python3 tools/pricing_ashley.py  -> src/partials/pricing.html
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import importlib.util
spec = importlib.util.spec_from_file_location("p", pathlib.Path(__file__).parent / "pricing.py")
src = (pathlib.Path(__file__).parent / "pricing.py").read_text(encoding="utf-8").split("panels = []")[0]
ns = {"__file__": str(pathlib.Path(__file__).parent / "pricing.py")}; exec(src, ns)
DESIGN, BEDRIFT, PRIVAT, b = ns["DESIGN"], ns["BEDRIFT"], ns["PRIVAT"], ns["b"]
OUT = pathlib.Path(__file__).resolve().parent.parent / "src/partials/pricing.html"
TONES = ["salvie", "korall", "aprikos"]

def card(i, k_no, k_en, n_no, n_en, d_no, d_en, price, items, tema):
    price_html = (f'<p class="ap__price"><small>{b("fra","from")}</small><b>{price}</b><small>kr</small></p>' if price
                  else f'<p class="ap__price ap__price--ask"><b>{b("Skreddersydd","Tailor-made")}</b></p>')
    lis = "".join(f"<li>{b(a, c)}</li>" for a, c in items)
    return (f'<article class="ap ap--{TONES[i % 3]}" data-reveal style="--d:{i*80}ms"><p class="ap__k">{b(k_no, k_en)}</p>'
            f'<h2 class="ap__name">{b(n_no, n_en)}</h2><p class="ap__desc">{b(d_no, d_en)}</p>{price_html}<ul>{lis}</ul>'
            f'<a class="ap__btn" href="kontakt.html?tema={tema}">{b("Velg pakken","Choose the package")} <span aria-hidden="true">↗</span></a></article>')

D2 = [(n, ne, k.split(". ")[-1], ke.split(". ")[-1], *rest) for (k, ke, n, ne, *rest) in DESIGN]
panels = [f'<div class="aps" data-panel="design" hidden>{"".join(card(i, *p, "design") for i, p in enumerate(D2))}</div>',
          f'<div class="aps" data-panel="foto-bedrift" hidden>{"".join(card(i, *p, "foto") for i, p in enumerate(BEDRIFT))}</div>']
for k, (_, _, cards) in PRIVAT.items():
    panels.append(f'<div class="aps" data-panel="foto-privat-{k}" hidden>{"".join(card(i, *p, "foto") for i, p in enumerate(cards))}</div>')
chips = "".join(f'<button type="button" data-pcat="{k}" aria-pressed="{str(k == "familie").lower()}">{b(v[0], v[1])}</button>' for k, v in PRIVAT.items())
partner = ns["partner"] if "partner" in ns else ""

html = f'''<section class="wrap aprices" id="priser" data-pricing aria-label="{b("Priser","Prices")}">
  <div class="aptoggle">
    <div class="aptoggle__main seg2 seg2--design" role="group" aria-label="{b("Velg tjeneste","Choose service")}"><span class="seg2__pill" aria-hidden="true"></span><button type="button" data-type="foto">{b("Foto","Photo")}</button><button type="button" data-type="design">{b("Grafisk design","Graphic design")}</button></div>
    <div class="aptoggle__sub" role="group" aria-label="{b("Velg kundetype","Choose client type")}" data-only="foto"><button type="button" data-kunde="bedrift">{b("Bedrift","Company")}</button><button type="button" data-kunde="privat">{b("Privat","Private")}</button></div>
    <div class="aptoggle__sub aptoggle__cats" role="group" aria-label="{b("Velg type","Choose type")}" data-only="foto-privat">{chips}</div>
  </div>
  <p class="apjourney" data-only="design">{b("Du trenger ikke å ta hele reisen med én gang. Sammen finner vi løsningen som passer virksomheten din i dag, og som legger til rette for videre vekst i morgen.","You don&#39;t have to take the whole journey at once. Together we find what suits your business today and sets you up to grow tomorrow.")}</p>
  {"".join(panels)}
  <div data-only="design">{partner}</div>
  <p class="apvat" data-only="foto-bedrift">{b("Alle priser er startpriser eks. mva. Pakkene kan tilpasses.","All prices are starting prices excl. VAT. Packages can be tailored.")}</p>
  <p class="apvat" data-only="design">{b("Alle priser er startpriser eks. mva. Ta kontakt for en skreddersydd løsning.","All prices are starting prices excl. VAT. Get in touch for a tailored solution.")}</p>
  <p class="apvat" data-only="foto-privat">{b("Priser inkl. mva. Ekstra ferdig redigerte bilder: 350 kr per bilde. *Trykk, kort og frakt avhenger av antall, format og papir.","Prices incl. VAT. Extra edited photos: 350 kr each. *Printing, cards and shipping depend on quantity, format and paper.")}</p>
</section>
'''
OUT.write_text(html, encoding="utf-8")
print("ok")
