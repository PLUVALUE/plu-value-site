# -*- coding: utf-8 -*-
"""Blog, pages légales et page promoteurs du site PLU Value (v4)."""
import re, html as H
from base import WA

MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']


def fdate(d):
    y, m, dd = d.split('-')
    return f"{int(dd)}{'er' if int(dd) == 1 else ''} {MOIS[int(m) - 1]} {y}"


CTA = f"""<aside class="help" aria-label="Faire étudier un bien">
      <h2>Votre bien a peut-être plus de potentiel que vous ne le pensez</h2>
      <p>PLU Value étudie gratuitement ce que votre maison ou votre terrain permet. Pour les projets que nous retenons, nous finançons les études et les démarches, et nous partageons avec vous la valeur créée au-dessus d'un prix de référence fixé ensemble. Aucun résultat n'est garanti : chaque bien est étudié au cas par cas.</p>
      <div class="cta"><a class="btn gold" href="/diagnostic">Faire étudier mon bien</a><a class="btn ghost" href="{WA}" target="_blank" rel="noopener">Écrire sur WhatsApp</a></div>
    </aside>"""

ARTICLES = []

# ---------------------------------------------------------------- articles d'origine (7 octobre), remis au positionnement actuel
ARTICLES.append(dict(
    slug="diviser-son-terrain-plu", date="2026-10-07", cat="Urbanisme · Division", read="7 min",
    title="Diviser son terrain : ce que le PLU autorise vraiment",
    desc="Division de terrain : zones du PLU, accès, emprise au sol, déclaration préalable ou permis d'aménager. Les règles à vérifier avant de vendre un lot à bâtir.",
    body="""
<p class="answer">Un grand jardin peut cacher un deuxième lot constructible. Mais diviser un terrain ne dépend ni de la surface seule ni de l'envie du propriétaire : c'est le plan local d'urbanisme (PLU) de la commune qui fixe ce qui est possible. Voici les points que nous vérifions à chaque étude.</p>

<h2>1. Dans quelle zone du PLU se trouve la parcelle ?</h2>
<p>Chaque parcelle est classée dans une zone : zones urbaines (U), zones à urbaniser (AU), zones agricoles (A) ou naturelles (N). Une division en vue de construire n'a de sens qu'en zone U, ou en zone AU ouverte à l'urbanisation. Le règlement de la zone, souvent découpé en sous-secteurs (UA, UB, UC…), contient les règles qui décident de tout le reste.</p>
<p>On consulte le zonage sur le <a href="https://www.geoportail-urbanisme.gouv.fr/" rel="noopener">Géoportail de l'urbanisme</a> ou en mairie, puis on lit le règlement écrit de la zone concernée.</p>

<h2>2. Les règles qui comptent pour créer un lot</h2>
<ul>
<li><strong>L'accès</strong> : le futur lot doit être desservi par une voie ou un passage. Beaucoup de PLU imposent une largeur minimale d'accès, et un lot « en drapeau » derrière la maison n'est possible que si cette largeur existe sur le côté.</li>
<li><strong>L'emprise au sol</strong> : la part maximale du terrain qui peut être couverte par des constructions. Après division, la maison existante doit encore respecter cette règle sur son nouveau lot, plus petit.</li>
<li><strong>La pleine terre et les espaces verts</strong> : de nombreux PLU imposent une part minimale de terrain non bâti et non imperméabilisé.</li>
<li><strong>L'implantation</strong> : les distances à respecter par rapport à la rue et aux limites séparatives réduisent la zone réellement constructible.</li>
<li><strong>La hauteur et le stationnement</strong> : nombre de places exigé par logement, hauteur maximale, qui conditionnent le type de maison réalisable.</li>
<li><strong>Les servitudes et les risques</strong> : plan de prévention des risques (inondation, mouvements de terrain), périmètre de monument historique, emplacements réservés. Ils peuvent rendre un projet impossible ou allonger son instruction.</li>
</ul>

<h2>3. Déclaration préalable ou permis d'aménager ?</h2>
<p>Une division en vue de construire relève en principe d'une <strong>déclaration préalable</strong>. Elle passe à un <strong>permis d'aménager</strong> lorsque le projet crée des voies, des espaces ou des équipements communs à plusieurs lots, ou lorsqu'il se situe dans certains périmètres protégés. Le délai d'instruction de droit commun est d'un mois pour une déclaration préalable et de trois mois pour un permis d'aménager, sauf majoration.</p>
<p>Avant même de déposer, un <strong>certificat d'urbanisme opérationnel</strong> permet d'interroger la mairie sur la faisabilité d'un projet précis et de figer les règles applicables pendant 18 mois.</p>

<h2>4. Le rôle du géomètre-expert</h2>
<p>Le géomètre établit le plan de division, procède au bornage et prépare le document qui crée les nouvelles parcelles au cadastre. C'est lui qui transforme une intuition (« il y a la place pour une maison ») en lots réels, aux surfaces exactes.</p>

<h2>5. Ce qu'on ne voit pas sur une annonce</h2>
<p>Deux terrains de même surface peuvent avoir des potentiels très différents : largeur de façade, position de la maison existante, pente, arbres protégés, réseaux disponibles. C'est pour cela qu'une étude au cas par cas reste indispensable avant de parler de prix.</p>
<p>Pour la suite des démarches, voir <a href="/blog/etapes-division-parcellaire.html">Division parcellaire : les étapes, du premier avis au lot vendu</a>.</p>
"""))

ARTICLES.append(dict(
    slug="maison-qui-ne-se-vend-pas", date="2026-10-07", cat="Vendre · Propriétaires", read="6 min",
    title="Maison qui ne se vend pas : les raisons fréquentes et les solutions",
    desc="Votre maison reste en vente depuis des mois ? Prix global trop élevé, surface inadaptée, trop de terrain : les causes fréquentes et les solutions, dont la division.",
    body="""
<p class="answer">Les visites s'enchaînent, les retours sont polis, mais personne ne signe. Le prix baisse une fois, deux fois. Quand une maison reste en vitrine pendant des mois, le problème n'est pas toujours le prix au mètre carré : c'est souvent le bien lui-même qui ne correspond plus au budget des acheteurs du quartier.</p>

<h2>Les causes que l'on rencontre le plus souvent</h2>
<h3>Un montant total trop élevé</h3>
<p>Une grande maison peut être affichée à un prix au m² raisonnable et rester hors de portée, simplement parce que le montant total dépasse ce que les ménages du secteur peuvent emprunter. Les familles achètent dans une fourchette de budget ; au-dessus, les acheteurs se raréfient.</p>
<h3>Trop de terrain</h3>
<p>Un très grand jardin plaît en photo, mais il a un coût (entretien, taxe foncière) et pèse sur le prix. Beaucoup d'acheteurs ne veulent pas payer des mètres carrés qu'ils n'utiliseront pas.</p>
<h3>Une surface ou une configuration atypique</h3>
<p>Maison trop grande, plusieurs niveaux, dépendances sans autorisation claire, gros travaux à prévoir : chaque particularité réduit le nombre d'acheteurs capables de se projeter et d'obtenir leur prêt.</p>
<h3>Des diagnostics ou une situation administrative qui inquiètent</h3>
<p>Un DPE défavorable, une extension non déclarée, une servitude mal comprise : autant de points qui font reculer un acheteur ou sa banque au dernier moment.</p>

<h2>Baisser le prix n'est pas la seule option</h2>
<p>La réponse classique consiste à réduire le prix jusqu'à trouver preneur. Elle coûte directement au vendeur. Avant d'en arriver là, il vaut la peine de se demander si le bien ne pourrait pas être <strong>présenté autrement</strong> :</p>
<ul>
<li><strong>Diviser le terrain</strong> pour vendre d'un côté une maison avec un jardin plus raisonnable, de l'autre un terrain à bâtir. Deux biens à des budgets plus accessibles touchent deux publics différents. Voir <a href="/division-terrain">la division de terrain</a>.</li>
<li><strong>Découper une grande maison</strong> en plusieurs logements quand le PLU et la configuration le permettent. Voir <a href="/division-maison-logements">la division de maison</a>.</li>
<li><strong>Régulariser</strong> une dépendance ou une extension pour lever un doute qui bloque les acheteurs.</li>
</ul>
<p>Ces solutions demandent une étude d'urbanisme, un géomètre, parfois un architecte, et des autorisations. C'est ce qui décourage la plupart des propriétaires.</p>

<h2>Ce que propose PLU Value</h2>
<p>Nous étudions gratuitement le potentiel de votre bien au regard du PLU. Si une valorisation est possible et que nous retenons le projet, nous vous proposons un <strong>partenariat de valorisation</strong> : vous restez propriétaire, nous finançons et pilotons les études et les démarches, et la valeur créée est partagée selon un contrat écrit. Si votre agent immobilier vous accompagne, il reste dans la boucle et garde son mandat.</p>
<p>Si vous cherchez plutôt à vendre vite, lisez aussi <a href="/blog/vendre-une-partie-de-son-terrain-maison-trop-grande.html">Maison devenue trop grande : peut-on vendre une partie de son terrain ?</a></p>
"""))

ARTICLES.append(dict(
    slug="contrat-de-valorisation-immobiliere", date="2026-10-07", cat="Notre modèle · Valorisation", read="6 min",
    title="Contrat de valorisation immobilière : rester propriétaire et partager la valeur créée", seo="Contrat de valorisation immobilière : comment ça marche",
    desc="Le contrat de valorisation permet à un propriétaire de rester maître de son bien pendant qu'un opérateur finance et pilote division, autorisations et démarches. Fonctionnement et points de vigilance.",
    body="""
<p class="answer">Entre « vendre en l'état » et « tout faire soi-même », il existe une troisième voie : confier la valorisation de son bien à un opérateur qui en assume le coût et le pilotage, tout en restant propriétaire jusqu'à la vente. C'est le principe du contrat de valorisation proposé par PLU Value.</p>

<h2>Le principe</h2>
<p>Le propriétaire conserve son bien. PLU Value étudie ce que le PLU permet (division, création d'un lot, découpe en logements), puis <strong>finance et pilote</strong> les démarches : géomètre, architecte si nécessaire, conseil juridique, dépôt des autorisations. Une fois les autorisations obtenues, le bien est vendu, en un ou plusieurs lots, par l'agence choisie avec le propriétaire. La valeur créée au-delà d'un prix de référence fixé ensemble au départ est partagée selon les conditions du contrat.</p>

<h2>Les étapes</h2>
<ol>
<li><strong>Analyse du bien</strong> : parcelle, zone du PLU, contraintes, marché local.</li>
<li><strong>Avis du comité</strong> : nous ne nous engageons que si nous pensons pouvoir réellement créer de la valeur. Nous n'avons aucun intérêt à engager des dépenses dans un projet qui ne fonctionne pas.</li>
<li><strong>Proposition écrite</strong> : prix de référence, répartition, calendrier, frais pris en charge, sortie si les autorisations sont refusées.</li>
<li><strong>Démarches</strong> : plan de division, dossiers d'urbanisme, purge des recours.</li>
<li><strong>Vente</strong> : par une agence immobilière, de préférence celle qui suit déjà le bien et qui garde ses mandats. PLU Value ne vend pas et ne publie pas d'annonces.</li>
</ol>

<h2>Pour qui ?</h2>
<ul>
<li>Le propriétaire qui ne veut pas brader un bien qui ne trouve pas preneur.</li>
<li>Les héritiers qui veulent vendre dans de bonnes conditions sans avancer de frais. Voir <a href="/succession-maison-familiale">succession et maison familiale</a>.</li>
<li>L'agent immobilier dont le mandat stagne et qui cherche une solution concrète à proposer à son vendeur.</li>
</ul>

<h2>Les points de vigilance</h2>
<p>Un contrat de valorisation se lit attentivement, de préférence avec son notaire : définition du prix de référence, durée, ce qui se passe si l'autorisation d'urbanisme est refusée, répartition des frais, conditions de sortie. Aucune plus-value n'est garantie : elle dépend des règles d'urbanisme et du marché au moment de la vente.</p>

<h2>Et si le vendeur préfère vendre ?</h2>
<p>Dans certains cas, une promesse d'achat peut être étudiée, directement ou par un investisseur partenaire. Elle est toujours assortie de conditions suspensives, notamment l'obtention des autorisations d'urbanisme. Le détail de ce que nous nous engageons à faire, et à ne pas faire, figure dans <a href="/nos-engagements">nos engagements</a>.</p>
"""))

ARTICLES.append(dict(
    slug="agent-immobilier-mandat-qui-stagne", date="2026-10-07", cat="Agents · Partenariat", read="5 min",
    title="Agents immobiliers : comment débloquer un mandat qui stagne",
    desc="Mandat en vente depuis des mois, vendeur qui refuse de baisser : une solution de valorisation par le PLU pour débloquer la vente, en gardant votre client et vos mandats.",
    body="""
<p class="answer">Tout agent connaît ce mandat : un bien trop grand ou trop cher au total, des visites sans suite, un vendeur qui ne veut pas entendre parler d'une nouvelle baisse. Le temps passe, l'annonce s'use, et la relation avec le vendeur se tend.</p>

<h2>Pourquoi certains biens bloquent</h2>
<p>Ce n'est pas toujours une question de prix au m². Grandes maisons, grands terrains, propriétés avec dépendances : leur <strong>montant total</strong> les sort du budget de la majorité des acheteurs du secteur. Le bien est bien placé, mais il n'est pas adapté à la demande.</p>

<h2>Changer le bien plutôt que le prix</h2>
<p>Quand le PLU le permet, un même bien peut devenir deux biens plus faciles à vendre : une maison avec un jardin raisonnable et un terrain à bâtir, ou plusieurs logements. Deux produits, deux budgets accessibles, deux publics d'acheteurs.</p>

<h2>Ce que PLU Value apporte à l'agent</h2>
<ul>
<li><strong>Une étude gratuite</strong> du potentiel du bien, à présenter à votre vendeur.</li>
<li><strong>Le financement et le pilotage</strong> des démarches (géomètre, autorisations) pour les projets retenus, sans frais avancés par le vendeur.</li>
<li><strong>Vos intérêts protégés</strong> : vous gardez votre client, et c'est vous qui vendez les lots créés. Nous vous transmettons les plans et les documents techniques ; nous ne publions pas d'annonces.</li>
<li><strong>Une charte de non-contournement</strong> : nous ne contactons jamais votre vendeur sans vous.</li>
</ul>

<h2>Comment ça se passe</h2>
<ol>
<li>Vous déposez le bien en quelques minutes, sous charte de confidentialité.</li>
<li>Nous analysons le bien et les règles du PLU.</li>
<li>Notre comité étudie la faisabilité.</li>
<li>Nous vous répondons : si nous pouvons apporter de la valeur, nous vous disons si nous nous engageons, et à quelles conditions.</li>
</ol>
<p>Le détail du partenariat est sur la page <a href="/agents-immobiliers">agents immobiliers</a>. Pour déposer un mandat : <a href="/diagnostic">dépôt d'un bien par un agent</a>.</p>
"""))

ARTICLES.append(dict(
    slug="etapes-division-parcellaire", date="2026-10-07", cat="Urbanisme · Méthode", read="6 min",
    title="Division parcellaire : les étapes, du premier avis au lot vendu",
    desc="Les étapes d'une division parcellaire : étude du PLU, certificat d'urbanisme, géomètre, déclaration préalable ou permis d'aménager, purge des recours, viabilisation et vente.",
    body="""
<p class="answer">Diviser une parcelle pour créer un terrain à bâtir suit un enchaînement assez précis. Connaître les étapes permet d'anticiper les délais et d'éviter les mauvaises surprises au moment de vendre.</p>

<h2>1. L'étude préalable</h2>
<p>Lecture du règlement du PLU de la zone, vérification de l'accès, des servitudes, des risques, des réseaux disponibles. C'est à ce stade qu'on sait si un lot est envisageable et quelle maison pourrait y être construite. Voir <a href="/blog/diviser-son-terrain-plu.html">ce que le PLU autorise vraiment</a>.</p>

<h2>2. Le certificat d'urbanisme opérationnel (facultatif mais utile)</h2>
<p>Il interroge la mairie sur un projet précis et fige les règles d'urbanisme applicables pendant 18 mois. Il sécurise la suite, notamment si le PLU venait à être modifié.</p>

<h2>3. Le plan de division et le bornage</h2>
<p>Le géomètre-expert mesure, propose le découpage, borne les limites et prépare les documents qui serviront au dossier d'urbanisme, puis au cadastre.</p>

<h2>4. L'autorisation d'urbanisme</h2>
<p>En principe une <strong>déclaration préalable</strong> (instruction d'un mois en droit commun), ou un <strong>permis d'aménager</strong> si le projet crée des voies ou des espaces communs, ou se trouve dans certains secteurs protégés (trois mois en droit commun). Les délais peuvent être majorés, par exemple en périmètre de monument historique.</p>

<h2>5. L'affichage et la purge des recours</h2>
<p>L'autorisation doit être affichée sur le terrain. Les tiers disposent de deux mois à compter du premier jour d'affichage continu pour former un recours. Une fois ce délai passé sans recours, l'autorisation est dite « purgée » : c'est ce qui rassure les acheteurs et leurs banques.</p>

<h2>6. Le document d'arpentage et la viabilisation</h2>
<p>Le géomètre fait enregistrer les nouvelles parcelles au cadastre. Selon le cas, le lot est viabilisé (raccordements à l'eau, à l'électricité, à l'assainissement) avant la vente, ou l'acquéreur s'en charge.</p>

<h2>7. La vente</h2>
<p>Le terrain à bâtir et la maison existante peuvent être vendus séparément, à des acheteurs différents : deux biens adaptés à la demande plutôt qu'un seul qui ne trouve pas preneur.</p>
<p>Chaque étape a un coût et un délai. Dans le cadre d'un <a href="/blog/contrat-de-valorisation-immobiliere.html">contrat de valorisation</a>, PLU Value finance et pilote ces étapes pour les projets qu'elle retient ; la vente est confiée à une agence immobilière.</p>
"""))


# ---------------------------------------------------------------- brouillons SEO (27/10, 03/11, 10/11) repris tels quels, sans l'ancien encadré d'offre
def _draft(folder, slug, date, cat, read, kind, fallback_desc=None):
    s = open(f'drafts/{folder}/index.html', encoding='utf-8').read()
    title = H.unescape(re.search(r'<h1>(.*?)</h1>', s, re.S).group(1))
    m = re.search(r'<meta name="description" content="(.*?)">', s)
    desc = H.unescape(m.group(1)) if m else fallback_desc
    if kind == 'article':
        body = re.search(r'<article>(.*?)</article>', s, re.S).group(1)
    else:
        body = re.search(r'</h1>(.*?)</main>', s, re.S).group(1)
    body = re.sub(r'<h1>.*?</h1>', '', body, count=1, flags=re.S)
    body = re.sub(r'<p class="meta">.*?</p>', '', body, count=1, flags=re.S)
    body, n = re.subn(r'<aside class="help".*?</aside>|<div class="aide">.*?</div>', '', body, flags=re.S)
    assert n == 1, (folder, n)
    body = body.replace('https://plu-value.fr/#deposer', '/deposer-un-bien').replace('https://plu-value.fr/', '/')
    assert '20 km' not in body and '18 mois, le vendeur' not in body and 'Zéro frais' not in body, folder
    ARTICLES.append(dict(slug=slug, date=date, cat=cat, read=read, title=title, desc=desc, body=body))


_draft('champigny', 'diviser-son-terrain-champigny-sur-marne', '2026-10-27', 'Par commune · Champigny-sur-Marne', '8 min', 'article',
       "Zone UP, bande de 20 m, emprise 40 %, retraits : ce que le PLU de Champigny-sur-Marne impose pour diviser un terrain, et les démarches à suivre.")
_draft('densification', 'densification-douce-pavillonnaire-commune', '2026-11-03', 'Communes · Urbanisme', '7 min', 'main')
_draft('vendre', 'vendre-une-partie-de-son-terrain-maison-trop-grande', '2026-11-10', 'Propriétaires · Maison trop grande', '8 min', 'article')

# ---------------------------------------------------------------- 12/11/2026
ARTICLES.append(dict(
    slug="diviser-une-maison-en-plusieurs-logements", date="2026-11-12", cat="Urbanisme · Division de maison", read="8 min",
    title="Diviser une maison en plusieurs logements : règles et démarches",
    seo="Diviser une maison en plusieurs logements : les règles",
    desc="Autorisations d'urbanisme, surface minimale de 14 m², PLU, stationnement, mise en copropriété : ce qu'il faut vérifier avant de diviser une maison en logements.",
    body="""
<p class="answer">Oui, une grande maison peut souvent devenir deux ou trois logements, mais trois filtres décident : le PLU de la commune, le Code de la construction (chaque logement créé doit faire au moins 14 m² et 33 m³ et avoir ses propres équipements) et, si les logements sont vendus séparément, la mise en copropriété. L'ordre compte : on vérifie les règles avant de dessiner les lots, pas après.</p>

<h2>Pourquoi diviser une maison plutôt que la vendre entière ?</h2>
<p>Parce que beaucoup de grandes maisons ne correspondent plus à ceux qui les habitent, ni au budget de ceux qui cherchent. Selon l'Insee, un quart des ménages vivent dans une résidence principale en sous-occupation très accentuée, et 79 % de ces logements sont occupés par une ou deux personnes (recensement 2022, Insee Première n° 2064).</p>
<p>Une maison de sept pièces trouve peu d'acheteurs à son prix. Deux logements plus petits s'adressent à des budgets plus courants. Ce n'est pas vrai partout, ni pour toutes les maisons : c'est ce que l'étude doit établir. Voir aussi <a href="/blog/maison-qui-ne-se-vend-pas.html">Maison qui ne se vend pas : les raisons fréquentes et les solutions</a>.</p>

<h2>Faut-il une autorisation d'urbanisme ?</h2>
<p>Pas toujours pour la division elle-même, mais souvent pour les travaux qu'elle demande. Le ministère de la Justice le résume ainsi : diviser un bâtiment en lots ne donne pas forcément lieu à une formalité d'urbanisme ; ce sont les travaux qui peuvent exiger une déclaration préalable ou un permis de construire, par exemple quand un changement de destination s'accompagne de travaux sur la structure ou la façade.</p>
<p>En pratique, créer une seconde entrée, ouvrir une fenêtre ou aménager des combles touche presque toujours à l'aspect extérieur ou à la surface. Demandez à la mairie quelle autorisation s'applique à votre projet avant de commencer.</p>
<div class="table">
  <table>
    <thead><tr><th>Autorisation</th><th>Délai d'instruction de droit commun</th><th>Source</th></tr></thead>
    <tbody>
      <tr><td>Déclaration préalable</td><td>1 mois</td><td>Code de l'urbanisme, art. R*423-23</td></tr>
      <tr><td>Permis de construire, maison individuelle</td><td>2 mois</td><td>service-public.gouv.fr</td></tr>
      <tr><td>Permis de construire, autres projets</td><td>3 mois</td><td>service-public.gouv.fr</td></tr>
    </tbody>
  </table>
</div>
<p>Ces délais courent à partir d'un dossier complet et sont allongés en secteur protégé.</p>

<h2>Que dit le PLU de votre commune ?</h2>
<p>C'est le premier filtre, et il change d'une commune à l'autre. Trois points sont à lire dans le règlement de votre zone :</p>
<ul>
  <li><strong>Le stationnement.</strong> Beaucoup de règlements exigent des places par logement. Un logement de plus peut donc demander une place de plus sur le terrain. C'est le blocage le plus fréquent sur une petite parcelle.</li>
  <li><strong>La taille minimale des logements.</strong> Le Code de l'urbanisme (art. L151-14) permet au PLU de délimiter des secteurs où les programmes doivent comporter une proportion de logements d'une taille minimale.</li>
  <li><strong>L'autorisation préalable de division.</strong> Dans ces secteurs, la commune ou l'intercommunalité peut soumettre à autorisation les travaux qui créent plusieurs logements dans un immeuble existant, et la refuser si les logements ne respectent pas les proportions et tailles fixées par le PLU (Code de la construction et de l'habitation, art. L126-19).</li>
</ul>
<p class="callout"><strong>Limite de cette page :</strong> un régime voisin, souvent appelé « permis de diviser », existe aussi dans les zones d'habitat dégradé (art. L126-18). Nous n'avons pas pu lire le texte officiel de cet article pour cette page : seule la mairie vous dira si votre adresse est concernée.</p>

<h2>Quelle taille et quels équipements pour chaque logement ?</h2>
<p>Le Code de la construction et de l'habitation (art. L126-17) interdit trois types de division :</p>
<ul>
  <li>celle d'un immeuble frappé d'une interdiction d'habiter, d'un arrêté de péril ou déclaré insalubre ;</li>
  <li>celle qui crée des logements de <strong>moins de 14 m² et de moins de 33 m³</strong> habitables ;</li>
  <li>celle qui crée des logements sans alimentation en eau potable, sans évacuation des eaux usées ou sans accès à l'électricité, ou sans constat de risque d'exposition au plomb et recherche d'amiante.</li>
</ul>
<p>Diviser sans respecter ces règles expose à une amende qui peut atteindre 15 000 €, et 25 000 € en cas de nouveau manquement dans les trois ans (art. L183-14).</p>
<p>Si les logements sont loués, ils doivent en plus être décents : au moins une pièce principale de 9 m² avec 2,20 m sous plafond, ou un volume habitable de 20 m³ (décret n° 2002-120, art. 4). Le règlement sanitaire départemental peut être plus exigeant.</p>

<h2>Vendre les logements séparément : la copropriété</h2>
<p>Vendre deux logements d'une même maison à deux acheteurs revient en général à créer une copropriété : un état descriptif de division, qui définit les lots, et un règlement de copropriété, qui fixe les parties communes et la répartition des charges.</p>
<p>Si la maison a plus de dix ans, la mise en copropriété doit être précédée d'un diagnostic technique global (Code de la construction et de l'habitation, art. L731-4). L'ANIL précise qu'il se fait avant la rédaction du règlement et de l'état descriptif.</p>
<p>C'est le notaire qui rédige ces actes. Les questions d'impôt et de taxe dépendent de votre situation : faites-les chiffrer par lui, nous ne publions pas de montant.</p>

<h2>Dans quel ordre s'y prendre ?</h2>
<ol>
  <li><strong>Lire le PLU</strong> de la zone : stationnement, taille des logements, autorisation préalable éventuelle. Le <a href="https://www.geoportail-urbanisme.gouv.fr/" rel="noopener">Géoportail de l'urbanisme</a> donne la zone de votre adresse.</li>
  <li><strong>Vérifier la maison</strong> : peut-on créer deux entrées, deux cuisines, deux salles d'eau, et séparer les compteurs sans toucher aux murs porteurs ?</li>
  <li><strong>Faire dessiner le projet</strong> par un architecte ou un maître d'œuvre, avec les surfaces de chaque logement.</li>
  <li><strong>Déposer l'autorisation</strong> d'urbanisme adaptée et attendre la fin des délais de recours.</li>
  <li><strong>Préparer la copropriété</strong> avec le géomètre et le notaire.</li>
  <li><strong>Vendre</strong>, par une agence immobilière.</li>
</ol>
<p>Notre page <a href="/division-maison-logements">division de maison</a> présente la façon dont PLU Value conduit ces étapes, et <a href="/nos-engagements">nos engagements</a> ce que nous prenons à notre charge.</p>

<h2>Peut-on le faire soi-même ?</h2>
<p>En théorie, oui. En pratique, une division de maison réunit plusieurs métiers : un urbaniste ou un avocat pour lire le règlement, un architecte pour vérifier que le bâtiment s'y prête, des entreprises pour chiffrer les travaux, un géomètre et un notaire pour la copropriété, et une bonne connaissance du marché pour créer des logements qui se vendent. Chacun se paie, et le tout prend des mois.</p>
<p>Le vrai risque n'est pas de ne pas y arriver : c'est d'y arriver mal. Un logement trop petit, une place de stationnement manquante, une autorisation refusée, et les frais sont engagés pour rien. C'est pour cela que PLU Value ne retient que les projets qu'elle peut mener au bout, et y engage ses propres moyens. Voir <a href="/notre-methode">notre méthode</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Quelle surface minimale pour un logement issu d'une division ?</summary><p>Le Code de la construction et de l'habitation (art. L126-17) interdit la division qui crée des logements de moins de 14 m² et de moins de 33 m³ habitables. Le PLU de la commune peut fixer des tailles plus grandes dans certains secteurs.</p></details>
<details><summary>Faut-il un permis de construire pour diviser une maison en deux logements ?</summary><p>Cela dépend des travaux. La division en lots ne demande pas toujours de formalité, mais les travaux peuvent exiger une déclaration préalable ou un permis de construire, par exemple en cas de changement de destination avec travaux sur la structure ou la façade. La mairie confirme le cas de votre projet.</p></details>
<details><summary>Combien de temps prend l'instruction ?</summary><p>En droit commun, un mois pour une déclaration préalable, deux mois pour un permis de construire portant sur une maison individuelle et trois mois pour les autres projets, à partir d'un dossier complet. Ces délais sont plus longs en secteur protégé, et il faut y ajouter les délais de recours.</p></details>
<details><summary>Faut-il créer une copropriété ?</summary><p>Oui en général si les logements sont vendus à des acheteurs différents : il faut un état descriptif de division et un règlement de copropriété, rédigés par un notaire. Si la maison a plus de dix ans, un diagnostic technique global doit précéder la mise en copropriété.</p></details>
<details><summary>Le PLU peut-il empêcher la division ?</summary><p>Oui, de fait : s'il exige des places de stationnement par logement que le terrain ne peut pas accueillir, ou s'il impose une taille minimale de logement que la maison ne permet pas d'atteindre. C'est pourquoi le PLU se lit en premier.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Ministère de la Justice, « Faut-il une autorisation pour diviser un bâtiment en plusieurs lots ? » : https://www.justice.fr/fiche/faut-autorisation-diviser-batiment-plusieurs-lots (consulté le 12/11/2026).</li>
  <li>Code de l'urbanisme, art. R*423-23 (délais d'instruction) : https://legifrance.gouv.fr/codes/section_lc/LEGITEXT000006074075/LEGISCTA000006158835/2026-02-03 (consulté le 12/11/2026).</li>
  <li>Service-public.gouv.fr, permis de construire (délais) : https://www.service-public.gouv.fr/particuliers/vosdroits/F1986 (consulté le 12/11/2026).</li>
  <li>Code de la construction et de l'habitation, art. L126-17 (divisions interdites) : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041565257 ; art. L126-19 (autorisation préalable) : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041565261 ; art. L183-14 (amende) : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041570625 (consultés le 12/11/2026). Art. L126-18 : texte non lu.</li>
  <li>Code de l'urbanisme, art. L151-14 (taille minimale des logements) : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000031211187 (consulté le 12/11/2026, extrait).</li>
  <li>Décret n° 2002-120 du 30 janvier 2002, art. 4 (logement décent) : https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000043842463 ; ministère de la Justice, « Logement à louer décent » : https://www.justice.fr/fiche/logement-decent (consultés le 12/11/2026).</li>
  <li>Code de la construction et de l'habitation, art. L731-4 (diagnostic technique global) : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000028779366 ; ANIL, « Diagnostic technique global de la copropriété » : https://anil.org/aj-copropriete-diagnostic-technique-global (consultés le 12/11/2026).</li>
  <li>Insee Première n° 2064, « Un quart des ménages vivent dans un logement en sous-occupation très accentuée », juillet 2025 : https://www.insee.fr/fr/statistiques/8606928 (consulté le 12/11/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique ni fiscal. Consultez la mairie de votre commune et un notaire avant toute décision.</p>
"""))

