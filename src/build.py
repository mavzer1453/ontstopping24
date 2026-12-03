#!/usr/bin/env python3
"""Generator voor ontstopping24.be.
python3 build.py prod     -> out/      (schone URL's, voor de echte site)
python3 build.py preview  -> preview/  (relatieve links naar index.html, voor het voorbeeld)
"""
import json, math, os, shutil, sys
from html import escape as e

MODE = sys.argv[1] if len(sys.argv) > 1 else "prod"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out" if MODE == "prod" else "preview")
SITE = "https://ontstopping24.be"
TODAY = "2026-11-29"

NAME = "Ontstopping24"
TEL_SHOW = "0483 39 94 64"
TEL = "+32483399464"
WA = "https://wa.me/32483399464"
STREET, PC, TOWN = "Brugsesteenweg 56", "8531", "Harelbeke"
VAT_SHOW = "BE 1012.722.956"
VAT = "BE1012722956"

# --------------------------------------------------------------------------
# Diensten
# --------------------------------------------------------------------------
SERVICES = [
 dict(key="wc", icon="wc",
  nl=dict(slug="wc-ontstoppen", name="WC ontstoppen", h1="WC ontstoppen, dag en nacht",
   title="WC ontstoppen 24/7 – Oost- & West-Vlaanderen | Ontstopping24",
   desc="Verstopt toilet? Ontstopping24 ontstopt je wc 24/7 in Oost- en West-Vlaanderen en Mons. Zonder agressieve chemicaliën. Bel 0483 39 94 64.",
   short="Toilet loopt niet meer door of het water stijgt? We maken de afvoer snel weer vrij.",
   intro=["Een verstopt toilet kan niet wachten. Loopt het water niet meer weg, stijgt het tot aan de rand of hoor je borrelende geluiden in de afvoer? Ontstopping24 komt 24 uur per dag, 7 dagen per week langs in Oost-Vlaanderen, West-Vlaanderen en de regio Mons.",
          "We zoeken eerst waar de verstopping precies zit. Daarna maken we de afvoer vrij met professioneel materiaal, zonder agressieve chemische middelen die je leidingen en dichtingen aantasten."],
   causes=["Te veel toiletpapier of vochtige doekjes", "Maandverband, wattenstaafjes of luiers", "Kalkaanslag in de afvoerbuis", "Een verstopping verder in de riolering"],
   faq=[("Mag ik zelf een chemische ontstopper gebruiken?", "Liever niet. Chemische middelen lossen een prop papier of doekjes zelden op en kunnen leidingen en dichtingen beschadigen. Een rubberen ontstopper proberen kan wel; helpt dat niet, bel ons dan."),
        ("Mijn wc raakt steeds opnieuw verstopt. Wat nu?", "Dan zit de oorzaak meestal dieper in de afvoer of de riolering. Met een hogedrukreiniging spoelen we de volledige leiding schoon, zodat het probleem niet terugkomt.")]),
  fr=dict(slug="debouchage-wc", name="Débouchage WC", h1="Débouchage WC, jour et nuit",
   title="Débouchage WC 24h/24 – Mons et région | Ontstopping24",
   desc="Toilettes bouchées ? Ontstopping24 débouche vos WC 24h/24 et 7j/7 à Mons et dans la région, sans produits chimiques agressifs. Appelez le 0483 39 94 64.",
   short="La chasse ne s'évacue plus ou l'eau monte ? Nous libérons rapidement l'évacuation.",
   intro=["Des toilettes bouchées, ça ne peut pas attendre. L'eau ne s'évacue plus, monte jusqu'au bord ou vous entendez des gargouillements ? Ontstopping24 intervient 24h/24 et 7j/7 à Mons et dans la région, ainsi qu'en Flandre-Occidentale et Orientale.",
          "Nous localisons d'abord l'endroit exact du bouchon. Ensuite, nous libérons l'évacuation avec du matériel professionnel, sans produits chimiques agressifs qui abîment vos canalisations et vos joints."],
   causes=["Trop de papier toilette ou de lingettes", "Protections hygiéniques, cotons-tiges ou couches", "Dépôts de calcaire dans la conduite", "Un bouchon plus loin dans l'égout"],
   faq=[("Puis-je utiliser un déboucheur chimique ?", "Mieux vaut éviter. Les produits chimiques dissolvent rarement un bouchon de papier ou de lingettes et peuvent abîmer les tuyaux et les joints. Une ventouse, oui ; si cela ne suffit pas, appelez-nous."),
        ("Mes toilettes se bouchent régulièrement. Que faire ?", "La cause se trouve souvent plus loin dans l'évacuation ou l'égout. Un hydrocurage nettoie toute la conduite pour que le problème ne revienne pas.")])),
 dict(key="septic", icon="septic",
  nl=dict(slug="septische-put-ontstoppen", name="Septische put ontstoppen", h1="Septische put ontstoppen",
   title="Septische put ontstoppen 24/7 | Ontstopping24",
   desc="Septische put verstopt, geurhinder of water dat terugloopt? Ontstopping24 ontstopt en spoelt de leidingen van je septische put, 24/7. Bel 0483 39 94 64.",
   short="Geurhinder, terugstromend water of een trage afvoer in het hele huis? We pakken het aan.",
   intro=["Een septische put die niet meer goed afvoert, merk je snel: geurhinder, water dat terugloopt in douche of wc, en afvoeren die in het hele huis traag worden. Ontstopping24 ontstopt de aan- en afvoerleidingen van je septische put, dag en nacht.",
          "Met hogedruk spoelen we de leidingen tussen woning en put grondig schoon, zodat het afvalwater weer vrij kan stromen."],
   causes=["Vet en etensresten uit de keuken", "Vochtige doekjes en ander afval dat niet in de wc hoort", "Wortels die in de leidingen groeien", "Een put die te lang niet geledigd werd"],
   faq=[("Hoe weet ik of mijn septische put verstopt is?", "Typische signalen zijn een rioolgeur in of rond het huis, borrelende afvoeren, water dat terugloopt en natte plekken rond de put."),
        ("Hoe voorkom ik problemen met mijn septische put?", "Gooi geen vet, doekjes of hygiënische producten weg via afvoer of wc en laat de put regelmatig nakijken. Hoe vaak hangt af van de grootte van de put en het aantal bewoners.")]),
  fr=dict(slug="debouchage-fosse-septique", name="Débouchage fosse septique", h1="Débouchage de fosse septique",
   title="Débouchage fosse septique 24h/24 – Mons | Ontstopping24",
   desc="Fosse septique bouchée, mauvaises odeurs ou eau qui remonte ? Ontstopping24 débouche et rince les conduites de votre fosse 24h/24. Appelez le 0483 39 94 64.",
   short="Odeurs, eau qui remonte ou évacuations lentes dans toute la maison ? Nous intervenons.",
   intro=["Une fosse septique qui n'évacue plus correctement se remarque vite : mauvaises odeurs, eau qui remonte dans la douche ou les WC, évacuations lentes dans toute la maison. Ontstopping24 débouche les conduites d'arrivée et de sortie de votre fosse septique, jour et nuit.",
          "Grâce à la haute pression, nous rinçons à fond les conduites entre la maison et la fosse pour que les eaux usées s'écoulent à nouveau librement."],
   causes=["Graisses et restes alimentaires de la cuisine", "Lingettes et autres déchets jetés dans les WC", "Racines qui pénètrent dans les conduites", "Une fosse qui n'a pas été vidangée depuis longtemps"],
   faq=[("Comment savoir si ma fosse septique est bouchée ?", "Les signes typiques : odeur d'égout dans ou autour de la maison, gargouillements, eau qui remonte et zones humides autour de la fosse."),
        ("Comment éviter les problèmes de fosse septique ?", "Ne jetez ni graisses, ni lingettes, ni protections hygiéniques dans les évacuations et faites contrôler la fosse régulièrement. La fréquence dépend de sa taille et du nombre d'habitants.")])),
 dict(key="kitchen", icon="sink",
  nl=dict(slug="keuken-gootsteen-ontstoppen", name="Keuken & gootsteen ontstoppen", h1="Keuken en gootsteen ontstoppen",
   title="Gootsteen & keuken ontstoppen 24/7 | Ontstopping24",
   desc="Gootsteen of keukenafvoer verstopt? Ontstopping24 verwijdert vet en resten uit je keukenafvoer, 24/7 in Oost- en West-Vlaanderen en Mons. Bel 0483 39 94 64.",
   short="Water blijft staan in de gootsteen? We verwijderen vet en resten uit de afvoer.",
   intro=["In de keuken ontstaat een verstopping meestal langzaam: vet, olie en etensresten zetten zich vast in de afvoer tot het water blijft staan. Ook de afvoer van vaatwasser of wasmachine kan erdoor geblokkeerd raken.",
          "Ontstopping24 maakt de gootsteen, de sifon en de afvoerleiding weer vrij. Bij een vetlaag die steeds terugkomt, reinigen we de leiding met hogedruk."],
   causes=["Vet en frituurolie die in de leiding stollen", "Koffiedik en etensresten", "Zeepresten en kalk", "Een verstopte afvoer van vaatwasser of wasmachine"],
   faq=[("Waarom raakt mijn gootsteen steeds opnieuw verstopt?", "Meestal zit er een vetlaag in de leiding die telkens nieuwe resten vasthoudt. Een hogedrukreiniging verwijdert die laag volledig."),
        ("Helpt heet water bij een verstopte gootsteen?", "Heet water kan een lichte vetverstopping soms losmaken, maar het vet stolt verderop in de leiding opnieuw. Bij een terugkerend probleem is een grondige reiniging nodig.")]),
  fr=dict(slug="debouchage-evier-cuisine", name="Débouchage évier & cuisine", h1="Débouchage d'évier et de cuisine",
   title="Débouchage évier et cuisine 24h/24 – Mons | Ontstopping24",
   desc="Évier ou évacuation de cuisine bouchés ? Ontstopping24 élimine graisses et résidus de vos canalisations, 24h/24 à Mons et dans la région. 0483 39 94 64.",
   short="L'eau stagne dans l'évier ? Nous éliminons graisses et résidus de l'évacuation.",
   intro=["Dans la cuisine, un bouchon se forme souvent lentement : graisses, huile et restes alimentaires se fixent dans l'évacuation jusqu'à ce que l'eau stagne. L'évacuation du lave-vaisselle ou de la machine à laver peut aussi se bloquer.",
          "Ontstopping24 libère l'évier, le siphon et la conduite d'évacuation. Si une couche de graisse revient sans cesse, nous nettoyons la conduite à haute pression."],
   causes=["Graisse et huile de friture qui figent dans la conduite", "Marc de café et restes alimentaires", "Résidus de savon et calcaire", "Évacuation du lave-vaisselle ou de la machine à laver bouchée"],
   faq=[("Pourquoi mon évier se bouche-t-il sans cesse ?", "En général, une couche de graisse dans la conduite retient de nouveaux résidus. Un hydrocurage l'élimine complètement."),
        ("L'eau chaude aide-t-elle contre un évier bouché ?", "L'eau chaude peut parfois décoller un léger bouchon de graisse, mais celle-ci fige à nouveau plus loin. Si le problème revient, un nettoyage en profondeur s'impose.")])),
 dict(key="shower", icon="shower",
  nl=dict(slug="douche-bad-ontstoppen", name="Douche & bad ontstoppen", h1="Douche en bad ontstoppen",
   title="Douche & bad ontstoppen 24/7 | Ontstopping24",
   desc="Douche of bad loopt traag af of is verstopt? Ontstopping24 verwijdert haren, zeep- en kalkresten, 24/7 in Oost- en West-Vlaanderen en Mons. 0483 39 94 64.",
   short="Douche of bad loopt traag af? We verwijderen haren, zeep en kalk uit de afvoer.",
   intro=["Haren, zeep en kalk vormen samen een taaie prop in de afvoer van je douche of bad. Eerst loopt het water trager weg, uiteindelijk sta je met je voeten in het water.",
          "Ontstopping24 reinigt de sifon en de afvoerleiding van douche, bad en lavabo, zodat alles weer vlot afloopt."],
   causes=["Haren die zich ophopen in de sifon", "Zeep- en shampooresten", "Kalkaanslag", "Een verstopping verder in de afvoerleiding"],
   faq=[("Mijn douche loopt traag af. Is dat al een verstopping?", "Ja, dat is meestal het begin. Hoe sneller je het laat oplossen, hoe kleiner de kans dat de afvoer volledig dichtslibt."),
        ("Hoe voorkom ik een verstopte douche?", "Gebruik een haarzeefje in het putje en maak de sifon af en toe schoon.")]),
  fr=dict(slug="debouchage-douche-baignoire", name="Débouchage douche & baignoire", h1="Débouchage de douche et de baignoire",
   title="Débouchage douche et baignoire 24h/24 – Mons | Ontstopping24",
   desc="Douche ou baignoire qui s'écoule mal ou bouchée ? Ontstopping24 élimine cheveux, savon et calcaire, 24h/24 à Mons et dans la région. 0483 39 94 64.",
   short="La douche ou la baignoire s'écoule mal ? Nous éliminons cheveux, savon et calcaire.",
   intro=["Cheveux, savon et calcaire forment ensemble un bouchon tenace dans l'évacuation de la douche ou de la baignoire. D'abord l'eau s'écoule plus lentement, puis vous vous retrouvez les pieds dans l'eau.",
          "Ontstopping24 nettoie le siphon et la conduite d'évacuation de la douche, de la baignoire et du lavabo pour que tout s'écoule à nouveau normalement."],
   causes=["Cheveux qui s'accumulent dans le siphon", "Résidus de savon et de shampoing", "Dépôts de calcaire", "Un bouchon plus loin dans la conduite"],
   faq=[("Ma douche s'écoule lentement. Est-ce déjà un bouchon ?", "Oui, c'est généralement le début. Plus vite vous le faites traiter, moins l'évacuation risque de se boucher complètement."),
        ("Comment éviter une douche bouchée ?", "Utilisez un filtre à cheveux et nettoyez le siphon de temps en temps.")])),
 dict(key="jet", icon="jet",
  nl=dict(slug="hogedrukreiniging-riolering", name="Hogedrukreiniging riolering", h1="Hogedrukreiniging van riolering en afvoer",
   title="Hogedrukreiniging riolering 24/7 | Ontstopping24",
   desc="Hardnekkige of terugkerende verstopping? Ontstopping24 reinigt riolering en afvoerleidingen met hogedruk, 24/7 in Oost- en West-Vlaanderen en Mons.",
   short="Hardnekkige verstopping of preventief onderhoud: we spuiten de leidingen schoon.",
   intro=["Met een hogedrukspuiting reinigen we afvoerleidingen en riolering grondig van binnenuit. Een krachtige waterstraal verwijdert vet, slib, kalk en wortelresten over de hele lengte van de leiding, niet alleen op één plek.",
          "Hogedrukreiniging is de oplossing bij hardnekkige of terugkerende verstoppingen, en ook als preventief onderhoud voor woningen, appartementsgebouwen, horeca en bedrijven."],
   causes=["Verstoppingen die steeds terugkomen", "Vet- en slibafzetting in de riolering", "Wortelingroei", "Rioolgeur in huis"],
   faq=[("Is hogedrukreiniging veilig voor mijn leidingen?", "Ja. De druk en de spuitkop worden aangepast aan het soort leiding en de staat ervan."),
        ("Wanneer kies je voor hogedrukreiniging?", "Bij verstoppingen die blijven terugkomen, bij een vetlaag of slib in de leiding, of als onderhoud om problemen te voorkomen.")]),
  fr=dict(slug="hydrocurage-canalisations", name="Hydrocurage canalisations", h1="Hydrocurage des canalisations et égouts",
   title="Hydrocurage canalisations et égouts 24h/24 | Ontstopping24",
   desc="Bouchon tenace ou récurrent ? Ontstopping24 nettoie égouts et canalisations à haute pression, 24h/24 à Mons et dans la région. Appelez le 0483 39 94 64.",
   short="Bouchon tenace ou entretien préventif : nous nettoyons les conduites à haute pression.",
   intro=["Avec l'hydrocurage, nous nettoyons les canalisations et les égouts en profondeur, de l'intérieur. Un puissant jet d'eau élimine graisses, boues, calcaire et racines sur toute la longueur de la conduite, pas seulement à un endroit.",
          "L'hydrocurage est la solution aux bouchons tenaces ou récurrents, et aussi un entretien préventif pour les maisons, immeubles, restaurants et entreprises."],
   causes=["Bouchons qui reviennent sans cesse", "Dépôts de graisse et de boue dans l'égout", "Racines dans les conduites", "Odeur d'égout dans la maison"],
   faq=[("L'hydrocurage est-il sans danger pour mes canalisations ?", "Oui. La pression et la buse sont adaptées au type de conduite et à son état."),
        ("Quand choisir l'hydrocurage ?", "En cas de bouchons récurrents, de graisse ou de boue dans la conduite, ou comme entretien pour éviter les problèmes.")])),
]

