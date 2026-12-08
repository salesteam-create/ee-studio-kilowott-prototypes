# Pricing from Elisabet's document (Design: brand journey. Foto: business portraits, private packages).
# Run: python3 tools/pricing.py  -> src/partials/pricing.html
import pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "src/partials/pricing.html"
b = lambda no, en: f"[[{no}||{en}]]"

DESIGN = [
 ("1. Spire", "1. Seed", "Fundamentet for en sterk merkevare", "The foundation for a strong brand",
  "For nyetablerte virksomheter som trenger et profesjonelt uttrykk for å komme godt i gang.", "For new businesses that need a professional look to get off to a good start.",
  "32 490", [("Strategimøte (opptil 2 timer)", "Strategy meeting (up to 2 hours)"), ("Logodesign", "Logo design"), ("Visuell identitet: font og fargepalett", "Visual identity: fonts and colour palette"), ("Enkel profilmanual", "Simple brand guidelines")]),
 ("2. Vekst", "2. Growth", "Når merkevaren får et ansikt", "When the brand gets a face",
  "For bedrifter som vil styrke kommunikasjonen med profesjonelle bilder, eller trenger en rebranding.", "For businesses that want to strengthen their communication with professional photos, or need a rebrand.",
  "42 490", [("Strategimøte", "Strategy meeting"), ("2 alternativer til logodesign", "2 logo design options"), ("Visuell identitet", "Visual identity"), ("Enkel profilmanual", "Simple brand guidelines"), ("30 situasjonsbilder", "30 workplace photos"), ("1,5–2 timer portrettfoto", "1.5–2 hours of portraits")]),
 ("3. Full blomst", "3. Full bloom", "En helhetlig merkevare i full blomst", "A complete brand in full bloom",
  "For virksomheter som vil samle design, fotografi og digitale flater i én gjennomført merkevare.", "For businesses that want design, photography and digital in one complete brand.",
  None, [("To alternativer til logo", "Two logo options"), ("Visuell identitet", "Visual identity"), ("Komplett profilmanual med designmaler", "Complete guidelines with design templates"), ("Bildebank til nettside og sosiale medier", "Image bank for website and social media"), ("1,5–2 timer ansattbilder", "1.5–2 hours of staff portraits"), ("Nettside", "Website")]),
]
BEDRIFT = [
 ("Portrettpakke", "Portrait package", "Klassisk", "Classic", "For bedrifter som ønsker profesjonelle portrettbilder av ansatte. Perfekt til LinkedIn, nettside, presentasjoner og pressemateriell.", "For businesses that want professional staff portraits. Perfect for LinkedIn, website, presentations and press.",
  "9 490", [("Opptil 1,5 timer fotografering", "Up to 1.5 hours of photography"), ("Enkel lyssetting", "Simple lighting"), ("Bilder i høy oppløsning", "High-resolution images")]),
 ("Portrettpakke", "Portrait package", "Team", "Team", "For virksomheter som ønsker en helhetlig presentasjon av menneskene bak bedriften.", "For businesses that want a complete presentation of the people behind the company.",
  "12 490", [("Portrettbilder", "Portraits"), ("Gruppebilde", "Group photo"), ("Opptil 2 timer fotografering", "Up to 2 hours of photography"), ("Bilder i høy oppløsning", "High-resolution images")]),
 ("Portrettpakke", "Portrait package", "Komplett", "Complete", "Den komplette portrettdagen, perfekt når virksomheten ønsker å bygge en bildebank.", "The complete portrait day, perfect when you want to build an image bank.",
  "15 490", [("Portretter", "Portraits"), ("30 situasjonsbilder", "30 workplace photos"), ("Opptil 3 timer fotografering", "Up to 3 hours of photography"), ("Bilder i høy oppløsning", "High-resolution images")]),
]
PRIVAT = {
 "familie": ("Familie", "Family", [
  ("Familiepakke", "Family package", "Øyeblikket", "The moment", "For dere som ønsker vakre familiebilder og et favorittbilde på veggen.", "For those who want beautiful family photos and a favourite on the wall.",
   "10 490", [("Planleggingsmøte", "Planning meeting"), ("Inntil 1 time fotografering av barna", "Up to 1 hour photographing the children"), ("5 ferdig redigerte bilder", "5 fully edited photos"), ("1 lokasjon", "1 location"), ("Innrammet bilde 30 × 40 cm", "Framed photo 30 × 40 cm")]),
  ("Familiepakke", "Family package", "Minner sammen", "Memories together", "Flere kombinasjoner og bilder som kan tas frem igjen og igjen.", "More combinations and photos to look back on again and again.",
   "12 490", [("Inntil 1,5 time: portretter og gruppebilde", "Up to 1.5 hours: portraits and group photo"), ("8 ferdig redigerte bilder", "8 fully edited photos"), ("Digitale bilder i høy oppløsning", "High-resolution digital images")]),
  ("Familiepakke", "Family package", "Forevige det", "Keep it forever", "Den komplette familieopplevelsen, med album og veggkunst som blir en del av hjemmet.", "The complete family experience, with an album and wall art that become part of your home.",
   "18 490", [("Inntil 2 timer: portretter og gruppebilde", "Up to 2 hours: portraits and group photo"), ("10 ferdig redigerte bilder", "10 fully edited photos"), ("Fotoalbum", "Photo album"), ("Innrammet veggbilde 50 × 70 cm", "Framed wall print 50 × 70 cm")])]),
 "bryllup": ("Bryllup", "Wedding", [
  ("Bryllupspakke", "Wedding package", "Begynnelsen", "The beginning", "For mindre bryllup og par som ønsker bilder fra vielsen og en egen portrettfotografering.", "For smaller weddings and couples who want the ceremony and a portrait session.",
   "27 490", [("Planleggingsmøte", "Planning meeting"), ("Vielse", "Ceremony"), ("Portretter og familieportretter", "Portraits and family portraits"), ("Ett innrammet bilde", "One framed photo"), ("Redigerte bilder i høy kvalitet", "High-quality edited photos")]),
  ("Bryllupspakke", "Wedding package", "Feiringen", "The celebration", "Fra vielsen til familie, gjester og den første delen av feiringen.", "From the ceremony to family, guests and the first part of the celebration.",
   "51 490", [("Planleggingsmøte", "Planning meeting"), ("6 timers fotografering", "6 hours of photography"), ("Vielse, portretter og gruppebilder", "Ceremony, portraits and group photos"), ("Mottakelse", "Reception"), ("Eksklusivt bryllupsalbum", "Exclusive wedding album")]),
  ("Bryllupspakke", "Wedding package", "Hele historien", "The whole story", "Fra de første forberedelsene til den siste dansen.", "From the first preparations to the last dance.",
   "75 490", [("Fotoplan og kjøreplan", "Photo and timing plan"), ("Inntil 12 timers fotografering", "Up to 12 hours of photography"), ("Forberedelser, vielse, middag, taler og fest", "Preparations, ceremony, dinner, speeches and party"), ("Privat bildegalleri", "Private photo gallery"), ("Bryllupsalbum og stort innrammet bilde", "Wedding album and large framed print")])]),
 "konfirmasjon": ("Konfirmasjon", "Confirmation", [
  ("Konfirmasjon", "Confirmation", "Øyeblikket", "The moment", "Perfekt for portrettbilder.", "Perfect for portraits.",
   "9 490", [("Inntil 1 time fotografering", "Up to 1 hour of photography"), ("5 ferdig redigerte bilder", "5 fully edited photos"), ("Digitale bilder i høy oppløsning", "High-resolution digital images")]),
  ("Konfirmasjon", "Confirmation", "Minner", "Memories", "Perfekt for portrettbilder, med flere ferdige bilder.", "Perfect for portraits, with more finished photos.",
   "11 490", [("Inntil 1,5 time fotografering", "Up to 1.5 hours of photography"), ("10 ferdig redigerte bilder", "10 fully edited photos"), ("Digitale bilder i høy oppløsning", "High-resolution digital images")]),
  ("Konfirmasjon", "Confirmation", "Hele historien", "The whole story", "Portrettbilder og design av invitasjon og takkekort.", "Portraits plus design of invitations and thank-you cards.",
   "15 490", [("Inntil 1,5 time fotografering", "Up to 1.5 hours of photography"), ("10 ferdig redigerte bilder", "10 fully edited photos"), ("Design av invitasjon og takkekort*", "Invitation and thank-you card design*")])]),
 "gravid": ("Gravid", "Pregnancy", [
  ("Gravidfoto", "Pregnancy", "Øyeblikket", "The moment", "Portrett av henne.", "Portraits of her.",
   "10 490", [("Inntil 1 time fotografering", "Up to 1 hour of photography"), ("5 ferdig redigerte bilder", "5 fully edited photos"), ("Digitale bilder i høy oppløsning", "High-resolution digital images")]),
  ("Gravidfoto", "Pregnancy", "Minner sammen", "Memories together", "Portrett av paret.", "Portraits of the couple.",
   "12 490", [("Inntil 1,5 time fotografering", "Up to 1.5 hours of photography"), ("8 ferdig redigerte bilder", "8 fully edited photos"), ("Digitale bilder i høy oppløsning", "High-resolution digital images")]),
  ("Gravidfoto", "Pregnancy", "Forevige det", "Keep it forever", "Portretter av henne og paret, med fotoalbum.", "Portraits of her and the couple, with a photo album.",
   "19 490", [("Inntil 2 timer fotografering", "Up to 2 hours of photography"), ("10 ferdig redigerte bilder", "10 fully edited photos"), ("Fotoalbum*", "Photo album*")])]),
}