ARTICLES.append(dict(
    slug="maison-en-indivision-qui-ne-se-vend-pas", date="2026-11-15", cat="Succession · Indivision", read="7 min",
    title="Maison en indivision qui ne se vend pas : que peuvent faire les héritiers ?",
    seo="Maison en indivision qui ne se vend pas : que faire ?",
    desc="Maison des parents héritée à plusieurs, sans accord ou sans acheteur : règles de l'indivision, frais qui courent, options avant de baisser le prix.",
    body="""
<p class="answer">Une maison en indivision qui ne se vend pas bloque souvent pour deux raisons qui se cumulent : il faut l'accord de tous les héritiers pour la vendre, et une grande maison de famille trouve peu d'acheteurs à son prix. Avant de baisser le prix ou d'aller au tribunal, une troisième voie mérite d'être étudiée : vérifier si le bien peut se vendre autrement, en plusieurs lots. Ce n'est pas possible partout, et cela se vérifie.</p>

<h2>La maison des parents est vide, et rien ne bouge : pourquoi ?</h2>
<p>La situation est fréquente. Les parents sont partis, vous êtes deux, trois ou quatre à hériter, et la maison où vous avez grandi est en vente depuis des mois. L'un veut vendre vite, l'autre refuse de « brader », un troisième habite loin et ne répond plus. Pendant ce temps, la maison reste fermée.</p>
<p>Juridiquement, vous êtes en indivision : tant que le partage n'est pas fait, les biens du défunt appartiennent ensemble à tous les héritiers, explique le ministère de la Justice [1]. Personne ne possède « sa » chambre ou « sa » moitié de jardin : chacun détient une part de l'ensemble.</p>

<h2>Faut-il que tous les héritiers soient d'accord pour vendre ?</h2>
<p>Oui, en principe. Pour les actes les plus importants, dont la vente d'un bien immobilier, la décision doit être prise à l'unanimité [1]. Un seul héritier qui refuse le prix, ou qui ne signe pas, suffit à tout arrêter.</p>
<p>Il existe des exceptions. Le tribunal peut autoriser la vente à la demande d'héritiers qui détiennent au moins les deux tiers des droits indivis ; cette dérogation ne joue pas si le bien est démembré (usufruit et nue-propriété) ou si l'un des héritiers fait l'objet d'une mesure de protection [1][2]. En cas de mésentente, le tribunal peut aussi nommer un mandataire chargé de gérer provisoirement [1].</p>
<p>Nous n'avons pas pu lire, dans une source officielle, le détail des étapes et des délais de cette procédure des deux tiers : demandez-le à votre notaire avant de vous y engager.</p>

<h2>Peut-on vous obliger à rester dans l'indivision ?</h2>
<p>Non. Les notaires le rappellent : nul ne peut être contraint à demeurer dans l'indivision, et chaque héritier peut demander le partage à tout moment [2]. Si le partage amiable est impossible, il se demande au tribunal ; les autres héritiers peuvent alors demander à rester en indivision entre eux, en attribuant sa part à celui qui veut sortir [1].</p>
<p>Deux autres points utiles :</p>
<ul>
  <li>Les héritiers peuvent signer une convention d'indivision pour organiser la gestion du bien, pour une durée déterminée de cinq ans au maximum [2][3].</li>
  <li>Un héritier peut céder sa part à un tiers ; les autres ne peuvent pas s'y opposer, mais ils disposent d'un droit de préemption sur cette part [2].</li>
</ul>
<p>La voie judiciaire existe donc, mais elle abîme les relations familiales et ne règle pas la question de fond : pourquoi cette maison ne trouve-t-elle pas preneur ?</p>

<h2>Qui paie pendant que la maison ne se vend pas ?</h2>
<p>Tout le monde. Chaque héritier doit régler les dettes de l'indivision à proportion de sa part [2]. Pour la taxe foncière, chacun paie sa quote-part ; celui qui a tout avancé peut se faire rembourser par les autres [4].</p>
<p>Le calendrier fiscal, lui, n'attend pas la vente. La déclaration de succession doit être déposée dans les six mois du décès, et les droits se règlent au même moment [5][6]. Un paiement fractionné peut être demandé : sur un an au plus en trois versements, ou sur trois ans en sept versements si au moins la moitié des biens ne sont pas liquides, avec l'accord de tous les héritiers et des intérêts [7]. Votre notaire vous dira ce qui s'applique à votre succession : nous ne chiffrons aucun cas particulier.</p>
<p>Nous n'avons pas trouvé de source officielle qui précise qui paie l'entretien et l'assurance d'une maison restée vide : c'est une question à poser au notaire, et un sujet à mettre par écrit entre héritiers.</p>

<h2>Baisser le prix, attendre, ou vendre autrement ?</h2>
<p>Quand une maison héritée ne se vend pas, les héritiers ont en général quatre options.</p>
<div class="table"><table>
  <thead><tr><th>Option</th><th>Ce que cela règle</th><th>Ce que cela ne règle pas</th></tr></thead>
  <tbody>
    <tr><td>Ne rien faire</td><td>Rien à décider aujourd'hui</td><td>Les charges courent, la maison vide se dégrade, le désaccord s'installe</td></tr>
    <tr><td>Baisser le prix</td><td>Peut déclencher une offre</td><td>Chaque héritier reçoit moins ; celui qui refusait le prix refusera encore</td></tr>
    <tr><td>Aller au tribunal</td><td>Met fin au blocage d'un héritier</td><td>La maison reste difficile à vendre telle quelle</td></tr>
    <tr><td>Étudier une vente en plusieurs lots</td><td>S'adresse à d'autres acheteurs, à d'autres budgets</td><td>N'est pas possible partout : il faut le vérifier</td></tr>
  </tbody>
</table></div>
<p>La quatrième option est la moins connue. Une maison de famille avec un grand jardin, ou une maison de sept ou huit pièces, coûte trop cher au total pour la plupart des acheteurs du quartier. Selon les règles de la commune, il est parfois possible de détacher un terrain à bâtir, ou de créer plusieurs logements dans la maison. Chaque lot vise alors un budget plus courant. Le désaccord sur le prix change aussi de nature : on ne discute plus d'une baisse, mais d'un projet.</p>
<p>Rien n'est automatique. Tout dépend du plan local d'urbanisme, du terrain, du bâtiment et du marché local. Pour comprendre les deux pistes, voir <a href="/blog/vendre-une-partie-de-son-terrain-maison-trop-grande.html">vendre une partie de son terrain</a> et <a href="/blog/diviser-une-maison-en-plusieurs-logements.html">diviser une maison en plusieurs logements</a>. Notre page <a href="/succession-maison-familiale">succession et maison familiale</a> décrit la façon dont nous travaillons avec les héritiers et leur notaire.</p>

<h2>Pourquoi ne pas le faire seuls ?</h2>
<p>Parce qu'une division demande plusieurs métiers à la fois : lire le règlement d'urbanisme, vérifier que le bâtiment ou le terrain s'y prête, faire chiffrer les travaux, faire borner, obtenir les autorisations, connaître les prix du secteur, et avancer les frais pendant des mois. À plusieurs héritiers, il faut en plus que tous décident ensemble à chaque étape.</p>
<p>Mal préparé, un projet peut être refusé par la mairie, ou coûter des frais sans résultat. Dans une indivision déjà tendue, c'est le scénario à éviter.</p>
<p>PLU Value réunit ces métiers. L'étude préalable est gratuite ; si rien n'est réaliste, nous vous le disons, avec la raison. Pour les projets que nous retenons, nous engageons nos propres moyens dans les études et les démarches : nous avons donc le même intérêt que vous à ce que le projet aboutisse. La vente reste confiée à une agence immobilière, et les actes à votre notaire. Voir <a href="/nos-engagements">nos engagements</a>, ou <a href="/diagnostic">présentez-nous le bien</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Un seul héritier peut-il bloquer la vente de la maison ?</summary><p>Oui, en principe : la vente d'un bien immobilier en indivision se décide à l'unanimité. Le tribunal peut toutefois autoriser la vente à la demande d'héritiers détenant au moins les deux tiers des droits indivis, sauf si le bien est démembré ou si un héritier est sous mesure de protection.</p></details>
<details><summary>Peut-on sortir de l'indivision sans l'accord des autres ?</summary><p>Oui. Nul ne peut être contraint à demeurer dans l'indivision : chaque héritier peut demander le partage, à l'amiable ou, à défaut, devant le tribunal. Il peut aussi céder sa part, les autres héritiers disposant d'un droit de préemption.</p></details>
<details><summary>Qui paie la taxe foncière d'une maison en indivision ?</summary><p>Chaque héritier paie sa quote-part. Celui qui a réglé la totalité peut demander aux autres de lui rembourser leur part.</p></details>
<details><summary>Combien de temps a-t-on pour régler la succession auprès des impôts ?</summary><p>La déclaration de succession doit être déposée dans les six mois du décès, douze mois si le décès a eu lieu à l'étranger, et les droits sont dus au même moment. Un paiement fractionné peut être demandé sous conditions. Le notaire vous indiquera votre situation exacte.</p></details>
<details><summary>Diviser la maison ou le terrain, est-ce toujours possible ?</summary><p>Non. Cela dépend du plan local d'urbanisme, des servitudes, de la configuration du terrain et du bâtiment, et de l'intérêt économique de l'opération. C'est ce qu'une étude préalable permet de savoir avant toute décision.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Ministère de la Justice, « Succession : indivision entre les héritiers » : https://www.justice.fr/fiche/succession-indivision-entre-heritiers (consulté le 15/11/2026).</li>
  <li>Notaires de France, « Acheter en indivision (règles générales) » : https://www.notaires.fr/fr/immobilier-fiscalite/achat-et-vente-cas-particuliers/le-regime-de-lindivision (consulté le 15/11/2026).</li>
  <li>Code civil, convention d'indivision à durée déterminée (cinq ans au plus) : https://www.legifrance.gouv.fr/codes/id/LEGIARTI000006444603/2007-01-01 (consulté le 15/11/2026).</li>
  <li>Service-public.gouv.fr, « Impôts locaux : qui doit payer la taxe foncière en cas d'indivision ? » : https://www.service-public.gouv.fr/particuliers/vosdroits/F263 (consulté le 15/11/2026, version anglaise de la fiche).</li>
  <li>Service-public.gouv.fr, « Déclaration de succession » : https://www.service-public.gouv.fr/particuliers/vosdroits/R10279 (consulté le 15/11/2026).</li>
  <li>Ministère de la Justice, « Droits de succession - Déclaration » : https://www.justice.fr/fiche/droits-succession-declaration (consulté le 15/11/2026).</li>
  <li>Ministère de la Justice, « Paiement des droits de succession » : https://www.justice.fr/fiche/paiement-droits-succession (consulté le 15/11/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique ni fiscal. Consultez votre notaire avant toute décision.</p>
"""))

ARTICLES.append(dict(
    slug="vendre-sa-maison-residence-senior-ehpad", date="2026-11-15", cat="Propriétaires · Résidence senior et EHPAD", read="7 min",
    title="Vendre sa maison pour aller en résidence senior ou payer l'EHPAD : faut-il tout vendre ?",
    seo="Vendre sa maison pour aller en résidence senior",
    desc="Résidence senior ou EHPAD à financer : ce que coûte un EHPAD selon la CNSA, les aides, la règle fiscale à connaître et les options avant de vendre la maison.",
    body="""
<p class="answer">Vendre sa maison pour aller en résidence senior, ou pour payer l'EHPAD d'un conjoint ou d'un parent, est souvent la bonne décision. Mais « vendre la maison » ne veut pas forcément dire la vendre d'un seul bloc, au premier prix proposé. Avant de signer, trois vérifications valent la peine : ce que le séjour coûtera vraiment, les aides et la règle fiscale qui s'appliquent, et la façon de vendre qui correspond le mieux à votre bien.</p>

<h2>La maison est devenue trop grande : à quel moment faut-il se décider ?</h2>
<p>Les enfants sont partis, il reste quatre chambres vides, un escalier qui fatigue et un jardin qu'on n'arrive plus à entretenir. Selon l'Insee, 34,4 % des personnes de 65 ans ou plus vivent seules dans leur logement, et 43,4 % des femmes de cet âge (chiffres 2023) [1]. Vous n'êtes pas un cas isolé.</p>
<p>Le plus souvent, la décision se prend dans l'urgence : une chute, une hospitalisation, une place qui se libère. C'est le pire moment pour vendre, parce qu'on accepte alors la première offre. Y réfléchir avant, quand rien ne presse, laisse le choix.</p>

<h2>Résidence autonomie, résidence services, EHPAD : quelle différence ?</h2>
<p>Les résidences autonomie et les résidences services s'adressent à des personnes âgées autonomes qui veulent vivre de façon indépendante avec des services. L'EHPAD, lui, est un établissement médicalisé : il héberge des personnes, en général âgées d'au moins 60 ans, qui ont besoin de soins et d'aide au quotidien [2].</p>
<p>Nous n'avons pas pu ouvrir la page officielle qui compare résidences autonomie et résidences services (pour-les-personnes-agees.gouv.fr), et nous n'avons trouvé aucun chiffre officiel sur le coût d'une résidence services : demandez un devis complet à chaque résidence, services compris.</p>

<h2>Combien coûte un EHPAD ?</h2>
<p>La Caisse nationale de solidarité pour l'autonomie (CNSA) publie les prix. En 2024, pour une chambre seule en hébergement permanent, le prix médian était de 2 138 € par mois dans une chambre habilitée à l'aide sociale, et de 3 016 € par mois dans une chambre non habilitée [3]. Ce montant additionne l'hébergement et le tarif dépendance minimal, avant aides.</p>
<div class="table"><table>
  <thead><tr><th>Statut de l'établissement</th><th>Chambre habilitée à l'aide sociale</th><th>Chambre non habilitée</th></tr></thead>
  <tbody>
    <tr><td>Public</td><td>2 109 €</td><td>2 250 €</td></tr>
    <tr><td>Privé non lucratif</td><td>2 200 €</td><td>2 527 €</td></tr>
    <tr><td>Privé commercial</td><td>2 064 €</td><td>3 186 €</td></tr>
  </tbody>
</table></div>
<p class="hint">Prix médians mensuels 2024, chambre seule, hébergement permanent. Source : CNSA [3].</p>
<p>Les écarts entre départements sont importants : pour une chambre non habilitée, la CNSA relève 5 106 € par mois à Paris et 4 186 € dans les Hauts-de-Seine, contre 2 055 € en Lozère [3]. Sur plusieurs années, la somme à réunir est donc élevée, et c'est ce qui conduit beaucoup de familles à vendre la maison.</p>

<h2>Quelles aides, et que deviennent-elles à la succession ?</h2>
<p>L'aide sociale à l'hébergement (ASH) paie tout ou partie des frais d'hébergement quand les revenus ne suffisent pas, dans les établissements qui ont des places réservées à l'aide sociale : EHPAD, résidences autonomie, unités de soins de longue durée [4]. Deux points sont à connaître avant de la demander :</p>
<ul>
  <li>le département peut tenir compte des revenus des enfants, gendres et belles-filles pour fixer son montant [4] ;</li>
  <li>c'est une avance : le département peut la récupérer au décès sur la succession, et sur une donation faite dans les dix ans avant la demande ou après celle-ci [4].</li>
</ul>
<p>Autrement dit, garder la maison en demandant l'aide sociale ne la protège pas toujours pour les enfants. C'est une question à poser au notaire et au conseil départemental, pas à trancher seul.</p>

<h2>Y a-t-il un impôt quand on vend la maison ?</h2>
<p>La plus-value sur la vente de la résidence principale est exonérée. Si vous avez déjà quitté le logement, l'exonération reste possible lorsque vous l'avez occupé jusqu'à sa mise en vente et que la vente a lieu dans un délai normal, en principe un an [5].</p>
<p>Une règle particulière existe pour la personne entrée en maison de retraite médicalisée : la vente doit intervenir dans les deux ans qui suivent l'entrée, le logement doit être resté libre de toute occupation depuis, et des conditions de revenus et de patrimoine s'appliquent [5].</p>
<p>Ces délais comptent pour la suite : un projet qui prend du temps doit être calé avec le notaire dès le départ. Nous ne chiffrons aucune situation personnelle.</p>

<h2>Faut-il vendre toute la maison, d'un seul bloc ?</h2>
<p>Pas forcément. Une grande maison sur un grand terrain coûte cher au total, et peu d'acheteurs ont ce budget. Selon l'Insee, un quart des ménages vivent dans un logement en sous-occupation très accentuée [6] : beaucoup de grandes maisons cherchent preneur en même temps. Vous avez en général quatre options.</p>
<ul>
  <li><strong>Ne rien décider.</strong> La maison reste, les charges aussi, et la décision se prendra plus tard, dans l'urgence.</li>
  <li><strong>Vendre en l'état.</strong> C'est le plus simple. Le prix dépend du nombre d'acheteurs capables d'acheter l'ensemble.</li>
  <li><strong>Baisser le prix</strong> si la maison ne part pas : c'est autant de moins pour financer le séjour.</li>
  <li><strong>Vérifier si le bien peut se vendre autrement</strong> : détacher une partie du terrain, ou créer plusieurs logements dans la maison. Chaque lot s'adresse à un budget plus courant.</li>
</ul>
<p>La dernière option n'est pas possible partout. Elle dépend des règles d'urbanisme de la commune, du terrain et du bâtiment, et elle demande plus de temps qu'une vente simple : elle ne convient donc pas à toutes les situations, en particulier quand il faut payer un établissement tout de suite. Elle mérite d'être étudiée quand la décision se prépare à l'avance. Pour comprendre, voir <a href="/blog/vendre-une-partie-de-son-terrain-maison-trop-grande.html">vendre une partie de son terrain</a> et <a href="/blog/diviser-une-maison-en-plusieurs-logements.html">diviser une maison en plusieurs logements</a>, ou notre page <a href="/valoriser-maison-familiale">valoriser une maison familiale</a>.</p>

<h2>Pourquoi ne pas le faire seul ?</h2>
<p>Parce qu'une division réunit plusieurs métiers : lire le plan local d'urbanisme, vérifier que le terrain ou la maison s'y prête, faire chiffrer les travaux, faire borner, obtenir les autorisations, connaître les prix du secteur, et avancer les frais pendant des mois. À 75 ou 80 ans, ou pour des enfants qui gèrent déjà l'entrée d'un parent en établissement, c'est beaucoup.</p>
<p>Mal préparé, un projet peut être refusé par la mairie, ou coûter des frais sans résultat, au moment où chaque euro compte.</p>
<p>PLU Value réunit ces métiers. L'étude préalable est gratuite ; si rien n'est réaliste, ou si une vente simple est préférable dans votre cas, nous vous le disons. Pour les projets que nous retenons, nous engageons nos propres moyens dans les études et les démarches : nous avons donc le même intérêt que vous à bien faire. La vente reste confiée à une agence immobilière, et les actes à votre notaire. Voir <a href="/nos-engagements">nos engagements</a>, ou <a href="/diagnostic">présentez-nous votre bien</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Combien coûte un EHPAD par mois ?</summary><p>Selon la CNSA, en 2024, le prix médian d'une chambre seule en hébergement permanent était de 2 138 € par mois en chambre habilitée à l'aide sociale et de 3 016 € en chambre non habilitée, avant aides. Les prix varient fortement selon le département et le statut de l'établissement.</p></details>
<details><summary>L'aide sociale à l'hébergement est-elle reprise sur la succession ?</summary><p>Oui, elle peut l'être : le département peut récupérer les sommes versées au décès du bénéficiaire sur sa succession, et sur une donation faite dans les dix ans avant la demande ou après celle-ci.</p></details>
<details><summary>Paie-t-on un impôt sur la vente de sa résidence principale quand on part en établissement ?</summary><p>La plus-value sur la résidence principale est exonérée. Après un départ, la vente doit intervenir dans un délai normal, en principe un an. Pour une entrée en maison de retraite médicalisée, une règle particulière prévoit un délai de deux ans, sous conditions. Faites vérifier votre situation par le notaire.</p></details>
<details><summary>Peut-on vendre seulement une partie de son terrain pour financer une résidence senior ?</summary><p>Parfois. Cela dépend des règles d'urbanisme de la commune et de la configuration du terrain, et cela demande des autorisations et un bornage. Une étude préalable permet de le savoir avant toute décision.</p></details>
<details><summary>Les enfants doivent-ils participer aux frais d'EHPAD ?</summary><p>Pour l'aide sociale à l'hébergement, le département peut tenir compte des revenus des enfants, gendres et belles-filles. Les petits-enfants en sont dispensés.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Insee, « Personnes vivant seules dans leur logement selon l'âge et le sexe » (données 2023) : https://www.insee.fr/fr/statistiques/2381512 (consulté le 15/11/2026).</li>
  <li>Ministère de la Justice, « Éhpad : établissement d'hébergement pour personnes âgées dépendantes » : https://www.justice.fr/fiche/ehpad-etablissement-hebergement-personnes-agees-dependantes (extrait lu le 15/11/2026) ; pour-les-personnes-agees.gouv.fr, « Résidence autonomie et résidence services : quelle différence ? » (extrait lu le 15/11/2026, page complète non ouverte).</li>
  <li>CNSA, Repères statistiques n° 27, « En 2024, un écart moyen de 1 000 euros par mois entre les chambres habilitées à l'aide sociale en EHPAD et les autres », mars 2026 : https://www.cnsa.fr/sites/default/files/2026-04/PUB_RS-n27_Prix-EHPAD_2024_vf.pdf (consulté le 15/11/2026).</li>
  <li>Ministère de la Justice, « Aide sociale à l'hébergement (ASH) d'une personne âgée » : https://www.justice.fr/fiche/aide-sociale-hebergementash-personne-agee (consulté le 15/11/2026).</li>
  <li>impots.gouv.fr, « Plus-values exonérées » : https://www.impots.gouv.fr/particulier/plus-values-exonerees (consulté le 15/11/2026).</li>
  <li>Insee Première n° 2064, « Un quart des ménages vivent dans un logement en sous-occupation très accentuée », juillet 2025 : https://www.insee.fr/fr/statistiques/8606928 (consulté le 12/11/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique, fiscal ou médical. Consultez votre notaire et le conseil départemental avant toute décision.</p>
"""))

# ---------------------------------------------------------------- 16/11/2026
ARTICLES.append(dict(
    slug="faut-il-baisser-le-prix-de-sa-maison", date="2026-11-16", cat="Vendre · Maison en vente depuis longtemps", read="7 min",
    title="Faut-il baisser le prix de sa maison quand elle ne se vend pas ?",
    seo="Faut-il baisser le prix de sa maison qui ne se vend pas ?",
    desc="Des visites, pas d'offre, un mandat qui arrive à échéance : avant de baisser le prix de sa maison, ce qu'il faut vérifier, et les autres façons de vendre.",
    body="""
<p class="answer">Faut-il baisser le prix de sa maison quand elle ne se vend pas ? Parfois oui : si des maisons comparables se vendent moins cher autour de chez vous, le marché a déjà répondu. Mais quand la maison est grande ou posée sur un grand terrain, ce n'est pas toujours le prix au mètre carré qui bloque : c'est le montant total, que peu d'acheteurs peuvent emprunter. Dans ce cas, baisser encore ne règle rien, et il existe d'autres façons de vendre à étudier avant.</p>

<h2>Des mois de visites et toujours pas d'offre : que se passe-t-il ?</h2>
<p>L'annonce est en ligne depuis le printemps. Il y a eu des visites, des compliments sur le jardin, puis plus de nouvelles. L'agence a proposé une baisse, puis une autre, et le mandat arrive à échéance.</p>
<p>Le marché, lui, n'est pas à l'arrêt. Les notaires comptent 949 000 ventes de logements anciens sur douze mois à fin mai 2026, en progression de 5,7 % sur un an. Mais ils notent aussi que « les acquéreurs prennent plus de temps » pour concrétiser et que « les négociations retrouvent une place plus importante » [1]. En Île-de-France, les prix des maisons baissaient encore légèrement au premier trimestre 2026 (-0,4 %) [1].</p>

<h2>Pourquoi ma maison ne part pas alors que le prix au m² est correct ?</h2>
<p>Parce qu'un acheteur n'achète pas un prix au mètre carré : il achète avec une mensualité. Le Haut Conseil de stabilité financière a demandé aux banques, dans sa recommandation de janvier 2021, que le taux d'effort des emprunteurs n'excède pas 35 % et que la durée du crédit n'excède pas 25 ans, avec une marge de souplesse limitée à 20 % des crédits accordés [2]. Et le taux moyen des nouveaux crédits à l'habitat était de 3,32 % en septembre 2026, selon la Banque de France [3].</p>
<p><strong>Exemple.</strong> Un ménage qui gagne 5 000 € par mois ne peut pas, en principe, dépasser 1 750 € de mensualités (35 %). Si le prix total de votre maison demande une mensualité plus élevée, ce ménage ne peut pas faire d'offre, même s'il a adoré la visite.</p>
<p>Plus le prix total est haut, moins il reste de ménages capables de suivre. C'est le cas typique de la grande maison familiale : selon l'Insee, 41 % des maisons individuelles sont en sous-occupation très accentuée, c'est-à-dire qu'elles comptent au moins trois pièces de plus que ce dont le ménage a besoin [4]. Beaucoup de grandes maisons, peu de grands budgets.</p>

<h2>Comment savoir si c'est vraiment le prix qui bloque ?</h2>
<p>Avant de baisser, posez-vous trois questions simples, et posez-les à votre agent immobilier.</p>
<ul>
  <li><strong>Y a-t-il des visites ?</strong> Peu ou pas de visites : le prix affiché, les photos ou l'annonce écartent les acheteurs avant même qu'ils se déplacent.</li>
  <li><strong>Que disent ceux qui ont visité ?</strong> « Trop de travaux », « trop grand pour nous », « trop de terrain à entretenir », « la banque ne suit pas » : ce ne sont pas des remarques sur le prix au m², ce sont des remarques sur le bien lui-même ou sur son montant total.</li>
  <li><strong>À quel prix se sont vendues les maisons voisines, et lesquelles ?</strong> Si les ventes récentes du quartier concernent surtout des maisons plus petites, la vôtre n'a peut-être pas de vrai point de comparaison.</li>
</ul>
<p>Nous n'avons trouvé aucune statistique officielle sur « la bonne baisse » ou sur le nombre de visites sans offre à partir duquel il faudrait réagir. Les seuils que l'on lit sur les sites d'annonces sont des règles de pratique, pas des mesures.</p>

<h2>Quelles sont mes options, honnêtement ?</h2>
<div class="table"><table>
  <thead><tr><th>Option</th><th>Quand elle a du sens</th><th>Sa limite</th></tr></thead>
  <tbody>
    <tr><td>Ne rien changer et attendre</td><td>Vous n'êtes pas pressé et les visites sont régulières.</td><td>Les charges continuent, et une annonce ancienne finit par inquiéter les acheteurs.</td></tr>
    <tr><td>Baisser le prix</td><td>Des maisons comparables se vendent moins cher près de chez vous.</td><td>Chaque baisse est perdue pour vous. Si c'est le montant total qui bloque, il faut baisser beaucoup pour changer de catégorie d'acheteurs.</td></tr>
    <tr><td>Changer l'annonce ou d'agence</td><td>Peu de visites, photos ou description faibles.</td><td>Ne change rien si le bien lui-même ne correspond pas aux budgets du quartier.</td></tr>
    <tr><td>Vendre autrement : en plusieurs lots</td><td>Grande maison ou grand terrain, et des règles d'urbanisme qui le permettent.</td><td>Pas possible partout. Demande des études, des autorisations et du temps.</td></tr>
  </tbody>
</table></div>
<p>Si vous devez vendre vite, une baisse franche reste souvent la voie la plus simple.</p>

<h2>Et si le problème n'était pas le prix, mais la taille du bien ?</h2>
<p>C'est la question que presque personne ne pose. Une maison de sept pièces sur un grand terrain s'adresse à très peu d'acheteurs. La même propriété, présentée en deux biens, peut en intéresser beaucoup plus :</p>
<ul>
  <li><strong>détacher une partie du terrain</strong> : d'un côté la maison avec un jardin plus facile à vivre, de l'autre un terrain à bâtir. Voir <a href="/division-terrain">la division de terrain</a> et notre article <a href="/blog/vendre-une-partie-de-son-terrain-maison-trop-grande.html">vendre une partie de son terrain</a> ;</li>
  <li><strong>créer deux ou trois logements dans la maison</strong>, quand le bâtiment et les règles le permettent. Voir <a href="/blog/diviser-une-maison-en-plusieurs-logements.html">diviser une maison en plusieurs logements</a>.</li>
</ul>
<p>Chaque lot coûte moins cher au total que l'ensemble, et s'adresse donc à des budgets plus courants. Cela ne veut pas dire que la somme des lots dépassera votre prix actuel : cela dépend de la commune, du terrain, des travaux et du marché, et seule une étude peut le dire.</p>
<p>Car tout n'est pas permis. C'est le plan local d'urbanisme de la commune qui décide : reculs par rapport à la rue et aux voisins, part du terrain qui peut être construite, accès, stationnement. Une division de terrain passe au minimum par une déclaration préalable en mairie, dont le délai d'instruction est d'un mois, deux mois en général en secteur protégé [5], sans compter les études à mener avant. Ce n'est donc pas une solution rapide.</p>

<h2>Mon mandat arrive à échéance : que puis-je faire ?</h2>
<p>Un mandat de vente doit avoir une durée limitée. Le plus souvent, il est irrévocable pendant trois mois ; ensuite, vous pouvez y mettre fin en prévenant l'agent quinze jours à l'avance par lettre recommandée avec accusé de réception [6]. Relisez votre mandat : la durée et les conditions exactes y figurent.</p>
<p>La fin d'un mandat n'oblige pas à se fâcher avec son agent. Il connaît votre bien et les objections des visiteurs : c'est souvent lui qui peut dire si le blocage vient du prix ou de la taille du bien. Voir aussi <a href="/blog/maison-qui-ne-se-vend-pas.html">maison qui ne se vend pas : les raisons fréquentes et les solutions</a>.</p>

<h2>Pourquoi ne pas le faire seul ?</h2>
<p>Parce que « couper en deux » ne se résume pas à tracer un trait sur un plan. Il faut lire le règlement d'urbanisme, vérifier les accès et les réseaux, faire intervenir un géomètre, parfois un architecte, faire chiffrer les travaux, déposer les bonnes demandes en mairie, connaître les prix réels du secteur pour chaque lot, et avancer tous ces frais pendant des mois.</p>
<p>Mal préparé, le projet peut être refusé par la mairie, ou coûter des frais sans résultat, pendant que la maison reste invendue.</p>
<p>PLU Value réunit ces métiers. L'étude préalable est gratuite ; si rien n'est réaliste, ou si une baisse de prix est la réponse la plus raisonnable, nous vous le disons. Pour les projets que nous retenons, nous engageons nos propres moyens dans les études et les démarches : nous avons donc le même intérêt que vous à bien faire. Nous ne vendons pas et ne publions pas d'annonces : la vente reste confiée à une agence immobilière, la vôtre si vous en avez une. Voir <a href="/nos-engagements">nos engagements</a>, ou <a href="/diagnostic">présentez-nous votre bien</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>De combien faut-il baisser le prix d'une maison qui ne se vend pas ?</summary><p>Il n'existe pas de pourcentage officiel. La bonne référence, ce sont les ventes récentes de maisons comparables dans votre quartier, que votre agent ou votre notaire peut vous montrer. Si aucune maison comparable ne s'est vendue, le problème vient peut-être de la taille du bien plus que de son prix.</p></details>
<details><summary>Au bout de combien de temps faut-il s'inquiéter ?</summary><p>Nous n'avons pas trouvé de délai de vente officiel qui serve de repère. Les notaires constatent en 2026 que les acquéreurs prennent plus de temps pour concrétiser et négocient davantage. Plus que la durée, regardez le nombre de visites et ce que disent les visiteurs.</p></details>
<details><summary>Peut-on changer d'agence quand la maison ne se vend pas ?</summary><p>Oui, à la fin de la période d'irrévocabilité prévue au mandat, le plus souvent trois mois, en respectant un préavis de quinze jours par lettre recommandée avec accusé de réception. Vérifiez les clauses de votre propre mandat.</p></details>
<details><summary>Une grande maison se vend-elle mieux en plusieurs lots ?</summary><p>Pas toujours. Des lots plus petits s'adressent à plus d'acheteurs, mais la division dépend des règles d'urbanisme de la commune, de la configuration du terrain et du bâtiment, et elle demande des études, des autorisations et du temps. Une étude préalable permet de le savoir avant toute décision.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Notaires de France (Conseil supérieur du notariat), Note de conjoncture immobilière n° 72, juillet 2026 : https://acte3.notaires.fr/wp-content/uploads/2026/09/Note-de-conjoncture-n°72-Juillet-2026.pdf (consulté le 16/11/2026).</li>
  <li>Haut Conseil de stabilité financière, recommandation n° R-HCSF-2021-1 du 27 janvier 2021 relative à l'octroi de crédits immobiliers résidentiels en France : https://www.economie.gouv.fr/files/files/directions_services/hcsf/HCSF_Recommandation_R-HCSF-2021-1.pdf (consulté le 16/11/2026). Nous n'avons pas pu confirmer sur une page officielle les textes qui l'ont suivie ; votre banque ou votre courtier vous indiquera les règles appliquées aujourd'hui.</li>
  <li>Banque de France, « Crédits aux particuliers », septembre 2026, mis en ligne le 5 novembre 2026 (chiffre provisoire) : https://www.banque-france.fr/fr/statistiques/credit/credits-aux-particuliers-2026-09 (consulté le 16/11/2026).</li>
  <li>Insee Première n° 2064, « Un quart des ménages vivent dans un logement en sous-occupation très accentuée », juillet 2025 : https://www.insee.fr/fr/statistiques/8606928 (consulté le 16/11/2026).</li>
  <li>Service-public, « Déclaration préalable (DP) », fiche F17578 : https://www.service-public.gouv.fr/particuliers/vosdroits/F17578 (consulté le 16/11/2026).</li>
  <li>Ministère de la Justice, « Quel mandat de vente peut-on confier à un agent immobilier ? », mise à jour du 19 septembre 2025 : https://www.justice.fr/fiche/mandat-vente-on-confier-agent-immobilier (consulté le 16/11/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique, fiscal ou financier. Chaque bien est étudié au cas par cas ; consultez votre notaire et votre agent immobilier avant toute décision.</p>
"""))

