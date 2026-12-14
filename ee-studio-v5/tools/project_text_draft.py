# DRAFT project texts for the projects that had no longer text in Elisabet's document.
# Written only from facts already on the site (summary, category, client). Each project gets
# "draft": true so the texts are easy to find and approve. Edit freely, then run:
#   python3 tools/project_text_draft.py   (from ee-studio-v5; rewrites assets/js/data.js in place)
# A project that already has a longer text is never overwritten.
# Website link: add "url": "https://..." to a project here (or in data.js) to show a Website row.
import json, pathlib, re

def trim(long, desc):
    """Drop opening sentences that only repeat the summary shown above the Read more text."""
    norm = lambda x: re.sub(r"\W+", " ", x).strip().lower()
    paras = long.split("\n\n")
    sents = re.split(r"(?<=[.!?])\s+", paras[0])
    dn = norm(desc)
    while sents and norm(sents[0]) and norm(sents[0]) in dn:
        sents.pop(0)
    paras[0] = " ".join(sents)
    return "\n\n".join(x for x in paras if x.strip())

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "assets/js/data.js"

D = {
 "bolgen": dict(
  oppdrag="Visuell identitet", oppdrag_en="Visual identity",
  long="Bølgen Media trengte en identitet som var like levende som navnet. Utgangspunktet var bevegelsen i bølgene: noe som aldri står stille, men som likevel har en tydelig rytme.\n\nJeg utviklet logo, fargepalett, maler og bildekor som ett samlet system. Målet var at alt fra presentasjoner til bilen på veien skulle kjennes igjen som Bølgen med en gang.",
  long_en="Bølgen Media needed an identity as lively as its name. The starting point was the movement of waves: always in motion, yet with a clear rhythm.\n\nI developed the logo, colour palette, templates and vehicle wrap as one system, so that everything from presentations to the car on the road is instantly recognisable as Bølgen."),
 "not-so-far": dict(
  oppdrag="Utstilling og trykksaker", oppdrag_en="Exhibition and print",
  long="Not so far from around us er et prosjekt om forholdet mellom det nære og det globale. Uttrykket skulle være like direkte som temaet: gult, grønt og høylytt.\n\nJeg utformet utstillingen og trykksakene som én helhet, slik at plakater, tekster og rom snakker samme språk og trekker publikum inn.",
  long_en="Not so far from around us is a project about the relationship between the local and the global. The look had to be as direct as the subject: yellow, green and loud.\n\nI designed the exhibition and the printed material as one, so the posters, texts and space speak the same language and draw visitors in."),
 "ma-exhibition": dict(
  oppdrag="Grafisk profil og romdesign", oppdrag_en="Graphic identity and spatial design",
  long="Masterutstillingen ved Universitetet i Bergen samler arbeidene til mange ulike designere. Oppgaven var å lage en grafisk profil og et romdesign som gir utstillingen et felles uttrykk, uten å ta oppmerksomheten fra prosjektene.\n\nProfilen ble brukt på plakater, skilting og i selve rommet, og hjalp besøkende å finne frem og forstå helheten.",
  long_en="The master's exhibition at the University of Bergen brings together the work of many different designers. The task was to create a graphic identity and spatial design that gives the exhibition one voice without taking attention from the projects.\n\nThe identity was used on posters, signage and in the space itself, helping visitors find their way and see the whole."),
 "otd-energy": dict(
  oppdrag="Standdesign", oppdrag_en="Stand design",
  long="Standdesign for Offshore Technology Days. Målet var en stand som føles åpen og inviterende, slik at det blir naturlig å stoppe opp og ta en prat.\n\nJeg jobbet med plassering, flater og grafikk slik at budskapet er lett å fange opp på avstand, mens selve rommet gir plass til gode samtaler.",
  long_en="Stand design for Offshore Technology Days. The aim was a stand that feels open and welcoming, so it is natural to stop and talk.\n\nI worked with layout, surfaces and graphics so the message is easy to read from a distance, while the space itself leaves room for good conversations."),
 "beyond-sight": dict(
  oppdrag="Utstillingsdesign", oppdrag_en="Exhibition design",
  long="Beyond Sight er en utstilling om å oppleve verden uten synet. Det krevde et design som ikke bare er visuelt, men som også inviterer til å bruke andre sanser.\n\nJeg utformet utstillingen med vekt på materialer, form og hvordan besøkende beveger seg gjennom rommet.",
  long_en="Beyond Sight is an exhibition about experiencing the world without sight. It called for a design that is not only visual, but invites visitors to use their other senses.\n\nI designed the exhibition with a focus on materials, form and how visitors move through the space."),
 "sart": dict(
  oppdrag="Bacheloroppgave: materiale, identitet og emballasje", oppdrag_en="Bachelor thesis: material, identity and packaging",
  long="SART var min bacheloroppgave. Jeg utviklet papir laget av frukt- og grønnsaksrester, og undersøkte hvordan matavfall kan bli et nytt og vakkert materiale.\n\nProsjektet fikk også egen identitet og emballasje, slik at materialet kunne presenteres som et ferdig produkt. Målet var å vise at bærekraft og god design kan gå hånd i hånd.",
  long_en="SART was my bachelor thesis. I developed paper made from fruit and vegetable waste, exploring how food waste can become a new and beautiful material.\n\nThe project also got its own identity and packaging, so the material could be presented as a finished product. The aim was to show that sustainability and good design go hand in hand."),
 "pluggi": dict(
  oppdrag="Identitet og appdesign", oppdrag_en="Identity and app design",
  long="Identitet og appdesign for Pluggi. Uttrykket skulle være varmt, tydelig og vennlig, med en oransje farge som gir energi og gjør appen lett å kjenne igjen.\n\nJeg utformet logo og visuelt språk, og sørget for at identiteten fungerer like godt i appen som i annen kommunikasjon.",
  long_en="Identity and app design for Pluggi. The look had to be warm, clear and friendly, with an orange that adds energy and makes the app easy to recognise.\n\nI designed the logo and visual language, and made sure the identity works as well in the app as in other communication."),
 "tyee": dict(
  oppdrag="Logo", oppdrag_en="Logo",
  long="Logo for Tyee Fishing Co. Logoen skulle leve mange steder: på klær, på båter og på YouTube.\n\nDerfor var det viktig med en form som er enkel, robust og lett å kjenne igjen, både stort og smått.",
  long_en="Logo for Tyee Fishing Co. The logo had to live in many places: on clothing, on boats and on YouTube.\n\nThat made it important to find a form that is simple, robust and easy to recognise, both large and small."),
 "ung-kreft": dict(
  oppdrag="Gaveeske og emballasje", oppdrag_en="Gift box and packaging",
  long="Gaveeske og emballasje for Ung Kreft. En gave skal kjennes personlig, og emballasjen er det første mottakeren møter.\n\nJeg utformet esken slik at den føles gjennomtenkt og varm, og formidler omtanke allerede før den åpnes.",
  long_en="Gift box and packaging for Ung Kreft. A gift should feel personal, and the packaging is the first thing the recipient sees.\n\nI designed the box to feel thoughtful and warm, showing care even before it is opened."),
 "kombucha-leather": dict(
  oppdrag="Materialstudie", oppdrag_en="Material study",
  long="En materialstudie der jeg utforsket kombuchalær, et materiale som dyrkes frem av bakteriekulturer.\n\nJeg testet hvordan materialet kan formes til vesker og objekter, og hva det kan bety for mer bærekraftige alternativer til tradisjonelle materialer.",
  long_en="A material study exploring kombucha leather, a material grown from bacterial cultures.\n\nI tested how it can be shaped into bags and objects, and what it could mean as a more sustainable alternative to traditional materials."),
 "tilbring": dict(
  oppdrag="Visuell profil og nettside", oppdrag_en="Visual identity and website",
  long="Nettside og visuell profil for Tilbring. Målet var et samlet uttrykk der profilen og nettsiden henger tett sammen.\n\nJeg utformet profilen og tok den videre inn i nettsiden, slik at opplevelsen blir lik uansett hvor kundene møter Tilbring.",
  long_en="Website and visual identity for Tilbring. The aim was one coherent look where the identity and the website work closely together.\n\nI designed the identity and carried it into the website, so the experience is the same wherever customers meet Tilbring."),
 "aud-horpestad": dict(
  oppdrag="Logo og visittkort", oppdrag_en="Logo and business cards",
  long="Personlig logo og visittkort for Aud Horpestad. En personlig logo skal kjennes ekte og si noe om personen bak.\n\nJeg utformet logoen og tok den videre til visittkort, slik at førsteinntrykket blir både profesjonelt og personlig.",
  long_en="Personal logo and business cards for Aud Horpestad. A personal logo should feel genuine and say something about the person behind it.\n\nI designed the logo and carried it onto business cards, so the first impression is both professional and personal."),
 "bemba": dict(
  oppdrag="Logo", oppdrag_en="Logo",
  long="Målet var et merke med personlighet, der det håndlagde gir varme og særpreg, samtidig som formen er tydelig nok til å fungere i mange sammenhenger.",
  long_en="The aim was a mark with personality, where the handmade feel adds warmth and character while the form stays clear enough to work in many settings."),
 "catharina": dict(
  oppdrag="Logo og mønster", oppdrag_en="Logo and pattern",
  long="Logo og mønster for Catharina Designs. Mønsteret gir merkevaren et ekstra lag og kan brukes på alt fra emballasje til sosiale medier.\n\nSammen gir logoen og mønsteret et helhetlig uttrykk som er lett å kjenne igjen.",
  long_en="Logo and pattern for Catharina Designs. The pattern adds an extra layer to the brand and can be used on everything from packaging to social media.\n\nTogether, the logo and pattern create a coherent look that is easy to recognise."),
 "knut-roertveit": dict(
  oppdrag="Platecover", oppdrag_en="Album cover",
  long="Oppgaven var å la maleriene få hovedrollen, og gi coveret en typografi og komposisjon som rammer dem inn uten å konkurrere.",
  long_en="The task was to let the paintings take centre stage, with typography and composition that frame them without competing."),
 "diego-barretta": dict(
  oppdrag="Logo", oppdrag_en="Logo",
  long="Logo for en profesjonell syklist.\n\nLogoen skulle fange fart og energi, og samtidig fungere på drakter, utstyr og i sosiale medier.",
  long_en="Logo for a professional cyclist.\n\nThe logo had to capture speed and energy, while working on kit, equipment and social media."),
 "woodling": dict(
  oppdrag="Kolleksjonsbilder", oppdrag_en="Collection photography",
  long="Målet var å vise produktene både i bruk og i detalj, slik at bildene fungerer i nettbutikk, i sosiale medier og i kampanjer.",
  long_en="The aim was to show the products both in use and in detail, so the images work in the online shop, on social media and in campaigns."),
 "surfd": dict(
  oppdrag="Produktbilder", oppdrag_en="Product photography",
  long="Jeg fotograferte både produktene og menneskene bak, for å fange stemningen i butikken og vise at Surfd er mer enn varene på hyllene.",
  long_en="I photographed both the products and the people behind them, to capture the feel of the shop and show that Surfd is more than what is on the shelves."),
 "accenture-ons": dict(
  oppdrag="Eventfoto", oppdrag_en="Event photography",
  long="Accentures paviljong på ONS: samtaler, scene og stemning.\n\nPå et stort arrangement skjer mye samtidig. Jeg fotograferte alt fra innlegg på scenen til samtalene rundt, slik at Accenture fikk bilder som viser både innholdet og atmosfæren.",
  long_en="Accenture's pavilion at ONS: conversations, stage and atmosphere.\n\nAt a large event a lot happens at once. I photographed everything from talks on stage to the conversations around them, giving Accenture images that show both the content and the atmosphere."),
 "portretter": dict(
  oppdrag="Ansatt- og profilportretter", oppdrag_en="Staff and profile portraits",
  long="Ansatt- og profilportretter for blant andre Equinor og Inspirit365.\n\nEt godt portrett viser både personlighet og profesjonalitet. Jeg legger vekt på at fotograferingen skal føles trygg og avslappet, slik at bildene blir naturlige og skaper tillit.",
  long_en="Staff and profile portraits for clients including Equinor and Inspirit365.\n\nA good portrait shows both personality and professionalism. I make the shoot feel safe and relaxed, so the photos look natural and build trust."),
}

src = DATA.read_text(encoding="utf-8")
head, body = src.split("window.EE_PROJECTS = ", 1)
data = json.loads(body.strip().rstrip(";"))
done = 0
for p in data:
    d = D.get(p["slug"])
    if not d:
        continue
    if not p.get("long") or p.get("draft"):
        d = dict(d)
        for lk, dk in (("long", "desc"), ("long_en", "desc_en")):
            d[lk] = trim(d[lk], p.get(dk, ""))
        p.update(d); p["draft"] = True; done += 1
    else:
        for k in ("oppdrag", "oppdrag_en"):
            p.setdefault(k, d[k])
note = '   Website link: add "url": "https://..." to a project to show a Website row on its page.\n   "draft": true marks suggested texts for Elisabet to review (tools/project_text_draft.py). */'
if "Website link:" not in head:
    head = head.replace("images[0] is the cover. */", "images[0] is the cover.\n" + note)
DATA.write_text(head + "window.EE_PROJECTS = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
print("drafted", done, "projects")
