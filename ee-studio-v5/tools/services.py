# Generates the "What I can help you with" lists from Elisabet's service texts (document pages 1-5).
# Run from ee-studio-v5: python3 tools/services.py
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent / "src/partials"

DESIGN = [
 ("sandnes-havneterminal-4", "Visuell kommunikasjon", "Visual communication",
  "Det handler ikke bare om hvordan noe ser ut, men hva det forteller. Gjennom design, fotografi og visuelle uttrykk hjelper jeg deg med å formidle budskapet ditt på en tydelig og engasjerende måte, slik at virksomheten blir sett, forstått og husket.",
  "It's not just about how something looks, but what it says. Through design, photography and visual expression I help you get your message across clearly and engagingly, so your business is seen, understood and remembered."),
 ("fjordxplore-1", "Historiefortelling", "Storytelling",
  "Alle bedrifter har en historie verdt å fortelle. Jeg hjelper deg med å finne frem til menneskene, verdiene og det som gjør virksomheten din unik, og formidle historien gjennom design og fotografi som skaper en personlig og ekte forbindelse med kundene dine.",
  "Every business has a story worth telling. I help you find the people, the values and what makes your business unique, and tell that story through design and photography that creates a personal, genuine connection with your customers."),
 ("sandnes-havneterminal-1", "Merkevarebygging", "Branding",
  "En sterk merkevare handler om mer enn hva du tilbyr. Det handler om hvem du er, hva som gjør deg unik og hvorfor kundene skal velge akkurat deg. Jeg hjelper deg med alt fra merkevarestrategi, visuell identitet, logo, farger og typografi til profilmanual.",
  "A strong brand is about more than what you offer. It's about who you are, what makes you unique and why customers should choose you. I help with everything from brand strategy, visual identity, logo, colours and typography to brand guidelines."),
 ("bolgen-3", "Visuell identitet og logo", "Visual identity and logo",
  "En helhetlig visuell identitet bygger tillit, skaper gjenkjennelse og gir virksomheten et troverdig og profesjonelt uttrykk. Logo, fargepalett, typografi, grafiske elementer og bildestil utvikles for å fungere sammen, med en profilmanual som gjør det enkelt å være konsekvent.",
  "A coherent visual identity builds trust, recognition and a credible, professional look. Logo, colour palette, typography, graphic elements and image style are made to work together, with brand guidelines that make it easy to stay consistent."),
 ("fomo-works-3", "Grafisk design og trykksaker", "Graphic design and print",
  "God design handler om mer enn å se bra ut, den skal kommunisere riktig. Jeg designer markedsmateriell, presentasjoner, visittkort, brosjyrer, kataloger og brukervennlige maler, tilpasset virksomhetens identitet og målgruppe.",
  "Good design is about more than looking good; it has to communicate. I design marketing material, presentations, business cards, brochures, catalogues and easy-to-use templates, tailored to your identity and audience."),
 ("jaerenkaffiglede-3", "Emballasjedesign", "Packaging design",
  "God emballasje skal gjøre mer enn å se fin ut. Jeg utvikler pakningsdesign som fremhever produktet, forteller historien bak og gjør det enklere for kundene å legge merke til og velge akkurat ditt produkt.",
  "Good packaging should do more than look nice. I design packaging that highlights the product, tells the story behind it and makes it easier for customers to notice and choose yours."),
 ("otd-energy-2", "Messe- og utstillingsdesign", "Trade fair and exhibition design",
  "Fra rollups til komplett messestandkonsept hjelper jeg deg med å skape en helhetlig messeopplevelse som tiltrekker oppmerksomhet og representerer merkevaren din på en profesjonell måte.",
  "From roll-ups to a complete stand concept, I help you create a coherent trade fair experience that draws attention and represents your brand professionally."),
 ("tilbring-1", "Digital synlighet", "Digital presence",
  "Strategisk visuelt innhold som holder merkevaren aktiv, relevant og synlig over tid, fra planlegging av innhold til bilder og video. Sammen med dyktige utviklere kan jeg også tilby moderne, brukervennlige nettsider.",
  "Strategic visual content that keeps your brand active, relevant and visible over time, from content planning to photos and video. Together with skilled developers I can also deliver modern, user-friendly websites."),
 ("beyond-sight-1", "Bevisstgjørende design", "Awareness design",
  "Inkluderende design som skaper bevissthet rundt samfunnsaktuelle temaer, fra utstillinger til kampanjer.",
  "Inclusive design that raises awareness of social issues, from exhibitions to campaigns."),
]