# --------------------------------------------------------------------------
# Werkgebied
# --------------------------------------------------------------------------
NL_CITIES = [  # naam, provincie, lat, lon
 ("Harelbeke","West-Vlaanderen",50.855,3.310),("Kortrijk","West-Vlaanderen",50.828,3.265),("Brugge","West-Vlaanderen",51.209,3.224),
 ("Oostende","West-Vlaanderen",51.215,2.927),("Roeselare","West-Vlaanderen",50.946,3.123),("Waregem","West-Vlaanderen",50.889,3.426),
 ("Ieper","West-Vlaanderen",50.851,2.885),("Menen","West-Vlaanderen",50.797,3.120),("Wevelgem","West-Vlaanderen",50.810,3.180),
 ("Izegem","West-Vlaanderen",50.914,3.214),("Tielt","West-Vlaanderen",50.999,3.327),("Torhout","West-Vlaanderen",51.065,3.101),
 ("Knokke-Heist","West-Vlaanderen",51.350,3.266),("Blankenberge","West-Vlaanderen",51.313,3.132),("Poperinge","West-Vlaanderen",50.855,2.726),
 ("Diksmuide","West-Vlaanderen",51.032,2.864),("Veurne","West-Vlaanderen",51.072,2.662),("Kuurne","West-Vlaanderen",50.851,3.284),
 ("Zwevegem","West-Vlaanderen",50.812,3.338),("Deerlijk","West-Vlaanderen",50.853,3.354),("Koksijde","West-Vlaanderen",51.116,2.638),
 ("Middelkerke","West-Vlaanderen",51.185,2.820),("De Panne","West-Vlaanderen",51.099,2.592),
 ("Gent","Oost-Vlaanderen",51.054,3.717),("Aalst","Oost-Vlaanderen",50.937,4.040),("Sint-Niklaas","Oost-Vlaanderen",51.165,4.143),
 ("Dendermonde","Oost-Vlaanderen",51.028,4.101),("Lokeren","Oost-Vlaanderen",51.103,3.993),("Ronse","Oost-Vlaanderen",50.746,3.600),
 ("Oudenaarde","Oost-Vlaanderen",50.845,3.605),("Eeklo","Oost-Vlaanderen",51.186,3.564),("Geraardsbergen","Oost-Vlaanderen",50.773,3.882),
 ("Ninove","Oost-Vlaanderen",50.828,4.025),("Zottegem","Oost-Vlaanderen",50.869,3.811),("Wetteren","Oost-Vlaanderen",51.002,3.882),
 ("Deinze","Oost-Vlaanderen",50.984,3.527),("Zele","Oost-Vlaanderen",51.066,4.040),("Beveren","Oost-Vlaanderen",51.213,4.256),
 ("Merelbeke","Oost-Vlaanderen",51.000,3.750),("Temse","Oost-Vlaanderen",51.124,4.211),("Hamme","Oost-Vlaanderen",51.100,4.135),
 ("Lochristi","Oost-Vlaanderen",51.096,3.830),("Evergem","Oost-Vlaanderen",51.110,3.710),("Maldegem","Oost-Vlaanderen",51.207,3.443),
]
FR_CITIES = [
 ("Mons","Hainaut",50.454,3.952),("Saint-Ghislain","Hainaut",50.448,3.819),("Quaregnon","Hainaut",50.440,3.865),
 ("Frameries","Hainaut",50.409,3.896),("Boussu","Hainaut",50.434,3.795),("Colfontaine","Hainaut",50.408,3.850),
 ("Jurbise","Hainaut",50.530,3.910),("Quévy","Hainaut",50.355,3.945),
]
MONS_SECTIONS = ["Ciply","Cuesmes","Flénu","Ghlin","Harmignies","Harveng","Havré","Hyon","Jemappes","Maisières","Mesvin",
                 "Nimy","Nouvelles","Obourg","Saint-Denis","Saint-Symphorien","Spiennes","Villers-Saint-Ghislain"]