# ---------------------------------------------------------------- 19/11/2026
ARTICLES.append(dict(
    slug="terrain-a-batir-val-de-marne-primo-accedant", date="2026-11-17", cat="Acheteurs · Terrain à bâtir", read="7 min",
    title="Primo-accédant : comment trouver un terrain à bâtir dans le Val-de-Marne ?",
    seo="Terrain à bâtir Val-de-Marne : guide du primo-accédant",
    desc="Primo-accédant : comment trouver un terrain à bâtir dans le Val-de-Marne ? Où chercher, quoi vérifier avant d'acheter, budget total et PTZ. Guide prudent.",
    body="""
<p class="answer">Les terrains à bâtir sont rares dans le Val-de-Marne, et ceux que l'on voit en annonce sont souvent des morceaux de parcelles déjà bâties. Il faut donc chercher à plusieurs endroits (annonces, agents, notaires, lots issus de divisions), puis vérifier trois choses avant de signer : que le terrain est réellement constructible selon le PLU, qu'un certificat d'urbanisme confirme votre projet, et que le budget complet, terrain et construction compris, tient la route.</p>

<h2>Pourquoi est-il si difficile de trouver un terrain à bâtir dans le Val-de-Marne ?</h2>
<p>Le Val-de-Marne est un département très urbanisé : il reste peu de grandes parcelles libres. Quand on cherche « terrain à bâtir 94 » en ligne, les premiers résultats sont presque tous des annonces (portails d'annonces, réseaux d'agences), pas des explications. Aucune des pages que nous avons consultées le 17 novembre 2026 ne détaille le budget complet d'un projet de construction dans le département, ni les règles d'urbanisme à vérifier avant d'acheter.</p>
<p>Un autre point compte pour les acheteurs : le schéma directeur de la région Île-de-France (SDRIF-E) vise la construction de 70 000 logements par an, et 64 551 logements ont été autorisés dans la région sur les douze mois de 2025 (DRIEAT). Les terrains issus de la division de grandes parcelles pavillonnaires font partie des réponses : selon une étude de l'Institut Paris Région citée par la presse spécialisée, cette « densification douce » produit environ 4 500 logements individuels par an dans la région.</p>

<h2>Où chercher un terrain à bâtir quand on est primo-accédant ?</h2>
<div class="table">
  <table>
    <thead><tr><th>Où chercher</th><th>À savoir</th></tr></thead>
    <tbody>
      <tr><td>Portails d'annonces et sites d'agences</td><td>Le plus visible, mais très disputé. Lisez l'annonce avec méthode : « constructible » doit être confirmé par le PLU, pas par le vendeur.</td></tr>
      <tr><td>Agents immobiliers de la commune</td><td>Ils connaissent les terrains avant la mise en ligne. Dites-leur votre budget, votre commune cible et que vous êtes prêt à construire.</td></tr>
      <tr><td>Notaires</td><td>Ils voient passer des ventes de terrains issus de successions ou de divisions et peuvent orienter.</td></tr>
      <tr><td>Lots issus d'une division de terrain</td><td>Un propriétaire qui détache une partie de sa parcelle crée un lot plus petit, donc souvent plus accessible. C'est une piste à surveiller, sans certitude d'en trouver un.</td></tr>
    </tbody>
  </table>
</div>

<h2>Que vérifier avant d'acheter un terrain à bâtir ?</h2>
<h3>1. La constructibilité : le PLU</h3>
<p>Cherchez l'adresse sur le <a href="https://www.geoportail-urbanisme.gouv.fr/" rel="noopener">Géoportail de l'urbanisme</a> : vous y trouvez la zone de la parcelle puis le règlement de la commune. Les articles à lire concernent l'emprise au sol, les retraits par rapport à la rue et aux voisins, l'accès, le stationnement et, le cas échéant, une taille minimale de terrain. Un PLU peut avoir été modifié ou remplacé par un PLU intercommunal : demandez à la mairie la version en vigueur. Notre guide <a href="/blog/diviser-son-terrain-plu.html">Diviser son terrain : ce que dit le PLU</a> explique comment lire ces règles.</p>
<h3>2. Le certificat d'urbanisme opérationnel</h3>
<p>Il permet de demander à la mairie si votre projet précis est réalisable sur ce terrain. Ce n'est pas une autorisation de construire, mais il est valable 18 mois à compter de sa délivrance (service-public.gouv.fr, fiche F1633). Une promesse de vente peut être signée sous la condition de son obtention : posez la question au notaire.</p>
<h3>3. Les risques du sol</h3>
<p>Pour un terrain non bâti et constructible situé en zone d'exposition moyenne ou forte au retrait-gonflement des argiles, le vendeur doit, selon la presse spécialisée, fournir une étude géotechnique (article L132-4 du Code de la construction et de l'habitation). Nous n'avons pas pu lire ce texte sur Légifrance : vérifiez votre adresse sur <a href="https://www.georisques.gouv.fr/" rel="noopener">Géorisques</a> et confirmez avec le notaire.</p>
<h3>4. L'accès et les réseaux</h3>
<p>Demandez comment le lot est desservi (voie, eau, électricité, assainissement) et qui paie les raccordements. Cela change fortement le prix réel : un terrain moins cher en annonce peut coûter plus cher une fois relié aux réseaux. Nous ne publions aucun chiffre de raccordement, car il dépend de chaque terrain.</p>

<h2>Quel budget prévoir au-delà du prix du terrain ?</h2>
<p>Le prix affiché n'est qu'une partie du projet. Voici les postes à prévoir, sans chiffre inventé : demandez un devis ou une confirmation pour chacun.</p>
<ul>
  <li><strong>Le terrain</strong> et les frais de notaire de l'acquisition (le notaire donne le montant exact pour votre dossier).</li>
  <li><strong>L'étude de sol</strong>, si elle n'est pas fournie par le vendeur, et les raccordements aux réseaux.</li>
  <li><strong>La construction</strong> : avec un contrat de construction de maison individuelle, le constructeur doit avoir souscrit une garantie de livraison, au sens de la loi, et vous en remettre l'attestation, ainsi que celle de son assurance de responsabilité professionnelle et de son assurance décennale (service-public.gouv.fr, fiche F34554).</li>
  <li><strong>La taxe d'aménagement</strong>, due par le propriétaire pour les travaux soumis à autorisation, au-delà d'un seuil de surface (service-public.gouv.fr).</li>
  <li><strong>Les assurances et le financement</strong> : le prêt, ses frais et l'assurance emprunteur.</li>
</ul>
<p>Le permis de construire d'une maison individuelle est instruit en deux mois après dépôt d'un dossier complet (le délai est plus long dans certains secteurs protégés), et il est valable trois ans (service-public.gouv.fr, fiche F1986, vérifiée le 13 février 2026). Le chantier s'ajoute à ces délais.</p>

<h2>Le prêt à taux zéro peut-il m'aider à construire ?</h2>
<p>Peut-être. Selon service-public.gouv.fr (page vérifiée le 15 septembre 2026), le prêt à taux zéro (PTZ) s'adresse aux personnes qui n'ont pas été propriétaires de leur résidence principale au cours des deux années précédentes, pour acheter ou construire leur résidence principale. Il doit compléter au moins un autre prêt, et vos revenus doivent rester sous un plafond qui dépend du nombre de personnes logées et de la commune.</p>
<p>Les conditions de zone ont changé pour les offres de prêt émises à partir d'avril 2025. Lors de notre relecture du 19 novembre 2026, nous n'avons pas pu confirmer sur la page officielle quelles communes sont éligibles pour un logement neuf, ni jusqu'à quelle date : faites la simulation officielle ou posez la question à votre banque, qui dira aussi si le terrain entre dans le coût retenu. Nous ne publions aucun plafond.</p>
<p class="callout"><strong>À retenir :</strong> cette page ne remplace ni un courtier, ni une banque, ni un notaire. Les règles des aides changent d'une année à l'autre ; vérifiez la version en vigueur le jour de votre demande.</p>

<h2>Pourquoi les lots issus de division comptent pour les primo-accédants ?</h2>
<p>Une grande maison sur un grand terrain est souvent hors de portée d'un premier achat. Quand son propriétaire peut, selon le PLU, détacher un lot, deux biens plus accessibles apparaissent au lieu d'un seul. Pour un primo-accédant, c'est un terrain à bâtir ou un logement à une taille et un budget plus réalistes. Pour le vendeur, c'est parfois une autre voie que la baisse de prix, et pour la commune, du logement créé dans un tissu déjà urbanisé, sans consommer d'espaces naturels.</p>
<p>Cette voie ne se décrète pas : elle dépend du PLU de chaque commune, de l'accès et des réseaux. C'est ce que PLU Value étudie avec les propriétaires : voir <a href="/division-terrain">la division de terrain</a> et <a href="/notre-methode">notre méthode</a>. Côté vendeur, lire aussi <a href="/blog/vendre-une-partie-de-son-terrain-maison-trop-grande.html">Maison devenue trop grande : vendre une partie de son terrain</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Un primo-accédant peut-il obtenir un prêt à taux zéro pour construire une maison ?</summary><p>Oui, sous conditions. Selon service-public.gouv.fr (page vérifiée le 15 septembre 2026), le prêt à taux zéro concerne les personnes qui n'ont pas été propriétaires de leur résidence principale au cours des deux années précédentes, pour acheter ou construire leur résidence principale, en complément d'un autre prêt et sous plafond de revenus. Les conditions de zone dépendent de la date de l'offre de prêt : la banque ou le simulateur officiel confirme votre cas.</p></details>
<details><summary>Qu'est-ce qu'un certificat d'urbanisme opérationnel et pourquoi le demander avant d'acheter ?</summary><p>C'est un document de la mairie qui indique si un projet précis est réalisable sur un terrain. Il n'est pas une autorisation de construire. Il est valable 18 mois à compter de sa délivrance (service-public.gouv.fr).</p></details>
<details><summary>Combien de temps faut-il pour obtenir un permis de construire pour une maison ?</summary><p>Pour une maison individuelle, le délai d'instruction est de deux mois à compter du dépôt d'un dossier complet, davantage dans certains secteurs protégés ; le permis est ensuite valable trois ans (service-public.gouv.fr, page vérifiée le 13 février 2026). Cela ne comprend ni la préparation du dossier ni le chantier.</p></details>
<details><summary>Qui paie la taxe d'aménagement ?</summary><p>Le propriétaire, pour les travaux soumis à autorisation qui dépassent un seuil de surface (service-public.gouv.fr). Le montant dépend de la surface et des taux votés localement : la mairie le précise.</p></details>
<details><summary>PLU Value vend-elle des terrains à bâtir ?</summary><p>Non. PLU Value étudie avec le propriétaire ce que son bien permet et, pour les projets qu'elle retient, finance les études et les démarches. PLU Value ne vend pas et ne publie pas d'annonces : la vente est faite par une agence immobilière. Aucun terrain n'est proposé sur cette page.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Service-public.gouv.fr, prêt à taux zéro (« vérifié le 15 septembre 2026 ») : https://www.service-public.gouv.fr/particuliers/vosdroits/F10871 (consulté le 17/11/2026, relu le 19/11/2026 ; conditions de zone pour le neuf et date de fin du dispositif non confirmées à la relecture).</li>
  <li>Service-public.gouv.fr, certificat d'urbanisme (valable 18 mois ; « vérifié le 2 juillet 2025 ») : https://www.service-public.gouv.fr/particuliers/vosdroits/F1633 (consulté le 17/11/2026, relu le 19/11/2026).</li>
  <li>Service-public.gouv.fr, permis de construire (délai d'instruction, validité ; « vérifié le 13 février 2026 ») : https://www.service-public.gouv.fr/particuliers/vosdroits/F1986 (consulté le 17/11/2026, relu le 19/11/2026).</li>
  <li>Service-public.gouv.fr, contrat de construction de maison individuelle (« vérifié le 10 juillet 2026 ») : https://www.service-public.gouv.fr/particuliers/vosdroits/F34554 (consulté le 17/11/2026, relu le 19/11/2026).</li>
  <li>Service-public.gouv.fr, taxe d'aménagement (actualité publiée le 7 janvier 2026) : https://www.service-public.gouv.fr/particuliers/actualites/A15416 (consulté le 17/11/2026, relu le 19/11/2026).</li>
  <li>Construires.fr, étude géotechnique en zone d'argile (article L132-4 du Code de la construction et de l'habitation ; source non officielle, texte de loi non lu) : https://www.construires.fr/etude-geotechnique-loi-elan-zone-argile-obligatoire/ (consulté le 17/11/2026).</li>
  <li>Géoportail de l'urbanisme : https://www.geoportail-urbanisme.gouv.fr/ ; Géorisques : https://www.georisques.gouv.fr/ (consultés le 17/11/2026).</li>
  <li>Région Île-de-France, « Le SDRIF-E officiellement adopté », 13 juin 2025 (70 000 logements par an) : https://www.iledefrance.fr/toutes-les-actualites/le-sdrif-e-officiellement-adopte-au-terme-de-3-annees-de-preparation (consulté le 19/11/2026).</li>
  <li>DRIEAT Île-de-France, bilan trimestriel des chiffres du bâtiment francilien, 4e trimestre 2025, publié le 4 mars 2026 (logements autorisés, cumul sur douze mois au 31 décembre 2025) : https://www.drieat.ile-de-france.developpement-durable.gouv.fr/IMG/pdf/bilan_trimestriel_des_chiffres_du_batiment_francilien_t4_2025_vfinal.pdf (consulté le 19/11/2026).</li>
  <li>Lesepl.fr, « Des trajectoires et des pistes pour accompagner la mutation des tissus pavillonnaires », 29 novembre 2024, qui rend compte de l'étude de l'Institut Paris Région (4 500 logements individuels par an ; source secondaire, étude d'origine non lue) : https://lesepl.fr/2024/11/des-trajectoires-et-des-pistes-pour-accompagner-la-mutation-des-tissus-pavillonnaires/ (consulté le 19/11/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique, fiscal ni financier. Consultez un notaire, un courtier ou une banque et la mairie de votre commune avant toute décision.</p>
"""))

ARTICLES.append(dict(
    slug="diviser-son-terrain-saint-maur-des-fosses", date="2026-11-19", cat="Par commune · Saint-Maur-des-Fossés", read="8 min",
    title="Peut-on diviser son terrain à Saint-Maur-des-Fossés ?",
    seo="Diviser son terrain à Saint-Maur-des-Fossés : le PLUi",
    desc="Diviser son terrain à Saint-Maur-des-Fossés : zone UP du PLUi, bande de 20 m, emprise 40 %, pleine terre 50 %, retraits. Ce qu'il faut vérifier avant.",
    body="""
<p class="answer">Peut-on diviser son terrain à Saint-Maur-des-Fossés ? Parfois, mais plus rarement qu'on ne le croit. Dans la zone pavillonnaire (zone UP du PLUi), on ne construit que dans une bande de 20 mètres depuis la rue, la moitié du terrain doit rester en pleine terre, et ces règles s'appliquent à chaque lot créé. Le fond de jardin se détache donc rarement ; un terrain large sur la rue ou à l'angle de deux rues a plus de chances. Tout dépend de votre parcelle.</p>

<h2>J'ai un grand jardin à Saint-Maur : est-ce que cela suffit ?</h2>
<p>La maison a été achetée il y a trente ans, à La Varenne, à Adamville ou ailleurs dans la boucle de la Marne. Le jardin est grand, vous n'en utilisez plus que la moitié, et un voisin vous a dit un jour : « Vous pourriez vendre un bout de terrain. »</p>
<p>La surface ne suffit pas. À Saint-Maur, ce qui compte d'abord, c'est la forme du terrain : sa largeur sur la rue, la place de la maison, les arbres. Avant de parler de prix, il faut lire le règlement.</p>

<h2>Quel règlement d'urbanisme s'applique à Saint-Maur aujourd'hui ?</h2>
<p>Ce n'est plus le PLU de la commune. Saint-Maur-des-Fossés relève du plan local d'urbanisme intercommunal (PLUi) de Paris Est Marne &amp; Bois, approuvé par le conseil de territoire le 12 décembre 2023 et entré en vigueur le 12 janvier 2024. La Ville indique qu'il s'inscrit dans la continuité de l'ancien PLU communal.</p>
<p>Le règlement est commun aux treize communes du territoire, mais chaque article contient un passage propre à Saint-Maur. C'est lui qu'il faut lire : les règles de <a href="/blog/diviser-son-terrain-champigny-sur-marne.html">Champigny-sur-Marne</a>, par exemple, ne sont pas les mêmes.</p>
<p class="callout"><strong>Limite de cette page :</strong> nous avons lu le règlement de la zone UP dans sa version approuvée le 12 décembre 2023. Le territoire indique qu'une première évolution du PLUi a été approuvée le 6 mai 2025 et a mis en ligne un règlement mis à jour, que nous n'avons pas pu ouvrir. Nous n'avons lu ni le plan de zonage, ni le plan de prévention du risque d'inondation. Faites confirmer chaque règle par le service urbanisme avant toute décision.</p>

<h2>Ma maison est-elle en zone pavillonnaire ?</h2>
<p>Le règlement décrit la zone UP comme celle des « secteurs pavillonnaires à préserver ». Elle reprend l'ancienne zone U3 du PLU communal, avec deux secteurs particuliers, UPa et UPb (anciens U3a et U3b).</p>
<p>Pour connaître votre zone, consultez le plan de zonage sur le site de Paris Est Marne &amp; Bois ou le <a href="https://www.geoportail-urbanisme.gouv.fr/" rel="noopener">Géoportail de l'urbanisme</a>.</p>

<h2>Que dit le règlement de la zone UP pour un terrain que l'on veut diviser ?</h2>
<p>Première règle, la plus importante : en cas de lotissement ou de division, « le règlement s'applique à chaque lot issu de la division » (article UP.2, point 4). Chaque lot est donc examiné séparément, y compris celui qui garde la maison.</p>
<div class="table">
  <table>
    <thead><tr><th>Ce que vous voulez savoir</th><th>Ce que dit le règlement (Saint-Maur, zone UP)</th><th>Article</th></tr></thead>
    <tbody>
      <tr><td>Faut-il une surface minimale ?</td><td>Nous n'en avons trouvé aucune pour Saint-Maur.</td><td>UP.3 à UP.5</td></tr>
      <tr><td>Où peut-on construire ?</td><td>Dans une bande de 20 m de profondeur depuis la rue. Au-delà : seulement annexes, piscines et terrasses non couvertes.</td><td>UP.6</td></tr>
      <tr><td>À quelle distance de la rue ?</td><td>Recul d'au moins 5 m (3 m en UPa, 7 m le long des quais de Marne).</td><td>UP.6</td></tr>
      <tr><td>À quelle distance des voisins ?</td><td>Dans la bande, la construction peut toucher une seule limite latérale, avec un mur sans ouverture. Sinon, retrait de 6 m si la façade a des baies, 4 m sans baie. En fond de parcelle : 8 m avec baies, 4 m sans.</td><td>UP.7</td></tr>
      <tr><td>Entre deux maisons sur un même terrain ?</td><td>8 m si l'une des façades a des baies, 4 m sinon.</td><td>UP.8</td></tr>
      <tr><td>Quelle surface bâtie au sol ?</td><td>40 % du terrain au plus (50 % en UPa).</td><td>UP.9</td></tr>
      <tr><td>Quelle part de jardin ?</td><td>Au moins 50 % du terrain en espaces verts de pleine terre (20 % en UPa, 30 % en UPb).</td><td>UP.14</td></tr>
      <tr><td>Et les arbres ?</td><td>Toute construction nouvelle se tient à 5 m au moins du collet des arbres ; un arbre à planter par tranche de 100 m² de terrain libre.</td><td>UP.15</td></tr>
      <tr><td>Combien de places de stationnement ?</td><td>1,5 place par logement à plus de 500 m d'une gare ou d'un transport en site propre, 1 place à moins de 500 m.</td><td>UP.17</td></tr>
      <tr><td>Quel accès ?</td><td>Un accès d'au moins 3,50 m de large sur une voie ouverte à la circulation, directement ou par une servitude de passage de même largeur.</td><td>UP.19</td></tr>
    </tbody>
  </table>
</div>
<p>Le règlement renvoie aussi au plan de prévention du risque d'inondation : en zone inondable, une construction n'est admise que si elle est compatible avec ce plan.</p>

<h2>Pourquoi la bande de 20 mètres décide-t-elle de presque tout ?</h2>
<p>Parce qu'elle écarte le projet auquel on pense en premier : la maison neuve au fond du jardin. Au-delà de 20 mètres, le texte lu n'admet que des annexes, des piscines et des terrasses.</p>
<p>Ce qui reste possible se joue en façade. Exemple de calcul, qui ne vaut pour aucun terrain réel : avec un recul de 5 m et une bande de 20 m, il reste 15 m de profondeur. Sur un lot large de 12 m, une maison posée sur une limite latérale et tenue à 4 m de l'autre, sans baie de ce côté, dispose de 8 m de largeur. Chaque lot doit encore respecter l'emprise, la pleine terre, le stationnement et la distance aux arbres.</p>
<p>La division concerne donc surtout les terrains larges sur la rue, ceux qui donnent sur deux rues, ou les maisons implantées d'un seul côté de la parcelle. Même là, rien n'est acquis.</p>

<h2>Quelles sont mes options si mon terrain est grand ?</h2>
<ul>
  <li><strong>Ne rien faire.</strong> C'est un choix respectable.</li>
  <li><strong>Vendre la maison et tout le terrain.</strong> C'est le plus simple. Si le terrain avait un potentiel, c'est l'acheteur qui en profitera.</li>
  <li><strong>Diviser, si le règlement le permet.</strong> Vous gardez la maison et un jardin plus petit, ou vous vendez deux biens au lieu d'un. C'est plus long, et cela n'aboutit pas toujours. Voir notre page <a href="/division-terrain">division de terrain</a>.</li>
</ul>

<h2>Quelles démarches pour diviser à Saint-Maur ?</h2>
<ol>
  <li><strong>Vérifier la zone</strong> et lire le règlement à jour.</li>
  <li><strong>Demander un certificat d'urbanisme opérationnel.</strong> Il indique si le projet est réalisable sur la parcelle. La mairie répond en deux mois et le certificat est valable 18 mois (service-public.gouv.fr, fiche F1633).</li>
  <li><strong>Faire dessiner la division</strong> par un géomètre-expert, avec les lots et les accès.</li>
  <li><strong>Déposer la demande d'autorisation.</strong> Service-public.gouv.fr classe la division d'un terrain en plusieurs lots parmi les travaux soumis à déclaration préalable : un mois d'instruction, deux mois en général en secteur protégé, validité de trois ans (fiche F17578). Certains projets demandent une autre autorisation, point que nous n'avons pas relu sur une page officielle : la mairie le précisera.</li>
  <li><strong>Signer chez le notaire</strong>, qui chiffre aussi les impôts et taxes de votre cas. La vente elle-même est confiée à une agence immobilière.</li>
</ol>
<p>Le détail de ces étapes est dans <a href="/blog/etapes-division-parcellaire.html">Les étapes d'une division parcellaire</a>.</p>

<h2>Pourquoi ne pas le faire seul ?</h2>
<p>Parce qu'une division réussie à Saint-Maur tient à quelques mètres. Il faut lire le règlement comme le lira l'instructeur (urbanisme, droit), placer une maison qui respecte les retraits, les arbres et la pleine terre sur chacun des lots (architecture, géomètre), chiffrer les travaux et les raccordements, savoir ce qui se vend dans le quartier, et avancer les frais pendant des mois sans savoir si la mairie dira oui.</p>
<p>Mal préparée, une demande peut être refusée, et les frais sont dépensés pour rien. PLU Value réunit ces métiers et commence par une étude gratuite. Pour les projets qu'elle retient, elle finance les études et les démarches et partage avec vous la valeur créée au-dessus d'un prix de référence fixé ensemble : elle a donc le même intérêt que vous à ne lancer que ce qui tient. Voir <a href="/notre-methode">notre méthode</a> et <a href="/nos-engagements">nos engagements</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Y a-t-il une surface minimale pour diviser un terrain à Saint-Maur-des-Fossés ?</summary><p>Nous n'avons trouvé aucune surface minimale de terrain pour Saint-Maur dans le règlement de la zone UP du PLUi (version approuvée le 12 décembre 2023). Ce sont les autres règles, appliquées à chaque lot, qui limitent la division : bande de 20 m, emprise de 40 %, 50 % de pleine terre, retraits.</p></details>
<details><summary>Peut-on construire une maison au fond de son jardin à Saint-Maur ?</summary><p>En zone UP, le règlement que nous avons lu n'autorise les constructions que dans une bande de 20 m de profondeur depuis la rue. Au-delà, seules les annexes, les piscines et les terrasses non couvertes sont admises. Vérifiez la zone de votre terrain et la version à jour du règlement auprès du service urbanisme.</p></details>
<details><summary>PLU Value peut-elle dire si mon terrain est divisible ?</summary><p>Pas sans l'étudier. Aucune page ne peut dire qu'un terrain précis est divisible : cela dépend de sa zone, de ses dimensions, de la place de la maison et des arbres. L'étude de PLU Value est gratuite et commence par cette vérification.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Paris Est Marne &amp; Bois, « Plan local d'urbanisme intercommunal » (approbation du 12 décembre 2023, évolution approuvée le 6 mai 2025, pièces du dossier) : https://www.parisestmarnebois.fr/fr/plan-local-durbanisme-intercommunal (consulté le 19/11/2026).</li>
  <li>Ville de Saint-Maur-des-Fossés, « Élaboration du plan local d'urbanisme intercommunal » (entrée en vigueur le 12 janvier 2024, continuité avec le PLU communal) : https://www.saint-maur.com/ma-ville/cadre-de-vie/les-grands-projets/elaboration-du-plan-local-durbanisme-intercommunal (consulté le 19/11/2026).</li>
  <li>PLUi Paris Est Marne &amp; Bois, règlement de la zone UP (pièce 5.5), version « PLUi approuvé le 12 décembre 2023 », passages « Pour la commune de Saint-Maur-des-Fossés » des articles UP.2, UP.6, UP.7, UP.8, UP.9, UP.14, UP.15, UP.17 et UP.19 : https://parisestmarnebois.fr/sites/default/files/2023-12/5-5_PEMB-PLUi-UP-REGLEMENT.pdf (consulté le 19/11/2026).</li>
  <li>Même règlement, version mise en ligne en juin 2025 : https://www.parisestmarnebois.fr/sites/default/files/2025-06/5-5_PEMB-PLUi_UP-REGLEMENT.pdf (non lu : le fichier n'a pas pu être ouvert le 19/11/2026).</li>
  <li>Service-public.gouv.fr, « Certificat d'urbanisme », fiche F1633 : https://www.service-public.gouv.fr/particuliers/vosdroits/F1633 (consulté le 19/11/2026).</li>
  <li>Service-public.gouv.fr, « Déclaration préalable (DP) », fiche F17578, vérifiée le 22 octobre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F17578 (consulté le 19/11/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique ni fiscal, et ne dit rien d'un terrain en particulier. Consultez le service urbanisme de la mairie et un notaire avant toute décision.</p>
"""))