BEDRIFT = [
 ("portretter-2", "Ansattfoto", "Staff portraits",
  "Et godt portrett handler om mer enn et fint smil. Det skal formidle personlighet, profesjonalitet og skape tillit. Jeg fotograferer ansatte, ledelse og gründere i studio eller på arbeidsplassen, tilpasset bedriftens visuelle profil.",
  "A good portrait is about more than a nice smile. It should show personality and professionalism and build trust. I photograph staff, leaders and founders in the studio or at work, matched to your visual identity."),
 ("havneterminalen-2", "Situasjonsbilder", "Workplace photography",
  "Menneskene er ofte virksomhetens viktigste ressurs. Gjennom autentiske miljøbilder dokumenterer jeg arbeidsdagen, kulturen og menneskene som skaper virksomheten, og gir kundene et innblikk i hvem dere er.",
  "People are often a business's most important asset. Through authentic workplace photos I document the working day, the culture and the people, giving customers a glimpse of who you are."),
 ("electrocompaniet-4", "Kampanje- og produktbilder", "Campaign and product photos",
  "Før kunden kjøper produktet, kjøper de inntrykket av det. Gjennom lyssetting, komposisjon og etterbehandling skaper jeg bilder som fremhever kvalitet, detaljer og håndverk, til nettbutikk, kataloger og annonser.",
  "Before customers buy the product, they buy the impression of it. Through lighting, composition and editing I create images that bring out quality, detail and craft, for online shops, catalogues and ads."),
 ("ons-afterparty-2", "Eventfoto", "Event photography",
  "Et arrangement handler om mer enn programmet. Jeg dokumenterer konferanser, messer, seminarer og konserter med et dokumentarisk uttrykk som fanger både de store øyeblikkene og detaljene mellom dem.",
  "An event is about more than the programme. I document conferences, trade fairs, seminars and concerts in a documentary style that captures both the big moments and the details in between."),
]

PRIVAT = [
 ("par-2", "Par", "Couples",
  "Parbilder handler om dere to: nærheten, blikkene og det som gjør dere til dere. Jeg legger til rette for en avslappet fotografering hvor dere kan være dere selv, enten det er forlovelse, jubileum eller bare fordi.",
  "Couple photos are about the two of you: the closeness, the looks and what makes you you. I keep the shoot relaxed so you can be yourselves, whether it's an engagement, an anniversary or just because."),
 ("benedicte-isak-3", "Bryllup", "Wedding",
  "Bryllupsdagen går fort, men bildene av minnene blir igjen. Jeg dokumenterer dagen med et naturlig og dokumentarisk uttrykk, med fokus på følelsene, menneskene og de små øyeblikkene.",
  "A wedding day goes fast, but the pictures stay. I document the day in a natural, documentary style, focusing on the emotions, the people and the small moments."),
]

def rows(items, link, start=1, num=False, see=None):
    out = []
    for i, (img, no, en, tno, ten) in enumerate(items):
        on = i == 0
        n = f'<span class="wid__n">{i + start:02d}</span>' if num else ""
        out.append(
            f'<div class="wid__row{" is-on" if on else ""}" data-img="assets/work/{img}.webp">'
            f'<button class="wid__btn" type="button" aria-expanded="{str(on).lower()}">{n}'
            f'<span class="wid__t">[[{no}||{en}]]</span><span class="wid__go"><span class="arw"></span></span></button>'
            f'<div class="wid__desc"><div><p>[[{tno}||{ten}]]</p>'
            f'<p class="wid__links"><a class="wid__see" href="{link}">{see or "[[Se hva jeg tilbyr||See what I offer]]"} <span class="arw" aria-hidden="true"></span></a></p></div></div></div>')
    return "".join(out)

def section(title, toggle, lists, first_img, foot_world, cls="", foot=""):
    return f'''<section class="wrap section{cls}" id="tilbud" data-wid>
  <div class="head">
    <div><p class="eyebrow">[[Hva jeg gjør||What I do]]</p><h2 class="h-xl" style="margin-top:.8rem">{title}</h2></div>
    {toggle}
  </div>
  <div class="wid">
    <figure class="wid__media" data-wid-media><img class="is-on" src="assets/work/{first_img}.webp" alt="" loading="lazy"></figure>
    <div>
      {lists}
      {foot}
    </div>
  </div>
</section>
'''

seg = lambda a, an, b, bn: (f'<div class="seg2 seg2--design" role="group"><span class="seg2__pill" aria-hidden="true"></span>'
                            f'<button type="button" data-wid-grp="{a}" aria-pressed="true">{an}</button><button type="button" data-wid-grp="{b}" aria-pressed="false">{bn}</button></div>')
help_t = "[[Hva jeg kan <span class=\"s\">hjelpe</span> deg med||What I can <span class=\"s\">help</span> you with]]"
offer_t = "[[Tjenester jeg kan <span class=\"s\">tilby</span> deg||Services I can <span class=\"s\">offer</span> you]]"

(ROOT / "wid-home.html").write_text(section(help_t, seg("design", "Design", "foto", "[[Foto||Photo]]"),
    f'<div class="wid__list" data-grp="design">{rows(DESIGN, "arbeid.html?spor=design")}</div>'
    f'<div class="wid__list" data-grp="foto" hidden>{rows(BEDRIFT + PRIVAT, "arbeid.html?spor=foto")}</div>', DESIGN[0][0], ""), encoding="utf-8")
