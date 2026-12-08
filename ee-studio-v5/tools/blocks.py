# Structured service grids, process steps and FAQs for the Design and Foto service pages.
# All Norwegian text from Elisabet's document; English is a faithful translation. Run: python3 tools/blocks.py
import pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "src/partials"
b = lambda no, en: f"[[{no}||{en}]]"

# ---------- Service groups ----------
DESIGN = [
 ("Merkevarebygging", "Branding", "En sterk merkevare starter med en tydelig strategi og et uttrykk som føles riktig.", "A strong brand starts with a clear strategy and a look that feels right.", "sandnes-havneterminal-1", [
  ("Merkevarestrategi", "Brand strategy", "Sammen definerer vi retning og posisjon: hvem du er, hva du står for og hvordan virksomheten skal oppfattes, slik at design, kommunikasjon og markedsføring trekker i samme retning.", "Together we define direction and position: who you are, what you stand for and how you want to be seen, so design, communication and marketing pull the same way."),
  ("Visuell identitet", "Visual identity", "Logo, fargepalett, typografi, grafiske elementer og bildestil som fungerer sammen og skaper en tydelig rød tråd, slik at du blir lettere å kjenne igjen.", "Logo, colour palette, typography, graphic elements and image style that work together as one clear thread, so you're easier to recognise."),
  ("Logodesign", "Logo design", "Tidløse, funksjonelle logoer bygget på strategi fremfor trender, som fungerer like godt digitalt som på trykk.", "Timeless, functional logos built on strategy rather than trends, working just as well on screen as in print."),
  ("Profilmanual", "Brand guidelines", "Retningslinjer for logo, farger, typografi og grafiske elementer, slik at merkevaren brukes konsekvent på tvers av kanaler.", "Guidelines for logo, colours, typography and graphic elements, so the brand is used consistently across channels.")]),
 ("Grafisk design", "Graphic design", "God design handler om mer enn å se bra ut. Den skal kommunisere riktig.", "Good design is about more than looking good. It has to communicate.", "fomo-works-3", [
  ("Markedsmateriell", "Marketing material", "Materiell tilpasset identiteten og målgruppen din, som fanger oppmerksomheten og gjør det enklere å forstå hvem dere er.", "Material tailored to your identity and audience that catches attention and makes it easier to understand who you are."),
  ("Presentasjonsdesign", "Presentation design", "Profesjonelle presentasjoner som gjør komplekst innhold enklere å forstå og bygger troverdighet.", "Professional presentations that make complex content easier to grasp and build credibility."),
  ("Messedesign", "Trade fair design", "Fra rollups til komplett messestand: en helhetlig messeopplevelse som tiltrekker oppmerksomhet.", "From roll-ups to a complete stand: a coherent trade fair experience that draws people in."),
  ("Emballasjedesign", "Packaging design", "Pakningsdesign som fremhever produktet, forteller historien bak og gjør det lettere å velge akkurat ditt.", "Packaging that highlights the product, tells its story and makes it easier to choose yours."),
  ("Trykksaker", "Print", "Visittkort, brosjyrer, menyer og kataloger med fokus på kvalitet og helhet.", "Business cards, brochures, menus and catalogues made with care for quality and consistency."),
  ("Grafiske maler", "Templates", "Brukervennlige maler til presentasjoner, dokumenter og sosiale medier, så det er enkelt å holde uttrykket.", "Easy-to-use templates for presentations, documents and social media, so it's simple to stay on brand.")]),
 ("Digital synlighet", "Digital presence", "Visuelt innhold og digitale flater som holder merkevaren synlig over tid.", "Visual content and digital touchpoints that keep your brand visible over time.", "tilbring-1", [
  ("Innhold til sosiale medier", "Social media content", "Strategisk innhold, fra planlegging til bilder og video, som holder merkevaren aktiv og relevant.", "Strategic content, from planning to photos and video, that keeps your brand active and relevant."),
  ("Nettsider", "Websites", "Sammen med dyktige utviklere: moderne, brukervennlige nettsider der strategi, design og innhold jobber sammen.", "With skilled developers: modern, user-friendly websites where strategy, design and content work together.")]),
]
FOTO = [
 ("Bedrift", "Business", "Profesjonelle bilder som styrker merkevaren, til nettside, sosiale medier, annonser og markedsføring.", "Professional photos that strengthen your brand, for your website, social media, ads and marketing.", "havneterminalen-2", [
  ("Ansattfoto", "Staff portraits", "Naturlige portretter av ansatte, ledelse og gründere, i studio eller på arbeidsplassen, tilpasset bedriftens profil.", "Natural portraits of staff, leaders and founders, in the studio or at work, matched to your brand."),
  ("Situasjonsbilder", "Workplace photography", "Autentiske bilder av arbeidsdagen, kulturen og menneskene som gir kundene et innblikk i hvem dere er.", "Authentic images of the working day, the culture and the people, giving customers a look at who you are."),
  ("Kampanje- og produktbilder", "Campaign and product photos", "Før kunden kjøper produktet, kjøper de inntrykket av det. Bilder som fremhever kvalitet, detaljer og håndverk.", "Before customers buy the product, they buy the impression of it. Images that bring out quality, detail and craft."),
  ("Eventfoto", "Event photography", "Konferanser, messer, seminarer og konserter, dokumentert med et naturlig og dokumentarisk uttrykk.", "Conferences, trade fairs, seminars and concerts, documented in a natural, documentary style.")]),
 ("Privat", "Private", "Bilder som blir mer verdifulle for hvert år, med et naturlig og tidløst uttrykk.", "Photos that become more precious every year, in a natural, timeless style.", "benedicte-isak-3", [
  ("Familie", "Family", "Nærhet, latter og små øyeblikk, i en avslappet fotografering hvor alle kan være seg selv.", "Closeness, laughter and small moments, in a relaxed shoot where everyone can be themselves."),
  ("Gravid", "Pregnancy", "Elegante og naturlige bilder som bevarer forventningen og gleden før et nytt familiemedlem kommer.", "Elegant, natural photos that hold on to the anticipation before a new family member arrives."),
  ("Konfirmasjon", "Confirmation", "En milepæl verdt å huske, fotografert med et personlig og tidløst uttrykk, alene eller med familien.", "A milestone worth remembering, photographed in a personal, timeless style, alone or with family."),
  ("Bryllup", "Wedding", "Historien om dagen dere aldri får tilbake, fortalt gjennom følelsene, menneskene og de små øyeblikkene.", "The story of a day you'll never get back, told through the emotions, the people and the small moments.")]),
]