ARTICLES.append(dict(
    slug="vendre-la-maison-de-ses-parents-apres-un-deces", date="2026-11-23", cat="Succession · Maison des parents", read="7 min",
    title="Vendre la maison de ses parents après un décès : par quoi commencer ?",
    seo="Vendre la maison de ses parents après un décès",
    desc="Notaire, délais, accord entre frères et sœurs, frais d'une maison vide, diagnostics : les étapes pour vendre la maison de ses parents, et une piste méconnue.",
    body="""
<p class="answer">Pour vendre la maison de ses parents après un décès, il faut d'abord passer chez le notaire : dès qu'une succession comprend un bien immobilier, son intervention est obligatoire et il établit l'attestation de propriété au nom des héritiers. Il faut ensuite l'accord de tous les héritiers sur la vente et sur le prix. Avant de fixer ce prix, une question mérite d'être posée : cette maison doit-elle forcément se vendre en un seul morceau ?</p>

<h2>La maison est vide, les papiers s'accumulent : par quoi commencer ?</h2>
<p>Vous avez les clés, des pièces pleines de souvenirs, et des frères et sœurs qui n'ont pas tous le même rythme. Selon l'Insee, un héritier d'un bien immobilier a en moyenne 54 ans [8] : on hérite en pleine vie active, souvent loin de la maison, avec peu de temps pour s'en occuper.</p>
<p>Le premier rendez-vous est chez le notaire. Le recours à un notaire est obligatoire quand la succession comprend un bien immobilier ; il l'est aussi quand elle atteint 5 965 € ou qu'il existe un testament ou une donation entre époux [1]. Le notaire établit l'attestation de propriété immobilière, l'acte qui constate que la maison appartient désormais aux héritiers [1].</p>
<p>D'après un site d'information des notaires, tant que cette attestation n'est pas enregistrée, aucune vente ne peut être réalisée [10]. Nous n'avons pas trouvé cette précision sur une page de l'administration : demandez à votre notaire à quel moment vous pourrez signer.</p>

<h2>Sommes-nous pressés par des délais ?</h2>
<p>Oui, mais moins qu'on ne le croit pour la vente elle-même. Trois délais sont à connaître.</p>
<div class="table"><table>
  <thead><tr><th>Démarche</th><th>Délai</th><th>Source</th></tr></thead>
  <tbody>
    <tr><td>Accepter ou refuser la succession</td><td>Personne ne peut vous obliger à choisir pendant 4 mois ; ensuite, si l'on vous somme de choisir, vous avez 2 mois ; sans sommation, 10 ans au plus</td><td>[2]</td></tr>
    <tr><td>Déposer la déclaration de succession</td><td>6 mois à compter du décès (décès en France métropolitaine)</td><td>[4]</td></tr>
    <tr><td>En cas de retard</td><td>Intérêt de 0,20 % par mois, et majoration de 10 % à partir du 13e mois</td><td>[4]</td></tr>
  </tbody>
</table></div>
<p>Ces délais concernent l'administration fiscale, pas la vente. Rien n'oblige à vendre la maison dans les six mois. Mais si des droits de succession sont dus, il faut les régler alors que l'argent de la maison n'est pas encore là : parlez-en tôt au notaire, qui vous dira ce qui s'applique à votre succession. Nous ne chiffrons aucun cas particulier.</p>

<h2>Faut-il que tous les frères et sœurs soient d'accord ?</h2>
<p>Oui. Tant que le partage n'est pas fait, vous êtes en indivision, et pour vendre un bien immobilier, « la décision doit être prise à l'unanimité » [3]. Le tribunal peut autoriser la vente à la demande d'héritiers qui ont au moins les deux tiers des droits, sauf si la propriété est démembrée (usufruit d'un côté, nue-propriété de l'autre) [3].</p>
<p>Le plus souvent, le désaccord ne porte pas sur le principe mais sur le prix. Si c'est votre cas, lisez <a href="/blog/maison-en-indivision-qui-ne-se-vend-pas.html">Maison en indivision qui ne se vend pas : que peuvent faire les héritiers ?</a></p>

<h2>Que coûte une maison qui reste vide ?</h2>
<p>Une maison fermée continue de coûter, et ces frais se partagent entre héritiers.</p>
<ul>
  <li><strong>L'assurance.</strong> Le logement doit rester assuré pendant tout le règlement de la succession. Les contrats se poursuivent, et les héritiers préviennent l'assureur du décès [5]. Demandez-lui par écrit ce que le contrat couvre quand la maison n'est plus habitée : nous n'avons pas trouvé de règle officielle sur ce point.</li>
  <li><strong>Les impôts locaux.</strong> La taxe foncière reste due. S'y ajoute, dans certaines communes, une taxe sur les logements vacants : elle vise les logements non meublés et inoccupés depuis au moins un an dans les zones où le logement manque, ou depuis plus de deux ans dans les communes qui l'ont décidé [6]. La fiche officielle prévoit que la taxe n'est pas due quand la vacance ne dépend pas de vous, par exemple un logement mis en vente au prix du marché qui ne trouve pas d'acheteur [6]. Nous avons lu cette fiche dans sa version traduite, et ces règles doivent changer en 2027 : faites confirmer votre cas par votre centre des impôts.</li>
  <li><strong>L'entretien.</strong> Chauffage hors gel, jardin, toiture, visites régulières : une maison fermée demande des visites régulières.</li>
</ul>

<h2>Quels diagnostics faut-il avant de mettre en vente ?</h2>
<p>La maison de vos parents a souvent plusieurs décennies. Le dossier à remettre à l'acheteur comprend notamment le diagnostic de performance énergétique (DPE), le constat de risque d'exposition au plomb, l'état d'amiante, l'état des installations d'électricité et de gaz de plus de quinze ans, l'état de l'assainissement non collectif, l'état relatif aux termites, l'état des risques et le diagnostic bruit, selon l'âge et la situation du bien [7].</p>
<p>Si la maison est mal classée au DPE, un audit énergétique s'ajoute : en métropole, il concerne les maisons classées E, F ou G [7]. Ces deux fiches ont été lues dans leur version traduite, et la plus ancienne ne cite que F et G : le diagnostiqueur vous confirmera la règle à jour.</p>

<h2>Vendre en l'état, baisser le prix, attendre : quelles options ?</h2>
<div class="table"><table>
  <thead><tr><th>Option</th><th>Ce qu'elle apporte</th><th>Sa limite</th></tr></thead>
  <tbody>
    <tr><td>Garder la maison</td><td>Du temps pour décider, un lieu de famille</td><td>Les frais courent, et il faut s'entendre sur qui paie et qui s'en occupe</td></tr>
    <tr><td>Vendre en l'état</td><td>Simple, une seule vente</td><td>Une grande maison ancienne, à rénover, coûte cher au total : peu d'acheteurs ont ce budget</td></tr>
    <tr><td>Baisser le prix</td><td>Peut déclencher une offre</td><td>Chaque héritier reçoit moins</td></tr>
    <tr><td>Étudier une vente en plusieurs lots</td><td>S'adresse à d'autres acheteurs, à des budgets plus courants</td><td>Pas possible partout : cela dépend des règles de la commune</td></tr>
  </tbody>
</table></div>
<p>La dernière option est celle dont les guides ne parlent pas. Beaucoup de maisons de parents ont été bâties sur de grands terrains, ou comptent plus de pièces qu'une famille n'en cherche aujourd'hui. Selon le plan local d'urbanisme, il est parfois possible de <a href="/division-terrain">détacher une partie du terrain</a> pour qu'une maison y soit construite, ou de créer plusieurs logements dans la maison. Voir aussi <a href="/blog/diviser-une-maison-en-plusieurs-logements.html">Diviser une maison en plusieurs logements</a>.</p>
<p>Ce n'est pas automatique, et personne ne peut le dire sans avoir lu le règlement de la zone et regardé le terrain. Mais c'est avant la mise en vente qu'il faut se poser la question : une fois la maison vendue entière, c'est l'acheteur qui décidera de ce qu'il en fait.</p>
<p>Un point d'attention : l'impôt sur une éventuelle plus-value se calcule à partir de la valeur retenue pour les droits de succession [9]. Le choix entre vendre en l'état et vendre en lots peut donc avoir un effet fiscal. Faites-le chiffrer par le notaire avant de décider.</p>

<h2>Pourquoi ne pas le faire seuls ?</h2>
<p>Parce qu'une division demande plusieurs métiers en même temps : lire le règlement d'urbanisme, vérifier que le terrain ou le bâtiment s'y prête, faire dessiner le projet, obtenir des devis, connaître les prix du quartier, déposer les demandes en mairie, et avancer les frais pendant des mois.</p>
<p>Mal préparée, une demande peut être refusée par la mairie, ou coûter des frais sans résultat. Dans une succession, où chacun attend sa part, c'est le scénario à éviter.</p>
<p>PLU Value réunit ces métiers. L'étude est gratuite ; si rien n'est réaliste, nous vous le disons, avec la raison. Pour les projets que nous retenons, nous engageons nos propres moyens dans les études et les démarches : nous avons donc le même intérêt que vous à bien faire. La vente reste confiée à une agence immobilière, et les actes à votre notaire. Notre page <a href="/succession-maison-familiale">succession et maison familiale</a> explique comment nous travaillons avec les héritiers ; vous pouvez aussi <a href="/diagnostic">nous présenter le bien</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Peut-on vendre la maison de ses parents sans notaire ?</summary><p>Non. Le recours à un notaire est obligatoire dès que la succession comprend un bien immobilier : il établit l'attestation de propriété immobilière au nom des héritiers, puis l'acte de vente.</p></details>
<details><summary>Combien de temps a-t-on pour vendre la maison après le décès ?</summary><p>Aucun délai n'est imposé pour vendre. En revanche, la déclaration de succession doit être déposée dans les six mois du décès, et un retard entraîne un intérêt de 0,20 % par mois. Le notaire vous indiquera votre calendrier.</p></details>
<details><summary>Un frère ou une sœur peut-il empêcher la vente ?</summary><p>Oui, en principe : la vente d'un bien immobilier en indivision se décide à l'unanimité. Le tribunal peut l'autoriser à la demande d'héritiers ayant au moins les deux tiers des droits, sauf si la propriété est démembrée.</p></details>
<details><summary>Faut-il continuer à assurer la maison vide ?</summary><p>Oui. Le logement doit rester assuré pendant tout le règlement de la succession, et les héritiers doivent prévenir l'assureur du décès. Demandez-lui ce que le contrat couvre quand la maison n'est plus occupée.</p></details>
<details><summary>La maison de mes parents peut-elle être divisée ?</summary><p>Personne ne peut le dire sans l'étudier. Cela dépend du plan local d'urbanisme, des dimensions du terrain, de la place de la maison et du marché local. L'étude de PLU Value est gratuite et commence par cette vérification.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Service-public.gouv.fr, « Le recours à un notaire est-il obligatoire dans le cadre d'une succession ? », fiche F1295, vérifiée le 1er janvier 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F1295 (consulté le 23/11/2026).</li>
  <li>Service-public.gouv.fr, « Accepter ou renoncer à la succession (option successorale) », fiche F1199, vérifiée le 19 novembre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F1199 (consulté le 23/11/2026).</li>
  <li>Service-public.gouv.fr, « Succession : indivision entre les héritiers », fiche F1296, vérifiée le 16 avril 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F1296 (consulté le 23/11/2026).</li>
  <li>Service-public.gouv.fr, « Droits de succession - Déclaration », fiche F80, vérifiée le 14 septembre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F80 (consulté le 23/11/2026).</li>
  <li>Service-public.gouv.fr, « Un proche est décédé », fiche F16507, vérifiée le 1er octobre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F16507 (consulté le 23/11/2026).</li>
  <li>Service-public.gouv.fr, taxes sur les logements vacants, fiche F17293 : https://www.service-public.gouv.fr/particuliers/vosdroits/F17293 (consulté le 23/11/2026, version anglaise de la fiche, datée du 9 janvier 2024) ; actualité sur la réforme prévue en 2027 : https://www.service-public.gouv.fr/particuliers/actualites/A18896 (consulté le 23/11/2026, version anglaise).</li>
  <li>Service-public.gouv.fr, diagnostics immobiliers en cas de vente, fiche F10798 : https://www.service-public.gouv.fr/particuliers/vosdroits/F10798 ; audit énergétique, fiche F37110, vérifiée le 14 septembre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F37110 (consultés le 23/11/2026, versions anglaises des fiches).</li>
  <li>Insee Analyses n° 125, « Les héritiers d'un bien immobilier ont en moyenne 54 ans, les bénéficiaires d'une donation en ont 48 », 6 octobre 2026 : https://www.insee.fr/fr/statistiques/9061645 (consulté le 23/11/2026).</li>
  <li>Service-public.gouv.fr, plus-value immobilière, fiche F10864, vérifiée le 15 avril 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F10864 (consulté le 23/11/2026, version anglaise de la fiche).</li>
  <li>Efficience notaires, « Attestation de propriété immobilière » (site d'information notarial, non officiel) : https://efficience.notaires.fr/besoins/attestation-de-propriete-immobiliere-succession/ (consulté le 23/11/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique ni fiscal. Consultez votre notaire avant toute décision.</p>
"""))

# ---------------------------------------------------------------- 26/11/2026
ARTICLES.append(dict(
    slug="declaration-prealable-de-division", date="2026-11-26", cat="Urbanisme · Déclaration préalable", read="7 min",
    title="Déclaration préalable de division : faut-il la déposer, avec quelles pièces et quels délais ?",
    seo="Déclaration préalable de division : pièces, délais, étapes",
    desc="Faut-il une déclaration préalable pour diviser un terrain ? Cerfa, pièces, délai d'un mois, affichage, cas dispensés : la procédure sourcée.",
    body="""
<p class="answer">Oui, en principe : pour détacher une ou plusieurs parcelles en vue d'y construire, il faut déposer une déclaration préalable (DP) en mairie, sauf si la division crée des voies ou des équipements communs, auquel cas c'est un permis d'aménager. La mairie dispose d'un mois pour répondre, en général deux mois en secteur protégé, et son silence vaut accord. Une division sans projet de construction est, elle, dispensée de formalité d'urbanisme hors périmètre protégé [1].</p>

<h2>Quand une déclaration préalable est-elle obligatoire pour diviser un terrain ?</h2>
<p>Le code de l'urbanisme appelle « lotissement » toute division d'une propriété foncière ayant pour objet de créer un ou plusieurs lots destinés à être bâtis [2]. Quand un lotissement n'est pas soumis à permis d'aménager, il fait l'objet d'une déclaration préalable [3]. C'est le cas le plus courant pour un particulier qui détache un terrain à bâtir de son jardin.</p>
<div class="table"><table>
<thead><tr><th>Votre situation</th><th>Formalité (d'après service-public.gouv.fr)</th></tr></thead>
<tbody>
<tr><td>Détacher un lot pour y construire, sans voie ni espace commun</td><td>Déclaration préalable [1]</td></tr>
<tr><td>Diviser sans aucun projet de construction, hors périmètre protégé</td><td>Aucune formalité d'urbanisme [1]</td></tr>
<tr><td>Division avec création de voies ou d'équipements communs</td><td>Permis d'aménager [1]</td></tr>
<tr><td>Division en secteur protégé (abords de monument historique, site patrimonial, site classé)</td><td>À confirmer en mairie : la fiche officielle se contredit et indique être « en cours de mise à jour » [1]</td></tr>
</tbody></table></div>
<p>Certaines divisions ne demandent ni DP ni permis d'aménager : par exemple le détachement d'un terrain supportant des bâtiments qui ne sont pas destinés à être démolis, ou le rattachement d'une partie de terrain à une propriété contiguë [4]. Ces exceptions sont encadrées : demandez-les par écrit à la mairie plutôt que de les présumer.</p>

<h2>Quel formulaire et quelles pièces joindre au dossier ?</h2>
<p>Selon service-public.gouv.fr, la DP pour détacher des lots en vue de construire, hors secteur protégé et sans création de voie ni d'espace commun, se dépose sur le Cerfa n° 16703*03, en deux exemplaires, ou en ligne si votre commune accepte les dépôts dématérialisés [5]. Les pièces mentionnées comme obligatoires sont un plan de situation du terrain, un plan de masse et un plan en coupe ; des plans de façades et de toitures s'ajoutent si des bâtiments sont modifiés [5].</p>
<p>La liste exacte dépend de votre dossier. Nous n'avons pas relu le détail des articles R*442-3 et suivants sur le contenu du dossier ; la notice jointe au formulaire fait foi. Dans la pratique, le géomètre-expert prépare le plan de division et vérifie les limites : voir <a href="/blog/etapes-division-parcellaire.html">les étapes d'une division parcellaire</a>.</p>

<h2>Quel est le délai d'instruction, et que se passe-t-il sans réponse ?</h2>
<p>Le délai est d'un mois à partir du dépôt, en général de deux mois en secteur protégé. La mairie a un mois pour vous signaler que le dossier est incomplet ; vous avez alors trois mois pour le compléter. Si vous ne recevez aucune réponse dans le délai, la décision est tacite et vaut accord [6].</p>
<p>Une décision de refus ou des prescriptions que vous contestez peuvent être discutées : recours gracieux dans le mois qui suit la notification, puis contentieux dans les deux mois [7]. Si l'architecte des Bâtiments de France a émis un avis défavorable, un recours préalable est obligatoire [7].</p>

<h2>Comment l'accord est-il affiché, et qui peut le contester ?</h2>
<p>Un extrait de la décision est affiché en mairie dans les huit jours pendant deux mois, et un panneau doit être posé sur le terrain pendant toute la durée du chantier [6]. L'affichage compte, car c'est lui qui fait courir le délai pendant lequel des voisins ou d'autres tiers peuvent contester l'autorisation. Nous n'avons pas relu l'article du code qui fixe ce délai ; notre article sur <a href="/blog/etapes-division-parcellaire.html">les étapes de la division</a> en donne le principe, à confirmer auprès de votre notaire.</p>
<p>Une autorisation accordée est valable trois ans [6].</p>

<h2>La DP suffit-elle pour vendre le lot ?</h2>
<p>Non. La déclaration préalable répond à une seule question : la division est-elle acceptable au regard de l'urbanisme ? Pour vendre, il faut aussi un bornage et un plan de division par un géomètre-expert, puis un acte chez le notaire. L'acheteur devra ensuite obtenir son propre permis de construire. C'est pour cela que la vérification des règles du PLU (recul, emprise, accès, taille du lot) vient avant le dépôt : une DP acceptée n'empêche pas qu'un lot trop petit ou mal desservi reste difficile à vendre. Voir <a href="/division-terrain">la division de terrain</a> et <a href="/blog/diviser-son-terrain-plu.html">ce que le PLU autorise vraiment</a>.</p>
<p>Pour savoir avant de déposer si le projet est réaliste sur votre parcelle, le <em>certificat d'urbanisme opérationnel</em> permet d'interroger la mairie sur un projet précis ; notre article sur les étapes en détaille l'intérêt.</p>

<h2>Pourquoi un dossier de division est-il parfois refusé ou bloqué ?</h2>
<p>Les motifs les plus courants tiennent au règlement du PLU, pas à la forme du dossier : lot trop étroit ou en deuxième rideau, accès insuffisant, réseaux à renforcer, emprise ou recul non respectés. Nous n'avons pas de statistique officielle sur les refus et n'en publions donc aucune. Ce que l'on peut dire : lire le règlement de la zone et vérifier l'accès avant de payer un géomètre évite la plupart des dossiers mal engagés. Notre page <a href="/notre-methode">notre méthode</a> décrit l'ordre dans lequel nous faisons ces vérifications.</p>

<h2>Questions fréquentes</h2>
<details><summary>Quel Cerfa utiliser pour une déclaration préalable de division ?</summary><p>Pour détacher un ou plusieurs lots en vue de construire, hors secteur protégé et sans création de voie ni d'espace commun, c'est le Cerfa n° 16703*03 selon service-public.gouv.fr [5]. Vérifiez le formulaire en vigueur le jour du dépôt.</p></details>
<details><summary>Combien de temps la mairie met-elle à répondre ?</summary><p>Un mois à partir du dépôt, en général deux mois en secteur protégé. Sans réponse dans le délai, la décision est tacite et vaut accord [6].</p></details>
<details><summary>Faut-il une déclaration préalable pour diviser un terrain sans construire ?</summary><p>Selon service-public.gouv.fr, une division sans projet de construction est dispensée de formalité d'urbanisme hors périmètre protégé [1]. Elle le devient dès que l'on détache un lot en vue d'y construire.</p></details>
<details><summary>Quand faut-il un permis d'aménager plutôt qu'une DP ?</summary><p>Quand la division crée des voies ou des équipements communs [1]. En secteur protégé, la règle est en cours de mise à jour sur le site officiel : demandez à la mairie la procédure applicable à votre parcelle.</p></details>
<details><summary>La DP suffit-elle pour vendre un lot ?</summary><p>Non : il faut aussi un plan de division et un bornage par un géomètre-expert, puis un acte notarié. L'acheteur devra obtenir son permis de construire.</p></details>

<h2>Sources</h2>
<ol class="sources">
<li>Service-public.gouv.fr, « Diviser son terrain : quelles formalités ? », fiche F37932, vérifiée le 21 juillet 2026, mise à jour annoncée en cours : https://www.service-public.gouv.fr/particuliers/vosdroits/F37932 (consulté le 24/11/2026).</li>
<li>Code de l'urbanisme, article L442-1, Légifrance : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000025019439 (consulté le 24/11/2026).</li>
<li>Code de l'urbanisme, article L442-3, Légifrance, www.legifrance.gouv.fr (consulté le 24/11/2026).</li>
<li>Code de l'urbanisme, article R*442-1 (cas non soumis à DP ni à permis d'aménager), Légifrance, www.legifrance.gouv.fr (consulté le 24/11/2026).</li>
<li>Service-public.gouv.fr, fiche R1995, Cerfa n° 16703*03 « Déclaration préalable, installations et aménagements non soumis à permis d'aménager » : https://www.service-public.gouv.fr/particuliers/vosdroits/R1995 (consulté le 24/11/2026).</li>
<li>Service-public.gouv.fr, « Déclaration préalable (DP) », fiche F17578, vérifiée le 22 octobre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F17578 (consulté le 24/11/2026).</li>
<li>Service-public.gouv.fr, fiche R1995 (recours gracieux et contentieux, avis de l'ABF), modifiée le 12 novembre 2026 (consulté le 24/11/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique. Les textes évoluent : vérifiez auprès de votre mairie et de votre notaire avant toute démarche.</p>
"""))

ARTICLES.append(dict(
    slug="maison-trop-grande-a-la-retraite-que-faire", date="2026-11-26", cat="Propriétaires · Retraite", read="8 min",
    title="Maison trop grande à la retraite : que faire, sans forcément tout vendre ?",
    seo="Maison trop grande à la retraite : que faire ?",
    desc="Maison trop grande à la retraite, que faire ? Adapter, accueillir un jeune, viager, vendre, ou vendre seulement une partie : les options comparées, sourcées.",
    body="""
<p class="answer">Maison trop grande à la retraite, que faire ? Vous avez cinq pistes : rester et adapter la maison, accueillir quelqu'un dans les chambres vides, vendre en viager en restant sur place, tout vendre pour plus petit, ou vendre seulement une partie (un bout de terrain, ou une partie de la maison transformée en logement). La dernière piste est la moins connue. Elle n'est pas possible partout : elle dépend des règles d'urbanisme de votre commune, et se vérifie avant de décider.</p>

<h2>Les enfants sont partis : votre maison est-elle vraiment « trop grande » ?</h2>
<p>Il reste trois ou quatre chambres où personne ne dort, un étage que l'on ne chauffe plus qu'à Noël, un jardin qui demande chaque année un peu plus d'efforts. Vous n'êtes pas un cas isolé. Selon l'Insee, 41 % des maisons individuelles sont en « sous-occupation très accentuée », c'est-à-dire qu'elles comptent au moins trois pièces de plus que ce qui est théoriquement nécessaire au ménage. Et 60 % des ménages concernés comptent une personne de 60 ans ou plus [1].</p>
<p>Ce chiffre ne dit pas qu'il faut partir. Une maison où l'on a ses repères, ses voisins et de la place pour les petits-enfants a une valeur qui ne se mesure pas en pièces. La question utile est plutôt : qu'est-ce qui pèse le plus ? L'escalier, l'entretien, les charges, le jardin, ou le besoin d'argent pour la suite ? La réponse oriente vers l'une des options qui suivent.</p>

<h2>Quelles sont vos options, honnêtement ?</h2>
<div class="table">
  <table>
    <thead><tr><th>Option</th><th>Ce qu'elle règle</th><th>Ce qu'elle ne règle pas</th></tr></thead>
    <tbody>
      <tr><td>Ne rien changer</td><td>Vous gardez tout</td><td>L'entretien, les charges et l'escalier restent</td></tr>
      <tr><td>Adapter la maison</td><td>Le quotidien : douche, escalier, accès</td><td>La surface et le jardin restent à entretenir</td></tr>
      <tr><td>Accueillir un jeune ou un locataire</td><td>La maison vit, une présence, parfois un revenu</td><td>Il faut accepter de partager son chez-soi</td></tr>
      <tr><td>Viager occupé</td><td>Un revenu, et vous restez sur place</td><td>La maison ne sera pas transmise aux enfants</td></tr>
      <tr><td>Tout vendre pour plus petit</td><td>Moins de charges, un logement adapté</td><td>Vous quittez la maison et le quartier</td></tr>
      <tr><td>Vendre une partie seulement</td><td>Moins de surface à tenir, de l'argent sans tout quitter</td><td>Possible seulement si les règles locales le permettent ; demande du temps</td></tr>
    </tbody>
  </table>
</div>

<h2>Peut-on rester en adaptant la maison ?</h2>
<p>Souvent, oui. L'aide publique MaPrimeAdapt' finance une partie des travaux d'adaptation du logement et de ses accès extérieurs : monte-escalier, aménagement de la salle de bain, rampe, élargissement de la porte d'entrée. Selon service-public.gouv.fr, un propriétaire occupant y a droit sous conditions de ressources dès 70 ans, sans condition de perte d'autonomie ; l'aide couvre 50 % ou 70 % du montant des travaux selon les revenus, dans la limite de 22 000 € hors taxes de travaux [2]. Nous avons lu cette fiche dans sa version anglaise : vérifiez les conditions sur la fiche en français ou auprès de France Rénov' avant de vous engager.</p>

<h2>Et si quelqu'un occupait les chambres vides ?</h2>
<p>C'est le principe du logement partagé solidaire, aussi appelé cohabitation intergénérationnelle. Selon service-public.gouv.fr, une personne de plus de 60 ans qui dispose d'au moins une chambre libre peut accueillir un jeune de moins de 30 ans, soit gratuitement en échange de menus services ou d'un temps de présence, soit contre une participation financière modeste. Un contrat écrit fixe la durée et les engagements de chacun [3]. Cette page officielle date d'août 2024 : faites confirmer les règles en vigueur.</p>
<p>C'est une bonne réponse à la solitude et aux pièces vides. Ce n'en est pas une si vous avez besoin d'une somme importante.</p>

<h2>Le viager permet-il de rester chez soi ?</h2>
<p>Oui, dans sa forme « occupée ». Selon service-public.gouv.fr, avec un viager occupé, le vendeur conserve jusqu'à son décès l'usufruit ou un droit d'usage du bien vendu. L'acheteur verse une rente, et parfois une somme au départ appelée bouquet, qui n'est pas obligatoire [4]. En contrepartie, la maison est vendue : elle ne fera pas partie de ce que vous transmettrez.</p>
<p>Une formule voisine consiste à vendre la nue-propriété en gardant l'usufruit. Nous n'avons pas pu lire de fiche officielle à son sujet pour cette page : parlez-en à votre notaire, qui vous dira aussi ce que chaque formule change pour vos impôts et pour vos héritiers.</p>

<h2>Faut-il tout vendre pour un appartement ou une résidence services ?</h2>
<p>C'est le choix le plus simple à comprendre : vous vendez, vous achetez ou louez plus petit, de plain-pied ou avec ascenseur, près des commerces. C'est aussi le plus lourd à vivre, parce qu'il faut tout quitter d'un coup. Nous n'avons pas pu ouvrir les pages du portail public pour-les-personnes-agees.gouv.fr pendant la préparation de cet article ; nous ne donnons donc ici aucun tarif de résidence. Notre article <a href="/blog/vendre-sa-maison-residence-senior-ehpad.html">vendre sa maison pour aller en résidence senior ou payer l'EHPAD</a> détaille cette piste.</p>
<p>Un point à connaître avant de mettre en vente : une grande maison sur un grand terrain coûte cher au total, et peu d'acheteurs ont ce budget. Elle peut donc mettre du temps à trouver preneur.</p>

<h2>Peut-on vendre seulement une partie de sa maison ou de son terrain ?</h2>
<p>Parfois, et c'est la piste que les guides oublient. Elle prend deux formes.</p>
<ul>
  <li><strong>Vendre une partie du terrain.</strong> Le fond du jardin, ou un côté de la parcelle, devient un terrain sur lequel une autre maison sera construite. Vous gardez votre maison et un jardin plus petit. Détacher un lot à bâtir passe en général par une déclaration préalable en mairie, instruite en un mois, deux en secteur protégé [5]. Voir <a href="/blog/vendre-une-partie-de-son-terrain-maison-trop-grande.html">vendre une partie de son terrain</a> et notre page <a href="/division-terrain">division de terrain</a>.</li>
  <li><strong>Créer un second logement dans la maison.</strong> Par exemple : vous gardez le rez-de-chaussée, et l'étage devient un logement indépendant, avec son entrée. Le ministère de la Justice rappelle que diviser un bâtiment en lots ne demande pas d'autorisation en soi, mais que les travaux nécessaires peuvent être soumis à déclaration préalable ou à permis de construire [6]. Voir <a href="/blog/diviser-une-maison-en-plusieurs-logements.html">diviser une maison en plusieurs logements</a>.</li>
</ul>
<p>Dans les deux cas, c'est le plan local d'urbanisme de votre commune qui décide : distance aux limites, part du terrain qui peut être bâtie, accès, places de stationnement par logement. Deux maisons de la même rue peuvent recevoir deux réponses différentes. Personne ne peut vous dire que votre terrain est divisible sans avoir lu le règlement de votre zone et regardé votre parcelle.</p>
<p>Il faut aussi être clair sur le temps. Entre l'étude, l'autorisation, les délais de recours, le géomètre et le notaire, une division se compte en mois. Elle convient quand la décision se prépare, pas quand il faut de l'argent tout de suite. Notre page <a href="/valoriser-maison-familiale">valoriser une maison familiale</a> explique comment nous abordons ces situations.</p>

<h2>Pourquoi ne pas le faire seul ?</h2>
<p>Parce que diviser n'est pas une démarche, c'est un petit projet immobilier. Il faut lire le règlement d'urbanisme comme un juriste, vérifier avec un architecte que la maison ou le terrain s'y prête, faire chiffrer les travaux, connaître le marché pour savoir ce qui trouvera un acheteur, puis avancer les frais de géomètre, d'études et de dossier pendant des mois avant la première vente.</p>
<p>Mal préparée, une division peut être refusée par la mairie, ou aboutir à un lot dont personne ne veut : les frais sont alors payés pour rien, et votre propre maison peut y perdre. C'est un risque réel, et il n'y a aucune raison de le porter seul à l'âge où l'on veut se simplifier la vie.</p>
<p>PLU Value réunit ces métiers. L'étude de votre bien est gratuite. Quand nous retenons un projet, nous y engageons nos propres moyens : nous finançons les études et les démarches, et nous partageons avec vous la valeur créée au-dessus d'un prix de référence fixé au départ. Nous avons donc le même intérêt que vous à ce que ce soit bien fait. La vente est confiée à une agence immobilière, et rien n'est promis d'avance : chaque bien est étudié au cas par cas. Voir <a href="/nos-engagements">nos engagements</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Que faire d'une maison trop grande à la retraite ?</summary><p>Cinq pistes existent : adapter la maison pour y rester, accueillir un jeune ou un locataire, vendre en viager occupé, tout vendre pour un logement plus petit, ou vendre seulement une partie du terrain ou de la maison quand les règles d'urbanisme le permettent. Le bon choix dépend de ce qui vous pèse le plus et de votre besoin d'argent.</p></details>
<details><summary>Peut-on rester chez soi en vendant une partie de sa maison ?</summary><p>Parfois. On peut détacher une partie du terrain, ou créer un second logement dans la maison. C'est le plan local d'urbanisme de la commune qui dit si c'est possible, et il faut l'étudier avant de décider.</p></details>
<details><summary>Combien de temps faut-il pour vendre une partie de son terrain ?</summary><p>Nous ne donnons pas de délai, car il dépend du dossier. La seule instruction d'une déclaration préalable prend un mois, deux en secteur protégé, et il faut y ajouter l'étude, les délais de recours, le géomètre et le notaire : comptez en mois, pas en semaines.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Insee Première n° 2064, « Un quart des ménages vivent dans un logement en sous-occupation très accentuée », juillet 2025 : https://www.insee.fr/fr/statistiques/8606928 (consulté le 26/11/2026).</li>
  <li>Service-public.gouv.fr, « MaPrimeAdapt' : travaux d'adaptation du logement à la perte d'autonomie », fiche F37501, vérifiée le 1er janvier 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F37501 (consulté le 26/11/2026, version anglaise de la fiche).</li>
  <li>Service-public.gouv.fr, « Tout savoir sur le logement partagé solidaire », actualité A17556, publiée le 20 août 2024 : https://www.service-public.gouv.fr/particuliers/actualites/A17556 (consulté le 26/11/2026 ; la page signale elle-même son ancienneté).</li>
  <li>Service-public.gouv.fr, « Achat ou vente en viager : quelles sont les règles ? », A16435, vérifié le 18 août 2025 : https://www.service-public.gouv.fr/particuliers/actualites/A16435 (consulté le 26/11/2026).</li>
  <li>Service-public.gouv.fr, « Déclaration préalable (DP) », fiche F17578, vérifiée le 22 octobre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F17578 (consulté le 26/11/2026, version anglaise de la fiche).</li>
  <li>Ministère de la Justice, « Faut-il une autorisation pour diviser un bâtiment en plusieurs lots ? », mis à jour le 14 mai 2024 : https://www.justice.fr/fiche/faut-autorisation-diviser-batiment-plusieurs-lots (consulté le 26/11/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique, fiscal, médical ni patrimonial. Non lus pour cette page : le portail pour-les-personnes-agees.gouv.fr et toute fiche officielle sur la vente en nue-propriété. Consultez votre notaire avant toute décision.</p>
"""))

