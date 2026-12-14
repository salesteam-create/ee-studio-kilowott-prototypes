# Project texts from Elisabet's document "Tekst til Nettside - EE" (NO), with condensed English.
# Run from ee-studio-v5: python3 tools/project_text.py  (rewrites assets/js/data.js in place)
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "assets/js/data.js"

# Photo categories renamed to the names Elisabet uses in her document
CAT = {"Miljø": ("Situasjonsbilder", "Workplace"), "Produkt": ("Produktbilder", "Product"),
       "Event": ("Eventfoto", "Events"), "Interiør": ("Interiørbilder", "Interiors"),
       "Portrett": ("Portretter", "Portraits")}

P = {
 "havneterminalen": dict(
  desc="Livet på terminalen: maskiner, ansatte i samspill, daglig drift og havnens beliggenhet.",
  desc_en="Life at the terminal: machines, people working together, daily operations and the harbour setting.",
  oppdrag="Situasjonsbilder", oppdrag_en="Workplace photography", bruk="Nettside, sosiale medier, kampanjer og presentasjoner", bruk_en="Website, social media, campaigns and presentations", sted="Sandnes",
  long="Sandnes Havneterminal er et sentralt knutepunkt for sjøtransport og logistikk i regionen. Med tjenester innen offshore, cruise, terminaldrift og spesialtransport spiller de en viktig rolle i å knytte sjø og land sammen.\n\nOppdraget var å fotografere livet på terminalen, med fokus på maskiner, ansatte i samspill, daglig drift og havnens beliggenhet. Jeg bidro også til å videreutvikle virksomhetens logo.\n\nMålet var å formidle Sandnes Havneterminal som en moderne, pålitelig og fremtidsrettet aktør innen sjølogistikk. Resultatet ble en oppdatert logo og en bildebank som viser både dimensjonene og detaljene i virksomheten. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="Sandnes Havneterminal is a key hub for shipping and logistics in the region, covering offshore, cruise, terminal operations and special transport.\n\nI photographed life at the terminal, focusing on the machines, people working together, daily operations and the harbour setting, and helped develop the company's logo. The result was an updated logo and an image bank showing both the scale and the details of the business. Done while working at Bølgen Media."),
 "sandnes-havneterminal": dict(
  desc="Videreutvikling av logo og et visuelt uttrykk for en moderne, pålitelig aktør innen sjølogistikk.",
  desc_en="A refined logo and visual expression for a modern, reliable player in maritime logistics.",
  oppdrag="Videreutvikling av logo", oppdrag_en="Logo refinement", bruk="Nettside, presentasjoner, kampanjer og sosiale medier", bruk_en="Website, presentations, campaigns and social media", sted="Sandnes",
  long="Sandnes Havneterminal er et sentralt knutepunkt for sjøtransport og logistikk i regionen, med tjenester innen offshore, cruise, terminaldrift og spesialtransport.\n\nJeg bidro til å videreutvikle virksomhetens logo, i tillegg til å fotografere livet på terminalen. Målet var å formidle Sandnes Havneterminal som en moderne, pålitelig og fremtidsrettet aktør innen sjølogistikk. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="Sandnes Havneterminal is a key hub for shipping and logistics in the region.\n\nI helped refine the company's logo and photographed life at the terminal. The aim was to present Sandnes Havneterminal as a modern, reliable and forward-looking player in maritime logistics. Done while working at Bølgen Media."),
 "norsea": dict(
  desc="Situasjons- og kampanjebilder med fokus på mennesker, logistikk og hverdagen på basene.",
  desc_en="Workplace and campaign photos of people, logistics and daily life at the bases.",
  oppdrag="Situasjonsbilder, kampanjebilder og ansattfoto", oppdrag_en="Workplace, campaign and staff photos", bruk="Nettside og sosiale medier", bruk_en="Website and social media", sted="Stavanger",
  long="Gjennom fotografering har jeg produsert innhold som gir et ekte innblikk i hverdagen på NorSeas baser, fra operasjoner og logistikk til menneskene bak leveransene. Målet har vært å løfte frem bredden i virksomheten og synliggjøre selskapets tjenester på en profesjonell og forståelig måte.\n\nEn viktig del av arbeidet har vært å finne kreative vinklinger som gjør komplekse tjenester og arbeidsprosesser enklere å forstå. Bildematerialet er produsert som en del av innholdsarbeidet til Facebook og LinkedIn. Fotooppdraget ble gjennomført som en del av mitt arbeid i Bølgen Media.",
  long_en="Photography that gives a real look at daily life on NorSea's bases, from operations and logistics to the people behind the deliveries.\n\nA key part of the work was finding creative angles that make complex services easier to understand. The images were made for content on Facebook and LinkedIn. Done while working at Bølgen Media."),
 "scantech": dict(
  desc="En variert bildeserie med fokus på mennesker, teknologi og industrielle arbeidsmiljøer.",
  desc_en="A varied series on people, technology and industrial workplaces.",
  oppdrag="Situasjonsbilder og kampanjebilder", oppdrag_en="Workplace and campaign photos", bruk="Nettside, sosiale medier og markedsmateriell", bruk_en="Website, social media and marketing material", sted="Stavanger",
  long="Situasjons- og kampanjebilder for Scan Tech som en del av et større samarbeid innen markedsføring og visuell kommunikasjon. Jeg har produsert bilder fra blant annet Bore- og riggkonferansen, selskapets produksjonslinje, fasiliteter og ulike tekniske enheter.\n\nBildematerialet inngår i et større samarbeid hvor jeg også har jobbet med innholdsproduksjon, markedsføring på LinkedIn og grafisk utforming av kampanjemateriell. Fotografiene brukes aktivt på nettside, i sosiale medier, på messer og i trykksaker.",
  long_en="Workplace and campaign photos for Scan Tech as part of a wider collaboration in marketing and visual communication, from the drilling conference to the production line and technical units.\n\nThe collaboration also included content production, LinkedIn marketing and campaign design. The photos are used on the website, social media, at trade fairs and in print."),
 "objektsikring": dict(
  desc="Fagfolk i arbeid: håndverk, kompetanse og arbeidsprosesser, fotografert på Tjelta.",
  desc_en="Skilled people at work: craft, expertise and processes, photographed at Tjelta.",
  oppdrag="Bedrifts- og situasjonsfotografering, flyers", oppdrag_en="Business and workplace photography, flyers", bruk="Nettside og intern og ekstern kommunikasjon", bruk_en="Website and internal and external communication", sted="Tjelta, Rogaland",
  long="Objektsikring AS leverer løsninger innen områdesikring, blant annet gjerder, porter og sikkerhetsløsninger. Fotograferingen ble gjennomført på Tjelta, med fokus på å dokumentere de ansatte i naturlige arbeidssituasjoner, praktisk håndverk og samarbeid.\n\nI tillegg har jeg jobbet med grafisk design og utforming av flyers som presenterer bedriftens tjenester. Resultatet er en troverdig bildebank kombinert med grafisk materiell. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="Objektsikring AS supplies perimeter security such as fences, gates and security solutions. I documented the team in real working situations at Tjelta: hands-on craft and collaboration.\n\nI also designed flyers presenting their services. The result is a credible image bank alongside printed material. Done while working at Bølgen Media."),
 "mossiges-minde": dict(
  desc="Mennesker, aktiviteter og fellesskap på en sosial møteplass for seniorer i Sandnes.",
  desc_en="People, activities and community at a social meeting place for seniors in Sandnes.",
  oppdrag="Situasjonsbilder, interiør og portretter", oppdrag_en="Workplace, interior and portrait photography", bruk="Nettside, sosiale medier og kampanjemateriell", bruk_en="Website, social media and campaign material", sted="Sandnes, Rogaland",
  long="Mossiges Minde er en sosial møteplass for seniorer over 60 år, med fokus på aktivitet, forebyggende helsearbeid, trygghet og fellesskap.\n\nBildeserien kombinerer naturlige situasjoner fra aktivitetene, portretter av ansatte og interiørbilder som gjenspeiler den inkluderende atmosfæren. Målet var å synliggjøre mangfoldet av aktiviteter, samtidig som bildene formidler trygghet, livsglede og tilhørighet. Arbeidet ble utført som en del av mitt arbeid i Bølgen Media.",
  long_en="Mossiges Minde is a social meeting place for people over 60, focused on activity, preventive health, safety and community.\n\nThe series combines real moments from the activities, staff portraits and interiors that reflect the welcoming atmosphere, showing joy, safety and belonging. Done while working at Bølgen Media."),
 "smiaa": dict(
  desc="Menneskene, håndverket og produksjonsmiljøet hos en maskineringsbedrift i Randaberg.",
  desc_en="The people, craft and production floor of a machining company in Randaberg.",
  oppdrag="Situasjonsbilder og ansattfoto", oppdrag_en="Workplace and staff photos", bruk="Nettside, sosiale medier og kampanjemateriell", bruk_en="Website, social media and campaign material", sted="Randaberg, Rogaland",
  long="SMIAA spesialiserer seg på maskinering og mekanisk produksjon, med presisjon, kvalitet og effektivitet i sentrum.\n\nGjennom autentiske situasjonsbilder dokumenterte jeg de ansatte i arbeid, maskinparken og ulike deler av produksjonsprosessen, i tillegg til ansattportretter. Målet var en helhetlig bildebank som formidler kompetanse, arbeidsmiljø og fokus på kvalitet. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="SMIAA specialises in machining and mechanical production, where precision and quality come first.\n\nI documented the team at work, the machinery and the production process, plus staff portraits, to build an image bank that shows their skill and work environment. Done while working at Bølgen Media."),
 "private-cruise": dict(
  desc="Eksklusive yachtopplevelser, mennesker og den spektakulære naturen i Ryfylke.",
  desc_en="Exclusive yacht experiences, people and the spectacular Ryfylke fjords.",
  oppdrag="Reiselivs- og situasjonsbilder, brosjyrer og plakater", oppdrag_en="Travel and lifestyle photography, brochures and posters", bruk="Nettside, sosiale medier og kampanjemateriell", bruk_en="Website, social media and campaign material", sted="Lysefjorden og Ryfylke",
  long="Private Cruise tilbyr private yachtcruise i noen av Vestlandets mest spektakulære fjordområder, blant annet Lysefjorden og Preikestolen.\n\nFotograferingen ble gjennomført under en båttur i Ryfylke, med gjester som nyter opplevelsen, sosiale øyeblikk om bord og fjordlandskapet. I tillegg bidro jeg med grafisk design av brosjyrer og plakater. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="Private Cruise offers private yacht trips in some of western Norway's most spectacular fjords, including Lysefjorden and Preikestolen.\n\nI photographed guests enjoying the trip, social moments on board and the landscape, and designed brochures and posters. Done while working at Bølgen Media."),
 "electrocompaniet": dict(
  desc="Stilrene produktbilder og stemningsfulle miljøbilder av eksklusive norske HiFi-produkter.",
  desc_en="Clean product shots and atmospheric lifestyle images of premium Norwegian hi-fi.",
  oppdrag="Produkt- og miljøfotografering", oppdrag_en="Product and lifestyle photography", bruk="Nettside, kampanjer, flyers, plakater og rollups", bruk_en="Website, campaigns, flyers, posters and roll-ups", sted="Sandnes",
  long="Electrocompaniet er en norsk produsent av eksklusive HiFi-produkter med over 40 års historie, eksportert til mer enn 50 land.\n\nGjennom nøye komponerte produktbilder ønsket jeg å synliggjøre de karakteristiske detaljene og den høye kvaliteten. I tillegg fotograferte jeg produktene i ulike miljøer for å vise hvordan de passer inn i moderne interiører. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="Electrocompaniet is a Norwegian maker of premium hi-fi with over 40 years of history, exported to more than 50 countries.\n\nCarefully composed product shots bring out the details and quality, and lifestyle images show the products in modern interiors. Done while working at Bølgen Media."),
 "bondenes": dict(
  desc="Arbeidsklær og produkter i bruk, i naturlige og landlige omgivelser.",
  desc_en="Workwear and products in use, in natural rural settings.",
  oppdrag="Produkt- og situasjonsfotografering", oppdrag_en="Product and lifestyle photography", bruk="Nettside, sosiale medier og kampanjemateriell", bruk_en="Website, social media and campaign material", sted="Sandnes, Rogaland",
  long="Bøndenes Innkjøpslag er et samvirkeforetak og en butikk i Sandnes med produkter innen landbruk, arbeidsklær, hage og fritid.\n\nGjennom planlagte situasjonsbilder, produktdetaljer og stemningsbilder viste jeg produktene i bruk og fremhevet funksjonalitet og kvalitet, i en atmosfære som gjenspeiler tilknytningen til landbruk og friluftsliv. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="Bøndenes Innkjøpslag is a cooperative and store in Sandnes for farming, workwear, garden and outdoor products.\n\nPlanned lifestyle shots, product details and mood images show the products in use, rooted in farming and outdoor life. Done while working at Bølgen Media."),
 "enigma": dict(
  desc="Mat- og interiørbilder som får frem smakene og atmosfæren hos Enigma på Bryne.",
  desc_en="Food and interior photos that capture the flavours and atmosphere of Enigma in Bryne.",
  oppdrag="Mat-, produkt- og interiørfotografering", oppdrag_en="Food, product and interior photography", bruk="Nettside, sosiale medier og kampanjemateriell", bruk_en="Website, social media and campaign material", sted="Bryne, Rogaland",
  long="Enigma er en restaurant i hjertet av Bryne med meksikansk streetfood og burgere. Det som startet som en foodtruck er i dag en restaurant med tydelig identitet.\n\nJeg fotograferte rettene med fokus på farger, teksturer og detaljer, og interiøret for å formidle atmosfæren. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="Enigma is a restaurant in central Bryne serving Mexican street food and burgers, grown from a food truck into a place with a clear identity.\n\nI photographed the dishes with a focus on colour, texture and detail, and the interior to capture the atmosphere. Done while working at Bølgen Media."),
 "fomo-interior": dict(
  desc="Møterom med særpreg og personlighet, fotografert for nettside, app og sosiale medier.",
  desc_en="Meeting rooms with character, photographed for the website, app and social media.",
  oppdrag="Interiørfotografering", oppdrag_en="Interior photography", bruk="Nettside, app og sosiale medier", bruk_en="Website, app and social media", sted="FOMO Works, Sandnes",
  long="FOMO Works er et moderne kontor- og næringsbygg som kombinerer kreative arbeidsmiljøer med inspirerende møteplasser.\n\nJeg fotograferte samtlige større møterom i første etasje. Gjennom bevisst bruk av lys, perspektiv og komposisjon fremhevet jeg utforming, materialvalg, farger og atmosfære, samtidig som hvert rom beholdt sin egen karakter. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="FOMO Works is a modern office building combining creative workspaces with inspiring meeting places.\n\nI photographed all the larger meeting rooms on the ground floor, using light, perspective and composition to show the design, materials and atmosphere of each room. Done while working at Bølgen Media."),
 "fomo-works": dict(
  desc="Salgsprospekt og trykksaker som presenterer byggets lokaler, fasiliteter og muligheter.",
  desc_en="A sales prospectus and print presenting the building's spaces, facilities and possibilities.",
  oppdrag="Salgsprospekt, grafisk design og foto", oppdrag_en="Sales prospectus, graphic design and photography", bruk="Salgsprospekt, nettside og presentasjoner", bruk_en="Sales prospectus, website and presentations", sted="Forus, Sandnes",
  long="FOMO Works er et moderne kontor- og næringsbygg på Forus, utviklet for å samle bedrifter, gründere og kreative fagmiljøer under samme tak.\n\nJeg hadde ansvar for både fotografering og grafisk design av et salgsprospekt som skulle presentere byggets lokaler, fasiliteter og muligheter. Målet var et visuelt tiltalende og informativt prospekt som fremhever FOMOs særpreg og konsept. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="FOMO Works is a modern office building at Forus, made to bring companies, founders and creative people under one roof.\n\nI was responsible for both the photography and the graphic design of a sales prospectus presenting the spaces and facilities, highlighting FOMO's character and concept. Done while working at Bølgen Media."),
 "kompaniet": dict(
  desc="Romlige kvaliteter, materialvalg og farger i flere av Kompaniets interiørprosjekter.",
  desc_en="Space, materials and colour across several of Kompaniet's interior projects.",
  oppdrag="Interiørfotografering", oppdrag_en="Interior photography", bruk="Nettside og sosiale medier", bruk_en="Website and social media", sted="UiS, ZIP 4020 og Manesjen",
  long="Oppdraget omfattet fotografering av flere av Kompaniets prosjekter, blant annet UiS, ZIP 4020 og Manesjen hos Sirkus Renaa.\n\nFotograferingen kombinerte oversiktsbilder med detaljerte motiver for å formidle både helheten og de visuelle kvalitetene i hvert prosjekt, slik at hvert av dem beholder sin egen identitet og atmosfære. Arbeidet ble utført da jeg jobbet hos Adsign Ideutvikling AS.",
  long_en="Photography of several of Kompaniet's projects, including UiS, ZIP 4020 and Manesjen at Sirkus Renaa.\n\nWide shots and close details show both the whole and the qualities of each space, so every project keeps its own identity. Done while working at Adsign Ideutvikling AS."),
 "serviceforum": dict(
  desc="Faglig engasjement og stemning på en studentdrevet konferanse om fremtidens service.",
  desc_en="Engagement and atmosphere at a student-run conference on the future of service.",
  oppdrag="Konferansefotografering", oppdrag_en="Conference photography", bruk="LinkedIn, sosiale medier og digital markedsføring", bruk_en="LinkedIn, social media and digital marketing", sted="Stavanger",
  long="Serviceforum er en studentdrevet konferanse som samler studenter og næringsliv rundt temaet «Fremtidens service».\n\nMålet var å fange det faglige engasjementet, atmosfæren og de naturlige øyeblikkene under konferansen, og skape en variert bildeserie til bruk i digital markedsføring og sosiale medier. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="Serviceforum is a student-run conference bringing students and business together around the future of service.\n\nThe aim was to capture the engagement, atmosphere and natural moments for use in digital marketing and social media. Done while working at Bølgen Media."),
 "otd25": dict(
  desc="Mennesker, aktivitet og nettverksbygging under OTD 2025 i Stavanger.",
  desc_en="People, activity and networking at OTD 2025 in Stavanger.",
  oppdrag="Eventfotografering", oppdrag_en="Event photography", bruk="LinkedIn, sosiale medier og digital markedsføring", bruk_en="LinkedIn, social media and digital marketing", sted="Stavanger",
  long="OTD er en møteplass for energibransjen, hvor bedrifter og fagpersoner samles for å presentere teknologi og bygge relasjoner.\n\nPå oppdrag for ShowOff fotograferte jeg arrangementet med en dokumentarisk tilnærming, med fokus på autentiske øyeblikk, menneskelige møter og atmosfæren. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="OTD is a meeting place for the energy industry, where companies present technology and build relationships.\n\nFor ShowOff I documented the event with a documentary approach, focusing on real moments, encounters and atmosphere. Done while working at Bølgen Media."),
 "ons-afterparty": dict(
  desc="Neodrill x Xait Energy Lounge under ONS 2026: samtaler, konsert og god stemning.",
  desc_en="Neodrill x Xait Energy Lounge at ONS 2026: conversations, live music and a great atmosphere.",
  oppdrag="Event- og konsertfotografering", oppdrag_en="Event and concert photography", bruk="LinkedIn, sosiale medier og digital markedsføring", bruk_en="LinkedIn, social media and digital marketing", sted="Stavanger",
  long="Neodrill og Xait inviterte kunder, samarbeidspartnere og bransjefolk til Energy Lounge under ONS 2026, en sosial møteplass for nye relasjoner og gode samtaler.\n\nJeg dokumenterte atmosfæren, de menneskelige møtene og de spontane øyeblikkene. Målet var å formidle verdien av relasjonene som skapes når bransjen samles utenfor de formelle rammene. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="Neodrill and Xait invited clients, partners and industry people to the Energy Lounge during ONS 2026, a relaxed place for new connections.\n\nI documented the atmosphere, the encounters and the spontaneous moments, showing the value of relationships built outside the formal setting. Done while working at Bølgen Media."),
 "jaerenkaffiglede": dict(
  desc="Adventskalender med en hovedeske og 24 esker, inspirert av kaffens opprinnelse.",
  desc_en="An advent calendar of one main box and 24 small boxes, inspired by where coffee comes from.",
  oppdrag="Emballasjedesign og produktfoto", oppdrag_en="Packaging design and product photography", bruk="Butikk, nettside og sosiale medier", bruk_en="Retail, website and social media", sted="Jæren",
  long="Jæren Kaffi Glede er et kaffebrenneri på Jæren med lidenskap for kvalitetskaffe og gode råvarer.\n\nJeg hadde ansvar for emballasjedesignet til adventskalenderen, bestående av en hovedeske og 24 individuelle esker. Konseptet er inspirert av kaffens opprinnelse, med håndtegnede illustrasjoner, organiske teksturer og en fargepalett som gradvis beveger seg fra kjølige vintertoner til varme julefarger. Jeg har også utviklet påskekalenderen for 2026, åtte bokser som sammen danner en større illustrasjon, og fotografert produktene.",
  long_en="Jæren Kaffi Glede is a coffee roastery on Jæren with a passion for quality coffee.\n\nI designed the advent calendar packaging: one main box and 24 small boxes, inspired by coffee's origins, with hand-drawn illustrations, organic textures and a palette moving from cool winter tones to warm Christmas colours. I also designed the 2026 Easter calendar, eight boxes forming one larger illustration, and photographed the products."),
 "fjordxplore": dict(
  desc="Logo, visuell identitet og bilder for et transport- og opplevelsesselskap i Stavanger-regionen.",
  desc_en="Logo, visual identity and photography for a transport and experience company near Stavanger.",
  oppdrag="Merkevarebygging, logodesign og foto", oppdrag_en="Branding, logo design and photography", bruk="Nettside og sosiale medier", bruk_en="Website and social media", sted="Stavanger",
  long="Et større samarbeid innen merkevarebygging og visuell kommunikasjon for Fjord Xplore, med logodesign og visuell identitet.\n\nBildeserien viser selskapets transporttjenester, mennesker og kjente destinasjoner i Stavanger-regionen, blant annet Sola, Hafrsfjord og Stavanger sentrum, og formidler komfort, eksklusivitet og opplevelser. Arbeidet ble utført da jeg jobbet hos Bølgen Media.",
  long_en="A wider branding and visual communication collaboration for Fjord Xplore, including the logo and visual identity.\n\nThe photography shows their transport services, people and well-known destinations around Stavanger, conveying comfort, exclusivity and experiences. Done while working at Bølgen Media."),
 "par": dict(
  desc="Kreativ parfotografering med farget lys, silhuetter, røyk og vann.",
  desc_en="Creative couple portraits with coloured light, silhouettes, smoke and water.",
  oppdrag="Parfotografering og kreativ lyssetting", oppdrag_en="Couple portraits and creative lighting",
  long="I denne bildeserien ønsket jeg å utforske hvordan kreativ lyssetting kan formidle nærhet og følelser uten at ansiktsuttrykkene nødvendigvis er synlige.\n\nGjennom rim light, farget lys, røyk og vann skapte jeg dybde, bevegelse og et filmatisk uttrykk. Målet var å utfordre det tradisjonelle parportrettet og bruke lys som et historiefortellende virkemiddel.",
  long_en="In this series I explored how creative lighting can convey closeness and emotion without faces being fully visible.\n\nRim light, coloured light, smoke and water add depth, movement and a cinematic feel, using light itself to tell the story."),
 "benedicte-isak": dict(
  desc="Romantiske bryllupsportretter i frodige, grønne omgivelser.",
  desc_en="Romantic wedding portraits in lush green surroundings.",
  oppdrag="Bryllups- og portrettfotografering", oppdrag_en="Wedding and portrait photography",
  long="Under portrettfotograferingen av Benedicte og Isak ønsket jeg å kombinere et romantisk og kunstnerisk uttrykk med naturlige øyeblikk som gjenspeiler parets personligheter.\n\nMed blomstrende omgivelser og mykt lys skapte jeg en romantisk og eventyrlig atmosfære, med klassiske portretter, lekne øyeblikk og bevegelse.",
  long_en="With Benedicte and Isak I combined a romantic, artistic look with natural moments that reflect who they are.\n\nBlossoming surroundings and soft light created a fairytale atmosphere, mixing classic portraits with playful moments and movement."),
 "max-eileen": dict(
  desc="Personlige bryllupsportretter med lekenhet, nærhet og et snev av western.",
  desc_en="Personal wedding portraits with playfulness, closeness and a touch of western style.",
  oppdrag="Bryllups- og portrettfotografering", oppdrag_en="Wedding and portrait photography",
  long="Under bryllupsfotograferingen av Max og Eileen ønsket jeg å fremheve parets personligheter, kjemi og lekne samspill, i en avslappet atmosfære hvor latter og nærhet fikk prege bildene.\n\nDen kreative tilnærmingen kombinerte moderne bryllupsestetikk med elementer inspirert av western- og cowboystilen, som gjenspeiler parets personlige stil.",
  long_en="With Max and Eileen I wanted their personalities and playful chemistry to lead, in a relaxed setting full of laughter and closeness.\n\nModern wedding aesthetics met elements of western and cowboy style that reflect their own taste."),
}

# Design projects grouped into Elisabet's service categories (used by the category chips)
GRP = {"Visuell identitet": ("Identitet og logo", "Identity and logo"), "Logo": ("Identitet og logo", "Identity and logo"),
       "App og identitet": ("Identitet og logo", "Identity and logo"), "Emballasje": ("Emballasje", "Packaging"),
       "Utstillingsdesign": ("Utstilling og stand", "Exhibitions and stands"), "Standdesign": ("Utstilling og stand", "Exhibitions and stands"),
       "Trykksak": ("Trykksaker", "Print"), "Platecover": ("Trykksaker", "Print"), "Nettside": ("Digitalt", "Digital"),
       "Materialdesign": ("Konsept og materialer", "Concept and materials")}

# Categories per project, from Elisabet's own descriptions. A project can sit in several
# categories, and in both worlds when the job covered design and photo.
DLAB = {"id": ("Identitet og logo", "Identity and logo"), "pack": ("Emballasje", "Packaging"),
        "exhib": ("Utstilling og stand", "Exhibitions and stands"), "print": ("Trykksaker", "Print"),
        "concept": ("Konsept og materialer", "Concept and materials"), "brand": ("Merkevarebygging", "Branding")}
DTAGS = {"bolgen": ["id", "brand"], "jaerenkaffiglede": ["pack"], "sandnes-havneterminal": ["id", "brand"],
         "not-so-far": ["exhib", "print", "brand"], "ma-exhibition": ["exhib", "print", "brand"],
         "otd-energy": ["exhib"], "beyond-sight": ["exhib"], "fomo-works": ["print"], "sart": ["concept"],
         "pluggi": ["id"], "tyee": ["id"], "ung-kreft": ["pack"], "fjordxplore": ["id", "print", "brand"],
         "kombucha-leather": ["concept"], "tilbring": ["id", "brand"], "aud-horpestad": ["id", "print"],
         "bemba": ["id"], "catharina": ["id"], "knut-roertveit": ["print"], "diego-barretta": ["id"],
         # photo jobs that also included design work
         "objektsikring": ["print"], "private-cruise": ["print"], "scantech": ["print"]}
# design jobs that also included photography (photo category)
FTAGS = {"jaerenkaffiglede": ("Produktbilder", "Product"), "fjordxplore": ("Situasjonsbilder", "Workplace")}

src = DATA.read_text(encoding="utf-8")
head, body = src.split("window.EE_PROJECTS = ", 1)
data = json.loads(body.strip().rstrip(";"))
for p in data:
    if p["cat"] in CAT and p["world"] == "foto":
        p["cat"], p["cat_en"] = CAT[p["cat"]]
    p.pop("year", None)
    if p["world"] == "design" and p["cat"] in GRP:
        p["grp"], p["grp_en"] = GRP[p["cat"]]
    if p["slug"] in P:
        p.update(P[p["slug"]])
    if p["slug"] == "tilbring":
        p["cat"], p["cat_en"] = "Visuell identitet og nettside", "Visual identity and website"
    tags = {}
    if p["slug"] in DTAGS:
        k = DTAGS[p["slug"]]
        tags["design"] = ([DLAB[x][0] for x in k], [DLAB[x][1] for x in k])
    if p["world"] == "foto":
        tags["foto"] = ([p["cat"]], [p["cat_en"]])
    if p["slug"] in FTAGS:
        tags["foto"] = ([FTAGS[p["slug"]][0]], [FTAGS[p["slug"]][1]])
    p["tags"] = {w: v[0] for w, v in tags.items()}
    p["tags_en"] = {w: v[1] for w, v in tags.items()}
    p.pop("grp", None); p.pop("grp_en", None)
DATA.write_text(head + "window.EE_PROJECTS = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
print("updated", sum(p["slug"] in P for p in data), "projects")