def svc(groups, world):
    out = [f'<section class="wrap section" id="tilbud" aria-label="{b("Tjenester","Services")}">',
           f'  <div class="head"><div><p class="eyebrow">{b("Hva jeg gjør","What I do")}</p><h2 class="h-xl" style="margin-top:.8rem">{b("Tjenester jeg kan <span class=\"s\">tilby</span> deg","Services I can <span class=\"s\">offer</span> you")}</h2></div></div>']
    n = 0
    for gi, (gno, gen, ino, ien, img, items) in enumerate(groups):
        anchor = ' id="privat"' if gno == "Privat" else (' id="bedrift"' if gno == "Bedrift" else "")
        out.append(f'  <div class="svx"{anchor} data-reveal>')
        out.append(f'    <div class="svx__head"><span class="svx__k">{gi+1:02d}</span><h3 class="h-lg">{b(gno, gen)}</h3><p>{b(ino, ien)}</p>'
                   f'<figure class="svx__img"><img src="assets/work/{img}.webp" alt="" loading="lazy"></figure>'
                   f'<a class="textlink" href="arbeid.html?spor={world}{"&amp;kunde=" + ("privat" if gno == "Privat" else "bedrift") if world == "foto" else ""}">{b("Se arbeid","See work")} <span class="circ"><span class="arw"></span></span></a></div>')
        out.append('    <div class="svx__grid">')
        for (tno, ten, dno, den) in items:
            n += 1
            out.append(f'      <article class="svx__card"><span class="svx__n">{n:02d}</span><h4>{b(tno, ten)}</h4><p>{b(dno, den)}</p></article>')
        out.append('    </div>\n  </div>')
    out.append(f'  <div class="svx__foot"><a class="pill pill--korall pill--lg" href="kontakt.html?tema={world}">{b("La oss ta en prat","Let&#39;s talk")} <span class="arw" aria-hidden="true"></span></a></div>')
    out.append('</section>\n')
    return "\n".join(out)