# ---------------------------------------------------------------- 30/11/2026
ARTICLES.append(dict(
    slug="maison-avec-grand-terrain-difficile-a-vendre", date="2026-11-30", cat="Vendre · Grande maison, grand terrain", read="7 min",
    title="Maison avec grand terrain difficile à vendre : pourquoi, et que faire avant de baisser encore le prix ?",
    seo="Maison avec grand terrain difficile à vendre : que faire ?",
    desc="Visites sans offre, prix déjà baissé : pourquoi une maison avec grand terrain est difficile à vendre, et les options à étudier avant de baisser encore.",
    body="""
<p class="answer">Une maison avec grand terrain est souvent difficile à vendre pour une raison simple : son prix total dépasse le budget de la plupart des acheteurs du quartier, qui ne veulent pas payer un jardin et des pièces dont ils n'ont pas l'usage. Avant de baisser encore le prix, une question mérite d'être posée : le bien peut-il se vendre autrement, en deux lots plutôt qu'en un seul ? Cela dépend du PLU de la commune, et cela se vérifie.</p>

<h2>Vous reconnaissez-vous dans cette situation ?</h2>
<p>La maison est en vente depuis des mois. Les visiteurs la trouvent belle, ils admirent le jardin, puis ils disent : « c'est trop grand pour nous », « c'est beaucoup d'entretien », « c'est au-dessus de notre budget ». Vous avez déjà baissé le prix une fois, peut-être deux. Le mandat arrive à échéance et votre agent vous parle d'une nouvelle baisse.</p>
<p>Ce n'est pas forcément la maison qui pose problème, ni l'agent. C'est souvent la taille du lot que vous mettez en vente.</p>

<h2>Pourquoi une maison avec grand terrain est-elle difficile à vendre ?</h2>
<p><strong>Parce que les acheteurs raisonnent en budget total, pas en prix au mètre carré.</strong> Un bien peut être affiché à un prix au m² tout à fait correct et rester hors de portée, parce que l'addition de la maison et du terrain dépasse ce que les ménages du secteur peuvent financer. Plus le montant monte, moins il y a d'acheteurs en face.</p>
<p><strong>Parce que les ménages sont petits.</strong> Selon l'Insee, la taille moyenne des ménages est de 2,14 personnes par résidence principale en 2023, et 38,9 % des résidences principales sont occupées par une seule personne. Peu de familles cherchent six ou sept pièces.</p>
<p><strong>Parce que les grandes maisons sont déjà plus grandes que les besoins de ceux qui y vivent.</strong> L'Insee compte 41 % des maisons individuelles en « sous-occupation très accentuée », c'est-à-dire avec au moins trois pièces de plus que les besoins théoriques du ménage ; c'est le cas de 86 % des logements de six pièces ou plus (recensement 2022). Ces maisons arriveront un jour sur le marché, face aux mêmes acheteurs.</p>
<p><strong>Parce qu'un grand terrain est aussi une charge.</strong> Il se tond, se taille, se clôture. Beaucoup d'acheteurs le regardent comme du travail en plus, et ne veulent pas payer des mètres carrés qu'ils n'utiliseront pas.</p>

<h2>Faut-il attendre que le marché remonte ?</h2>
<p>Personne ne peut vous le promettre. La note de conjoncture des Notaires de France de juillet 2026 relevait des prix des maisons anciennes en léger recul sur un an au premier trimestre 2026 : -0,2 % en France métropolitaine, -0,4 % en Île-de-France. Elle notait aussi que les acquéreurs prennent plus de temps pour concrétiser leur projet. Nous n'avons pas pu vérifier si une note plus récente a été publiée depuis.</p>
<p>Attendre a un coût : pendant ce temps, la maison se chauffe, s'assure, s'entretient, et une annonce qui reste longtemps en ligne finit par inquiéter ceux qui la voient.</p>

<h2>Quelles sont vos options ?</h2>
<div class="table">
  <table>
    <thead><tr><th>Option</th><th>Ce qu'elle apporte</th><th>Ce qu'elle coûte ou risque</th></tr></thead>
    <tbody>
      <tr><td>Ne rien changer</td><td>Aucune démarche</td><td>Les charges courent, l'annonce vieillit</td></tr>
      <tr><td>Baisser le prix</td><td>Élargit le nombre d'acheteurs possibles</td><td>La baisse est entièrement pour vous, sans certitude de vendre</td></tr>
      <tr><td>Changer la présentation ou l'agence</td><td>Utile si l'annonce ou les photos desservent le bien</td><td>Ne change rien si le blocage est la taille du lot</td></tr>
      <tr><td>Vendre autrement : diviser</td><td>Deux biens plus petits, à des budgets plus courants</td><td>Pas possible partout ; demande des études, des autorisations et du temps</td></tr>
    </tbody>
  </table>
</div>
<p>Aucune de ces options n'est la bonne pour tout le monde. Sur la baisse de prix, voir notre article <a href="/blog/faut-il-baisser-le-prix-de-sa-maison.html">Faut-il baisser le prix de sa maison quand elle ne se vend pas ?</a></p>

<h2>Peut-on vendre le terrain à part, et garder une maison plus facile à vendre ?</h2>
<p>Parfois. L'idée est de détacher une partie du jardin pour en faire un terrain à bâtir, et de vendre la maison avec un jardin plus raisonnable. Deux biens, deux publics : une famille pour la maison, un ménage qui veut faire construire pour le terrain. Voir <a href="/division-terrain">la division de terrain</a>.</p>
<p>Mais c'est le plan local d'urbanisme (PLU) de votre commune qui décide : distances à respecter, part du terrain qui peut être bâtie, accès à la rue, stationnement. Un grand terrain n'est pas toujours un terrain divisible. Deux démarches officielles permettent de le savoir :</p>
<ul>
  <li><strong>Le certificat d'urbanisme.</strong> La demande est gratuite. Le certificat d'information renseigne sur les règles applicables au terrain ; la mairie a un mois pour répondre. Le certificat opérationnel indique si un projet précis est réalisable sur la parcelle ; la mairie a deux mois. Il est valable 18 mois. Il peut être demandé par le propriétaire ou par toute personne intéressée, par exemple un agent immobilier ou un notaire (service-public.gouv.fr).</li>
  <li><strong>La déclaration préalable.</strong> Son délai d'instruction est d'un mois à partir d'un dossier complet, en général deux mois en secteur protégé. Le maire peut encore retirer sa décision dans les trois mois s'il l'estime illégale (service-public.gouv.fr). Voir <a href="/blog/declaration-prealable-de-division.html">Déclaration préalable de division : pièces et délais</a>.</li>
</ul>
<p>Ces délais sont ceux de l'administration. Ils ne disent rien du temps qu'il faut pour préparer le dossier, ni de celui qu'il faut ensuite pour vendre.</p>

<h2>Et si c'est la maison elle-même qui est trop grande ?</h2>
<p>Quand le terrain ne se divise pas, la maison le peut parfois : deux logements au lieu d'un, chacun avec son entrée. Là encore, le PLU, le stationnement et les règles de construction décident. Voir <a href="/division-maison-logements">la division de maison en logements</a>.</p>

<h2>Que devient mon agent immobilier ?</h2>
<p>Il reste votre interlocuteur pour la vente. PLU Value ne vend pas et ne publie pas d'annonces : la vente est faite par une agence immobilière. Si une division est possible, votre agent a deux biens à vendre au lieu d'un seul qui stagne.</p>
<p>Côté mandat, le ministère de la Justice rappelle que la durée est le plus souvent de trois mois irrévocables, que le mandat exclusif contient obligatoirement cette clause de trois mois, et que pour y mettre fin ensuite il faut prévenir l'agent quinze jours à l'avance par lettre recommandée avec avis de réception. Relisez votre mandat avant toute décision. Notre page <a href="/agents-immobiliers">agents immobiliers</a> explique comment nous travaillons avec eux.</p>

<h2>Pourquoi ne pas le faire seul ?</h2>
<p>Sur le papier, diviser consiste à tracer un trait sur un plan. Dans les faits, il faut lire le règlement d'urbanisme et l'interpréter, vérifier le droit (servitudes, accès, réseaux), faire dessiner un projet qui tienne sur le terrain, obtenir des devis, connaître le marché pour créer des lots qui trouvent preneur, puis payer le géomètre et les études pendant des mois avant de toucher quoi que ce soit.</p>
<p>Mal préparée, une division peut être refusée par la mairie, ou être acceptée sans qu'aucun acheteur ne veuille du lot créé. Les frais, eux, sont dépensés. Et une maison à qui l'on a retiré trop de jardin, ou le mauvais côté du jardin, se vend moins bien qu'avant.</p>
<p>PLU Value réunit ces métiers. Nous étudions gratuitement votre bien ; si nous retenons le projet, nous finançons les études et les démarches, et nous partageons avec vous la valeur créée au-dessus d'un prix de référence fixé au départ. Nous engageons nos propres moyens : nous avons donc le même intérêt que vous à ce que ce soit bien fait. Et quand la division n'est pas possible, nous vous le disons. Voir <a href="/notre-methode">notre méthode</a> et <a href="/nos-engagements">nos engagements</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Pourquoi ma grande maison ne se vend-elle pas alors que le prix au m² est correct ?</summary><p>Parce que les acheteurs comparent d'abord le montant total à leur budget. Une grande maison sur un grand terrain peut être bien placée au mètre carré et dépasser quand même ce que la plupart des ménages du quartier peuvent financer.</p></details>
<details><summary>Un grand terrain est-il toujours divisible ?</summary><p>Non. Tout dépend du PLU de la commune : distances aux limites, part du terrain constructible, accès, stationnement. Seule une étude du règlement, confirmée par un certificat d'urbanisme opérationnel, permet de le savoir pour une adresse donnée.</p></details>
<details><summary>Combien de temps faut-il pour savoir si la mairie accepte ?</summary><p>La mairie a deux mois pour répondre à une demande de certificat d'urbanisme opérationnel. Une déclaration préalable est instruite en un mois à partir d'un dossier complet, en général deux mois en secteur protégé. Le temps de préparation du dossier s'ajoute à ces délais.</p></details>
<details><summary>Dois-je retirer ma maison de la vente pour étudier une division ?</summary><p>Pas nécessairement. L'étude du PLU peut se faire pendant que la maison reste en vente. Parlez-en à votre agent immobilier et relisez les conditions de votre mandat avant de changer quoi que ce soit.</p></details>
<details><summary>Qui vend les lots une fois la division faite ?</summary><p>Une agence immobilière. PLU Value ne vend pas et ne publie pas d'annonces ; son rôle est d'étudier, de financer et de conduire la division des projets qu'elle retient.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Insee, « Taille des ménages », données annuelles de 1968 à 2023, paru le 25/06/2026 : https://www.insee.fr/fr/statistiques/2381486 (consulté le 30/11/2026).</li>
  <li>Insee Première n° 2064, « Un quart des ménages vivent dans un logement en sous-occupation très accentuée », juillet 2025 : https://www.insee.fr/fr/statistiques/8606928 (consulté le 30/11/2026).</li>
  <li>Notaires de France, note de conjoncture immobilière n° 72, juillet 2026 : https://acte3.notaires.fr/wp-content/uploads/2026/09/Note-de-conjoncture-n°72-Juillet-2026.pdf (consulté le 30/11/2026). Existence d'une note plus récente : non vérifiée.</li>
  <li>Service-public.gouv.fr, « Certificat d'urbanisme (CU) », vérifié le 2 juillet 2025 : https://www.service-public.gouv.fr/particuliers/vosdroits/F1633 (consulté le 30/11/2026).</li>
  <li>Service-public.gouv.fr, « Déclaration préalable de travaux (DP) », vérifié le 22 octobre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F17578 (consulté le 30/11/2026).</li>
  <li>Ministère de la Justice, fiche sur le mandat de vente confié à un agent immobilier, mise à jour le 19 septembre 2025 : https://www.justice.fr/fiche/mandat-vente-on-confier-agent-immobilier (consulté le 30/11/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique ni fiscal. Chaque terrain est un cas particulier : consultez la mairie de votre commune et un notaire avant toute décision.</p>
"""))

ARTICLES.append(dict(
    slug="diviser-son-terrain-villiers-sur-marne", date="2026-11-30", cat="Par commune · Villiers-sur-Marne", read="8 min",
    title="Peut-on diviser son terrain à Villiers-sur-Marne ?",
    seo="Diviser son terrain à Villiers-sur-Marne : le PLUi",
    desc="Diviser son terrain à Villiers-sur-Marne : zone UP du PLUi, recul de 5,5 m, 8 m en fond de parcelle, emprise 40 %, pleine terre 40 %. À vérifier avant.",
    body="""
<p class="answer">Peut-on diviser son terrain à Villiers-sur-Marne ? Parfois. Dans la zone pavillonnaire (zone UP du PLUi), le règlement que nous avons lu ne fixe ni surface minimale ni profondeur maximale pour construire. Mais il demande 8 mètres entre la maison existante et la nouvelle limite du fond, 8 mètres entre deux maisons, 40 % du terrain en pleine terre et 40 % au plus de surface bâtie. Un terrain profond a donc plus de chances qu'un terrain court. Tout dépend de votre parcelle.</p>

<h2>J'ai un grand jardin à Villiers-sur-Marne : est-ce que cela suffit ?</h2>
<p>Le jardin est grand, la tonte prend la matinée, et le fond du terrain ne sert plus vraiment. Vous vous demandez si vous pourriez en vendre une partie.</p>
<p>La surface seule ne répond pas à la question. À Villiers-sur-Marne, ce qui compte, c'est la profondeur du terrain, la place exacte de la maison et la largeur disponible pour un accès. Avant de parler de prix, il faut lire le règlement.</p>

<h2>Quel règlement d'urbanisme s'applique à Villiers-sur-Marne ?</h2>
<p>Villiers-sur-Marne fait partie des communes couvertes par le plan local d'urbanisme intercommunal (PLUi) de Paris Est Marne &amp; Bois. Le règlement de la zone UP que nous avons lu porte en page de garde « PLUi approuvé le 12 décembre 2023 » et « Modification simplifiée n°1 approuvée le 6 mai 2025 ».</p>
<p>Chaque article contient un passage propre à Villiers-sur-Marne. C'est lui qu'il faut lire : les règles de <a href="/blog/diviser-son-terrain-saint-maur-des-fosses.html">Saint-Maur-des-Fossés</a> ou de <a href="/blog/diviser-son-terrain-champigny-sur-marne.html">Champigny-sur-Marne</a> ne sont pas les mêmes.</p>
<p class="callout"><strong>Limite de cette page :</strong> nous avons lu le règlement écrit de la zone UP (version de juin 2025) le 30 novembre 2026. Nous n'avons pas pu confirmer qu'aucune modification n'est intervenue depuis, et nous n'avons lu ni le plan de zonage, ni les dispositions générales. Faites confirmer chaque règle par le service urbanisme avant toute décision.</p>

<h2>Ma maison est-elle en zone pavillonnaire ?</h2>
<p>Le règlement présente la zone UP comme celle des « secteurs pavillonnaires à préserver ». À Villiers-sur-Marne, elle comprend un secteur UPa, aux règles plus strictes. Pour connaître la zone de votre terrain, consultez le plan de zonage ou le <a href="https://www.geoportail-urbanisme.gouv.fr/" rel="noopener">Géoportail de l'urbanisme</a>.</p>

<h2>Que dit le règlement de la zone UP pour diviser son terrain à Villiers-sur-Marne ?</h2>
<div class="table">
  <table>
    <thead><tr><th>Ce que vous voulez savoir</th><th>Ce que dit le règlement (Villiers-sur-Marne, zone UP)</th><th>Article</th></tr></thead>
    <tbody>
      <tr><td>Faut-il une surface minimale ?</td><td>Nous n'en avons trouvé aucune pour Villiers-sur-Marne.</td><td>—</td></tr>
      <tr><td>Peut-on construire au fond du terrain ?</td><td>Nous n'avons trouvé aucune profondeur maximale depuis la rue (pas de « bande constructible »), contrairement à d'autres communes du territoire.</td><td>UP.6, UP.7</td></tr>
      <tr><td>À quelle distance de la rue ?</td><td>Recul d'au moins 5,5 m si l'ensemble des bâtiments de la parcelle, existants et projetés, ne dépasse pas 250 m² de surface de plancher. Au-delà de 250 m² : recul d'au moins la moitié de la longueur du terrain.</td><td>UP.6</td></tr>
      <tr><td>À quelle distance des voisins, sur les côtés ?</td><td>La construction peut s'implanter sur une limite latérale. Si le terrain fait 17 m de large ou plus à l'endroit de la construction, elle se tient en retrait des limites. Retrait d'au moins 5 m s'il y a une vue directe, 2,50 m sinon.</td><td>UP.7</td></tr>
      <tr><td>Et au fond ?</td><td>Les constructions nouvelles se tiennent à 8 m au moins de la limite de fond de parcelle.</td><td>UP.7</td></tr>
      <tr><td>Et si je divise ?</td><td>« En cas de division d'une parcelle bâtie ou à bâtir », les constructions existantes doivent être à 8 m au moins de la nouvelle limite de fond.</td><td>UP.7</td></tr>
      <tr><td>Entre deux maisons sur un même terrain ?</td><td>8 m au moins entre deux bâtiments qui ne se touchent pas.</td><td>UP.8</td></tr>
      <tr><td>Quelle surface bâtie au sol ?</td><td>40 % du terrain au plus (30 % en UPa).</td><td>UP.9</td></tr>
      <tr><td>Quelle part de jardin ?</td><td>Au moins 40 % d'espaces verts de pleine terre (50 % en UPa).</td><td>UP.14</td></tr>
      <tr><td>Combien de places de stationnement ?</td><td>1,5 place par logement à plus de 500 m d'une gare ou d'un transport en site propre, 1 place à moins de 500 m. Les places sont en principe closes et couvertes.</td><td>UP.17</td></tr>
      <tr><td>Quel accès ?</td><td>3 m de large au moins pour un seul logement ; 3,50 m pour plusieurs logements, jusqu'à dix places de stationnement.</td><td>UP.19</td></tr>
    </tbody>
  </table>
</div>
<p>Un point reste ouvert. Pour d'autres communes, le règlement écrit qu'il s'applique à chaque lot issu d'une division. Nous n'avons pas retrouvé cette phrase pour Villiers-sur-Marne : demandez au service urbanisme comment il calcule l'emprise et la pleine terre après une division.</p>

<h2>Pourquoi tout se joue-t-il sur 8 mètres ?</h2>
<p>Parce que cette distance revient trois fois : derrière votre maison, derrière la maison neuve, et entre deux bâtiments d'un même terrain.</p>
<p>Exemple de calcul, qui ne vaut pour aucun terrain réel. Votre maison commence à 6 m de la rue et s'arrête à 16 m. La nouvelle limite ne peut pas passer à moins de 8 m derrière elle, soit à 24 m de la rue. Sur le lot du fond, la maison neuve doit elle-même rester à 8 m du fond. Si le terrain fait 40 m de profondeur, il reste 8 m de profondeur pour la bâtir, avant même de compter les retraits sur les côtés. S'il en fait 32, il ne reste rien.</p>
<p>Il faut ensuite amener un accès jusqu'au lot du fond : au moins 3 m de large le long de votre maison pour un seul logement. Et la règle des 250 m² compte tous les bâtiments de la parcelle, existants et projetés : une grande maison existante peut changer le recul exigé.</p>

<h2>Quelles sont mes options si mon terrain est grand ?</h2>
<ul>
  <li><strong>Ne rien faire.</strong> C'est un choix respectable.</li>
  <li><strong>Vendre la maison et tout le terrain.</strong> C'est le plus simple. Si le terrain avait un potentiel, c'est l'acheteur qui en profitera.</li>
  <li><strong>Diviser, si le règlement le permet.</strong> Vous gardez la maison et un jardin plus petit, ou vous vendez deux biens au lieu d'un. C'est plus long, et cela n'aboutit pas toujours. Voir notre page <a href="/division-terrain">division de terrain</a>.</li>
</ul>

<h2>Quelles démarches pour diviser à Villiers-sur-Marne ?</h2>
<ol>
  <li><strong>Demander un certificat d'urbanisme.</strong> La demande est gratuite, la mairie a deux mois pour répondre et le certificat est valable 18 mois (service-public.gouv.fr, fiche F1633).</li>
  <li><strong>Faire dessiner la division</strong> par un géomètre-expert, avec les lots et les accès.</li>
  <li><strong>Déposer la demande d'autorisation.</strong> Service-public.gouv.fr cite la division d'un terrain en plusieurs lots parmi les travaux soumis à déclaration préalable : un mois d'instruction, deux mois en général en secteur protégé (fiche F17578). Voir <a href="/blog/declaration-prealable-de-division.html">notre guide de la déclaration préalable de division</a>.</li>
  <li><strong>Signer chez le notaire</strong>, qui chiffre aussi les impôts et taxes de votre cas. La vente elle-même est confiée à une agence immobilière.</li>
</ol>

<h2>Pourquoi ne pas le faire seul ?</h2>
<p>Parce qu'à Villiers-sur-Marne, une division tient à quelques mètres et à plusieurs calculs qui se croisent. Il faut lire le règlement comme le lira l'instructeur (urbanisme, droit), placer une maison qui respecte les 8 mètres, les retraits, la pleine terre et les arbres (architecture, géomètre), chiffrer l'accès, les raccordements et les travaux, savoir ce qui se vend dans le quartier, et avancer les frais pendant des mois sans savoir si la mairie dira oui.</p>
<p>Mal préparée, une demande peut être refusée, et les frais sont dépensés pour rien. PLU Value réunit ces métiers et commence par une étude gratuite. Pour les projets qu'elle retient, elle finance les études et les démarches et partage avec vous la valeur créée au-dessus d'un prix de référence fixé ensemble : elle a donc le même intérêt que vous à ne lancer que ce qui tient. Voir <a href="/notre-methode">notre méthode</a> et <a href="/nos-engagements">nos engagements</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Y a-t-il une surface minimale pour diviser un terrain à Villiers-sur-Marne ?</summary><p>Nous n'avons trouvé aucune surface minimale de terrain pour Villiers-sur-Marne dans le règlement de la zone UP du PLUi (version de juin 2025). Ce sont les autres règles qui limitent la division : 8 m en fond de parcelle, 8 m entre deux bâtiments, emprise de 40 %, 40 % de pleine terre, recul de 5,5 m sur la rue.</p></details>
<details><summary>Peut-on construire une maison au fond de son jardin à Villiers-sur-Marne ?</summary><p>Le règlement lu ne fixe pas de profondeur maximale depuis la rue. Mais la maison existante doit rester à 8 m de la nouvelle limite, la maison neuve à 8 m du fond de son terrain, et il faut un accès d'au moins 3 m de large.</p></details>
<details><summary>PLU Value peut-elle dire si mon terrain est divisible ?</summary><p>Pas sans l'étudier. Aucune page ne peut dire qu'un terrain précis est divisible : cela dépend de sa zone, de ses dimensions, de la place de la maison et des arbres. L'étude de PLU Value est gratuite et commence par cette vérification.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>PLUi Paris Est Marne &amp; Bois, règlement écrit de la zone UP (pièce 5.5), page de garde « PLUi approuvé le 12 décembre 2023 – Modification simplifiée n°1 approuvée le 6 mai 2025 », passages « Villiers-sur-Marne » des articles UP.2, UP.6, UP.7, UP.8, UP.9, UP.14, UP.17 et UP.19 : https://www.parisestmarnebois.fr/sites/default/files/2025-06/5-5_PEMB-PLUi_UP-REGLEMENT.pdf (consulté le 30/11/2026).</li>
  <li>Paris Est Marne &amp; Bois, page « Plan local d'urbanisme intercommunal » : https://www.parisestmarnebois.fr/fr/plan-local-durbanisme-intercommunal (non lue : la page n'a pas pu être ouverte le 30/11/2026).</li>
  <li>Service-public.gouv.fr, « Certificat d'urbanisme », fiche F1633, vérifiée le 2 juillet 2025 : https://www.service-public.gouv.fr/particuliers/vosdroits/F1633 (consulté le 30/11/2026).</li>
  <li>Service-public.gouv.fr, « Déclaration préalable de travaux (DP) », fiche F17578, vérifiée le 22 octobre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F17578 (consulté le 30/11/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique ni fiscal, et ne dit rien d'un terrain en particulier. Consultez le service urbanisme de la mairie et un notaire avant toute décision.</p>
"""))