ALL_OV = [x.strip() for x in """Aalst, Aalter, Assenede, Berlare, Beveren-Kruibeke-Zwijndrecht, Brakel, Buggenhout, Deinze, Denderleeuw, Dendermonde, Destelbergen, Eeklo, Erpe-Mere, Evergem, Gavere, Gent, Geraardsbergen, Haaltert, Hamme, Herzele, Horebeke, Kaprijke, Kluisbergen, Kruisem, Laarne, Lebbeke, Lede, Lierde, Lievegem, Lochristi, Lokeren, Maarkedal, Maldegem, Merelbeke-Melle, Nazareth-De Pinte, Ninove, Oosterzele, Oudenaarde, Ronse, Sint-Gillis-Waas, Sint-Laureins, Sint-Lievens-Houtem, Sint-Martens-Latem, Sint-Niklaas, Stekene, Temse, Waasmunster, Wetteren, Wichelen, Wortegem-Petegem, Zele, Zelzate, Zottegem, Zulte, Zwalm""".split(",")]
ALL_WV = [x.strip() for x in """Alveringem, Anzegem, Ardooie, Avelgem, Beernem, Blankenberge, Bredene, Brugge, Damme, De Haan, De Panne, Deerlijk, Dentergem, Diksmuide, Gistel, Harelbeke, Heuvelland, Hooglede, Houthulst, Ichtegem, Ieper, Ingelmunster, Izegem, Jabbeke, Knokke-Heist, Koekelare, Koksijde, Kortemark, Kortrijk, Kuurne, Langemark-Poelkapelle, Ledegem, Lendelede, Lichtervelde, Lo-Reninge, Menen, Mesen, Middelkerke, Moorslede, Nieuwpoort, Oostende, Oostkamp, Oostrozebeke, Oudenburg, Pittem, Poperinge, Roeselare, Spiere-Helkijn, Staden, Tielt, Torhout, Veurne, Vleteren, Waregem, Wervik, Wevelgem, Wielsbeke, Wingene, Zedelgem, Zonnebeke, Zuienkerke, Zwevegem""".split(",")]
PAGE_ALIAS = {"Beveren-Kruibeke-Zwijndrecht": "Beveren", "Merelbeke-Melle": "Merelbeke"}

def slugify(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii","ignore").decode().lower()
    return "".join(c if c.isalnum() else "-" for c in s).strip("-").replace("--","-")

def nearest(city, pool, n=5):
    _, _, la, lo = city
    d = lambda c: math.hypot((c[2]-la)*111, (c[3]-lo)*70)
    return [c for c in sorted(pool, key=d) if c[0] != city[0]][:n]

# --------------------------------------------------------------------------
# Paden en links
# --------------------------------------------------------------------------
def href(frm, to):
    """frm/to zijn mapjes als '' of 'fr/debouchage-wc/'; anker kan in to."""
    anchor = ""
    if "#" in to:
        to, anchor = to.split("#", 1); anchor = "#" + anchor
    if MODE == "prod":
        return "/" + to + anchor
    depth = frm.count("/")
    return "../" * depth + (to + "index.html" if not to.endswith((".css", ".svg", ".xml")) else to) + anchor

def asset(frm, path):
    return "/" + path if MODE == "prod" else "../" * frm.count("/") + path

def abs_url(path):
    return SITE + "/" + path

# --------------------------------------------------------------------------
# Iconen en illustratie
# --------------------------------------------------------------------------
ICONS = {
 "wc": '<path d="M14 6h12v14H14z"/><path d="M8 20h28c0 9-6 15-14 15h-2c-7 0-12-6-12-15z"/><path d="M16 35l-2 7h18l-2-7"/>',
 "septic": '<path d="M6 16h36"/><rect x="12" y="16" width="24" height="22" rx="4"/><path d="M18 10v6M30 10v6M12 28h24"/>',
 "sink": '<path d="M6 22h36v4c0 7-6 12-13 12H19C12 38 6 33 6 26z"/><path d="M22 22V12c0-3 2-5 5-5h5v5"/><path d="M24 38v6"/>',
 "shower": '<path d="M10 42V10c0-3 2-5 5-5h3c3 0 5 2 5 5v3"/><path d="M15 17h16l-3 6H18z"/><path d="M19 28l-1 4M24 28v4M29 28l1 4M18 36l-1 4M24 36v4M30 36l1 4"/>',
 "jet": '<path d="M4 18h22v12H4z"/><path d="M26 22h6v4h-6"/><path d="M34 18l10-4M34 24h11M34 30l10 4"/>',
}
def icon(k):
    return f'<svg class="ic" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'

LOGO = ('<svg class="logo-mark" viewBox="0 0 32 32" aria-hidden="true"><path d="M16 2C16 2 5 14 5 20.5A11 11 0 0 0 27 20.5C27 14 16 2 16 2Z" fill="#1f5eff"/>'
        '<path d="M11 21a5 5 0 0 0 5 5" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/></svg>')

def scene(label):
    return f'''<svg class="scene" viewBox="0 0 640 470" role="img" aria-label="{e(label)}">
<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f6bff"/><stop offset="1" stop-color="#1846c9"/></linearGradient>
 <linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b2f28"/><stop offset="1" stop-color="#241c17"/></linearGradient>
 <linearGradient id="pipe" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c8d2df"/><stop offset=".5" stop-color="#8d9bb0"/><stop offset="1" stop-color="#5d6b80"/></linearGradient>
 <linearGradient id="van" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dfe6f1"/></linearGradient>
</defs>
<rect width="640" height="320" fill="url(#sky)"/>
<g opacity=".18" fill="#fff"><circle cx="90" cy="70" r="2"/><circle cx="180" cy="40" r="1.6"/><circle cx="300" cy="90" r="1.8"/><circle cx="380" cy="34" r="1.5"/><circle cx="250" cy="150" r="1.4"/></g>
<g transform="translate(540 86)">
 <circle r="52" fill="#fff"/><circle r="52" fill="none" stroke="#e8352b" stroke-width="7"/>
 <g stroke="#0d1b33" stroke-width="3" stroke-linecap="round"><path d="M0-44v8M0 44v-8"/></g>
 <text y="9" text-anchor="middle" font-family="Archivo, Arial, sans-serif" font-weight="800" font-size="27" fill="#0d1b33">24/7</text>
</g>
<g>
 <path d="M40 300V170l85-62 85 62v130z" fill="#f3efe8"/><path d="M28 176l97-72 97 72" fill="none" stroke="#e8352b" stroke-width="12" stroke-linejoin="round"/>
 <rect x="62" y="196" width="40" height="38" rx="3" fill="#ffd66b"/><rect x="148" y="236" width="38" height="64" rx="3" fill="#0d1b33"/>
 <path d="M62 215h40M82 196v38" stroke="#f3efe8" stroke-width="3"/>
</g>
<rect y="296" width="640" height="10" fill="#3fae5a"/>
<rect y="306" width="640" height="164" fill="url(#soil)"/>
<g fill="#4a3c33" opacity=".7"><circle cx="40" cy="340" r="4"/><circle cx="330" cy="330" r="3"/><circle cx="590" cy="450" r="5"/><circle cx="120" cy="455" r="3"/><circle cx="480" cy="335" r="3"/></g>
<rect x="138" y="306" width="22" height="92" fill="url(#pipe)"/>
<rect x="0" y="388" width="640" height="40" rx="4" fill="url(#pipe)"/>
<path d="M0 393h640" stroke="#e4eaf2" stroke-width="2" opacity=".8"/>
<path d="M232 396c10-6 24-4 30 4 8-4 20 0 22 10-2 10-14 14-24 10-10 6-26 2-28-8-6-4-6-12 0-16z" fill="#6b4a2c"/>
<g stroke="#7fd0ff" stroke-width="3" stroke-linecap="round" class="jet">
 <path d="M372 404h-70"/><path d="M372 410h-82"/><path d="M372 416h-70"/><path d="M372 399l-56-6"/><path d="M372 421l-56 6"/>
</g>
<rect x="416" y="306" width="34" height="82" fill="#5d6b80"/><rect x="408" y="296" width="50" height="10" rx="3" fill="#2a3446"/>
<path d="M433 290c0 30 2 60-6 90-6 18-20 24-55 26" fill="none" stroke="#e8352b" stroke-width="7" stroke-linecap="round"/>
<circle cx="372" cy="410" r="6" fill="#0d1b33"/>
<g>
 <path d="M440 214h128c10 0 16 6 20 14l22 32c3 5 4 10 4 15v13c0 6-4 10-10 10H440c-6 0-10-4-10-10v-64c0-6 4-10 10-10z" fill="url(#van)"/>
 <path d="M574 222l26 36h-34c-4 0-6-2-6-6v-30z" fill="#bcd3ff"/>
 <rect x="430" y="262" width="184" height="10" fill="#e8352b"/>
 <text x="446" y="250" font-family="Archivo, Arial, sans-serif" font-weight="800" font-size="17" fill="#0d1b33">Ontstopping24</text>
 <circle cx="468" cy="298" r="20" fill="#0d1b33"/><circle cx="468" cy="298" r="8" fill="#c8d2df"/>
 <circle cx="578" cy="298" r="20" fill="#0d1b33"/><circle cx="578" cy="298" r="8" fill="#c8d2df"/>
</g>
</svg>'''

# --------------------------------------------------------------------------
# Teksten per taal
# --------------------------------------------------------------------------
T = {
 "nl": dict(home="", lang="nl-BE", areas="werkgebied/", contact="contact/", privacy="privacy/",
   nav=[("Diensten","#diensten"),("Werkgebied","werkgebied/"),("Contact","contact/")],
   call="Bel nu", wa="WhatsApp", always="24/7 bereikbaar, ook in het weekend en op feestdagen",
   other_lang=("FR","fr/"), services_h="Onze diensten", more="Meer info",
   foot_services="Diensten", foot_area="Werkgebied", foot_company="Bedrijf",
   vat="Btw", addr_label="Adres", privacy_l="Privacy", breadcrumb_home="Home",
   cta_h="Verstopping? Bel ons nu, dag en nacht.", cta_p="Leg het probleem kort uit aan de telefoon en je weet meteen waar je aan toe bent.",
   faq_h="Veelgestelde vragen", causes_h="Veelvoorkomende oorzaken", steps_h="Zo gaan we te werk",
   steps=[("call","Je belt ons","24/7, ook 's nachts en in het weekend."),("van","Nog dezelfde dag","Onze camionnette vertrekt naar jou."),("door","Tok tok, we zijn er","We zoeken waar de verstopping zit."),("fix","Probleem opgelost","De afvoer loopt weer vrij."),("smile","Blije klant","We controleren alles samen met jou."),("bye","En weg zijn we","Op naar de volgende klant.")],
   areas_h="Werkgebied", areas_p="Ontstopping24 werkt in heel Oost-Vlaanderen en West-Vlaanderen en in de regio Mons.",
   nearby="Ook in de buurt", region_mons="Regio Mons"),
 "fr": dict(home="fr/", lang="fr-BE", areas="fr/zone-intervention/", contact="fr/contact/", privacy="fr/confidentialite/",
   nav=[("Services","fr/#services"),("Zone","fr/zone-intervention/"),("Contact","fr/contact/")],
   call="Appeler", wa="WhatsApp", always="Joignable 24h/24, 7j/7, week-ends et jours fériés compris",
   other_lang=("NL",""), services_h="Nos services", more="En savoir plus",
   foot_services="Services", foot_area="Zone d'intervention", foot_company="Entreprise",
   vat="TVA", addr_label="Adresse", privacy_l="Confidentialité", breadcrumb_home="Accueil",
   cta_h="Un bouchon ? Appelez-nous, jour et nuit.", cta_p="Expliquez brièvement le problème au téléphone et vous savez tout de suite à quoi vous en tenir.",
   faq_h="Questions fréquentes", causes_h="Causes fréquentes", steps_h="Comment ça se passe",
   steps=[("call","Vous nous appelez","24h/24, même la nuit et le week-end."),("van","Le jour même","Notre camionnette se met en route."),("door","Toc toc, nous voilà","Nous localisons le bouchon."),("fix","Problème résolu","L'évacuation s'écoule à nouveau."),("smile","Client satisfait","Nous vérifions tout avec vous."),("bye","Et c'est reparti","En route vers le client suivant.")],
   areas_h="Zone d'intervention", areas_p="Ontstopping24 intervient à Mons et dans toute la région, ainsi qu'en Flandre-Occidentale et Orientale.",
   nearby="Également à proximité", region_mons="Région de Mons"),
}

# --------------------------------------------------------------------------
# Schema.org
# --------------------------------------------------------------------------
BIZ_ID = SITE + "/#bedrijf"
def biz_schema():
    return {"@type": "Plumber", "@id": BIZ_ID, "name": NAME, "url": SITE + "/", "telephone": TEL, "vatID": VAT,
        "logo": SITE + "/assets/logo.svg", "image": SITE + "/assets/logo.svg",
        "address": {"@type": "PostalAddress", "streetAddress": STREET, "postalCode": PC, "addressLocality": TOWN,
                    "addressRegion": "West-Vlaanderen", "addressCountry": "BE"},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "00:00", "closes": "23:59"}],
        "areaServed": [{"@type": "AdministrativeArea", "name": "West-Vlaanderen"}, {"@type": "AdministrativeArea", "name": "Oost-Vlaanderen"},
                       {"@type": "City", "name": "Mons"}],
        "knowsLanguage": ["nl", "fr"], "sameAs": []}