# ---------- Process ----------
PROC_D = [("Samtale", "Conversation", "Vi starter med en samtale for å forstå virksomheten, behovene og målene dine. Hvem er dere?", "We start with a conversation to understand your business, needs and goals. Who are you?"),
          ("Første konsepter", "First concepts", "Med strategien som grunnlag utvikler jeg de første konseptene og retningene.", "With the strategy as a base, I develop the first concepts and directions."),
          ("Justeringer", "Refinement", "Vi justerer basert på tilbakemeldingene dine. To justeringsrunder er inkludert.", "We refine based on your feedback. Two rounds of revisions are included."),
          ("Levering", "Delivery", "Du får alle filer klare til bruk, gjerne med en profilmanual som sikrer riktig bruk.", "You receive all files ready to use, often with guidelines that keep it consistent.")]
PROC_F = [("Vi blir kjent", "Getting to know you", "Vi starter med en samtale om hvem du er, hva du ønsker å formidle, og hva bildene skal brukes til.", "We start with a conversation about who you are, what you want to say and what the photos will be used for."),
          ("Vi planlegger", "Planning", "Sammen avklarer vi ønsket uttrykk, sted, tidspunkt og andre detaljer som legger grunnlaget for fotograferingen.", "Together we agree on the look, place, timing and the details that set up the shoot."),
          ("Fotografering", "The shoot", "Jeg legger til rette for en trygg og avslappet opplevelse, slik at vi kan skape naturlige uttrykk og fange ekte øyeblikk.", "I make it a relaxed, comfortable experience, so we can capture natural expressions and real moments."),
          ("Ferdigstilling", "Finishing", "Jeg velger ut og bearbeider fotografiene, slik at du får høyoppløselige bilder klare til å brukes, deles og tas vare på.", "I select and edit the photos, so you get high-resolution images ready to use, share and keep.")]

def proc(steps, intro):
    cards = "".join(
        f'<article class="pc pc--{i+1}" style="--k:{i}"><p class="pc__top"><b>{i+1:02d}</b>&nbsp;&nbsp;<span>{b(a, c)}</span></p>'
        f'<span class="pc__n" aria-hidden="true">{i+1:02d}</span><p class="pc__txt">{b(d, e)}</p></article>'
        for i, (a, c, d, e) in enumerate(steps))
    return f'''<section class="pstage" data-pstage aria-label="{b("Arbeidsprosess","Process")}">
  <div class="pstage__pin">
    <div class="wrap pstage__in">
      <div class="pstage__head">
        <div><p class="eyebrow">{b("Prosess","Process")}</p><h2 class="h-xl">{b("Slik er min <span class=\"s\">arbeidsprosess</span>","This is how <span class=\"s\">I work</span>")}</h2></div>
        <p class="pstage__intro">{intro}</p>
      </div>
      <div class="pstage__cards">{cards}</div>
    </div>
  </div>
</section>
'''