DPAGE = [
 ("sandnes-havneterminal-4", "Merkevare og strategi", "Brand and strategy",
  "Sammen definerer vi retning og posisjon: hvem du er, hva du står for og hvordan virksomheten skal oppfattes, slik at design, kommunikasjon og markedsføring trekker i samme retning.",
  "Together we define direction and position: who you are, what you stand for and how you want to be seen, so design, communication and marketing pull the same way."),
 DESIGN[3][:1] + ("Logo og visuell identitet", "Logo and visual identity") + DESIGN[3][3:],
 DESIGN[4],
 DESIGN[5][:1] + ("Emballasje", "Packaging") + DESIGN[5][3:],
 DESIGN[6][:1] + ("Messe og utstilling", "Exhibitions and stands") + DESIGN[6][3:],
 ("tilbring-1", "Nettside og app", "Website and app",
  "Sammen med dyktige utviklere: moderne, brukervennlige nettsider og apper der strategi, design og innhold jobber sammen.",
  "With skilled developers: modern, user-friendly websites and apps where strategy, design and content work together."),
 DESIGN[8],
]
dfoot = ('<div class="wid__foot">'
         '<button class="pill pill--korall" type="button" data-drawer-open>[[La oss ta en prat||Let&#39;s talk]]</button></div>')
(ROOT / "wid-design.html").write_text(section(offer_t, "",
    f'<div class="wid__list" data-grp="design">{rows(DPAGE, "arbeid.html?spor=design", see="[[Se prosjekter||See projects]]")}</div>', DPAGE[0][0], "design", " wid--num", dfoot), encoding="utf-8")
(ROOT / "wid-foto.html").write_text(section(offer_t, seg("bedrift", "[[Bedrift||Business]]", "privat", "[[Privat||Private]]"),
    f'<div class="wid__list" data-grp="bedrift"><p class="wid__intro">[[Profesjonelle bilder som styrker merkevaren.||Professional photos that strengthen your brand.]]</p>{rows(BEDRIFT, "arbeid.html?spor=foto&amp;kunde=bedrift")}</div>'
    f'<div class="wid__list" data-grp="privat" hidden><p class="wid__intro">[[Bilder som blir mer verdifulle for hvert år.||Photos that become more precious every year.]]</p>{rows(PRIVAT, "arbeid.html?spor=foto&amp;kunde=privat")}</div>', BEDRIFT[0][0], "foto"), encoding="utf-8")
print("ok")

# Photo page: same list design as the Design page, short texts, Business / Private toggle
FBED = [
 ("portretter-2", "Ansattfoto", "Staff portraits",
  "Naturlige portretter av ansatte, ledere og gründere, i studio eller på arbeidsplassen.",
  "Natural portraits of staff, leaders and founders, in the studio or at your workplace."),
 ("havneterminalen-2", "Situasjonsbilder", "Workplace photography",
  "Ekte bilder av arbeidsdagen, kulturen og menneskene i virksomheten.",
  "Genuine images of the working day, the culture and the people in your business."),
 ("electrocompaniet-4", "Produktbilder", "Product photography",
  "Bilder som viser kvalitet og detaljer, til nettbutikk, kataloger og annonser.",
  "Images that show quality and detail, for online shops, catalogues and ads."),
 ("ons-afterparty-2", "Event og konferanser", "Events and conferences",
  "Konferanser, messer, seminarer og konserter, fanget på en naturlig måte.",
  "Conferences, trade fairs, seminars and concerts, captured naturally."),
 ("woodling-1", "Kampanjer", "Campaigns",
  "Kampanjebilder med en tydelig idé, til nett, sosiale medier og trykk.",
  "Campaign images built on a clear idea, for web, social media and print."),
 ("fomo-interior-1", "Interiør", "Interiors",
  "Lokaler, butikker og hotell, fotografert med lys og atmosfære.",
  "Offices, shops and hotels, photographed with light and atmosphere."),
]
FPRI = [
 ("par-2", "Par", "Couples",
  "En avslappet fotografering for forlovelse, jubileum eller bare fordi.",
  "A relaxed shoot for an engagement, an anniversary or just because."),
 ("benedicte-isak-3", "Bryllup", "Wedding",
  "Bryllupsdagen fortalt naturlig, med følelsene, menneskene og de små øyeblikkene.",
  "Your wedding day told naturally, with the emotions, the people and the small moments."),
]
see_p = "[[Se prosjekter||See projects]]"
(ROOT / "wid-foto.html").write_text(section(offer_t, seg("bedrift", "[[Bedrift||Business]]", "privat", "[[Privat||Private]]"),
    f'<div class="wid__list" data-grp="bedrift">{rows(FBED, "arbeid.html?spor=foto&amp;kunde=bedrift", see=see_p)}</div>'
    f'<div class="wid__list" data-grp="privat" hidden>{rows(FPRI, "arbeid.html?spor=foto&amp;kunde=privat", see=see_p)}</div>',
    FBED[0][0], "foto", " wid--num", dfoot), encoding="utf-8")
print("foto ok")