def card(i, k_no, k_en, n_no, n_en, d_no, d_en, price, items, tema):
    price_html = (f'<div class="pkg__price"><small>{b("fra","from")}</small><b>{price}</b><small>kr</small></div>' if price
                  else f'<div class="pkg__price pkg__price--ask"><b>{b("Skreddersydd","Tailor-made")}</b><small>{b("ta kontakt","get in touch")}</small></div>')
    lis = "".join(f"<li>{b(a, c)}</li>" for a, c in items)
    return (f'<article class="pkg" data-reveal style="--d:{i*80}ms"><div class="pkg__card"><div class="pkg__top"><p class="pkg__k">{b(k_no, k_en)}</p>'
            f'<h3 class="pkg__n">{b(n_no, n_en)}</h3><p class="pkg__desc">{b(d_no, d_en)}</p></div>{price_html}<ul>{lis}</ul>'
            f'<a class="pill pill--dark pkg__btn" href="kontakt.html?tema={tema}">{b("Velg pakken","Choose package")} <span class="arw" aria-hidden="true"></span></a></div></article>')

partner = f'''<div class="partner" data-reveal>
      <div><p class="eyebrow">{b("Kreativ samarbeidspartner","Creative partner")}</p><h3 class="h-lg">{b("La merkevaren din <span class=\"s\">blomstre</span>","Let your brand <span class=\"s\">bloom</span>")}</h3>
      <p>{b("Få en kreativ ressurs på laget, uten å måtte ansette en på fulltid. Fleksibelt samarbeid tilpasset deg: noen timer i måneden, faste dager eller en avtalt prosentandel.","Get a creative resource on the team without hiring full-time. Flexible collaboration that fits you: a few hours a month, fixed days or an agreed percentage.")}</p></div>
      <ul>{"".join(f"<li>{b(a,c)}</li>" for a,c in [("Strategi- og konseptutvikling","Strategy and concept development"),("Kampanjemateriell og trykksaker","Campaign material and print"),("Merkevarebygging","Branding"),("Kreativ rådgivning","Creative advice"),("Fotografering og bildebank","Photography and image bank"),("Bilder og video til sosiale medier","Photo and video for social media")])}</ul>
      <a class="pill pill--korall pill--lg" href="kontakt.html">{b("La oss ta en kaffe","Let&#39;s grab a coffee")} <span class="arw" aria-hidden="true"></span></a>
    </div>'''