# ---------- FAQ (from the document; only questions relevant to each page) ----------
Q = {
 "tjenester": ("Hvilke tjenester tilbyr EE Studio?", "What services does EE Studio offer?", "Jeg tilbyr fotografering (portrett, familie, arrangementer, produkt og bedrifts- og merkevarebilder) og grafisk design (logo, visuell identitet, trykksaker og webgrafikk). Mange kunder kombinerer begge deler, for eksempel en bildeserie til merkevaren sammen med en ny visuell identitet.", "I offer photography (portraits, family, events, product and business and brand photos) and graphic design (logo, visual identity, print and web graphics). Many clients combine both, for example a photo series alongside a new visual identity."),
 "hvor": ("Hvor holder du til, og hvor jobber du?", "Where are you based, and where do you work?", "Jeg er basert i Stavanger/Sandnes-området og jobber jevnlig i hele Rogaland. Jeg reiser gjerne lenger for de rette prosjektene. Ta kontakt, så finner vi ut av det sammen.", "I'm based in the Stavanger/Sandnes area and work regularly across Rogaland. I'm happy to travel further for the right projects. Get in touch and we'll work it out."),
 "sprak": ("Jobber du på norsk og engelsk?", "Do you work in Norwegian and English?", "Ja, jeg jobber gjerne på begge språk.", "Yes, I'm happy to work in both languages."),
 "bestille": ("Hvordan bestiller jeg?", "How do I book?", "Send meg en melding via kontaktskjemaet eller en e-post til elisabet@eestudio.no. Fortell litt om ideen din, tidsrammen og budsjettet hvis du har et. Jeg svarer innen 1–2 virkedager med spørsmål eller et forslag.", "Send me a message through the contact form or an email to elisabet@eestudio.no. Tell me about your idea, timeline and budget if you have one. I reply within 1–2 working days with questions or a proposal."),
 "forveien": ("Hvor langt i forveien bør jeg bestille?", "How far ahead should I book?", "Til fotoseanser er det som regel fint å bestille 1–2 uker i forveien. Bryllup og større arrangementer bør bestilles tidligere. Designprosjekter kan vanligvis starte innen 1–2 uker.", "For photo sessions, 1–2 weeks ahead is usually fine. Weddings and larger events should be booked earlier. Design projects can usually start within 1–2 weeks."),
 "seanse": ("Hva skjer under en fotoseanse?", "What happens during a photo session?", "Vi snakker sammen på forhånd om stil og uttrykk, lokasjoner og hva du skal ha på deg eller ta med. På selve dagen veileder jeg deg gjennom hele seansen, slik at du føler deg komfortabel, selv om du ikke liker å være foran kameraet.", "We talk beforehand about style, locations and what to wear or bring. On the day I guide you through the whole session, so you feel comfortable even if you don't like being in front of the camera."),
 "lokasjon": ("Kan jeg foreslå lokasjoner selv?", "Can I suggest locations myself?", "Ja, gjerne! Har du et sted som passer til prosjektet eller betyr noe for deg, tar jeg gjerne imot forslag. Har du ingen ideer, foreslår jeg passende lokasjoner i Stavanger/Sandnes-området.", "Yes, please do! If you have a place that suits the project or means something to you, I'm happy to hear it. If not, I'll suggest suitable locations around Stavanger/Sandnes."),
 "prosess": ("Hvordan foregår designprosessen?", "How does the design process work?", "Den følger vanligvis fire steg: en innledende samtale for å forstå behovene dine, første konsepter, justeringer basert på tilbakemeldingene dine og til slutt levering av alle filer.", "It usually follows four steps: an initial conversation to understand your needs, first concepts, refinements based on your feedback and finally delivery of all files."),
 "runder": ("Hvor mange justeringsrunder er inkludert?", "How many rounds of revisions are included?", "Designprosjekter inkluderer to justeringsrunder. Ekstra endringer faktureres per time.", "Design projects include two rounds of revisions. Extra changes are billed hourly."),
 "levering": ("Når får jeg bildene eller designene mine?", "When do I get my photos or designs?", "Redigerte bilder leveres vanligvis innen 1–2 uker. Fristen for designprosjekter avhenger av prosjektet, og du får en tidsplan når vi starter.", "Edited photos are usually delivered within 1–2 weeks. Design timelines depend on the project, and you get a schedule when we start."),
 "antall": ("Hvor mange bilder får jeg?", "How many photos do I get?", "Jeg sender ferdig redigerte bilder i høy oppløsning. Antallet avhenger av pakken du velger, eller av behovet vi avtaler på forhånd.", "I deliver fully edited, high-resolution images. The number depends on the package you choose or what we agree in advance."),
 "kommersielt": ("Kan jeg bruke bildene og designene kommersielt?", "Can I use the photos and designs commercially?", "Ja, med riktig lisens. Privat bruk er inkludert i alle pakker, men legges bildene ut, for eksempel på sosiale medier, må jeg krediteres. Ønsker du bruksrett uten kreditering, koster det 750 kr per bilde. Til kommersiell bruk avtaler vi bruksrettighetene på forhånd.", "Yes, with the right licence. Private use is included in all packages, but if photos are published, for example on social media, I must be credited. Use without credit costs 750 kr per image. For commercial use we agree the usage rights in advance."),
 "betaling": ("Hvordan betaler jeg?", "How do I pay?", "Jeg sender faktura med betalingsfrist på 14 dager. Ved større prosjekter ber jeg om et depositum på 30 % for å sikre datoen eller starte arbeidet.", "I send an invoice with 14 days to pay. For larger projects I ask for a 30% deposit to secure the date or start the work."),
 "avbestilling": ("Hva er avbestillingsreglene dine?", "What is your cancellation policy?", "Gi meg beskjed minst 48 timer før seansen hvis du må endre tidspunktet, så finner vi en ny tid. Avbestilling med kortere varsel kan medføre et gebyr.", "Let me know at least 48 hours before the session if you need to change the time, and we'll find a new one. Cancelling at shorter notice may incur a fee."),
 "portefolje": ("Viser du arbeidet i porteføljen din og på sosiale medier?", "Will you show the work in your portfolio and on social media?", "Jeg setter stor pris på å få vise arbeidet i porteføljen min og på sosiale medier. Vil du helst at jeg lar være, si fra, så respekterer jeg det.", "I really appreciate being able to show the work in my portfolio and on social media. If you'd rather I didn't, just say so and I'll respect it."),
}
def faq(keys):
    items = "".join(f'<div class="faq__item{" is-open" if i == 0 else ""}"><button class="faq__q" type="button" aria-expanded="{"true" if i == 0 else "false"}">{b(Q[k][0], Q[k][1])}</button><div class="faq__a"><div><p>{b(Q[k][2], Q[k][3])}</p></div></div></div>' for i, k in enumerate(keys))
    return f'''<section class="wrap section" aria-label="{b("Spørsmål","Questions")}">
  <div class="faqwrap">
    <div><p class="eyebrow">FAQ</p><h2 class="h-xl" style="margin-top:.8rem">{b("Ofte stilte <span class=\"s\">spørsmål</span>","Frequently asked <span class=\"s\">questions</span>")}</h2>
      <p class="body" style="margin-top:1.2rem">{b("Fant du ikke svaret? Send en e-post til elisabet@eestudio.no eller bruk kontaktskjemaet.","Didn't find your answer? Email elisabet@eestudio.no or use the contact form.")}</p></div>
    <div class="faq" data-faq>{items}</div>
  </div>
</section>
'''