# ---------------------------------------------------------------- 3 décembre 2026 : brouillon du 1er décembre (agents)
ARTICLES.append(dict(
    slug="agent-immobilier-division-parcellaire-garder-son-client", date="2026-12-03", cat="Agents · Division parcellaire", read="7 min",
    title="Agent immobilier : comment garder son client et vendre les lots quand un terrain est divisible ?",
    seo="Agent immobilier : garder son client en cas de division",
    desc="Un terrain est divisible : comment l'agent immobilier garde son client et vend les lots ? Mandat écrit, PLU, certificat d'urbanisme, étapes, sources.",
    body="""
<p class="answer">En proposant vous-même la division, avant qu'un autre professionnel ne le fasse, et en faisant signer un mandat écrit couvrant les lots à créer. Votre client reste votre client : la division produit plusieurs biens à vendre au lieu d'un seul, et la commission se rattache au mandat que vous détenez, signé avant la mise en relation avec l'acquéreur [1]. Reste à vérifier d'abord, auprès de la mairie, que le PLU permet la division [2].</p>

<h2>Pourquoi un terrain divisible peut-il faire perdre un client à l'agent ?</h2>
<p>Quand une maison avec grand terrain ne se vend pas, le vendeur finit souvent par écouter la première personne qui lui parle de division : un marchand de biens, un promoteur, un lotisseur, un « apporteur ». Si l'agent n'a rien proposé, le dossier lui échappe, alors que c'est lui qui avait le mandat et la confiance du vendeur. Les pages que nous avons lues sur le sujet expliquent la procédure aux particuliers ou le métier d'apporteur d'affaires ; aucune ne traite de ce que l'agent peut faire, lui, pour conserver le dossier [3][4].</p>
<p>Pour comprendre pourquoi un mandat s'essouffle, voir <a href="/blog/agent-immobilier-mandat-qui-stagne.html">mandat qui stagne : que proposer au vendeur ?</a> et, côté vendeur, <a href="/blog/maison-avec-grand-terrain-difficile-a-vendre.html">maison avec grand terrain difficile à vendre</a>.</p>

<h2>Que faut-il vérifier avant d'en parler au vendeur ?</h2>
<p>La question n'est pas « le terrain est grand », mais « la division est-elle permise ici ». Le règlement du PLU (accès, recul, emprise, forme et taille du lot) décide, parcelle par parcelle. Pour ne pas promettre ce que la mairie refusera, deux outils existent :</p>
<div class="table"><table>
<thead><tr><th>Outil</th><th>À quoi il sert</th><th>Délai et validité (service-public.gouv.fr)</th></tr></thead>
<tbody>
<tr><td>Lecture du règlement de la zone</td><td>Premier tri : accès, retraits, emprise, taille du lot</td><td>Immédiat ; ne remplace pas la mairie</td></tr>
<tr><td>Certificat d'urbanisme opérationnel</td><td>Interroger la mairie sur un projet précis ; il ne constitue pas une autorisation</td><td>Réponse en 2 mois, valable 18 mois [2]</td></tr>
<tr><td>Certificat d'urbanisme d'information</td><td>Connaître les règles applicables au terrain</td><td>Réponse en 1 mois [2]</td></tr>
</tbody></table></div>
<p>Avec le certificat opérationnel, vous arrivez chez le vendeur avec une réponse de la mairie, pas une opinion. C'est aussi ce qui évite d'engager un géomètre pour rien. Les étapes qui suivent sont détaillées dans <a href="/blog/etapes-division-parcellaire.html">les étapes de la division parcellaire</a>.</p>

<h2>Comment sécuriser sa commission sur les lots ?</h2>
<p>Selon les fiches officielles, le mandat de vente est écrit, daté et signé, en deux exemplaires originaux. En mandat simple, le vendeur peut confier la vente à plusieurs agents et c'est celui qui réalise la vente qui perçoit les honoraires ; en mandat exclusif, un seul agent est désigné, pour une durée irrévocable de trois mois, après laquelle le vendeur peut y mettre fin [5]. L'agent n'a droit à sa commission que s'il détient un mandat écrit signé avant de mettre en relation le vendeur et l'acquéreur, et les honoraires sont payés après la signature de l'acte définitif chez le notaire [1].</p>
<p>Concrètement, avant que la division ne soit lancée, il est prudent de prévoir par écrit, avec le vendeur : (1) que le mandat couvre la vente des lots à créer, ou qu'un avenant sera signé lot par lot ; (2) l'exclusivité éventuelle et sa durée ; (3) le prix de chaque lot, qui change forcément le prix de la maison restante. La rédaction exacte (un mandat par lot, un mandat global, une clause de répartition) relève d'un juriste : nous ne la publions pas comme modèle.</p>

<h2>Un apporteur d'affaires peut-il être rémunéré sur une division ?</h2>
<p>Un avocat spécialisé explique que le simple apport d'une affaire relève en principe de la liberté du commerce, alors que s'entremettre entre les parties pour faciliter la conclusion de la vente exige la carte professionnelle, et qu'une convention conclue sans carte serait nulle [6]. C'est une source secondaire : nous n'avons pas relu la loi du 2 janvier 1970 ni son décret d'application dans leur version actuelle. Si vous envisagez de rémunérer un tiers sur une opération de division, faites valider le cadre par un juriste avant tout engagement.</p>

<h2>Qui fait quoi dans une division, et quelle place pour l'agent ?</h2>
<div class="table"><table>
<thead><tr><th>Intervenant</th><th>Rôle</th></tr></thead>
<tbody>
<tr><td>Agent immobilier</td><td>Garde la relation avec le vendeur ; détient le mandat sur la maison et sur les lots ; présente et vend</td></tr>
<tr><td>Mairie</td><td>Répond au certificat d'urbanisme ; instruit la déclaration préalable (1 mois, en général 2 mois en secteur protégé) ou le permis d'aménager [2][7]</td></tr>
<tr><td>Géomètre-expert</td><td>Plan de division et limites des lots</td></tr>
<tr><td>Notaire</td><td>Acte de vente ; dit si une mention de bornage doit figurer dans l'acte (article L115-4 du code de l'urbanisme) [8]</td></tr>
<tr><td>Acquéreur du lot</td><td>Dépose ensuite son propre permis de construire</td></tr>
</tbody></table></div>
<p>La formalité dépend de la division : une déclaration préalable pour détacher un lot en vue de construire sans voie ni équipement commun, un permis d'aménager si la division crée ou aménage des voies, espaces ou équipements communs [9]. Voir <a href="/blog/declaration-prealable-de-division.html">déclaration préalable de division : pièces et délais</a>.</p>

<h2>Pourquoi ne pas monter la division seul, entre l'agent et le vendeur ?</h2>
<p>Parce que le mandat ne suffit pas. Une division demande de lire le règlement d'urbanisme, de sécuriser le droit (accès, servitudes, actes), de dessiner des lots qui se vendront, de chiffrer les travaux de viabilisation, de connaître le marché des terrains du quartier, et d'avancer des frais pendant des mois avant la première vente. Mal préparée, elle peut être refusée par la mairie, ou coûter des études au vendeur sans résultat : c'est alors la relation de l'agent avec son client qui en souffre.</p>
<p>PLU Value réunit ces métiers et étudie gratuitement ce que le bien permet. Pour les projets qu'elle retient, elle finance les études et les démarches avec ses propres moyens et partage avec le propriétaire la valeur créée au-dessus d'un prix de référence : elle a donc le même intérêt que le vendeur, et que son agent, à bien faire. PLU Value ne vend pas et ne publie pas d'annonces : la vente des lots reste le travail de l'agence. Rien n'est promis d'avance, chaque bien est étudié au cas par cas. Voir <a href="/agents-immobiliers">notre page pour les agents immobiliers</a>, <a href="/nos-engagements">nos engagements</a>, ou <a href="/deposer-un-bien">déposer un bien à étudier</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Puis-je confier la vente des lots à un mandat distinct de celui de la maison ?</summary><p>Le mandat de vente est écrit, daté et signé. En mandat simple, le vendeur peut confier la vente à plusieurs agents et c'est celui qui réalise la vente qui perçoit les honoraires ; en mandat exclusif, un seul agent est désigné. Qu'un mandat distinct par lot soit possible dépend de la rédaction du contrat : faites-le valider par un juriste.</p></details>
<details><summary>Qui paie la commission si le vendeur divise son terrain avec l'aide d'un tiers ?</summary><p>L'agent n'a droit à une commission que s'il a un mandat écrit signé avant la mise en relation du vendeur et de l'acquéreur, selon la fiche officielle citée en source. Si le mandat n'a pas prévu les lots à venir, la question se règle par avenant avec le vendeur, avant la division.</p></details>
<details><summary>Le PLU peut-il bloquer la division avant que je prenne un mandat ?</summary><p>Oui. Le règlement de la zone (accès, recul, emprise, forme du lot) peut rendre une division irréalisable. Le certificat d'urbanisme opérationnel permet d'interroger la mairie sur un projet précis ; la mairie a deux mois pour répondre et le certificat est valable 18 mois, selon service-public.gouv.fr.</p></details>
<details><summary>Un apporteur d'affaires peut-il être rémunéré sur une division ?</summary><p>Cela dépend de son rôle. Selon un avocat spécialisé que nous citons, un simple apport relève en principe de la liberté du commerce, mais s'entremettre entre les parties exige la carte professionnelle ; une convention conclue sans carte serait nulle. Nous n'avons pas relu les textes eux-mêmes : demandez un avis juridique avant de signer.</p></details>
<details><summary>Que devient mon client si un autre professionnel se charge de la division ?</summary><p>Le risque existe si le vendeur confie la division et la vente à un tiers. C'est pourquoi il vaut mieux proposer la solution soi-même, avant qu'un autre ne le fasse, en gardant le mandat sur les lots créés.</p></details>
<details><summary>PLU Value achète-t-elle le terrain ?</summary><p>Non. PLU Value n'achète pas et ne vend pas : elle étudie gratuitement le bien, finance les études des projets qu'elle retient, et l'agent garde son client et vend les lots. Aucun résultat n'est promis.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Justice.fr, « Vente immobilière : quelles sont les obligations de l'agent immobilier envers ses clients ? », mise à jour du 12 septembre 2025 (même contenu que la fiche F2954 de service-public.gouv.fr, que nous n'avons pas ouverte directement) : https://www.justice.fr/fiche/vente-immobiliere-obligations-agent-immobilier-clients (consultée le 03/12/2026).</li>
  <li>Service-public.gouv.fr, « Certificat d'urbanisme », fiche F1633, vérifiée le 2 juillet 2025 : https://www.service-public.gouv.fr/particuliers/vosdroits/F1633 (consultée le 03/12/2026).</li>
  <li>SeLoger Édito, « Vente découpe et division parcellaire », février 2026 : https://edito.seloger.com/construction/terrains/vente-decoupe-division-parcellaire-etapes-regles-connaitre-vendre-une-partie (consultée le 01/12/2026).</li>
  <li>Orpi MCH, « Apporteurs d'affaires : définition, missions, rémunération et cadre légal », mars 2026 : https://www.orpi.com/mchimmobilier/actualites/apporteurs-d-affaire-definition-missions-remuneration-et-cadre-legal (consultée le 01/12/2026).</li>
  <li>Service-public.gouv.fr, « Quel mandat de vente peut-on confier à une agence immobilière ? », fiche F1550, vérifiée le 18 juillet 2023 : https://www.service-public.gouv.fr/particuliers/vosdroits/F1550 (consultée le 03/12/2026) ; et Justice.fr, « Mandat de vente : confier la vente à un agent immobilier », mise à jour du 19 septembre 2025 : https://www.justice.fr/fiche/mandat-vente-on-confier-agent-immobilier (consultée le 01/12/2026).</li>
  <li>Victoris Avocat, « Apporteur d'affaires immobilier, carte T et loi Hoguet » (blog d'avocat, source secondaire) : https://www.victorisavocat.com/blog/apporteur-affaires-immobilier-carte-t-loi-hoguet (consultée le 01/12/2026).</li>
  <li>Service-public.gouv.fr, « Déclaration préalable (DP) », fiche F17578, vérifiée le 22 octobre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F17578 (consultée le 01/12/2026).</li>
  <li>Code de l'urbanisme, article L115-4 (mention du bornage dans la promesse ou l'acte de vente d'un terrain), Légifrance : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000031210397 (consulté le 01/12/2026) ; son champ exact (lots de lotissement, ZAC, AFU) n'a été lu que par résumé.</li>
  <li>Justice.fr, « Faut-il une autorisation d'urbanisme pour diviser un terrain ? » (articles R421-19 à R421-25 du code de l'urbanisme) : https://www.justice.fr/fiche/faut-autorisation-urbanisme-diviser-terrain (consultée le 01/12/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique. Les textes évoluent : vérifiez auprès de votre mairie, de votre notaire ou d'un avocat avant toute démarche. Limites de lecture : la loi du 2 janvier 1970 et le décret du 20 juillet 1972 n'ont pas été relus dans leur version actuelle ; les fiches F1550 et F1633 ont été relues le 03/12/2026 dans leur version traduite ; les fiches justice.fr sur le mandat et sur la division n'ont pas pu être rouvertes ce jour-là (dernière lecture le 01/12/2026).</p>
"""))


# ---------------------------------------------------------------- 07/12/2026
ARTICLES.append(dict(
    slug="net-vendeur-definition-calcul", date="2026-12-07", cat="Vendre · Net vendeur", read="8 min",
    title="Net vendeur : définition, calcul, et ce qui le fait vraiment bouger",
    seo="Net vendeur : définition, calcul et ce qui le change",
    desc="Prix net vendeur : définition, calcul à partir du prix affiché, ce qui reste à payer après (prêt, impôt), et ce qui le fait bouger plus que les honoraires.",
    body="""
<p class="answer">Le net vendeur est le prix de vente une fois retirés les honoraires de l'agence immobilière, quand ils sont à la charge du vendeur. Ce n'est pas encore la somme qui arrive sur votre compte : le prêt en cours, la mainlevée d'hypothèque et, selon le bien, l'impôt sur la plus-value passent après. Et ce qui fait le plus bouger un net vendeur n'est pas toujours le taux d'honoraires : c'est le prix lui-même, donc aussi ce que l'on met en vente.</p>

<h2>Net vendeur : quelle définition, au juste ?</h2>
<p>Vous mettez votre maison en vente, l'agent vous parle de « net vendeur » et de « prix FAI », et vous voulez savoir une seule chose : combien vous restera-t-il ?</p>
<p>Première surprise : nous n'avons trouvé aucune définition officielle du « net vendeur » sur les sites publics que nous avons lus (service-public.gouv.fr, DGCCRF, impots.gouv.fr, notaires.fr). C'est un terme d'usage. Les sites immobiliers le définissent comme le montant qui revient au vendeur une fois les honoraires d'agence retirés, s'ils sont à sa charge [1][2]. Le prix « FAI » (frais d'agence inclus), lui, est le prix que paie l'acheteur, honoraires compris.</p>
<p>Dire que c'est « ce que le vendeur encaisse réellement » est un raccourci : entre le net vendeur de l'annonce et le virement du notaire, il peut rester plusieurs lignes à retirer.</p>

<h2>Comment se fait le calcul du prix net vendeur ?</h2>
<p>La formule de base est simple :</p>
<p class="callout"><strong>Prix net vendeur = prix de vente honoraires inclus − honoraires de l'agence</strong></p>
<p>Le piège est dans le pourcentage. Des honoraires « de 5 % » ne donnent pas le même montant selon qu'ils sont calculés sur le prix honoraires inclus ou sur le prix hors honoraires. Les deux façons de compter existent sur les sites que nous avons lus [1][2].</p>
<div class="table"><table>
  <thead><tr><th>Exemple : bien affiché 420 000 € honoraires inclus</th><th>Honoraires</th><th>Net vendeur</th></tr></thead>
  <tbody>
    <tr><td>5 % calculés sur le prix honoraires inclus</td><td>21 000 €</td><td>399 000 €</td></tr>
    <tr><td>5 % calculés sur le prix hors honoraires</td><td>20 000 €</td><td>400 000 €</td></tr>
  </tbody>
</table></div>
<p>Simple exemple de calcul : le taux de 5 % est pris au hasard. Les honoraires d'un agent immobilier ne sont pas encadrés ; le client peut les négocier à la baisse [3]. Demandez toujours le montant en euros, et lisez-le dans le mandat.</p>
<p>Deux règles utiles à connaître :</p>
<ul>
  <li><strong>L'annonce dit qui paie.</strong> Si les honoraires sont à la charge du vendeur, l'agent affiche uniquement le prix de vente ; s'ils sont à la charge de l'acquéreur, il affiche le prix avec et sans les honoraires [3], et leur part en pourcentage du prix hors honoraires [4].</li>
  <li><strong>Rien n'est dû avant la vente.</strong> Les honoraires sont versés après la signature de l'acte définitif devant le notaire [3].</li>
</ul>

<h2>Les frais de notaire sont-ils retirés du net vendeur ?</h2>
<p>Non. Les frais d'acquisition, qu'on appelle « frais de notaire », sont en principe réglés par l'acquéreur [5]. Ils se composent surtout d'impôts et de taxes, et de la rémunération du notaire [5]. Ils ne se retirent donc pas de votre prix, mais ils pèsent sur le budget de votre acheteur.</p>

<h2>Que reste-t-il vraiment après le net vendeur ?</h2>
<p>Voici ce qui peut encore sortir du prix, selon votre situation.</p>
<div class="table"><table>
  <thead><tr><th>Poste</th><th>Ce que disent les sources officielles</th></tr></thead>
  <tbody>
    <tr><td>Diagnostics</td><td>Le vendeur doit remettre les diagnostics immobiliers à l'acheteur [6]. Ils sont commandés avant la mise en vente.</td></tr>
    <tr><td>Prêt en cours</td><td>Le capital restant dû est remboursé à la vente. Le contrat peut prévoir des indemnités de remboursement anticipé, plafonnées par deux limites : six mois d'intérêts sur le capital remboursé, au taux moyen du prêt, et 3 % du capital restant dû. Elles ne sont pas dues dans certains cas (changement de lieu de travail, perte d'emploi subie, décès) [7].</td></tr>
    <tr><td>Hypothèque</td><td>Si le bien est vendu avant la fin du prêt, il faut un acte de mainlevée, établi par le notaire, dont les frais sont à la charge de l'emprunteur [8].</td></tr>
    <tr><td>Impôt sur la plus-value</td><td>La vente de la résidence principale est totalement exonérée. Pour un autre bien (résidence secondaire, logement loué, terrain), la plus-value est imposée après abattements ; le notaire la calcule, la déclare et paie l'impôt au moment de la vente [9].</td></tr>
    <tr><td>Taxe foncière</td><td>Elle est due pour l'année entière par le propriétaire au 1er janvier. Un partage au prorata avec l'acheteur est possible, mais c'est un accord privé, écrit dans le compromis ou l'acte [10].</td></tr>
  </tbody>
</table></div>
<p><strong>Exemple.</strong> Sur un net vendeur de 400 000 €, avec 60 000 € de prêt à rembourser, il reste 340 000 € avant les autres lignes. Si le contrat prévoit des indemnités, le plafond de 3 % du capital restant dû représente ici 1 800 € au plus. Demandez à votre banque un décompte de remboursement, et à votre notaire ce qui s'applique à votre bien : nous ne chiffrons aucun impôt pour un cas particulier.</p>

<h2>Qu'est-ce qui fait vraiment bouger le net vendeur ?</h2>
<p>Trois leviers, de poids très inégal.</p>
<ul>
  <li><strong>Les honoraires.</strong> Ils se négocient, et il faut le faire. Mais comptez : sur un bien à 400 000 €, un point d'honoraires représente 4 000 €.</li>
  <li><strong>Le prix auquel le bien part.</strong> Sur le même bien, une baisse de 5 % représente 20 000 €. Voir <a href="/blog/faut-il-baisser-le-prix-de-sa-maison.html">Faut-il baisser le prix de sa maison quand elle ne se vend pas ?</a></li>
  <li><strong>Ce que l'on vend.</strong> C'est le levier le moins connu. Une maison sur un grand terrain se vend en un seul lot, à un seul acheteur, qui paie rarement le fond du jardin à son prix. Selon les règles de la commune, il est parfois possible de vendre la maison d'un côté et un terrain à bâtir de l'autre, ou de créer plusieurs logements dans une grande maison. Chaque lot s'adresse alors à un budget plus courant.</li>
</ul>
<p>Ce troisième levier n'existe pas pour tous les biens. Il dépend du plan local d'urbanisme, de la forme du terrain, des accès, des réseaux et du marché du quartier. Et il a ses propres lignes à retirer : géomètre, études, raccordements, autorisations, délais, et une fiscalité qui peut différer de celle de la résidence principale pour le terrain détaché (à faire vérifier par le notaire). Comparer honnêtement, c'est mettre côte à côte deux nets : la vente en l'état, et la vente en plusieurs lots une fois ces frais comptés. Voir <a href="/blog/vendre-une-partie-de-son-terrain-maison-trop-grande.html">vendre une partie de son terrain</a> et notre page <a href="/division-terrain">division de terrain</a>.</p>

<h2>Quelles options pour chercher un meilleur net vendeur ?</h2>
<div class="table"><table>
  <thead><tr><th>Option</th><th>Effet possible sur le net</th><th>Limite</th></tr></thead>
  <tbody>
    <tr><td>Vendre en l'état, au prix du marché</td><td>Le plus simple et le plus rapide à engager</td><td>Le terrain en trop est rarement payé à sa valeur</td></tr>
    <tr><td>Négocier les honoraires</td><td>Quelques milliers d'euros</td><td>Ne change pas le prix auquel le bien part</td></tr>
    <tr><td>Attendre ou afficher plus haut</td><td>Incertain</td><td>Les charges courent, et l'annonce vieillit</td></tr>
    <tr><td>Faire étudier une vente en plusieurs lots</td><td>Peut changer le prix total, pas seulement les frais</td><td>Pas possible partout ; des frais et des mois de démarches ; aucun résultat promis</td></tr>
  </tbody>
</table></div>

<h2>Pourquoi ne pas le faire seul ?</h2>
<p>Parce que savoir si un bien vaut plus en plusieurs lots demande plusieurs métiers : urbanisme, droit, architecture, devis de travaux et de raccordement, connaissance des prix du secteur, et de quoi avancer les frais pendant des mois. Mal préparée, une division peut être refusée par la mairie, ou coûter des frais sans résultat : le net vendeur baisse au lieu de monter.</p>
<p>PLU Value réunit ces métiers. L'étude préalable est gratuite ; si la vente en l'état est la meilleure option pour vous, nous vous le disons. Pour les projets que nous retenons, nous finançons les études et les démarches, et nous partageons avec vous la valeur créée au-dessus d'un prix de référence fixé ensemble : nous avons donc le même intérêt que vous à ce que le projet aboutisse. La vente reste faite par une agence immobilière, et l'acte par votre notaire. Voir <a href="/nos-engagements">nos engagements</a> et <a href="/notre-methode">notre méthode</a>, ou <a href="/deposer-un-bien">présentez-nous votre bien</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Quelle différence entre prix net vendeur et prix FAI ?</summary><p>Le prix FAI (frais d'agence inclus) est le prix payé par l'acheteur, honoraires compris. Le prix net vendeur est ce prix moins les honoraires de l'agence, quand ils sont à la charge du vendeur.</p></details>
<details><summary>Le net vendeur est-il la somme que je reçois du notaire ?</summary><p>Pas forcément. Le notaire rembourse d'abord le prêt en cours s'il y en a un, règle les frais de mainlevée d'hypothèque et, pour un bien qui n'est pas la résidence principale, l'impôt sur la plus-value. Demandez-lui un décompte prévisionnel.</p></details>
<details><summary>Peut-on négocier les honoraires de l'agence ?</summary><p>Oui. Les honoraires ne sont pas encadrés et le client peut les négocier à la baisse. Ils sont versés après la signature de l'acte définitif.</p></details>
<details><summary>Vendre en plusieurs lots augmente-t-il toujours le net vendeur ?</summary><p>Non. Cela dépend des règles d'urbanisme, du terrain, du marché local et des frais de l'opération. Seule une étude du bien permet de comparer les deux scénarios, et aucun résultat n'est promis.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>SeLoger, « Que veut dire : prix net vendeur ? » (mis à jour le 3 juillet 2026) : https://edito.seloger.com/node/8688 (consulté le 07/12/2026). Source privée, citée pour l'usage du terme.</li>
  <li>Pretto, « Prix net et prix FAI, quelles différences ? » (mis à jour le 20 novembre 2026) : https://www.pretto.fr/bien-immobilier/maison-ou-appartement/prix-net-et-prix-fai/ (consulté le 07/12/2026). Source privée, citée pour l'usage du terme.</li>
  <li>Service-public.gouv.fr, « Vente immobilière : quelles sont les obligations de l'agent immobilier envers ses clients ? » (vérifié le 12 septembre 2025) : https://www.service-public.gouv.fr/particuliers/vosdroits/F2954 (consulté le 07/12/2026).</li>
  <li>DGCCRF, fiche pratique « Agent immobilier » : https://www.economie.gouv.fr/dgccrf/Publications/Vie-pratique/Fiches-pratiques/Agent-immobilier (consulté le 07/12/2026). L'arrêté du 10 janvier 2017 qu'elle cite n'a pas été relu sur Légifrance.</li>
  <li>Notaires de France, « Frais de notaire : frais d'achat immobilier » (mis à jour le 11 février 2026) : https://www.notaires.fr/fr/immobilier-fiscalite/financement/les-frais-dacquisition (consulté le 07/12/2026, copie enregistrée le 27/10/2026).</li>
  <li>Service-public.gouv.fr, « Quels sont les diagnostics immobiliers à fournir en cas de vente d'un logement ? » (vérifié le 7 mars 2025) : https://www.service-public.gouv.fr/particuliers/vosdroits/F10798 (consulté le 07/12/2026). La page ne dit pas expressément qui les paie.</li>
  <li>Service-public.gouv.fr, « Peut-on rembourser son crédit immobilier par anticipation ? » (vérifié le 16 septembre 2026) : https://www.service-public.gouv.fr/particuliers/vosdroits/F1669 (consulté le 07/12/2026).</li>
  <li>Service-public.gouv.fr, « Peut-on faire lever une hypothèque ? » (vérifié le 3 janvier 2025) : https://www.service-public.gouv.fr/particuliers/vosdroits/R22315 (consulté le 07/12/2026).</li>
  <li>Service-public.gouv.fr, « Impôt sur le revenu - Plus-value immobilière » (vérifié le 15 avril 2026) : https://www.service-public.gouv.fr/particuliers/vosdroits/F10864 (consulté le 07/12/2026).</li>
  <li>Impots.gouv.fr, « J'ai acheté / vendu un bien immobilier cette année, dois-je payer une partie de la taxe foncière ? » (modifié le 20 juillet 2026) : https://www.impots.gouv.fr/particulier/questions/jai-achete-vendu-un-bien-immobilier-cette-annee-dois-je-payer-une-partie-de-la (consulté le 07/12/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique, fiscal ou financier. Les exemples chiffrés sont de simples calculs. Demandez un décompte à votre banque et à votre notaire avant toute décision.</p>
"""))