panels = []
panels.append(f'<div class="pkgs" data-panel="design" hidden>{"".join(card(i, *p, "design") for i, p in enumerate(DESIGN))}</div>')
panels.append(f'<div class="pkgs" data-panel="foto-bedrift" hidden>{"".join(card(i, *p, "foto") for i, p in enumerate(BEDRIFT))}</div>')
chips = "".join(f'<button type="button" class="catbar__b" data-pcat="{k}" aria-pressed="{str(k == "familie").lower()}">{b(v[0], v[1])}</button>' for k, v in PRIVAT.items())
for k, (_, _, cards) in PRIVAT.items():
    panels.append(f'<div class="pkgs" data-panel="foto-privat-{k}" hidden>{"".join(card(i, *p, "foto") for i, p in enumerate(cards))}</div>')

html = f'''<section class="panel panel--stein is-light" id="priser" data-pricing aria-label="{b("Priser","Prices")}">
  <div class="wrap">
    <div class="center">
      <div class="orn orn--xl" aria-hidden="true" style="margin-bottom:1.6rem"><span></span><span></span><span></span><span></span></div><p class="eyebrow">{b("Pakker &amp; prisoversikt","Packages &amp; prices")}</p>
      <h1 class="h-xl" style="margin-top:.8rem">{b("En merkevare bygges <span class=\"s\">ikke</span> på én dag","A brand isn&#39;t built in <span class=\"s\">a day</span>")}</h1>
      <p class="lead pintro">{b("Noen trenger hjelp med å legge grunnmuren, andre ønsker å styrke den visuelle identiteten eller gjøre merkevaren mer synlig. Uansett hvor dere er på reisen, møter jeg dere der dere er.","Some need help laying the foundation, others want to strengthen their visual identity or make the brand more visible. Wherever you are on the journey, I&#39;ll meet you there.")}</p>
    </div>
    <div class="ptoggles">
      <div class="seg2 seg2--main seg2--design" role="group" aria-label="{b("Velg tjeneste","Choose service")}"><span class="seg2__pill" aria-hidden="true"></span><button type="button" data-type="foto">{b("Foto","Photo")}</button><button type="button" data-type="design">{b("Grafisk design","Graphic design")}</button></div>
      <div class="seg2 seg2--sub" role="group" aria-label="{b("Velg kundetype","Choose client type")}" data-only="foto"><span class="seg2__pill" aria-hidden="true"></span><button type="button" data-kunde="bedrift">{b("Bedrift","Business")}</button><button type="button" data-kunde="privat">{b("Privat","Private")}</button></div>
      <div class="catbar pcats" data-only="foto-privat" role="group" aria-label="{b("Velg type","Choose type")}">{chips}</div>
    </div>
    <p class="pjourney" data-only="design">{b("Du trenger ikke å ta hele reisen med én gang. Sammen finner vi løsningen som passer virksomheten din i dag, og som legger til rette for videre vekst i morgen.","You don&#39;t have to take the whole journey at once. Together we find what suits your business today and sets you up to grow tomorrow.")}</p>
    {"".join(panels)}
    <div data-only="design">{partner}</div>
    <p class="pvat" data-only="foto-bedrift">{b("Alle priser er startpriser eks. mva. Pakkene kan tilpasses.","All prices are starting prices excl. VAT. Packages can be tailored.")}</p>
    <p class="pvat" data-only="design">{b("Alle priser er startpriser eks. mva. Ta kontakt for en skreddersydd løsning.","All prices are starting prices excl. VAT. Get in touch for a tailored solution.")}</p>
    <p class="pvat" data-only="foto-privat">{b("Priser inkl. mva. Ekstra ferdig redigerte bilder: 350 kr per bilde. *Trykk, kort og frakt avhenger av antall, format og papir.","Prices incl. VAT. Extra edited photos: 350 kr each. *Printing, cards and shipping depend on quantity, format and paper.")}</p>
  </div>
</section>
'''
OUT.write_text(html, encoding="utf-8")
print("ok")