def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": abs_url(p)} for i, (n, p) in enumerate(items)]}

def faq_schema(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

# --------------------------------------------------------------------------
# Paginasjabloon
# --------------------------------------------------------------------------
import hashlib
INDEXNOW_KEY = "4f8c2a91d7e64b3a9c0e15b7a2d84f63"
CSS_V = hashlib.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "style.css"), "rb").read()).hexdigest()[:8]
PAGES = []  # (path, lang) voor de sitemap

def page(path, lang, title, desc, body, alt=None, schema=None, noindex=False):
    t = T[lang]
    alts = ""
    if alt:
        nl_p, fr_p = alt
        alts = (f'<link rel="alternate" hreflang="nl-BE" href="{abs_url(nl_p)}">'
                f'<link rel="alternate" hreflang="fr-BE" href="{abs_url(fr_p)}">'
                f'<link rel="alternate" hreflang="x-default" href="{abs_url(nl_p)}">')
    graph = [biz_schema()] + (schema or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    other_label, other_path = t["other_lang"]
    switch_to = (alt[1] if lang == "nl" else alt[0]) if alt else other_path
    nav = "".join(f'<a href="{href(path, p)}">{e(n)}</a>' for n, p in t["nav"])
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    html = f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{abs_url(path)}">
{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{abs_url(path)}"><meta property="og:locale" content="{t["lang"].replace("-","_")}">
<meta name="theme-color" content="#1f5eff">
<meta name="msvalidate.01" content="494579F9D4800DE4351E0D64DB65EBE1">
<link rel="icon" href="{asset(path, "assets/logo.svg")}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800&family=Inter:wght@400;600&display=swap">
<link rel="stylesheet" href="{asset(path, "assets/style.css")}?v={CSS_V}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">{"Naar de inhoud" if lang=="nl" else "Aller au contenu"}</a>
<div class="topbar"><span class="dot" aria-hidden="true"></span>{e(t["always"])}</div>
<header class="hdr">
 <a class="brand" href="{href(path, t["home"])}">{LOGO}<span>Ontstopping<b>24</b></span></a>
 <nav class="nav">{nav}<a class="lang" href="{href(path, switch_to)}" hreflang="{"fr-BE" if lang=="nl" else "nl-BE"}">{other_label}</a></nav>
 <a class="btn btn-call hdr-call" href="tel:{TEL}">{e(t["call"])} <span>{TEL_SHOW}</span></a>
</header>
<main id="main">
{body}
{cta_band(lang)}
</main>
{footer(path, lang)}
<div class="langhint" id="langhint" hidden><a href="{href(path, switch_to)}" hreflang="{"fr-BE" if lang=="nl" else "nl-BE"}">{"Voir le site en français →" if lang=="nl" else "Bekijk de site in het Nederlands →"}</a><button type="button" aria-label="Sluiten / Fermer">×</button></div>
<script>{{
 const h=document.getElementById('langhint'),want='{"fr" if lang=="nl" else "nl"}';
 let seen=false;try{{seen=localStorage.getItem('lh')}}catch(x){{}}
 const langs=(navigator.languages||[navigator.language||'']).map(l=>(l||'').slice(0,2).toLowerCase());
 if(!seen&&langs[0]===want){{h.hidden=false}}
 h.querySelector('button').addEventListener('click',()=>{{h.hidden=true;try{{localStorage.setItem('lh','1')}}catch(x){{}}}});
 const v=document.querySelector('video.reel');
 if(v&&'IntersectionObserver' in window){{const io=new IntersectionObserver(es=>es.forEach(en=>{{if(en.isIntersecting){{v.play().catch(()=>{{}})}}else{{v.pause()}}}}),{{threshold:.4}});io.observe(v)}}
}}</script>
<div class="mbar"><a class="btn btn-call" href="tel:{TEL}">{e(t["call"])}: {TEL_SHOW}</a><a class="btn btn-wa" href="{WA}" rel="noopener">{t["wa"]}</a></div>
</body>
</html>'''
    dest = os.path.join(OUT, path, "index.html") if path != "404" else os.path.join(OUT, "404.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(html)
    if not noindex:
        PAGES.append(path)

HERO_IMG = "https://images.unsplash.com/photo-1676210134188-4c05dd172f89"
SPLIT_IMG = "https://images.unsplash.com/photo-1676210134190-3f2c0d5cf58d"
def uimg(base, w):
    return f"{base}?auto=format&fit=crop&w={w}&q=70"
def hero_img(base=HERO_IMG, lazy=False):
    srcset = ", ".join(f"{uimg(base, w)} {w}w" for w in (640, 1000, 1400, 1920))
    load = 'loading="lazy"' if lazy else 'fetchpriority="high"'
    return f'<img class="hero-bg" src="{uimg(base, 1400)}" srcset="{srcset}" sizes="100vw" alt="" {load}>'
def sh(title, sub=None):
    return f'<div class="sh"><h2>{e(title)}</h2>' + (f'<p>{e(sub)}</p>' if sub else '') + '</div>'
SUBS = {
 "nl": dict(services="Van een verstopte wc tot een volledig dichtgeslibde riolering: wij lossen het op.",
            steps="Van jouw telefoontje tot een vrije afvoer, zo eenvoudig gaat het.",
            why="Een ontstoppingsdienst waar je op kunt rekenen, dag en nacht.",
            faq="Staat je vraag er niet bij? Bel ons gerust."),
 "fr": dict(services="Des toilettes bouchées à l'égout complètement obstrué : nous réglons le problème.",
            steps="De votre appel à une évacuation libre, c'est aussi simple que ça.",
            why="Un service de débouchage sur lequel vous pouvez compter, jour et nuit.",
            faq="Votre question n'y est pas ? Appelez-nous."),
}

def cta_band(lang):
    t = T[lang]
    return f'''<section class="band cta">{hero_img(SPLIT_IMG, lazy=True)}<div class="wrap cta-in">
 <div><h2>{e(t["cta_h"])}</h2><p>{e(t["cta_p"])}</p></div>
 <div class="cta-btns"><a class="btn btn-call big" href="tel:{TEL}">{e(t["call"])}: {TEL_SHOW}</a><a class="btn btn-wa big" href="{WA}" rel="noopener">{t["wa"]}</a></div>
</div></section>'''

def footer(path, lang):
    t = T[lang]
    svc = "".join(f'<li><a href="{href(path, s[lang]["slug"] + "/" if lang=="nl" else "fr/" + s[lang]["slug"] + "/")}">{e(s[lang]["name"])}</a></li>' for s in SERVICES)
    if lang == "nl":
        big = ["Gent","Brugge","Kortrijk","Oostende","Aalst","Roeselare","Sint-Niklaas"]
        cities = "".join(f'<li><a href="{href(path, "ontstopping-" + slugify(c) + "/")}">Ontstopping {c}</a></li>' for c in big)
        cities += f'<li><a href="{href(path, "debouchage-mons/")}">Débouchage Mons</a></li>'
    else:
        cities = "".join(f'<li><a href="{href(path, "debouchage-" + slugify(c[0]) + "/")}">Débouchage {c[0]}</a></li>' for c in FR_CITIES[:6])
        cities += f'<li><a href="{href(path, "ontstopping-kortrijk/")}">Ontstopping Kortrijk</a></li>'
    cities += f'<li><a href="{href(path, t["areas"])}">{"Alle gemeenten" if lang=="nl" else "Toutes les communes"}</a></li>'
    return f'''<footer class="ftr"><div class="wrap ftr-grid">
 <div><a class="brand" href="{href(path, t["home"])}">{LOGO}<span>Ontstopping<b>24</b></span></a>
  <p>{e(t["always"])}.</p>
  <p><a class="ftr-tel" href="tel:{TEL}">{TEL_SHOW}</a></p></div>
 <div><h3>{t["foot_services"]}</h3><ul>{svc}</ul></div>
 <div><h3>{t["foot_area"]}</h3><ul>{cities}</ul></div>
 <div><h3>{t["foot_company"]}</h3>
  <p>{NAME}<br>{STREET}<br>{PC} {TOWN}<br>{t["vat"]}: {VAT_SHOW}</p>
  <p><a href="{href(path, t["privacy"])}">{t["privacy_l"]}</a> · <a href="{href(path, t["contact"])}">Contact</a></p></div>
</div><p class="wrap copy">© 2026 {NAME}</p></footer>'''

def svc_path(s, lang):
    return s[lang]["slug"] + "/" if lang == "nl" else "fr/" + s[lang]["slug"] + "/"

def services_grid(path, lang, city=None):
    t = T[lang]
    cards = []
    for s in SERVICES:
        d = s[lang]
        name = d["name"] + (f" in {city}" if city and lang == "nl" else (f" à {city}" if city else ""))
        cards.append(f'<a class="card" href="{href(path, svc_path(s, lang))}">{icon(s["icon"])}<h3>{e(name)}</h3><p>{e(d["short"])}</p><span class="more">{t["more"]} →</span></a>')
    cta_t = "Twijfel je?" if lang == "nl" else "Vous hésitez ?"
    cta_p = "Bel ons en leg het probleem kort uit. We zeggen je meteen wat we kunnen doen." if lang == "nl" else "Appelez-nous et décrivez le problème. Nous vous disons tout de suite ce que nous pouvons faire."
    cards.append(f'<a class="card card-cta" href="tel:{TEL}">{mini("call","ic")}<h3>{cta_t}</h3><p>{cta_p}</p><span class="more">{TEL_SHOW} →</span></a>')
    return f'<div class="cards">{"".join(cards)}</div>'

TRACK_ICONS = {
 "call": '<path d="M14 6h6l3 8-4 3c2 4 5 7 9 9l3-4 8 3v6c0 2-2 4-4 4C21 35 9 23 9 10c0-2 2-4 5-4z"/>',
 "van": '<path d="M4 14h22v16H4z"/><path d="M26 19h8l6 6v5H26z"/><circle cx="12" cy="32" r="3.5"/><circle cx="33" cy="32" r="3.5"/>',
 "door": '<path d="M12 42V6h18v36"/><path d="M8 42h28"/><circle cx="25" cy="25" r="1.6"/><path d="M36 14c2 2 2 6 0 8M40 11c4 4 4 10 0 14"/>',
 "fix": '<path d="M28 6a8 8 0 0 0-7 11L8 30a3 3 0 0 0 4 4l13-13a8 8 0 0 0 11-7l-5 3-4-1-1-4z"/>',
 "smile": '<circle cx="22" cy="22" r="16"/><path d="M15 26c2 4 12 4 14 0"/><path d="M16 17v2M28 17v2"/>',
 "bye": '<path d="M20 14h22v16H20z"/><path d="M20 19h-8l-6 6v5h14"/><circle cx="12" cy="32" r="3.5"/><circle cx="33" cy="32" r="3.5"/><path d="M44 18h3M44 23h4M44 28h3"/>',
}
VAN_SVG = ('<svg class="track-van" viewBox="0 0 60 34" aria-hidden="true"><path d="M2 6c0-2 2-4 4-4h30v24H2z" fill="#fff" stroke="#0d1b33" stroke-width="2"/>'
           '<path d="M36 10h11l9 10v6H36z" fill="#bcd3ff" stroke="#0d1b33" stroke-width="2"/><rect x="2" y="16" width="54" height="4" fill="#e8352b"/>'
           '<circle cx="13" cy="28" r="5" fill="#0d1b33"/><circle cx="46" cy="28" r="5" fill="#0d1b33"/></svg>')

REEL = {
 "nl": dict(h="Bekijk het in 20 seconden", p="Je belt, we komen nog dezelfde dag, en je verstopping is opgelost. Zo simpel is het.",
            name="Zo werkt Ontstopping24", desc="Korte video: je belt Ontstopping24, we komen nog dezelfde dag langs, lossen de verstopping op en vertrekken naar de volgende klant."),
 "fr": dict(h="Regardez en 20 secondes", p="Vous appelez, nous venons le jour même et votre bouchon est résolu. C'est aussi simple que ça.",
            name="Comment travaille Ontstopping24", desc="Courte vidéo : vous appelez Ontstopping24, nous venons le jour même, nous débouchons et repartons vers le client suivant."),
}
def reel_html(path, lang):
    r = REEL[lang]; t = T[lang]
    return (f'<section class="band alt"><div class="wrap reel-wrap"><div class="reel-txt"><h2>{e(r["h"])}</h2><p class="sub">{e(r["p"])}</p>'
            f'<a class="btn btn-call big" href="tel:{TEL}">{e(t["call"])}: {TEL_SHOW}</a></div>'
            f'<video class="reel" src="{asset(path, "assets/reel-" + lang + ".mp4")}" poster="{asset(path, "assets/reel-" + lang + ".jpg")}" '
            f'controls muted loop playsinline preload="none" aria-label="{e(r["name"])}"></video></div></section>')
def reel_video(path, lang):
    r = REEL[lang]
    return (f'<video class="reel" src="{asset(path, "assets/reel-" + lang + ".mp4")}" poster="{asset(path, "assets/reel-" + lang + ".jpg")}" '
            f'controls muted loop playsinline preload="none" aria-label="{e(r["name"])}"></video>')
def video_schema(lang):
    r = REEL[lang]
    return {"@type": "VideoObject", "name": r["name"], "description": r["desc"], "uploadDate": "2026-11-30T20:00:00+01:00",
            "thumbnailUrl": SITE + "/assets/reel-" + lang + ".jpg", "contentUrl": SITE + "/assets/reel-" + lang + ".mp4",
            "duration": "PT22S", "inLanguage": T[lang]["lang"], "publisher": {"@id": BIZ_ID}}

def steps_html(lang):
    t = T[lang]
    li = "".join(
        f'<li style="--i:{i}"><span class="stop"><svg viewBox="0 0 44 44" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{TRACK_ICONS[k]}</svg></span>'
        f'<h3>{e(h)}</h3><p>{e(p)}</p></li>'
        for i, (k, h, p) in enumerate(t["steps"]))
    return (f'<section class="band"><div class="wrap">{sh(t["steps_h"], SUBS[lang]["steps"])}'
            f'<div class="track"><div class="road" aria-hidden="true">{VAN_SVG}</div><ol class="stops">{li}</ol></div></div></section>')

def faq_html(lang, faq):
    t = T[lang]
    items = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    return f'<section class="band alt"><div class="wrap narrow">{sh(t["faq_h"], SUBS[lang]["faq"])}{items}</div></section>'

def crumb_html(path, items):
    parts = []
    for i, (n, p) in enumerate(items):
        parts.append(f'<span>{e(n)}</span>' if i == len(items) - 1 else f'<a href="{href(path, p)}">{e(n)}</a>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + " / ".join(parts) + "</nav>"

def area_lists(path, lang):
    have = {c[0] for c in NL_CITIES}
    def chips(names, prefix, word, pages):
        out = []
        for n in sorted(names):
            target = PAGE_ALIAS.get(n, n)
            if target in pages:
                out.append(f'<a href="{href(path, prefix + slugify(target) + "/")}" title="{word} {e(n)}">{e(n)}</a>')
            else:
                out.append(f'<span>{e(n)}</span>')
        return '<div class="chips">' + "".join(out) + "</div>"
    t = T[lang]
    fr_names = {c[0] for c in FR_CITIES}
    mons = [c[0] for c in FR_CITIES]
    secs = ", ".join(MONS_SECTIONS)
    note = (f"Inclusief alle deelgemeenten van Mons: {secs}." if lang == "nl" else f"Y compris toutes les sections de Mons : {secs}.")
    wv_h, ov_h = ("West-Vlaanderen", "Oost-Vlaanderen") if lang == "nl" else ("Flandre-Occidentale", "Flandre-Orientale")
    cnt = lambda L: (f"alle {len(L)} gemeenten" if lang == "nl" else f"les {len(L)} communes")
    return (f'<div class="regions all"><div class="region"><h3>{wv_h} <small>{cnt(ALL_WV)}</small></h3>{chips(ALL_WV, "ontstopping-", "Ontstopping", have)}</div>'
            f'<div class="region"><h3>{ov_h} <small>{cnt(ALL_OV)}</small></h3>{chips(ALL_OV, "ontstopping-", "Ontstopping", have)}</div>'
            f'<div class="region"><h3>{t["region_mons"]}</h3>{chips(mons, "debouchage-", "Débouchage", fr_names)}<p class="sub small">{e(note)}</p></div></div>')

MINI = {
 "call": '<path d="M14 6h6l3 8-4 3c2 4 5 7 9 9l3-4 8 3v6c0 2-2 4-4 4C21 35 9 23 9 10c0-2 2-4 5-4z"/>',
 "van": '<path d="M4 14h22v16H4z"/><path d="M26 19h8l6 6v5H26z"/><circle cx="12" cy="32" r="3.5"/><circle cx="33" cy="32" r="3.5"/>',
 "lang": '<path d="M6 8h20v14H14l-6 5v-5H6z"/><path d="M30 16h8v14h-2v5l-6-5h-8v-4"/>',
 "drop": '<path d="M22 6S10 19 10 26a12 12 0 0 0 24 0C34 19 22 6 22 6z"/><path d="M8 8l28 30"/>',
 "search": '<circle cx="19" cy="19" r="11"/><path d="M27 27l10 10"/>',
 "pin": '<path d="M22 40s-12-12-12-21a12 12 0 0 1 24 0c0 9-12 21-12 21z"/><circle cx="22" cy="19" r="4.5"/>',
}
def mini(k, cls="mi"):
    return f'<svg class="{cls}" viewBox="0 0 44 44" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">{MINI[k]}</svg>'

TRUST = {
 "nl": [("call","24/7 bereikbaar","Ook 's nachts en in het weekend"),("van","Nog dezelfde dag","Snel bij jou ter plaatse"),("lang","NL & FR","We spreken je taal"),("drop","Zonder chemie","Veilig voor je leidingen")],
 "fr": [("call","Joignable 24h/24","Même la nuit et le week-end"),("van","Le jour même","Rapidement chez vous"),("lang","FR & NL","Nous parlons votre langue"),("drop","Sans chimie","Sans danger pour vos tuyaux")],
}
def trust_html(lang):
    items = "".join(f'<li>{mini(k)}<div><b>{e(h)}</b><span>{e(p)}</span></div></li>' for k, h, p in TRUST[lang])
    return f'<div class="trust-band"><ul class="wrap trust">{items}</ul></div>'

REGIONS_TOP = {
 "West-Vlaanderen": ["Brugge","Kortrijk","Oostende","Roeselare","Waregem","Ieper","Harelbeke","Knokke-Heist"],
 "Oost-Vlaanderen": ["Gent","Aalst","Sint-Niklaas","Dendermonde","Lokeren","Oudenaarde","Ronse","Eeklo"],
}
def region_cards(path, lang):
    t = T[lang]
    def chips(names, prefix):
        return '<div class="chips">' + "".join(f'<a href="{href(path, prefix + slugify(n) + "/")}">{e(n)}</a>' for n in names) + "</div>"
    if lang == "nl":
        heads = ("Ontstopping in West-Vlaanderen", "Ontstopping in Oost-Vlaanderen", "Débouchage in de regio Mons")
        more = "Alle gemeenten"
    else:
        heads = ("Débouchage en Flandre-Occidentale", "Débouchage en Flandre-Orientale", "Débouchage dans la région de Mons")
        more = "Toutes les communes"
    cards = [
        (heads[0], chips(REGIONS_TOP["West-Vlaanderen"], "ontstopping-")),
        (heads[1], chips(REGIONS_TOP["Oost-Vlaanderen"], "ontstopping-")),
        (heads[2], chips([c[0] for c in FR_CITIES], "debouchage-")),
    ]
    html = "".join(f'<div class="region">{mini("pin","rpin")}<h3>{e(h)}</h3>{c}</div>' for h, c in cards)
    return f'<div class="regions">{html}</div><p class="more-link"><a href="{href(path, t["areas"])}">{more} →</a></p>'

# --------------------------------------------------------------------------
# Pagina's bouwen
# --------------------------------------------------------------------------
def build_home(lang):
    t = T[lang]; path = t["home"]
    if lang == "nl":
        h1 = "Ontstoppingsdienst 24/7 in Oost- & West-Vlaanderen en Mons"
        lead = "Verstopte wc, gootsteen, douche, septische put of riolering? Ontstopping24 is dag en nacht bereikbaar en komt bij je ter plaatse. Bel ons en we bespreken meteen wat er aan de hand is."
        title = "Ontstoppingsdienst 24/7 in Oost- & West-Vlaanderen | Ontstopping24"
        desc = "Ontstoppingsdienst 24/7 in Oost- en West-Vlaanderen en Mons: wc, gootsteen, douche, septische put en hogedrukreiniging van riolering. Bel 0483 39 94 64."
        pts = ["24 uur per dag, 7 dagen per week", "Nog dezelfde dag ter plaatse", "Nederlands- en Franstalig", "Ook voor bedrijven en appartementen"]
        why_h = "Waarom Ontstopping24?"
        why = [("Altijd bereikbaar", "Een verstopping kiest haar moment niet. Je kunt ons bellen op elk uur, ook 's nachts, in het weekend en op feestdagen."),
               ("Eerst zoeken, dan ontstoppen", "We pakken de oorzaak aan, niet alleen het symptoom. Zo blijft de afvoer ook na ons bezoek vrij."),
               ("Geen agressieve chemie", "We werken met ontstoppingsveren en hogedruk in plaats van bijtende middelen die je leidingen beschadigen."),
               ("Twee talen, één regio", "We helpen je in het Nederlands en in het Frans, van de kust tot Mons.")]
        scene_label = "Bus van Ontstopping24 die met hogedruk een verstopte riolering vrijmaakt"
    else:
        h1 = "Débouchage 24h/24 à Mons et dans toute la région"
        lead = "WC, évier, douche, fosse septique ou égout bouché ? Ontstopping24 est joignable jour et nuit et intervient chez vous. Appelez-nous et nous discutons tout de suite du problème."
        title = "Service de débouchage 24h/24 à Mons et environs | Ontstopping24"
        desc = "Service de débouchage 24h/24 et 7j/7 à Mons et dans la région : WC, évier, douche, fosse septique et hydrocurage des égouts. Appelez le 0483 39 94 64."
        pts = ["24h/24, 7j/7", "Sur place le jour même", "Francophone et néerlandophone", "Particuliers, immeubles et entreprises"]
        why_h = "Pourquoi Ontstopping24 ?"
        why = [("Toujours joignable", "Un bouchon ne choisit pas son moment. Vous pouvez nous appeler à toute heure, la nuit, le week-end et les jours fériés."),
               ("D'abord chercher, puis déboucher", "Nous traitons la cause, pas seulement le symptôme. L'évacuation reste libre après notre passage."),
               ("Pas de chimie agressive", "Nous travaillons au furet et à haute pression plutôt qu'avec des produits corrosifs qui abîment vos tuyaux."),
               ("Deux langues, une région", "Nous vous aidons en français et en néerlandais, de Mons à la côte.")]
        scene_label = "Camionnette d'Ontstopping24 qui débouche un égout à haute pression"
    pts_html = "".join(f"<li>{e(p)}</li>" for p in pts)
    why_icons = ["call", "search", "drop", "lang"]
    why_html = "".join(f'<div class="why">{mini(why_icons[k])}<div><h3>{e(h)}</h3><p>{e(p)}</p></div></div>' for k, (h, p) in enumerate(why))
    faq = ([("Wat kost een ontstopping?", "Dat hangt af van het soort verstopping en waar ze zit. Bel ons en leg het probleem kort uit; dan krijg je vooraf een prijsindicatie."),
            ("Komen jullie ook 's nachts en in het weekend?", "Ja. Ontstopping24 is 24/7 bereikbaar, ook op zon- en feestdagen."),
            ("In welke regio werken jullie?", "In heel West-Vlaanderen en Oost-Vlaanderen, en in Mons en omgeving."),
            ("Wat kan ik zelf doen in afwachting?", "Gebruik de afvoer niet meer, trek de wc niet opnieuw door en giet geen chemische ontstopper in de leiding. Zo voorkom je overlopen en schade.")]
           if lang == "nl" else
           [("Combien coûte un débouchage ?", "Cela dépend du type de bouchon et de son emplacement. Appelez-nous et décrivez brièvement le problème : vous recevez une estimation du prix à l'avance."),
            ("Intervenez-vous aussi la nuit et le week-end ?", "Oui. Ontstopping24 est joignable 24h/24 et 7j/7, dimanches et jours fériés compris."),
            ("Dans quelle région intervenez-vous ?", "À Mons et dans les communes voisines, ainsi que dans toute la Flandre-Occidentale et Orientale."),
            ("Que puis-je faire en attendant ?", "N'utilisez plus l'évacuation, ne tirez plus la chasse et ne versez pas de déboucheur chimique. Vous évitez ainsi débordements et dégâts.")])
    sid = "diensten" if lang == "nl" else "services"
    H = dict(
      nl=dict(h1a="Ontstoppingsdienst 24/7 ", h1b="in Oost- & West-Vlaanderen en Mons", badge="24/7 bereikbaar · ook in het weekend",
              checks=["Wc, gootsteen, douche en bad", "Septische put en riolering", "Hogedrukreiniging van leidingen", "Nog dezelfde dag ter plaatse"],
              more="Onze diensten", split_h="Eén telefoontje en we zijn onderweg",
              split_p=["Een verstopping komt altijd op het slechtste moment. Daarom is Ontstopping24 dag en nacht bereikbaar, ook in het weekend en op feestdagen. Je spreekt meteen met de vakman zelf, die je probleem inschat en nog dezelfde dag langskomt.",
                       "We werken met professioneel materiaal, zoals ontstoppingsveren en hogedruk, en niet met agressieve chemicaliën. Zo is je afvoer niet alleen vrij, maar blijft hij dat ook."],
              feats=[("call", "24/7 bereikbaar"), ("van", "Nog dezelfde dag ter plaatse")], img_alt="Vakman maakt de afvoer onder een gootsteen vrij"),
      fr=dict(h1a="Service de débouchage 24h/24 ", h1b="à Mons et dans toute la région", badge="Joignable 24h/24 · même le week-end",
              checks=["WC, évier, douche et baignoire", "Fosse septique et égouts", "Hydrocurage des canalisations", "Sur place le jour même"],
              more="Nos services", split_h="Un seul appel et nous sommes en route",
              split_p=["Un bouchon arrive toujours au pire moment. C'est pourquoi Ontstopping24 est joignable jour et nuit, même le week-end et les jours fériés. Vous parlez directement au technicien, qui évalue le problème et passe le jour même.",
                       "Nous travaillons avec du matériel professionnel, comme le furet et la haute pression, et pas avec des produits chimiques agressifs. Votre évacuation est libre, et le reste."],
              feats=[("call", "Joignable 24h/24"), ("van", "Sur place le jour même")], img_alt="Technicien qui débouche l'évacuation sous un évier"))[lang]
    checks = "".join(f"<li>{e(c)}</li>" for c in H["checks"])
    feats = "".join(f'<div class="feat">{mini(k)}<b>{e(x)}</b></div>' for k, x in H["feats"])
    split_ps = "".join(f"<p>{e(p)}</p>" for p in H["split_p"])
    split_srcset = ", ".join(f"{uimg(SPLIT_IMG, w)} {w}w" for w in (600, 900, 1200))
    body = f'''<section class="hero">{hero_img()}<div class="wrap hero-in">
 <div class="hero-txt">
  <span class="badge"><span class="dot" aria-hidden="true"></span>{e(H["badge"])}</span>
  <h1>{e(H["h1a"])}<span class="hl">{e(H["h1b"])}</span></h1>
  <p class="lead">{e(lead)}</p>
  <ul class="hchecks">{checks}</ul>
  <div class="hero-btns"><a class="btn btn-call big" href="tel:{TEL}">{e(t["call"])}: {TEL_SHOW}</a><a class="btn btn-wa big" href="{WA}" rel="noopener">{t["wa"]}</a><a class="btn btn-ghost big" href="#{sid}">{e(H["more"])} →</a></div>
 </div>
</div></section>
{trust_html(lang)}
<section class="band" id="{sid}"><div class="wrap">{sh(t["services_h"], SUBS[lang]["services"])}{services_grid(path, lang)}</div></section>
<section class="band alt"><div class="wrap split"><div class="split-img"><img src="{uimg(SPLIT_IMG, 900)}" srcset="{split_srcset}" sizes="(max-width:900px) 100vw, 560px" alt="{e(H["img_alt"])}" loading="lazy" width="900" height="675"></div>
<div class="split-txt"><h2>{e(H["split_h"])}</h2>{split_ps}<div class="feats">{feats}</div><a class="btn btn-call big" href="tel:{TEL}">{e(t["call"])}: {TEL_SHOW}</a></div></div></section>
{steps_html(lang)}
<section class="band alt"><div class="wrap">{sh(why_h, SUBS[lang]["why"])}<div class="why-grid"><div class="whys">{why_html}</div>{reel_video(path, lang)}</div></div></section>
<section class="band"><div class="wrap">{sh(t["areas_h"], t["areas_p"])}{region_cards(path, lang)}</div></section>
{faq_html(lang, faq)}'''
    page(path, lang, title, desc, body, alt=("", "fr/"), schema=[faq_schema(faq), video_schema(lang)])

def build_service(s, lang):
    t = T[lang]; d = s[lang]; path = svc_path(s, lang)
    causes = "".join(f"<li>{e(c)}</li>" for c in d["causes"])
    intro = "".join(f"<p>{e(p)}</p>" for p in d["intro"])
    others = "".join(f'<li><a href="{href(path, svc_path(o, lang))}">{e(o[lang]["name"])}</a></li>' for o in SERVICES if o is not s)
    crumb = [(t["breadcrumb_home"], t["home"]), (d["name"], path)]
    body = f'''<section class="hero small">{hero_img()}<div class="wrap">
 {crumb_html(path, crumb)}
 <div class="svc-head">{icon(s["icon"])}<h1>{e(d["h1"])}</h1></div>
 <p class="lead">{e(d["short"])}</p>
 <div class="hero-btns"><a class="btn btn-call big" href="tel:{TEL}">{e(t["call"])}: {TEL_SHOW}</a><a class="btn btn-wa big" href="{WA}" rel="noopener">{t["wa"]}</a></div>
</div></section>
{trust_html(lang)}
<section class="band"><div class="wrap two">
 <div class="prose">{intro}<h2>{t["causes_h"]}</h2><ul class="ticks dark">{causes}</ul></div>
 <aside class="side"><h2>{t["services_h"]}</h2><ul>{others}</ul><p class="side-call"><a href="tel:{TEL}">{TEL_SHOW}</a><br>{e(t["always"])}</p></aside>
</div></section>
{steps_html(lang)}
<section class="band alt"><div class="wrap">{sh(t["areas_h"], t["areas_p"])}{region_cards(path, lang)}</div></section>
{faq_html(lang, d["faq"])}'''
    svc_schema = {"@type": "Service", "name": d["name"], "serviceType": d["name"], "provider": {"@id": BIZ_ID},
                  "areaServed": ["West-Vlaanderen", "Oost-Vlaanderen", "Mons"], "description": d["desc"]}
    page(path, lang, d["title"], d["desc"], body, alt=(svc_path(s, "nl"), svc_path(s, "fr")),
         schema=[svc_schema, crumbs(crumb), faq_schema(d["faq"])])

NL_INTROS = [
 "Zit je in {c} met een verstopte wc, gootsteen, douche of afvoer? Ontstoppingsdienst Ontstopping24 is 24 uur per dag, 7 dagen per week bereikbaar en komt ter plaatse in {c} en de omliggende gemeenten.",
 "Een verstopping houdt geen rekening met de klok. Daarom staat onze ontstoppingsdienst in {c} dag en nacht klaar, ook in het weekend en op feestdagen. Bel {t} en we bespreken meteen wat er aan de hand is.",
 "Als ontstoppingsbedrijf helpt Ontstopping24 particulieren en bedrijven in {c} bij elke verstopping: van een toilet dat niet meer doortrekt tot een volledig dichtgeslibde riolering. We werken in heel {p}, 24/7.",
]
FR_INTROS = [
 "WC, évier, douche ou évacuation bouchés à {c} ? Ontstopping24 est joignable 24h/24 et 7j/7 et intervient à {c} et dans les communes voisines.",
 "Un bouchon ne prévient pas. C'est pourquoi Ontstopping24 est disponible jour et nuit à {c}, le week-end et les jours fériés compris. Appelez le {t} et nous discutons tout de suite du problème.",
 "Ontstopping24 aide les particuliers et les entreprises de {c} pour tout type de bouchon : des toilettes qui ne s'évacuent plus jusqu'à l'égout complètement obstrué. Nous intervenons dans toute la région, 24h/24.",
]

def build_city(city, i, lang):
    t = T[lang]; c, prov = city[0], city[1]
    if lang == "nl":
        path = "ontstopping-" + slugify(c) + "/"
        title = f"Ontstopping {c} | Ontstoppingsdienst 24/7"
        desc = f"Ontstoppingsdienst in {c}: Ontstopping24 ontstopt wc, gootsteen, douche, septische put en riolering, 24/7 en nog dezelfde dag. Bel 0483 39 94 64."
        h1 = f"Ontstoppingsdienst in {c}, 24/7"
        p1 = NL_INTROS[i % 3].format(c=c, t=TEL_SHOW, p=prov)
        if c == "Harelbeke":
            p2 = f"Onze vestiging ligt aan de {STREET} in Harelbeke. Van hieruit werken we in heel West- en Oost-Vlaanderen."
        else:
            p2 = f"Vanuit Harelbeke werken we in heel {prov} en de rest van Oost- en West-Vlaanderen. Je kunt ons in {c} bellen voor een dringende interventie of voor gepland onderhoud van je afvoer."
        near = nearest(city, NL_CITIES)
        near_html = "".join(f'<li><a href="{href(path, "ontstopping-" + slugify(n[0]) + "/")}">Ontstopping {e(n[0])}</a></li>' for n in near)
        faq = [(f"Komen jullie ook 's nachts of in het weekend naar {c}?", "Ja. Ontstopping24 is 24/7 bereikbaar, ook op zon- en feestdagen."),
               (f"Wat kost een ontstopping in {c}?", "De prijs hangt af van het soort verstopping en waar ze zit. Bel ons, leg het probleem kort uit en je krijgt vooraf een prijsindicatie."),
               (f"Welke verstoppingen lossen jullie op in {c}?", "Verstopte wc's, gootstenen, douches en baden, septische putten en riolering. Hardnekkige verstoppingen pakken we aan met hogedrukreiniging.")]
        extra = ""
        crumb = [(t["breadcrumb_home"], ""), (t["areas_h"], t["areas"]), (f"Ontstopping {c}", path)]
    else:
        path = "debouchage-" + slugify(c) + "/"
        title = f"Débouchage {c} | Déboucheur 24h/24 – Ontstopping24"
        desc = f"Bouchon à {c} ? Ontstopping24 débouche WC, évier, douche, fosse septique et égouts, 24h/24 et 7j/7. Appelez le 0483 39 94 64."
        h1 = f"Service de débouchage à {c}, 24h/24"
        p1 = FR_INTROS[i % 3].format(c=c, t=TEL_SHOW)
        p2 = f"Nous intervenons à {c} pour les urgences comme pour l'entretien planifié de vos évacuations, en français ou en néerlandais."
        near = nearest(city, FR_CITIES)
        near_html = "".join(f'<li><a href="{href(path, "debouchage-" + slugify(n[0]) + "/")}">Débouchage {e(n[0])}</a></li>' for n in near)
        faq = [(f"Intervenez-vous la nuit ou le week-end à {c} ?", "Oui. Ontstopping24 est joignable 24h/24 et 7j/7, dimanches et jours fériés compris."),
               (f"Combien coûte un débouchage à {c} ?", "Le prix dépend du type de bouchon et de son emplacement. Appelez-nous, décrivez brièvement le problème et vous recevez une estimation à l'avance."),
               (f"Quels bouchons traitez-vous à {c} ?", "WC, éviers, douches et baignoires, fosses septiques et égouts. Pour les bouchons tenaces, nous utilisons l'hydrocurage.")]
        extra = ""
        if c == "Mons":
            secs = ", ".join(MONS_SECTIONS)
            extra = f'<p>Nous intervenons dans toute l\'entité de Mons, notamment à {e(secs)}.</p>'
        crumb = [(t["breadcrumb_home"], "fr/"), (t["areas_h"], t["areas"]), (f"Débouchage {c}", path)]
    body = f'''<section class="hero small">{hero_img()}<div class="wrap">
 {crumb_html(path, crumb)}
 <h1>{e(h1)}</h1>
 <p class="lead">{e(p1)}</p>
 <div class="hero-btns"><a class="btn btn-call big" href="tel:{TEL}">{e(t["call"])}: {TEL_SHOW}</a><a class="btn btn-wa big" href="{WA}" rel="noopener">{t["wa"]}</a></div>
</div></section>
{trust_html(lang)}
<section class="band"><div class="wrap"><div class="prose"><p>{e(p2)}</p>{extra}</div>
{sh(t["services_h"] + (" in " if lang=="nl" else " à ") + c)}{services_grid(path, lang, c)}</div></section>
{steps_html(lang)}
<section class="band"><div class="wrap"><h2>{t["nearby"]}</h2><ul class="areas inline">{near_html}<li><a href="{href(path, t["areas"])}">{"Alle gemeenten" if lang=="nl" else "Toutes les communes"} →</a></li></ul></div></section>
{faq_html(lang, faq)}'''
    page(path, lang, title, desc, body, schema=[crumbs(crumb), faq_schema(faq)])

def build_areas(lang):
    t = T[lang]; path = t["areas"]
    if lang == "nl":
        title = "Werkgebied: Oost- & West-Vlaanderen en Mons | Ontstopping24"
        desc = "Ontstopping24 werkt 24/7 in alle gemeenten van West-Vlaanderen en Oost-Vlaanderen en in de regio Mons. Bekijk ons werkgebied."
        h1 = "Ons werkgebied"
        note = "Elke gemeente met een vinkje: daar komen we, 24/7. Twijfel je? Bel ons gerust op 0483 39 94 64."
        lead2 = "We komen in elke stad en gemeente van West-Vlaanderen en Oost-Vlaanderen, en in de hele regio Mons. Dag en nacht, en nog dezelfde dag ter plaatse."
    else:
        title = "Zone d'intervention : Mons et région | Ontstopping24"
        desc = "Ontstopping24 intervient 24h/24 à Mons et dans les communes voisines, ainsi qu'en Flandre-Occidentale et Orientale."
        h1 = "Notre zone d'intervention"
        note = "Chaque commune cochée : nous y intervenons, 24h/24. Un doute ? Appelez-nous au 0483 39 94 64."
        lead2 = "Nous intervenons dans toute la région de Mons et dans chaque commune de Flandre-Occidentale et Orientale. Jour et nuit, sur place le jour même."
    crumb = [(t["breadcrumb_home"], t["home"]), (t["areas_h"], path)]
    body = f'''<section class="hero small">{hero_img()}<div class="wrap">{crumb_html(path, crumb)}<h1>{e(h1)}</h1><p class="lead">{e(lead2)}</p></div></section>
{trust_html(lang)}
<section class="band"><div class="wrap">{area_lists(path, lang)}<p class="sub">{e(note)}</p></div></section>'''
    page(path, lang, title, desc, body, alt=(T["nl"]["areas"], T["fr"]["areas"]), schema=[crumbs(crumb)])

def build_contact(lang):
    t = T[lang]; path = t["contact"]
    if lang == "nl":
        title = "Contact – Ontstopping24 | 24/7 bereikbaar op 0483 39 94 64"
        desc = "Contacteer Ontstopping24: 24/7 bereikbaar via telefoon en WhatsApp op 0483 39 94 64. Brugsesteenweg 56, 8531 Harelbeke."
        h1 = "Contact"; lead = "De snelste weg is bellen. Je kunt ons ook een bericht of foto van het probleem sturen via WhatsApp."
        lbl = ("Telefoon", "WhatsApp", "Stuur een bericht", "Adres", "Bereikbaar", "24 uur per dag, 7 dagen per week")
    else:
        title = "Contact – Ontstopping24 | Joignable 24h/24 au 0483 39 94 64"
        desc = "Contactez Ontstopping24 : joignable 24h/24 par téléphone et WhatsApp au 0483 39 94 64."
        h1 = "Contact"; lead = "Le plus rapide est d'appeler. Vous pouvez aussi nous envoyer un message ou une photo du problème via WhatsApp."
        lbl = ("Téléphone", "WhatsApp", "Envoyer un message", "Adresse", "Disponibilité", "24h/24, 7j/7")
    crumb = [(t["breadcrumb_home"], t["home"]), ("Contact", path)]
    body = f'''<section class="hero small">{hero_img()}<div class="wrap">{crumb_html(path, crumb)}<h1>{h1}</h1><p class="lead">{e(lead)}</p></div></section>
<section class="band"><div class="wrap"><dl class="contact">
 <div><dt>{lbl[0]}</dt><dd><a href="tel:{TEL}">{TEL_SHOW}</a></dd></div>
 <div><dt>{lbl[1]}</dt><dd><a href="{WA}" rel="noopener">{lbl[2]}</a></dd></div>
 <div><dt>{lbl[4]}</dt><dd>{lbl[5]}</dd></div>
 <div><dt>{lbl[3]}</dt><dd>{NAME}<br>{STREET}<br>{PC} {TOWN}</dd></div>
 <div><dt>{t["vat"]}</dt><dd>{VAT_SHOW}</dd></div>
</dl></div></section>'''
    page(path, lang, title, desc, body, alt=(T["nl"]["contact"], T["fr"]["contact"]), schema=[crumbs(crumb)])

def build_privacy(lang):
    t = T[lang]; path = t["privacy"]
    if lang == "nl":
        title = "Privacy – Ontstopping24"; desc = "Privacyverklaring van Ontstopping24."
        h1 = "Privacyverklaring"
        txt = [f"{NAME}, {STREET}, {PC} {TOWN} (btw {VAT_SHOW}) is verantwoordelijk voor de verwerking van je persoonsgegevens.",
               "Deze website gebruikt geen trackingcookies en verzamelt via de site zelf geen persoonsgegevens. Als je ons belt of een bericht stuurt via WhatsApp, gebruiken we je naam, telefoonnummer, adres en de beschrijving van het probleem uitsluitend om je aanvraag te behandelen, de interventie uit te voeren en te factureren.",
               "We bewaren deze gegevens niet langer dan nodig voor die doeleinden en voor onze wettelijke (boekhoudkundige) verplichtingen. We verkopen je gegevens nooit aan derden.",
               "Je hebt het recht om je gegevens in te kijken, te laten verbeteren of te laten wissen. Neem daarvoor contact op via 0483 39 94 64. Je kunt ook een klacht indienen bij de Gegevensbeschermingsautoriteit (www.gegevensbeschermingsautoriteit.be).",
               "Bij het laden van de pagina's worden lettertypen opgehaald bij Google Fonts; daarbij ontvangt Google je IP-adres."]
    else:
        title = "Confidentialité – Ontstopping24"; desc = "Politique de confidentialité d'Ontstopping24."
        h1 = "Politique de confidentialité"
        txt = [f"{NAME}, {STREET}, {PC} {TOWN} (TVA {VAT_SHOW}) est responsable du traitement de vos données personnelles.",
               "Ce site n'utilise pas de cookies de suivi et ne collecte aucune donnée personnelle par lui-même. Si vous nous appelez ou nous écrivez via WhatsApp, nous utilisons votre nom, numéro de téléphone, adresse et la description du problème uniquement pour traiter votre demande, réaliser l'intervention et la facturer.",
               "Nous ne conservons ces données que le temps nécessaire à ces fins et à nos obligations légales (comptables). Nous ne vendons jamais vos données à des tiers.",
               "Vous avez le droit de consulter, rectifier ou faire effacer vos données. Contactez-nous au 0483 39 94 64. Vous pouvez aussi introduire une plainte auprès de l'Autorité de protection des données (www.autoriteprotectiondonnees.be).",
               "Lors du chargement des pages, des polices sont téléchargées depuis Google Fonts ; Google reçoit alors votre adresse IP."]
    body = f'<section class="hero small">{hero_img()}<div class="wrap"><h1>{h1}</h1></div></section><section class="band"><div class="wrap narrow prose">' + "".join(f"<p>{e(p)}</p>" for p in txt) + "</div></section>"
    page(path, lang, title, desc, body, alt=(T["nl"]["privacy"], T["fr"]["privacy"]))

def build_404():
    body = f'''<section class="hero small">{hero_img()}<div class="wrap"><h1>Pagina niet gevonden · Page introuvable</h1>
<p class="lead">Deze pagina bestaat niet. Cette page n'existe pas.</p>
<div class="hero-btns"><a class="btn btn-call big" href="/">Naar de homepage</a><a class="btn btn-wa big" href="/fr/">Vers l'accueil</a></div></div></section>'''
    page("404", "nl", "Pagina niet gevonden | Ontstopping24", "Pagina niet gevonden.", body, noindex=True)

def build_static():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "style.css"), os.path.join(OUT, "assets", "style.css"))
    for f in ("reel-nl.mp4", "reel-fr.mp4", "reel-nl.jpg", "reel-fr.jpg"):
        shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "media", f), os.path.join(OUT, "assets", f))
    with open(os.path.join(OUT, "assets", "logo.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M16 2C16 2 5 14 5 20.5A11 11 0 0 0 27 20.5C27 14 16 2 16 2Z" fill="#1f5eff"/><path d="M11 21a5 5 0 0 0 5 5" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/></svg>')
    urls = "".join(f"<url><loc>{abs_url(p)}</loc><lastmod>{TODAY}</lastmod></url>\n" for p in PAGES)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    svc_nl = "\n".join(f"- [{s['nl']['name']}]({abs_url(svc_path(s, 'nl'))}): {s['nl']['short']}" for s in SERVICES)
    svc_fr = "\n".join(f"- [{s['fr']['name']}]({abs_url(svc_path(s, 'fr'))}): {s['fr']['short']}" for s in SERVICES)
    with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(f"""# {NAME}

> {NAME} is een ontstoppingsdienst die 24 uur per dag, 7 dagen per week bereikbaar is in heel West-Vlaanderen, Oost-Vlaanderen en de regio Mons (Bergen). Service in het Nederlands en het Frans. / Service de débouchage 24h/24 et 7j/7 à Mons et dans la région, ainsi qu'en Flandre-Occidentale et Orientale.

- Telefoon / téléphone: {TEL_SHOW} ({TEL}), ook via WhatsApp
- Adres: {STREET}, {PC} {TOWN}, België
- Btw / TVA: {VAT_SHOW}
- Openingsuren: 24/7, ook weekends en feestdagen

## Diensten (NL)
{svc_nl}

## Services (FR)
{svc_fr}

## Werkgebied
- [Alle gemeenten in Oost- en West-Vlaanderen en de regio Mons]({abs_url(T['nl']['areas'])})
- [Zone d'intervention Mons et région]({abs_url(T['fr']['areas'])})
- [Contact]({abs_url(T['nl']['contact'])})
""")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        bots = ["Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "Perplexity-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "Google-Extended", "Applebot", "Applebot-Extended"]
        f.write("".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    with open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w") as f:
        f.write(INDEXNOW_KEY)

if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    for lang in ("nl", "fr"):
        build_home(lang); build_areas(lang); build_contact(lang); build_privacy(lang)
        for s in SERVICES:
            build_service(s, lang)
    for i, c in enumerate(NL_CITIES):
        build_city(c, i, "nl")
    for i, c in enumerate(FR_CITIES):
        build_city(c, i, "fr")
    build_404()
    build_static()
    print(MODE, len(PAGES), "pagina's ->", OUT)