ARTICLES.append(dict(
    slug="sortir-de-l-indivision-sans-vendre", date="2026-12-07", cat="Succession · Sortir de l'indivision", read="8 min",
    title="Sortir de l'indivision sans vendre la maison : les solutions, et celle qu'on oublie",
    seo="Sortir de l'indivision sans vendre : les solutions",
    desc="Sortir de l'indivision sans vendre la maison des parents : rachat de parts, soulte, cession, partage partiel, et la piste du terrain si personne ne peut payer.",
    body="""
<p class="answer">Oui, on peut sortir de l'indivision sans vendre la maison : un héritier rachète la part des autres, l'un d'eux cède la sienne, ou les biens sont partagés en lots avec une compensation en argent, la soulte. Le vrai obstacle est rarement le droit : c'est l'argent pour payer les autres. Quand personne ne l'a, une piste est souvent oubliée : vérifier si le terrain permet de vendre une partie seulement, et de garder la maison.</p>

<h2>L'un veut garder la maison, les autres veulent leur part : que faire ?</h2>
<p>C'est la situation la plus courante après un décès. Votre sœur voudrait garder la maison des parents, ou vous-même y êtes attaché. Votre frère, lui, a besoin de sa part. Personne ne veut « brader », personne ne veut se fâcher, et la maison reste entre vous trois.</p>
<p>Tant que le partage n'est pas fait, vous êtes en indivision : chacun possède une part de l'ensemble, pas une pièce ni un bout de jardin. L'indivision prend fin avec le partage, et un héritier peut demander le partage de tout ou partie des biens [1]. Sortir de l'indivision ne veut donc pas dire vendre à un inconnu. Il existe plusieurs chemins.</p>

<h2>Comment sortir de l'indivision sans vendre la maison ?</h2>
<h3>Racheter la part des autres</h3>
<p>C'est le partage amiable le plus fréquent : la maison est attribuée à l'un des héritiers, qui verse aux autres une somme d'argent. Le ministère de la Justice l'explique ainsi : les lots peuvent être de valeur inégale, à condition de verser en compensation une somme appelée soulte [2]. Le partage amiable suppose que tous soient d'accord, et le notaire est obligatoire dès qu'il y a un bien immobilier [2].</p>
<h3>Vendre sa propre part</h3>
<p>Un héritier peut vendre ses droits dans l'indivision. S'il les cède à quelqu'un d'extérieur, il doit d'abord prévenir les autres par acte de commissaire de justice, avec le prix et les conditions. Les autres héritiers sont prioritaires : ils ont un mois après cette notification pour reprendre la part aux mêmes conditions. Une vente faite sans cette étape peut être annulée pendant cinq ans [1].</p>
<h3>Partager une partie seulement</h3>
<p>Le partage amiable peut être total ou partiel [2]. Les héritiers répartissent les lots d'un commun accord ou par tirage au sort [2]. On peut donc régler le sort d'un bien et rester en indivision sur un autre.</p>
<h3>Demander l'attribution de la maison</h3>
<p>Certains héritiers peuvent demander à se faire attribuer en priorité certains biens, dont le logement [2]. Les conditions dépendent de votre situation : nous ne les avons pas lues en détail dans une source officielle, voyez-les avec le notaire.</p>
<h3>Rester ensemble, mais avec des règles</h3>
<p>Si personne n'est pressé, une convention d'indivision organise la gestion : elle est écrite, établie par un notaire quand il y a un bien immobilier, pour cinq ans au plus renouvelables ou pour une durée indéterminée [1]. À savoir : l'héritier qui utilise seul la maison doit une indemnité aux autres, sauf s'ils en décident autrement [1].</p>

<h2>Et si personne n'a de quoi racheter la part des autres ?</h2>
<p>C'est là que la plupart des familles se retrouvent bloquées. Racheter deux tiers d'une maison de famille demande un prêt que tout le monde n'obtient pas.</p>
<p>Il existe pourtant une question à se poser avant : <strong>le bien peut-il se diviser ?</strong> Beaucoup de maisons de famille sont posées sur un terrain plus grand que nécessaire. Selon les règles d'urbanisme de la commune, deux pistes peuvent s'ouvrir.</p>
<ul>
  <li><strong>Vendre une partie du terrain, garder la maison.</strong> Si un terrain à bâtir peut être détaché, sa vente peut aider à financer la soulte ou les frais de la succession. Celui qui tient à la maison la garde, avec un jardin plus petit ; les autres reçoivent de l'argent.</li>
  <li><strong>Composer de vrais lots.</strong> Une fois le terrain divisé, ou la maison séparée en logements, il y a plusieurs biens à répartir au lieu d'un seul. Le partage en lots, que la loi prévoit déjà, devient possible en pratique.</li>
</ul>
<p>Rien de cela n'est automatique. Tout dépend du plan local d'urbanisme, de la forme du terrain, des accès et du marché local ; une division a ses frais et prend des mois. Nous n'affirmons jamais qu'un terrain est divisible sans l'avoir étudié. Pour comprendre les démarches, voir <a href="/blog/vendre-une-partie-de-son-terrain-maison-trop-grande.html">vendre une partie de son terrain</a> et <a href="/blog/declaration-prealable-de-division.html">la déclaration préalable de division</a>.</p>

<h2>Quelles options, et que règle chacune ?</h2>
<div class="table"><table>
  <thead><tr><th>Option</th><th>Ce que cela règle</th><th>Ce que cela demande</th></tr></thead>
  <tbody>
    <tr><td>Ne rien faire</td><td>Rien à décider aujourd'hui</td><td>Les charges courent, le désaccord s'installe</td></tr>
    <tr><td>Rachat des parts avec soulte</td><td>La maison reste dans la famille</td><td>L'accord de tous sur la valeur, et de quoi payer</td></tr>
    <tr><td>Cession de sa part</td><td>Celui qui veut sortir sort</td><td>Un acheteur pour une part d'indivision ; priorité des autres héritiers</td></tr>
    <tr><td>Vente de la maison entière</td><td>Chacun reçoit de l'argent</td><td>L'accord de tous, ou le tribunal ; la maison quitte la famille</td></tr>
    <tr><td>Division, puis vente partielle ou partage en lots</td><td>Peut financer la soulte ou créer des lots à répartir</td><td>Que l'urbanisme le permette ; des études, des frais, des mois</td></tr>
  </tbody>
</table></div>
<p>Si la maison est déjà en vente sans succès, lisez aussi <a href="/blog/maison-en-indivision-qui-ne-se-vend-pas.html">Maison en indivision qui ne se vend pas</a>.</p>

<h2>Et si l'un des héritiers bloque tout ?</h2>
<p>Pour vendre un bien immobilier en indivision, la décision se prend en principe à l'unanimité. Le tribunal peut toutefois autoriser la vente à la demande d'héritiers qui détiennent au moins les deux tiers des droits [1]. À défaut d'accord sur le partage, celui-ci se demande au tribunal du lieu d'ouverture de la succession, qui désigne un notaire pour les opérations [2].</p>
<p>Une loi du 7 avril 2026 a retouché ces règles. D'après l'analyse de l'ANIL, elle maintient pour l'essentiel le droit commun (les deux tiers, avec l'accord du juge), permet à un héritier de demander au juge l'autorisation de vendre seul quand l'urgence et l'intérêt commun le justifient, et remanie le partage judiciaire ; un décret est encore attendu [3]. Nous n'avons pas pu lire le texte de la loi sur Légifrance ni la page des notaires qui la commente : avant toute démarche au tribunal, demandez à votre notaire ou à un avocat l'état exact des règles.</p>

<h2>Combien coûte une sortie d'indivision ?</h2>
<p>Nous ne publions pas de montant. Il y a les frais de l'acte notarié, et un impôt sur le partage : l'administration fiscale prélève un pourcentage de la valeur partagée [2]. Le taux lisible dans la documentation fiscale que nous avons ouverte date de 2020 ; nous ne le reprenons pas faute d'avoir pu confirmer qu'il est toujours en vigueur. Votre notaire chiffrera votre cas, ainsi que les droits de succession et l'éventuel impôt sur une vente.</p>

<h2>Pourquoi ne pas le faire seuls ?</h2>
<p>Le partage, c'est l'affaire du notaire. Mais savoir si le bien peut se diviser, et si cela vaut la peine, demande d'autres métiers : urbanisme, architecture, devis de travaux et de raccordement, connaissance des prix du secteur, et de quoi avancer les frais pendant des mois. À plusieurs héritiers, chaque étape doit en plus être décidée ensemble.</p>
<p>Mal préparée, une division peut être refusée par la mairie ou coûter des frais sans résultat : dans une famille déjà tendue, c'est le scénario à éviter. PLU Value réunit ces métiers. L'étude préalable est gratuite, et si rien n'est réaliste nous vous le disons, avec la raison. Pour les projets que nous retenons, nous engageons nos propres moyens dans les études et les démarches : nous avons donc le même intérêt que vous à bien faire. La vente est faite par une agence immobilière, les actes par votre notaire. Voir <a href="/succession-maison-familiale">succession et maison familiale</a> et <a href="/nos-engagements">nos engagements</a>, ou <a href="/deposer-un-bien">présentez-nous le bien</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Peut-on sortir de l'indivision sans vendre le bien ?</summary><p>Oui : par le rachat des parts par l'un des héritiers avec versement d'une soulte, par la cession de sa part, ou par un partage total ou partiel des biens. Un notaire est obligatoire dès qu'il y a un bien immobilier.</p></details>
<details><summary>Qu'est-ce qu'une soulte ?</summary><p>C'est la somme d'argent versée en compensation quand les lots du partage sont de valeur inégale, par exemple par l'héritier qui garde la maison.</p></details>
<details><summary>Puis-je vendre ma part à quelqu'un d'extérieur à la famille ?</summary><p>Oui, mais vous devez d'abord notifier votre projet aux autres héritiers par acte de commissaire de justice. Ils sont prioritaires et disposent d'un mois pour reprendre la part aux mêmes prix et conditions.</p></details>
<details><summary>Mon frère habite la maison : doit-il quelque chose aux autres ?</summary><p>L'héritier qui utilise seul le bien doit verser une indemnité aux autres, sauf décision contraire de ces derniers. Le montant se discute entre vous, avec le notaire.</p></details>
<details><summary>Vendre une partie du terrain pour payer la soulte, est-ce toujours possible ?</summary><p>Non. Cela dépend du plan local d'urbanisme, de la configuration du terrain et du marché local, et il faut l'accord des héritiers. Une étude préalable permet de le savoir avant de décider.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Ministère de la Justice, « Succession : indivision entre les héritiers » (mis à jour le 16 avril 2026) : https://www.justice.fr/fiche/succession-indivision-entre-heritiers (consulté le 07/12/2026).</li>
  <li>Ministère de la Justice, « Partage des biens de la succession » (mis à jour le 20 janvier 2025 ; la page signale la loi du 7 avril 2026 et un décret à venir) : https://www.justice.fr/fiche/partage-biens-succession (consulté le 07/12/2026).</li>
  <li>ANIL, « Simplification de la sortie de l'indivision et gestion des successions vacantes » (à jour au 15 avril 2026), sur la loi n° 2026-248 du 7 avril 2026 : https://www.anil.org/documentation-experte/analyses-juridiques-jurisprudence/analyses-juridiques-accueil/analyses-juridiques-2026/simplification-de-la-sortie-de-lindivision-et-gestion-des-successions-vacantes/ (consulté le 07/12/2026).</li>
  <li>Pages lues pour savoir ce qui existe déjà sur le sujet (sources privées) : PAP, « Comment ne pas vendre un bien en indivision ? » : https://www.pap.fr/patrimoine/indivision/comment-ne-pas-vendre-un-bien-en-indivision/a23230 ; SeLoger, « Comment sortir d'une indivision ? » : https://edito.seloger.com/node/18115 (consultées le 07/12/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique ni fiscal. Limites de lecture : les articles du Code civil (815 et suivants, 826 et suivants), la loi du 7 avril 2026 et la fiche service-public « Comment sortir de l'indivision ? » n'ont pas pu être ouverts le 07/12/2026 ; les règles citées viennent des fiches du ministère de la Justice. Consultez votre notaire avant toute décision.</p>
"""))


# ---------------------------------------------------------------- 10/12/2026
ARTICLES.append(dict(
    slug="plu-de-montreuil-diviser-son-terrain", date="2026-12-10", cat="Par commune · Montreuil", read="7 min",
    title="Peut-on diviser son terrain à Montreuil ?",
    seo="PLU de Montreuil : peut-on diviser son terrain ?",
    desc="PLUi Est Ensemble à Montreuil : zone UH, règle lot par lot, emprise, pleine terre, démarches (CU, DP). Ce que dit le règlement, et ce qu'on n'a pas lu.",
    body="""
<p class="answer">Parfois, à condition que chaque lot créé respecte à lui seul le règlement. À Montreuil, c'est le PLUi d'Est Ensemble qui s'applique, et non plus un PLU de Montreuil communal. Dans la zone pavillonnaire UH, les règles sont « appréciées au regard de chacun des lots » : le lot qui garde la maison comme le lot détaché doivent respecter une emprise au sol maximale et une part minimale de pleine terre [1][2]. La réponse dépend donc de la zone, de la forme et de la surface de votre parcelle. Elle se vérifie avant tout achat ou toute vente.</p>

<h2>PLU de Montreuil : quel document d'urbanisme s'applique ?</h2>
<p>Ce n'est plus un plan local d'urbanisme communal. Montreuil relève du plan local d'urbanisme intercommunal (PLUi) d'Est Ensemble, adopté par le conseil de territoire le 4 février 2020 [1][2]. Est Ensemble indique que la version en vigueur date du 17 novembre 2025, et publie le dossier complet, une carte interactive et un guide d'utilisation [1]. La carte est un outil d'information : Est Ensemble précise qu'elle ne doit pas servir à instruire une autorisation, car les données ne sont pas certifiées à la parcelle [1]. Pour une décision, c'est le plan de zonage du dossier opposable ou du Géoportail de l'urbanisme qui fait foi.</p>
<p class="callout"><strong>Limite de cette page.</strong> Nous avons lu le règlement écrit dans sa version approuvée le 4 février 2020 [2]. Le PLUi a été modifié depuis. Nous n'avons pas pu ouvrir le règlement en vigueur depuis le 17 novembre 2025, ni le plan de zonage de Montreuil. Chaque chiffre ci-dessous est à faire confirmer par le service urbanisme avant toute décision.</p>

<h2>Ma maison est-elle en zone pavillonnaire (UH) ?</h2>
<p>Le règlement définit la zone UH comme celle des « secteurs de préservation des formes urbaines existantes ». Ses tableaux citent Montreuil parmi les communes où cette zone existe [2]. D'autres zones couvrent Montreuil : un terrain n'est pas forcément en UH. Pour connaître la vôtre, ouvrez le plan de zonage sur le <a href="https://www.geoportail-urbanisme.gouv.fr/" rel="noopener">Géoportail de l'urbanisme</a> à l'adresse de la parcelle.</p>

<h2>Que dit le règlement pour un terrain que l'on veut diviser ?</h2>
<p>Deux règles de la zone UH comptent d'abord. Dans le cas d'un lotissement, ou d'une construction sur un terrain qui sera ensuite divisé, les règles de la zone sont appréciées lot par lot [2]. Et le règlement n'autorise « que d'une seule annexe par terrain ou par lot » [2].</p>
<div class="table"><table>
<thead><tr><th>Ce que vous voulez savoir</th><th>Ce que dit le règlement (version approuvée en 2020, zone UH)</th><th>Pour Montreuil</th></tr></thead>
<tbody>
<tr><td>Faut-il une surface minimale ?</td><td>Aucune trouvée dans les passages lus [2]</td><td>À confirmer en mairie</td></tr>
<tr><td>Comment la division est-elle jugée ?</td><td>Règles de la zone appréciées au regard de chaque lot [2]</td><td>Oui, la zone UH existe à Montreuil [2]</td></tr>
<tr><td>Combien de bâtiments annexes ?</td><td>Une seule annexe par terrain ou par lot [2]</td><td>Oui</td></tr>
<tr><td>Quelle part du terrain peut être bâtie, quelle part doit rester en pleine terre ?</td><td>Fixé par une lettre (« indice ») lue sur le plan de zonage. Exemples de la grille : indice E, 40 % d'emprise et 40 % de pleine terre ; indice F, 30 % et 50 % ; indice G, 20 % et 60 % [2]</td><td>Lettre applicable à votre rue : non lue</td></tr>
<tr><td>Y a-t-il une règle locale particulière ?</td><td>Une opération comptant au moins 50 % de logements locatifs sociaux ou en accession sociale peut atteindre 50 % d'emprise [2]</td><td>Règle propre à Montreuil</td></tr>
<tr><td>Recul sur la rue, distance aux voisins, accès, stationnement ?</td><td>Non lus pour la zone UH de Montreuil</td><td>À demander à la mairie</td></tr>
</tbody></table></div>
<p>Le règlement ajoute que les obligations de pleine terre « ne peuvent pas être remplies autrement que par de la pleine terre », et que le coefficient de biotope, quand il existe, s'y ajoute [2]. Un pavé ou une terrasse ne comptent donc pas comme du jardin.</p>

<h2>À quoi cela ressemble-t-il sur un terrain ?</h2>
<p>Exemple de calcul, qui ne vaut pour aucun terrain réel. Prenons un terrain de 400 m² que l'on divise en deux lots de 200 m², et supposons une règle de 40 % d'emprise et 40 % de pleine terre (l'indice E de la grille). Chaque lot pourrait alors porter au plus 80 m² de constructions au sol et devrait garder au moins 80 m² de pleine terre. La maison existante doit tenir dans ces limites sur son lot, sans quoi la division bloque, même si le lot détaché est parfait.</p>
<p>Ce raisonnement explique pourquoi la surface seule ne suffit pas : ce qui décide, c'est la lettre de votre secteur, la place de la maison sur la parcelle et ce qu'il reste de jardin une fois le terrain coupé en deux.</p>

<h2>Quelles démarches pour diviser à Montreuil ?</h2>
<ol>
<li><strong>Vérifier la zone et lire le règlement à jour</strong> (Géoportail de l'urbanisme, dossier opposable d'Est Ensemble) [1].</li>
<li><strong>Demander un certificat d'urbanisme opérationnel.</strong> Il indique si le terrain peut être utilisé pour le projet décrit. La mairie répond en deux mois et le certificat est valable 18 mois ; ce n'est pas une autorisation d'urbanisme [3].</li>
<li><strong>Faire dessiner la division par un géomètre-expert</strong>, avec les lots, les limites et l'accès.</li>
<li><strong>Déposer la demande d'autorisation.</strong> Service-public.gouv.fr cite la division d'un terrain en plusieurs lots parmi les travaux pouvant relever d'une déclaration préalable : un mois d'instruction, en général deux mois en secteur protégé, autorisation valable trois ans, qui tombe si la division n'est pas réalisée dans ce délai [4]. D'autres projets demandent un autre type d'autorisation, par exemple un permis d'aménager quand des voies ou équipements communs sont créés : la mairie vous le précisera. Détail dans <a href="/blog/declaration-prealable-de-division.html">notre article sur la déclaration préalable de division</a>.</li>
<li><strong>Signer chez le notaire</strong>, qui chiffre aussi les impôts et taxes de votre situation.</li>
</ol>
<p>Le détail des étapes est dans <a href="/blog/etapes-division-parcellaire.html">les étapes d'une division parcellaire</a>. Si votre parcelle se trouve près d'un monument historique ou dans un autre secteur protégé, les délais et l'avis de l'architecte des Bâtiments de France peuvent s'ajouter : nous n'avons pas lu ces périmètres pour Montreuil.</p>

<h2>Quelles sont mes options si mon terrain est grand ?</h2>
<p>Ne rien faire reste un choix respectable. Vendre la maison avec tout son terrain est le plus simple, mais si la parcelle avait un potentiel, c'est l'acheteur qui en profitera. Diviser, si le règlement le permet, donne deux biens à vendre au lieu d'un, au prix d'un délai plus long et sans certitude de résultat. Les règles de chaque commune diffèrent : comparez avec <a href="/blog/diviser-son-terrain-saint-maur-des-fosses.html">Saint-Maur-des-Fossés</a>, où s'applique un autre règlement. Voir aussi <a href="/division-terrain">la division de terrain</a>.</p>

<h2>Pourquoi ne pas le faire seul ?</h2>
<p>Lire une grille d'indices n'est que le début. Une division demande de l'urbanisme, du droit, de l'architecture, des devis de travaux et de raccordement, une connaissance des prix du quartier, et de quoi avancer les frais pendant des mois. Mal préparée, elle peut être refusée par la mairie ou coûter des frais sans résultat : un lot trop étroit, une maison qui dépasse l'emprise permise sur son nouveau lot, un accès oublié.</p>
<p>PLU Value réunit ces métiers. L'étude préalable est gratuite, et si rien n'est réaliste nous vous le disons, avec la raison. Dans les projets que nous retenons, nous engageons nos propres moyens : nous avons donc le même intérêt que vous à bien faire. La vente est faite par une agence immobilière. Voir <a href="/notre-methode">notre méthode</a>, ou <a href="/deposer-un-bien">présentez-nous votre bien</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Quel document d'urbanisme s'applique à Montreuil ?</summary><p>Le PLUi d'Est Ensemble, approuvé le 4 février 2020. Est Ensemble indique que sa version en vigueur date du 17 novembre 2025.</p></details>
<details><summary>Y a-t-il une taille minimale de terrain à Montreuil ?</summary><p>Dans la zone UH, nous n'en avons trouvé aucune dans les passages lus de la version de 2020. La contrainte vient des règles appliquées à chaque lot (emprise, pleine terre). À confirmer sur le règlement en vigueur.</p></details>
<details><summary>Faut-il une déclaration préalable pour diviser un terrain à Montreuil ?</summary><p>Service-public.gouv.fr cite la division en plusieurs lots parmi les travaux pouvant relever d'une déclaration préalable : un mois d'instruction, deux mois en général en secteur protégé. La mairie indique la procédure applicable à votre parcelle.</p></details>
<details><summary>Comment savoir si mon terrain est divisible avant de payer un géomètre ?</summary><p>Le certificat d'urbanisme opérationnel : réponse de la mairie en deux mois, validité 18 mois. Ce n'est pas une autorisation.</p></details>
<details><summary>Peut-on construire une deuxième maison au fond du jardin ?</summary><p>Cela dépend de la zone, de la forme du terrain, de l'accès et des règles d'implantation, que nous n'avons pas lues pour Montreuil. Chaque lot doit en tout cas respecter à lui seul l'emprise et la pleine terre.</p></details>

<h2>Sources</h2>
<ol class="sources">
<li>Est Ensemble, « PLUi en vigueur » (version en vigueur depuis le 17 novembre 2025 ; adoption le 4 février 2020 ; carte interactive à titre informatif) : https://www.est-ensemble.fr/plui-approuve (consulté le 08/12/2026 ; page non rouverte le 10/12/2026).</li>
<li>PLUi d'Est Ensemble, règlement écrit, version approuvée le 4 février 2020, zone UH (définition p. 161, règle appréciée lot par lot et annexe unique p. 165, pleine terre p. 214, disposition propre à Montreuil p. 216, grille d'indices p. 217 et suivantes), copie publiée par la ville de Bobigny : https://www.bobigny.fr/fileadmin/images/PDF/Urbanisme/5.1_Reglement_approuve.pdf (consulté le 10/12/2026). Version modifiée depuis : règlement en vigueur non lu.</li>
<li>Service-public.gouv.fr, « Certificat d'urbanisme (CU) », fiche F1633, vérifiée le 2 juillet 2025 : https://www.service-public.gouv.fr/particuliers/vosdroits/F1633 (consulté le 10/12/2026).</li>
<li>Service-public.gouv.fr, « Déclaration préalable (DP) », fiche F17578, vérifiée le 22 octobre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F17578 (consulté le 10/12/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique. Les textes évoluent : vérifiez auprès de votre mairie et de votre notaire avant toute démarche.</p>
"""))

ARTICLES.append(dict(
    slug="viager-nue-propriete-vente-a-terme-comparer", date="2026-12-10", cat="Propriétaires · Viager et autres solutions", read="8 min",
    title="Viager, nue-propriété, vente à terme : que comparer avant de signer, et la piste qu'on oublie",
    seo="Viager, nue-propriété, vente à terme : que comparer ?",
    desc="Viager, nue-propriété ou vente à terme : ce que vous recevez, ce que vous gardez, ce qu'il reste aux enfants. Et une autre piste : vendre une partie du terrain.",
    body="""
<p class="answer">Viager, nue-propriété et vente à terme ont un point commun : vous restez chez vous, mais vous vendez toute la maison. Ce qui change, c'est la façon d'être payé : une rente jusqu'au décès pour le viager, une somme en une fois pour la nue-propriété, des mensualités sur une durée fixée pour la vente à terme. Avant de signer, il existe une autre question, rarement posée : le terrain permet-il de n'en vendre qu'une partie, et de rester propriétaire de la maison ?</p>

<h2>La maison est payée, la retraite est juste : faut-il vendre en viager ?</h2>
<p>La situation est fréquente. La maison est à vous depuis longtemps. Elle vaut de l'argent, mais cet argent est dans les murs. La pension, elle, couvre mal la chaudière à changer, l'aide à domicile, ou le coup de pouce que vous aimeriez donner aux enfants. Vous ne voulez pas partir : c'est votre rue, vos voisins, votre jardin.</p>
<p>C'est là que l'on entend parler de viager, de nue-propriété, de vente à terme. Les trois mots se ressemblent. Voici ce que disent les sources officielles, sans conseil de placement : le choix dépend de votre âge, de votre famille et de vos besoins, et se prépare avec votre notaire.</p>

<h2>Viager, nue-propriété, vente à terme : quelle différence ?</h2>
<h3>Le viager</h3>
<p>Le viager consiste à vendre un bien en échange d'une rente versée jusqu'au décès du vendeur. Une somme payée comptant à la signature, le « bouquet », peut s'y ajouter ; elle n'est pas obligatoire. La rente peut être mensuelle, trimestrielle ou annuelle, et le notaire la calcule à partir de barèmes [1]. En viager occupé, le vendeur conserve jusqu'à son décès l'usufruit ou un droit d'usage du logement [1].</p>
<p>Trois points à connaître. Au décès du vendeur, l'acheteur entre en possession du bien sans démarche [1] ; les héritiers n'héritent pas de la maison, puisqu'elle ne fait plus partie du patrimoine [2]. Si l'acheteur cesse de payer, une clause dite résolutoire peut permettre au vendeur de reprendre son bien [1], et le notaire inscrit une hypothèque légale du vendeur [2]. Enfin, la rente est soumise à l'impôt sur le revenu, pour une fraction seulement, qui dépend de l'âge du vendeur au premier versement [1].</p>
<h3>La vente de la nue-propriété</h3>
<p>Ici, vous vendez les murs mais gardez l'usufruit, c'est-à-dire « le droit d'utiliser un bien et d'en percevoir les revenus, sans en être propriétaire » [3]. Le prix est payé en une fois, comptant, quelle que soit la durée de vie du vendeur [4]. L'usufruit s'éteint au décès de son titulaire [3][4] : l'acheteur devient alors pleinement propriétaire.</p>
<p>Pendant ce temps, l'usufruitier entretient le bien et paie la taxe foncière ; les grosses réparations reviennent au nu-propriétaire, sauf si elles viennent d'un manque d'entretien [3]. Attention : les notaires rappellent que, sans clause particulière, le nu-propriétaire ne peut pas être contraint de les faire [4]. C'est donc l'acte qui doit le prévoir.</p>
<h3>La vente à terme</h3>
<p>Dans une vente à terme, tout ou partie du prix est payé plus tard, par mensualités, pendant une durée écrite dans l'acte. À la différence du viager, cette durée ne dépend pas de l'âge du vendeur : elle est limitée et connue à l'avance. Si le vendeur décède avant la fin, l'acheteur continue de payer aux héritiers jusqu'au terme prévu [5]. Nous n'avons trouvé aucune fiche officielle nationale sur la vente à terme : ces éléments viennent d'une fiche de la chambre des notaires de Seine-et-Marne datée de 2018, à faire confirmer par votre notaire.</p>
<h3>Et le prêt viager hypothécaire ?</h3>
<p>Ce n'est pas une vente mais un prêt adossé à une hypothèque : vous restez propriétaire, et le remboursement (capital et intérêts) se fait en général au décès. Les héritiers remboursent la banque s'ils veulent garder le bien ; sinon leur responsabilité est limitée à la valeur du bien hypothéqué [6].</p>

<h2>Que comparer avant de signer ?</h2>
<div class="table"><table>
  <thead><tr><th>Solution</th><th>Ce que vous recevez</th><th>Ce que vous gardez</th><th>Pour les enfants</th><th>Ce qui reste incertain</th></tr></thead>
  <tbody>
    <tr><td>Viager occupé</td><td>Une rente à vie, parfois un bouquet [1]</td><td>Le droit d'occuper le logement [1]</td><td>La maison ne fait plus partie de la succession [2]</td><td>Le total reçu, qui dépend de la durée de vie</td></tr>
    <tr><td>Nue-propriété</td><td>Un prix payé comptant [4]</td><td>L'usufruit, jusqu'au décès [3]</td><td>La maison revient à l'acheteur au décès [4]</td><td>Qui fera les gros travaux, si l'acte ne le dit pas [4]</td></tr>
    <tr><td>Vente à terme</td><td>Des mensualités sur une durée fixée [5]</td><td>Ce que l'acte prévoit pour l'occupation</td><td>Ils reçoivent les mensualités restantes [5]</td><td>La capacité de l'acheteur à payer jusqu'au bout</td></tr>
    <tr><td>Prêt viager hypothécaire</td><td>Une somme prêtée [6]</td><td>La propriété de la maison [6]</td><td>Ils remboursent, ou la banque vend [6]</td><td>La dette, qui grossit avec les intérêts</td></tr>
    <tr><td>Vendre une partie du terrain</td><td>Le prix d'un terrain, si la division est possible</td><td>La maison, en pleine propriété, avec un jardin plus petit</td><td>La maison reste dans la succession</td><td>Si l'urbanisme le permet ; des mois de démarches</td></tr>
    <tr><td>Ne rien faire</td><td>Rien</td><td>Tout</td><td>Tout</td><td>Le besoin d'argent reste entier</td></tr>
  </tbody>
</table></div>
<p>Aucune ligne n'est « la bonne ». Mais dans les trois ventes, c'est toute la maison que vous cédez.</p>

<h2>Et si vous ne vendiez qu'une partie du terrain ?</h2>
<p>Beaucoup de maisons achetées il y a trente ou quarante ans sont posées sur un terrain plus grand que nécessaire. Selon le plan local d'urbanisme de la commune, il est parfois possible d'en détacher une partie et de la vendre comme terrain à bâtir. Vous gardez la maison, sans rente à attendre ni acheteur à surveiller, et vos enfants en héritent le moment venu.</p>
<p>Ce n'est pas possible partout, et nous n'affirmons jamais qu'un terrain est divisible sans l'avoir étudié. Tout dépend de la zone, de la forme de la parcelle, de l'accès et de ce que la maison occupe déjà. Les démarches ont leurs délais : la mairie a deux mois pour répondre à une demande de certificat d'urbanisme opérationnel [7], et l'instruction d'une déclaration préalable prend un mois, deux en général en secteur protégé [8].</p>
<p>Un point fiscal à connaître : la vente de la résidence principale est exonérée d'impôt sur la plus-value, mais l'administration précise qu'« un terrain à bâtir ne peut pas être qualifié de dépendance immédiate et nécessaire » [9]. La vente du terrain détaché ne suit donc pas forcément le même régime. Nous ne chiffrons rien : votre notaire le fera pour votre cas.</p>
<p>Pour aller plus loin : <a href="/blog/vendre-une-partie-de-son-terrain-maison-trop-grande.html">vendre une partie de son terrain</a>, <a href="/blog/maison-trop-grande-a-la-retraite-que-faire.html">maison trop grande à la retraite : que faire ?</a> et <a href="/blog/net-vendeur-definition-calcul.html">ce qui fait bouger le net vendeur</a>.</p>

<h2>Quelles questions poser au notaire avant un viager ?</h2>
<ul>
  <li>Qui paiera la taxe foncière, l'entretien et les gros travaux ? Sauf précision dans l'acte, le ministère de la Justice indique que le vendeur en viager occupé paie l'entretien courant et la taxe foncière, et l'acheteur les grosses réparations [1] : c'est donc l'acte qui tranche.</li>
  <li>La rente sera-t-elle revalorisée, et sur quel indice [1][2] ?</li>
  <li>Que se passe-t-il si l'acheteur ne paie plus, ou si je dois quitter la maison ?</li>
  <li>Et avant tout : mon terrain peut-il se diviser ? La réponse ne coûte rien et change la comparaison.</li>
</ul>

<h2>Pourquoi ne pas le faire seul ?</h2>
<p>Un viager se signe chez le notaire, et c'est son métier. Savoir si un terrain peut se diviser en est un autre. Il demande de l'urbanisme, du droit, de l'architecture, des devis de travaux, une connaissance des prix du quartier, et de quoi avancer les frais pendant des mois. Mal préparée, une division peut être refusée par la mairie ou coûter des frais sans résultat.</p>
<p>PLU Value réunit ces métiers. L'étude préalable est gratuite ; si rien n'est réaliste, nous vous le disons, avec la raison. Dans les projets que nous retenons, nous engageons nos propres moyens dans les études et les démarches : nous avons donc le même intérêt que vous à bien faire. La vente est faite par une agence immobilière, les actes par votre notaire. Voir <a href="/valoriser-maison-familiale">valoriser une maison familiale</a> et <a href="/nos-engagements">nos engagements</a>, ou <a href="/deposer-un-bien">présentez-nous votre bien</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Quelle différence entre viager et vente à terme ?</summary><p>En viager, la rente est versée jusqu'au décès du vendeur : sa durée est inconnue. En vente à terme, les mensualités sont versées pendant une durée fixée dans l'acte, qui ne dépend pas de l'âge du vendeur ; s'il décède avant, l'acheteur continue de payer aux héritiers.</p></details>
<details><summary>Mes enfants hériteront-ils de la maison vendue en viager ?</summary><p>Non. Selon les notaires, les héritiers du vendeur n'héritent pas du bien, puisqu'il ne fait plus partie de son patrimoine. Au décès, l'acheteur entre en possession du logement.</p></details>
<details><summary>Que se passe-t-il si l'acheteur ne paie plus la rente ?</summary><p>L'acte peut contenir une clause résolutoire, qui autorise le vendeur à reprendre son bien si plusieurs rentes ne sont plus versées. Le notaire inscrit aussi une hypothèque légale du vendeur. Faites-vous expliquer ces clauses avant de signer.</p></details>
<details><summary>Peut-on vendre une partie de son terrain au lieu de vendre en viager ?</summary><p>Parfois. Cela dépend du plan local d'urbanisme de la commune, de la forme du terrain et de son accès. Une étude préalable permet de le savoir avant de choisir ; aucun résultat n'est acquis d'avance.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Ministère de la Justice, « Achat ou vente en viager : quelles sont les règles ? » (mis à jour le 18 août 2025) : https://www.justice.fr/fiche/achat-vente-viager-regles (consulté le 10/12/2026).</li>
  <li>Notaires de France, « Vente et achat en viager » (mis à jour le 13 mars 2026) : https://www.notaires.fr/fr/immobilier-fiscalit%C3%A9/achat-et-vente-cas-particuliers/vente-et-achat-en-viager (consulté le 10/12/2026).</li>
  <li>Service-public.gouv.fr, « En quoi consiste l'usufruit ? », fiche F934, vérifiée le 3 juillet 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F934 (consulté le 10/12/2026).</li>
  <li>119e Congrès des notaires de France, rapport, « La vente de la nue-propriété du logement » (mis à jour le 31 janvier 2023) : https://www.rapport-congresdesnotaires.fr/2023-rapport-du-119e-congres/la-vente-de-la-nue-propriete-du-logement (consulté le 10/12/2026).</li>
  <li>Chambre des notaires de Seine-et-Marne, « Le paiement du prix » (publié le 22 octobre 2018) : https://chambre-seineetmarne.notaires.fr/fr/print/pdf/node/641 (consulté le 10/12/2026). Source ancienne, aucune fiche officielle nationale trouvée sur la vente à terme.</li>
  <li>Service-public.gouv.fr, « Prêt viager hypothécaire », fiche F36518, vérifiée le 1er juillet 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F36518 (consulté le 10/12/2026).</li>
  <li>Service-public.gouv.fr, « Certificat d'urbanisme (CU) », fiche F1633, vérifiée le 2 juillet 2025 : https://www.service-public.gouv.fr/particuliers/vosdroits/F1633 (consulté le 10/12/2026).</li>
  <li>Service-public.gouv.fr, « Déclaration préalable (DP) », fiche F17578, vérifiée le 22 octobre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F17578 (consulté le 10/12/2026).</li>
  <li>Impots.gouv.fr, « J'ai cédé ma résidence principale et le terrain attenant, la plus-value est-elle exonérée ? » (modifié le 6 juillet 2026) : https://www.impots.gouv.fr/particulier/questions/jai-cede-ma-residence-principale-et-le-terrain-attenant-la-plus-value-est-elle (consulté le 10/12/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique, fiscal ni de placement. Limites de lecture : la fiche service-public sur le viager et les pages du ministère de l'Économie n'ont pas pu être relues le 10/12/2026 ; la répartition des charges en viager occupé vient de la fiche du ministère de la Justice. Consultez votre notaire avant toute décision.</p>
"""))