(OUT / "svc-design.html").write_text(svc(DESIGN, "design"), encoding="utf-8")
(OUT / "svc-foto.html").write_text(svc(FOTO, "foto"), encoding="utf-8")
(OUT / "process.html").write_text(proc(PROC_D, b("Jeg starter aldri et prosjekt med skisser, men med en samtale og ett spørsmål: <b>Hvem er dere?</b>", "I never start a project by sketching, but with a conversation and one question: <b>Who are you?</b>")), encoding="utf-8")
(OUT / "process-foto.html").write_text(proc(PROC_F, b("Hvert oppdrag starter med det samme spørsmålet: <b>Hva er historien du ønsker å fortelle?</b>", "Every assignment starts with the same question: <b>What is the story you want to tell?</b>")), encoding="utf-8")
(OUT / "faq.html").write_text(faq(["tjenester", "prosess", "runder", "levering", "bestille", "forveien", "kommersielt", "betaling", "sprak"]), encoding="utf-8")
(OUT / "faq-work.html").write_text(faq(["tjenester", "hvor", "bestille", "forveien", "levering", "kommersielt", "portefolje", "sprak"]), encoding="utf-8")
(OUT / "faq-foto.html").write_text(faq(["seanse", "lokasjon", "forveien", "antall", "levering", "kommersielt", "avbestilling", "betaling", "hvor", "portefolje"]), encoding="utf-8")
print("ok")