ARTICLES.append(dict(
    slug="droits-de-succession-vendre-la-maison-pour-payer", date="2026-12-14", cat="Succession · Droits de succession", read="8 min",
    title="Droits de succession : faut-il vendre la maison pour les payer ?",
    seo="Droits de succession : vendre la maison pour les payer ?",
    desc="Droits de succession à payer et une maison qui ne se vend pas vite : délais, paiement fractionné ou différé, vente totale ou d'une partie du terrain.",
    body="""
<p class="answer">Les droits de succession se paient en principe au dépôt de la déclaration, mais la loi prévoit des délais dans certains cas : paiement fractionné ou différé, avec intérêts et sûretés. Vendre toute la maison n'est donc pas la seule façon de payer les droits. Quand la maison est le principal bien de la succession, une autre question mérite d'être posée avant : le terrain permet-il d'en vendre seulement une partie ?</p>

<h2>La maison est le seul gros bien de la succession : par où commencer ?</h2>
<p>La situation est fréquente. Un parent est décédé. Il laisse une maison, quelques économies, parfois peu de liquidités. Les enfants héritent, apprennent qu'il y aura peut-être des droits à payer, et se demandent s'il faudra tout vendre, vite, pour payer l'État. Pendant ce temps, la maison reste vide, les charges tombent, et chacun a son avis sur le prix.</p>
<p>Respirez : la première étape est de savoir <strong>si</strong> des droits sont dus, et combien, pour votre situation. Cela se fait avec le notaire. Nous ne chiffrons jamais un cas particulier ici ; voici seulement les règles générales que publient les administrations.</p>

<h2>Quelles sont les règles générales des droits de succession entre parents et enfants ?</h2>
<p>En ligne directe, pour un enfant, l'abattement est de 100 000 €. Il s'applique au décès de chacun des deux parents et pour chaque enfant, et l'administration tient compte de certaines donations déjà reçues [1]. Le barème est progressif et ne s'applique qu'à la part taxable après abattement : 5 % jusqu'à 8 072 €, 10 % jusqu'à 12 109 €, 15 % jusqu'à 15 932 €, 20 % jusqu'à 552 324 €, puis 30 %, 40 % et 45 % au-delà de seuils plus élevés [1].</p>
<p>Ces chiffres sont ceux de la fiche officielle. Ils ne disent pas ce que <em>vous</em> devrez : cela dépend de la valeur de la maison, du nombre d'héritiers, des donations passées, de ce que prévoit le testament. C'est le notaire qui établit le calcul.</p>

<h2>Quand faut-il déposer la déclaration, et payer ?</h2>
<p>La déclaration de succession se dépose dans les 6 mois du décès si la personne est décédée en France, 12 mois dans les autres cas. Elle n'est pas obligatoire si l'actif brut est inférieur à 50 000 € pour les héritiers en ligne directe et le conjoint survivant, à condition qu'ils n'aient pas reçu auparavant de donation non enregistrée ou non déclarée [2]. Les droits, eux, se paient au moment du dépôt [3][4].</p>
<p>Nous n'avons pas pu lire, sur les pages officielles ouvertes, le détail des intérêts ou pénalités en cas de retard de dépôt : demandez-le à votre notaire.</p>

<h2>Peut-on payer plus tard sans vendre la maison ?</h2>
<p>Oui, dans des conditions précises. Voici ce que disent l'administration fiscale et le ministère de la Justice :</p>
<ul>
<li><strong>Paiement fractionné</strong> : des versements égaux sur une période maximale d'un an après la date limite de dépôt de la déclaration ; trois ans si l'actif comprend au moins 50 % de biens non liquides, parmi lesquels les immeubles [3]. Le ministère de la Justice indique, dans le cas général, trois versements au plus sur un an, et sept au plus sur trois ans [4].</li>
<li><strong>Paiement différé</strong> : réservé à certains cas, par exemple des biens en nue-propriété ou un droit viager d'habitation du conjoint survivant [3][4].</li>
<li><strong>Intérêts</strong> : ils sont dus. L'administration indique 2 % pour les demandes faites depuis le 1er janvier 2026 [3]. La demande se fait au dépôt de la déclaration [3].</li>
<li><strong>Sûretés</strong> : si l'accord est obtenu, il faut les présenter dans un délai de 4 mois ; il peut s'agir d'une hypothèque [4].</li>
<li><strong>Solidarité</strong> : les héritiers sont solidaires du paiement des droits, et l'accord exprès de tous les héritiers est requis pour un paiement fractionné ou différé [4].</li>
<li><strong>Retard</strong> : en cas de paiement fractionné, tout retard fait perdre le bénéfice de l'échelonnement [4].</li>
</ul>
<p>Autrement dit : un délai existe, mais il ne dure pas des années, il a un coût, et il demande que les héritiers soient d'accord entre eux. Si les frères et sœurs ne le sont pas, voir <a href="/blog/maison-en-indivision-qui-ne-se-vend-pas.html">la maison en indivision qui ne se vend pas</a>.</p>

<h2>Quelles sont les options quand la maison est le seul bien ?</h2>
<div class="table"><table>
  <thead><tr><th>Option</th><th>Ce qu'elle permet</th><th>Ce qu'il faut regarder</th></tr></thead>
  <tbody>
    <tr><td>Payer avec les liquidités de la succession</td><td>Garder la maison</td><td>S'il y en a assez, ce que seul le notaire peut dire</td></tr>
    <tr><td>Paiement fractionné ou différé [3][4]</td><td>Gagner du temps</td><td>Intérêts, sûretés, accord de tous, durée limitée</td></tr>
    <tr><td>Vendre toute la maison</td><td>Récupérer le prix en une fois</td><td>Le délai de vente est incertain ; chaque héritier doit être d'accord</td></tr>
    <tr><td>Vendre une partie du terrain</td><td>Dégager de quoi payer, et garder la maison</td><td>Possible seulement si le plan local d'urbanisme le permet ; des mois de démarches</td></tr>
    <tr><td>Ne rien faire</td><td>Rien</td><td>Les délais courent, la maison reste vide, les charges continuent</td></tr>
  </tbody>
</table></div>
<p>Aucune ligne n'est « la bonne » dans l'absolu. La dernière ligne de choix, elle, est rarement évoquée par les sites qui parlent des droits de succession.</p>

<h2>Et si l'on ne vendait qu'une partie du terrain ?</h2>
<p>Beaucoup de maisons sont posées sur un terrain plus grand que nécessaire. Selon le plan local d'urbanisme, il est parfois possible d'en détacher une partie, qui se vend comme terrain à bâtir. La vente est alors faite par une agence immobilière ; les actes passent chez le notaire.</p>
<p>Cette piste ne règle pas tout, et nous n'affirmons jamais qu'un terrain est divisible sans l'avoir étudié. Elle a surtout un défaut de calendrier : les démarches prennent du temps. La mairie dispose de 2 mois pour traiter une demande de certificat d'urbanisme opérationnel, valable ensuite 18 mois [5]. L'instruction d'une déclaration préalable est d'un mois, et de deux mois en général en secteur protégé ; le délai ne démarre qu'avec un dossier complet [6]. Si les droits sont à payer dans les 6 mois, il faut donc se demander tôt si cette piste est réaliste, et la combiner si besoin avec un paiement fractionné.</p>
<p>La fiscalité d'une vente de terrain détaché d'un bien hérité dépend de votre situation : nous ne la chiffrons pas, c'est l'affaire du notaire.</p>
<p>Pour aller plus loin : <a href="/blog/vendre-la-maison-de-ses-parents-apres-un-deces.html">vendre la maison de ses parents après un décès</a> et <a href="/blog/sortir-de-l-indivision-sans-vendre.html">sortir de l'indivision sans vendre</a>.</p>

<h2>Pourquoi ne pas le faire seul ?</h2>
<p>Le calcul des droits et le choix du paiement, c'est le notaire. Mais savoir si le terrain peut se diviser, et si cela vaut la peine, demande d'autres métiers : urbanisme, droit, architecture, devis de travaux et de raccordement, connaissance du marché local, et de quoi avancer les frais pendant des mois. À plusieurs héritiers, chaque étape doit être décidée ensemble.</p>
<p>Mal préparée, une division peut être refusée par la mairie ou coûter des frais sans résultat, avec une échéance de paiement qui, elle, continue de courir. PLU Value réunit ces métiers. L'étude préalable est gratuite, et si rien n'est réaliste nous vous le disons, avec la raison. Pour les projets que nous retenons, nous engageons nos propres moyens dans les études et les démarches : nous avons donc le même intérêt que vous à bien faire. Voir <a href="/succession-maison-familiale">succession et maison familiale</a>, <a href="/division-terrain">la division de terrain</a> et <a href="/nos-engagements">nos engagements</a>, ou <a href="/deposer-un-bien">présentez-nous le bien</a>.</p>

<h2>Questions fréquentes</h2>
<details><summary>Faut-il vendre la maison pour payer les droits de succession ?</summary><p>Pas forcément. Les droits se paient en principe au dépôt de la déclaration, mais un paiement fractionné ou différé peut être accordé dans certains cas, avec intérêts et sûretés. Le notaire dit ce qui s'applique à votre succession.</p></details>
<details><summary>Quel est l'abattement pour un enfant ?</summary><p>100 000 € par enfant et par parent, d'après la fiche de service-public.gouv.fr vérifiée le 19 août 2026, en tenant compte de certaines donations déjà reçues.</p></details>
<details><summary>Dans quel délai faut-il déposer la déclaration de succession ?</summary><p>6 mois à compter du décès si la personne est décédée en France, 12 mois dans les autres cas. Elle n'est pas obligatoire sous 50 000 € d'actif brut pour les héritiers en ligne directe et le conjoint survivant, sous conditions.</p></details>
<details><summary>Tous les héritiers doivent-ils être d'accord pour étaler le paiement ?</summary><p>Oui : d'après le ministère de la Justice, l'accord exprès de tous les héritiers est requis pour un paiement différé ou fractionné, et les héritiers sont solidaires du paiement des droits.</p></details>
<details><summary>Peut-on vendre seulement une partie du terrain pour payer les droits ?</summary><p>Parfois, selon le plan local d'urbanisme, la forme du terrain et l'accord des héritiers. Les démarches prennent des mois : une étude préalable permet de savoir avant de décider.</p></details>

<h2>Sources</h2>
<ol class="sources">
  <li>Service-public.gouv.fr, « Quels sont les droits à payer sur une succession selon le lien avec le défunt ? », fiche F35794, vérifiée le 19 août 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F35794 (consulté le 14/12/2026).</li>
  <li>Impots.gouv.fr, « Dois-je faire une déclaration de succession en cas de décès d'un proche ? » (mis à jour le 30 mars 2026) : https://www.impots.gouv.fr/particulier/questions/dois-je-faire-une-declaration-de-succession-en-cas-de-deces-dun-proche (consulté le 14/12/2026).</li>
  <li>Impots.gouv.fr, « Comment puis-je payer les droits de succession ? » (mis à jour le 22 juillet 2026) : https://www.impots.gouv.fr/particulier/questions/comment-puis-je-payer-les-droits-de-succession (consulté le 14/12/2026).</li>
  <li>Ministère de la Justice, « Paiement des droits de succession » (mis à jour le 24 juillet 2025) : https://www.justice.fr/fiche/paiement-droits-succession (consulté le 14/12/2026).</li>
  <li>Service-public.gouv.fr, « Certificat d'urbanisme (CU) », fiche F1633, vérifiée le 2 juillet 2025 : https://www.service-public.gouv.fr/particuliers/vosdroits/F1633 (consulté le 14/12/2026).</li>
  <li>Service-public.gouv.fr, « Déclaration préalable (DP) », fiche F17578, vérifiée le 22 octobre 2026 : https://www.service-public.gouv.fr/particuliers/vosdroits/F17578 (consulté le 14/12/2026).</li>
</ol>
<p class="meta">Cette page est une information générale, pas un conseil juridique, fiscal ni de placement. Limites de lecture : la page impots.gouv.fr « comment calculer les droits de succession », le détail des intérêts de retard de dépôt et la version consolidée du Code général des impôts n'ont pas été lus ; les deux pages sur le paiement fractionné (impots.gouv.fr et justice.fr) décrivent les versements de façon un peu différente, nous citons les deux. Les droits, abattements et paiements dépendent de chaque situation : voyez votre notaire.</p>
"""))


SEO = {'densification-douce-pavillonnaire-commune': 'Densification douce du pavillonnaire : le rôle de la commune', 'vendre-une-partie-de-son-terrain-maison-trop-grande': 'Vendre une partie de son terrain : maison trop grande ?', 'diviser-son-terrain-champigny-sur-marne': 'Diviser son terrain à Champigny-sur-Marne : le PLU'}
# Titres de page des pages communes : « PLU de <commune> » en tête, c'est ce que les propriétaires tapent (3 décembre 2026).
SEO.update({'diviser-son-terrain-champigny-sur-marne': 'PLU de Champigny-sur-Marne : peut-on diviser son terrain ?',
            'diviser-son-terrain-saint-maur-des-fosses': 'PLU de Saint-Maur-des-Fossés : peut-on diviser son terrain ?',
            'diviser-son-terrain-villiers-sur-marne': 'PLU de Villiers-sur-Marne : peut-on diviser son terrain ?'})
for a in ARTICLES:
    if a['slug'] in SEO: a['seo'] = SEO[a['slug']]
ARTICLES.sort(key=lambda a: a['date'], reverse=True)

# Vidéo associée à un article (numéro d'épisode dans base.VIDEOS), placée après le premier paragraphe.
ARTICLE_VIDEO = {'vendre-une-partie-de-son-terrain-maison-trop-grande': 12, 'agent-immobilier-mandat-qui-stagne': 4,
                 'maison-qui-ne-se-vend-pas': 8, 'maison-en-indivision-qui-ne-se-vend-pas': 9, 'vendre-sa-maison-residence-senior-ehpad': 3, 'contrat-de-valorisation-immobiliere': 5}

ORG_LD = {"@type": "Organization", "name": "PLU Value", "url": "https://plu-value.fr/"}


def article_page(a):
    """Renvoie (slug, title, desc, body, ld) pour base.page()."""
    path = f"blog/{a['slug']}"  # adresse sans .html : c'est celle que Netlify sert et vers laquelle il réécrit les liens internes
    url = "https://plu-value.fr/" + path
    others = [o for o in ARTICLES if o is not a][:3]
    cards = "".join(f'<a class="card" href="/blog/{o["slug"]}.html"><span class="k">{o["cat"]}</span><h3>{o["title"]}</h3><em>Lire l\'article →</em></a>' for o in others)
    art_body, vld = a['body'], None
    if a['slug'] in ARTICLE_VIDEO:
        from base import video_inline
        vh, vld = video_inline(ARTICLE_VIDEO[a['slug']])
        assert '</p>' in art_body, a['slug']
        art_body = art_body.replace('</p>', '</p>\n' + vh, 1)
    body = f"""  <nav class="crumbs" aria-label="Fil d'Ariane"><a href="/">Accueil</a> › <a href="/blog/">Conseils</a> › {a['cat'].split(' · ')[-1]}</nav>
  <article class="post">
    <span class="eyebrow">{a['cat']}</span>
    <h1>{a['title']}</h1>
    <p class="meta">Publié le {fdate(a['date'])} · {a['read']} de lecture · PLU Value</p>
{art_body}
    {CTA}
  </article>
  <section aria-labelledby="h-lire"><h2 id="h-lire">À lire aussi</h2><div class="postlist">{cards}</div></section>"""
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": a['title'], "description": a['desc'], "datePublished": a['date'],
           "dateModified": a['date'], "inLanguage": "fr-FR", "author": ORG_LD, "publisher": ORG_LD, "mainEntityOfPage": url},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://plu-value.fr/"},
              {"@type": "ListItem", "position": 2, "name": "Conseils", "item": "https://plu-value.fr/blog/"},
              {"@type": "ListItem", "position": 3, "name": a['title'], "item": url}]}]
    if vld: ld.append(vld)
    faq = re.findall(r'<details[^>]*><summary>(.*?)</summary>\s*<p>(.*?)</p></details>', a['body'], re.S)
    if faq:
        strip = lambda t: H.unescape(re.sub(r'<[^>]+>', '', t)).strip()
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(r)}} for q, r in faq]})
    t = a.get('seo') or (a['title'] if len(a['title']) > 48 else a['title'] + " | PLU Value")
    return path, t, a['desc'], body, ld


def blog_index():
    cards = "".join(f'<a class="card" href="/blog/{a["slug"]}.html"><span class="k">{a["cat"]}</span><h2>{a["title"]}</h2><p>{a["desc"]}</p>'
                    f'<span class="hint">{fdate(a["date"])} · {a["read"]} de lecture</span></a>' for a in ARTICLES)
    body = f"""  <section aria-labelledby="h1">
    <span class="eyebrow">Conseils</span>
    <h1 id="h1">Division, PLU et maisons difficiles à vendre</h1>
    <p class="lead">Ce que le PLU permet vraiment, comment débloquer une vente, comment fonctionne un partenariat de valorisation. Des guides sourcés, pour les propriétaires, les agents immobiliers et les communes.</p>
    <div class="postlist">{cards}</div>
  </section>
  <section class="dark" aria-labelledby="h-b"><h2 id="h-b">Une question sur votre bien ?</h2><p>Présentez-le nous : l'étude préalable est gratuite.</p><div class="cta"><a class="btn gold" href="/diagnostic">Faire étudier mon bien</a></div></section>"""
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Conseils PLU Value", "url": "https://plu-value.fr/blog/",
          "blogPost": [{"@type": "BlogPosting", "headline": a['title'], "url": f"https://plu-value.fr/blog/{a['slug']}", "datePublished": a['date']} for a in ARTICLES]}
    return ("blog/", "Conseils : division de terrain, PLU, vente bloquée | PLU Value",
            "Guides pratiques et sourcés sur la division de terrain, la division de maison, le PLU et les biens qui ne trouvent pas preneur.", body, ld)


# ---------------------------------------------------------------- pages légales
MAJ = "12 novembre 2026"
ML = f"""  <article class="post">
    <span class="eyebrow">Informations légales</span>
    <h1>Mentions légales</h1>
    <p class="meta">Dernière mise à jour : {MAJ}</p>
    <h2>Éditeur du site</h2>
    <p>Le site plu-value.fr est édité par <strong>LATULIPE</strong>, société par actions simplifiée au capital de 1 000 €, dont le siège est situé 81 impasse de la Tulipe, 30900 Nîmes, immatriculée au RCS de Nîmes sous le numéro 921 470 951. PLU Value est une marque exploitée par LATULIPE SAS.</p>
    <p>Contact : <a href="mailto:contact@plu-value.fr">contact@plu-value.fr</a> · 07 56 98 67 00</p>
    <h2>Directeur de la publication</h2>
    <p>Rattarin Dowling, président de LATULIPE SAS.</p>
    <h2>Hébergement</h2>
    <p>Netlify, Inc., 101 2nd Street, San Francisco, CA 94105, États-Unis, <a href="https://www.netlify.com" rel="noopener">www.netlify.com</a>.</p>
    <h2>Activité</h2>
    <p>PLU Value étudie le potentiel d'urbanisme de biens immobiliers et propose des partenariats de valorisation. Les analyses publiées ou transmises sont indicatives : elles ne constituent ni une offre d'achat, ni un engagement, ni un conseil juridique, fiscal ou financier. Toute opération fait l'objet d'un accord écrit distinct, assorti de conditions suspensives.</p>
    <p>PLU Value n'exerce pas l'activité d'agent immobilier : elle ne vend pas de biens, ne publie pas d'annonces et ne perçoit pas d'honoraires de transaction. Les biens confiés par des professionnels le sont dans le respect de leurs mandats et de la <a href="/diagnostic">charte de confidentialité et de non-contournement</a>.</p>
    <h2>Propriété intellectuelle</h2>
    <p>L'ensemble des contenus du site (textes, visuels, schémas, logo, charte) est la propriété de l'éditeur, sauf mention contraire. Toute reproduction ou réutilisation sans autorisation écrite est interdite.</p>
    <h2>Responsabilité</h2>
    <p>L'éditeur s'efforce de fournir des informations exactes et à jour, notamment sur les règles d'urbanisme, mais ne peut garantir leur exhaustivité : les règles applicables dépendent du PLU en vigueur dans chaque commune et de la situation précise de chaque parcelle. Les schémas du site sont des schémas de principe.</p>
    <h2>Données personnelles</h2>
    <p>Voir notre <a href="/confidentialite.html">politique de confidentialité</a>.</p>
    <h2>Droit applicable</h2>
    <p>Le présent site est soumis au droit français.</p>
  </article>"""

PC = f"""  <article class="post">
    <span class="eyebrow">Données personnelles</span>
    <h1>Politique de confidentialité</h1>
    <p class="meta">Dernière mise à jour : {MAJ}</p>
    <p>Cette politique explique quelles données nous collectons via plu-value.fr et nos échanges par e-mail et WhatsApp, pourquoi, et quels sont vos droits au titre du Règlement général sur la protection des données (RGPD) et de la loi Informatique et Libertés.</p>
    <h2>Responsable du traitement</h2>
    <p>LATULIPE SAS, exploitant la marque PLU Value, 81 impasse de la Tulipe, 30900 Nîmes, RCS Nîmes 921 470 951. Contact : <a href="mailto:contact@plu-value.fr">contact@plu-value.fr</a>.</p>
    <h2>Données collectées</h2>
    <ul>
      <li><strong>Formulaires du site</strong> (dépôt d'un bien, demande d'étude, transmission par un notaire, critères d'investisseur ou de promoteur) : nom, société ou agence, téléphone, e-mail, numéro de carte professionnelle pour les agents ; informations sur le bien (adresse, surfaces, prix, historique de commercialisation) ; documents transmis (photos, diagnostics, plans).</li>
      <li><strong>Échanges</strong> : contenu de vos e-mails et de vos messages WhatsApp.</li>
      <li><strong>Prospection professionnelle</strong> : nom, structure et coordonnées professionnelles publiquement accessibles des professionnels de l'immobilier et des études notariales que nous contactons.</li>
    </ul>
    <p>Nous ne demandons aucune donnée sensible. Ne transmettez pas de données personnelles de vos clients au-delà de ce qui est nécessaire à l'étude du bien.</p>
    <h2>Finalités et bases légales</h2>
    <ul>
      <li>Étudier le bien présenté et vous répondre : mesures précontractuelles prises à votre demande.</li>
      <li>Assurer le suivi d'un partenariat ou d'une opération et respecter la charte de non-contournement : exécution du contrat.</li>
      <li>Contacter des professionnels pour leur présenter notre activité : intérêt légitime, avec possibilité de s'opposer à tout moment (réponse « STOP »).</li>
    </ul>
    <h2>Destinataires</h2>
    <p>Les données sont accessibles uniquement à l'équipe PLU Value et à nos prestataires techniques, dans la limite de leurs missions : Netlify (hébergement du site et réception des formulaires), Titan (messagerie), Make (automatisation des échanges), Google (tableurs de suivi), WhatsApp (messagerie instantanée), ainsi que des outils d'analyse assistée par intelligence artificielle utilisés pour préparer nos études. Certains prestataires sont situés hors de l'Union européenne, notamment aux États-Unis ; les transferts sont encadrés par les garanties prévues par le RGPD.</p>
    <p>Nous ne vendons ni ne louons vos données. Nous ne contactons jamais un vendeur confié par un agent sans l'accord de celui-ci.</p>
    <h2>Durées de conservation</h2>
    <ul>
      <li>Dossiers de biens et échanges associés : 3 ans après le dernier contact, ou la durée de l'opération augmentée des délais de prescription légaux si une opération est réalisée.</li>
      <li>Données de prospection : 3 ans après le dernier contact, ou jusqu'à votre opposition.</li>
    </ul>
    <h2>Cookies et mesure d'audience</h2>
    <p>Le site ne dépose ni cookies publicitaires ni cookies de mesure d'audience. Les polices de caractères sont chargées depuis Google Fonts, ce qui transmet techniquement votre adresse IP à Google.</p>
    <h2>Vos droits</h2>
    <p>Vous disposez d'un droit d'accès, de rectification, d'effacement, de limitation, d'opposition et de portabilité de vos données. Pour les exercer, écrivez à <a href="mailto:contact@plu-value.fr">contact@plu-value.fr</a>. Vous pouvez aussi introduire une réclamation auprès de la CNIL (<a href="https://www.cnil.fr" rel="noopener">www.cnil.fr</a>).</p>
  </article>"""

LEGAL = [("mentions-legales.html", "Mentions légales | PLU Value", "Mentions légales du site plu-value.fr : éditeur, hébergeur, activité, propriété intellectuelle.", ML),
         ("confidentialite.html", "Politique de confidentialité | PLU Value", "Données collectées par PLU Value, finalités, destinataires, durées de conservation et droits RGPD.", PC)]

# ---------------------------------------------------------------- promoteurs
PROMO_FORM = """<form name="criteres-promoteur" method="POST" data-netlify="true" netlify-honeypot="site-web" data-simple data-ok="ok-promo" novalidate>
      <input type="hidden" name="form-name" value="criteres-promoteur">
      <p class="hp"><label>Ne pas remplir <input name="site-web" tabindex="-1" autocomplete="off"></label></p>
      <div class="row two"><div class="f"><label for="p-nom">Nom *</label><input id="p-nom" name="nom" required autocomplete="name"></div><div class="f"><label for="p-soc">Société *</label><input id="p-soc" name="societe" required autocomplete="organization"></div></div>
      <div class="row two"><div class="f"><label for="p-email">E-mail *</label><input id="p-email" name="email" type="email" required autocomplete="email"></div><div class="f"><label for="p-tel">Téléphone</label><input id="p-tel" name="telephone" type="tel" autocomplete="tel"></div></div>
      <div class="f"><label for="p-zone">Communes ou secteurs recherchés *</label><input id="p-zone" name="zones" required></div>
      <div class="f"><span id="p-type-l" style="font-weight:600">Types d'opération</span>
        <div class="chips" role="group" aria-labelledby="p-type-l">
          <label><input type="checkbox" name="type-operation" value="maisons individuelles">Maisons individuelles</label>
          <label><input type="checkbox" name="type-operation" value="petit collectif">Petit collectif</label>
          <label><input type="checkbox" name="type-operation" value="lots à bâtir">Lots à bâtir</label>
          <label><input type="checkbox" name="type-operation" value="résidence gérée">Résidence gérée</label>
        </div></div>
      <div class="row two"><div class="f"><label for="p-min">Surface de plancher minimale (m²)</label><input id="p-min" name="sdp-min" type="number" min="0"></div><div class="f"><label for="p-max">Surface de plancher maximale (m²)</label><input id="p-max" name="sdp-max" type="number" min="0"></div></div>
      <div class="f"><label for="p-msg">Précisions</label><textarea id="p-msg" name="message"></textarea></div>
      <label class="check"><input type="checkbox" name="accord" value="oui" required><span>J'accepte d'être recontacté par PLU Value au sujet de fonciers. *</span></label>
      <p class="err" role="alert" hidden></p><div><button class="btn primary" type="submit">Envoyer mes critères</button></div>
    </form>
    <div class="okbox" id="ok-promo" hidden tabindex="-1" role="status"><b>Critères bien reçus.</b><p>Nous vous présenterons les fonciers qui correspondent.</p></div>"""

PROMO = ("promoteurs", "Promoteurs et constructeurs : fonciers étudiés | PLU Value",
         "Promoteurs et constructeurs : PLU Value vous présente des fonciers dont l'urbanisme a été étudié, avec des vendeurs informés. Indiquez vos critères.",
         f"""  <section aria-labelledby="h1">
    <span class="eyebrow">Promoteurs · Constructeurs</span>
    <h1 id="h1">Des fonciers étudiés avant de vous être présentés.</h1>
    <p class="lead">Nous repérons des terrains et des propriétés sous-exploités, nous vérifions ce que le PLU permet, et nous vous présentons ceux qui correspondent à vos critères.</p>
    <div class="cta"><a class="btn primary" href="#criteres">Indiquer mes critères</a><a class="btn ghost" href="/notre-methode">Notre méthode</a></div>
    <figure class="shot"><img src="/media/site-promoteurs.webp" alt="Plan de masse d'un terrain avec plusieurs lots à bâtir" width="1536" height="864"></figure>
  </section>
  <section aria-labelledby="h-a">
    <h2 id="h-a">Ce que contient un dossier</h2>
    <div class="grid3">
      <div class="card"><span class="k">Le foncier</span><ul><li>Adresse, parcelles, surfaces</li><li>Zone du PLU, règles d'implantation et de hauteur</li><li>Servitudes et risques connus</li></ul></div>
      <div class="card"><span class="k">Le cadre</span><ul><li>Analyse d'urbanisme revue par Me Pierre-Henry Blanc, avocat en urbanisme</li><li>Un vendeur informé, qui a accepté l'étude</li></ul></div>
      <div class="card"><span class="k">Le montage</span><ul><li>Promesse sous conditions suspensives, dont l'obtention des autorisations</li><li>Conditions convenues par écrit, dossier par dossier</li></ul></div>
    </div>
    <p class="note">Nous ne présentons un foncier qu'après l'avoir étudié. Chaque projet reste soumis au PLU en vigueur et aux autorisations obtenues.</p>
  </section>
  <section id="criteres" aria-labelledby="h-f"><h2 id="h-f">Indiquer vos critères</h2>{PROMO_FORM}</section>""")
