# LISEZ-MOI : Site évenementiel, recensement des activités de Saint-Étienne (42000 / 42100)

Date de collecte initiale : **mardi 1er décembre 2026**. Mises à jour : **mercredi 2 décembre 2026** (philosophie, couture, couple / sexualité) et **jeudi 3 décembre 2026** (jardinage, cinéma, Sainte-Barbe, Dystopia, loisirs indoor / fablab, puis balayage Google Maps / agendas officiels : gaming, concerts, comedy clubs, sport, ateliers, bien-être, brocantes). Langue : français. **Aucune image.**
Total : **1260 fiches** dans `00_INDEX_MAITRE.csv`, plus **4384 associations actives** dans `10_Annuaire_Officiel_RNA_Saint_Etienne.csv`.

## 1. Arborescence

```
Site évenementiel/
├── LISEZ-MOI.md / LISEZ-MOI.txt              ← ce fichier (contenu identique)
├── 00_INDEX_MAITRE.csv                         ← TOUTES les fiches (1 ligne = 1 activité / lieu / événement / offre)
├── 01_Ville_Saint_Etienne_et_Agenda.md         ← agenda officiel Ville + équipements municipaux + Noël + démocratie locale
├── 02_Bars_Restaurants_Soirees.md              ← bars, restos, soirées, jeux, karaoké, blind test, langues
├── 03_Clubs_Dessin_Peinture_Sculpture_Arts.md  ← dessin, peinture, sculpture, céramique, modèle vivant, ateliers
├── 04_Maisons_de_Quartier_MJC_Centres_Sociaux.md ← centres sociaux, MJC, amicales laïques, FJEP
├── 05_Petits_Coins_Culturels_Tiers_Lieux.md    ← galeries, librairies, cafés culturels, petites salles, tiers-lieux
├── 06_Associations_et_Clubs_Loisirs.md         ← clubs sportifs (guide OMSS), assos de loisirs, bénévolat, sorties
├── 07_Petits_Sites_Evenementiels.md            ← agrégateurs peu connus + événements qu'ils relaient
├── 08_Partis_Politiques_Reunions_Locales.md    ← fédérations de partis, réunions publiques, conseil municipal
├── 09_Tarifs_Reduits_Offres_Speciales.md       ← offres Ville / âge / demandeurs d'emploi / gratuit + synthèse transversale
└── 10_Annuaire_Officiel_RNA_Saint_Etienne.csv  ← annuaire brut des associations actives (API officielle)
```

## 2. Logique de tri

1. **Catégorie** (9 familles, préfixe d'ID) :

| Catégorie | Fiches |
|---|---|
| 01 Ville & agenda officiel | 427 |
| 02 Bars / Restaurants / Soirées | 28 |
| 03 Dessin / Peinture / Sculpture / Arts | 123 |
| 04 Maisons de quartier / MJC / Centres sociaux / Amicales | 58 |
| 05 Petits coins culturels / Tiers-lieux | 60 |
| 06 Associations & clubs de loisirs / sport | 408 |
| 07 Petits sites événementiels | 112 |
| 08 Partis politiques & réunions | 27 |
| 09 Tarifs réduits & offres spéciales | 17 |

   Préfixes d'ID : VIL = Ville, BAR = bars/restos, ART = arts plastiques, QRT = quartier, CUL = culture/tiers-lieux, ASS = associations/clubs, EVT = sites événementiels, POL = politique, TAR = tarifs/offres. Exemple : `ART-0042`.
2. **Sous-catégorie** : type précis, par exemple « Agenda officiel – Musique classique », « Club sportif OMSS – Natation », « Rue Raisin – atelier adultes » ou « Association déclarée (SIRENE/RNA) – Politique ».
3. **Ordre alphabétique** à l'intérieur de chaque sous-catégorie. Chaque fichier .md a un sommaire, puis un tableau par sous-catégorie.
4. **Doublons volontaires** : un même lieu peut apparaître dans plusieurs catégories quand il joue plusieurs rôles. Par exemple, l'Amicale Chapelon est à la fois un lieu d'art (Rues des Artistes), une amicale de quartier et une association RNA. Le Méliès apparaît comme cinéma et dans les tarifs.
5. **Retrouver une source** : colonne `Source_URL` (lien direct) et colonne `Plateforme_Source` (site, API ou fichier d'origine). Pour filtrer, ouvrez le CSV dans Excel ou LibreOffice (séparateur `;`, UTF-8), puis Données > Filtrer.

## 3. Dictionnaire des étiquettes (colonne Tags)

- Type : `#bar` `#pub` `#concert` `#theatre` `#cinema` `#musee` `#expo` `#galerie` `#street-art` `#atelier` `#dessin` `#peinture` `#ceramique` `#sculpture` `#modele-vivant` `#aquarelle` `#danse` `#yoga` `#sport` `#club` `#omss` `#rando` `#escalade` `#jeux` `#jeux-de-societe` `#karaoke` `#blindtest` `#langues` `#benevolat` `#numerique` `#jardinage` `#jardin-partage` `#jardin-familial` `#compostage` `#permaculture` `#horticulture` `#sainte-barbe` `#cinema` `#cine-club` `#festival-cinema` `#plein-air` `#cinema-ambulant` `#festival` `#techno` `#hardcore` `#fablab` `#repair-cafe` `#escape-game` `#laser-game` `#bowling` `#karting` `#trampoline` `#gaming` `#manga` `#vr` `#esport` `#speakeasy` `#bar-cache` `#pop-culture` `#cosplay` `#arcade` `#lancer-de-haches` `#karaoke-box` `#quiz` `#quiz-room` `#padel` `#pilates` `#crossfit` `#hyrox` `#run-club` `#cafe-ceramique` `#cuisine` `#patisserie` `#oenologie` `#spa` `#hammam` `#sauna` `#balneo` `#bain-froid` `#spa-poissons` `#bien-etre` `#vide-grenier` `#brocante` `#marche-createurs` `#pop-up` `#standup` `#comedy-club` `#humour` `#zenith` `#le-fil` `#philo` `#discussion` `#debat` `#conference` `#couture` `#accessoires` `#diy` `#broderie` `#macrame` `#tricot` `#crochet` `#textile` `#bijoux` `#salon-de-the` `#couple` `#relations` `#sexualite` `#vie-affective` `#groupe-de-parole` `#transidentite` `#genre` `#education-populaire` `#ecoute`
- Public : `#enfants` `#ados` `#adultes` `#jeunes` `#seniors` `#famille` `#13-29ans` `#15-18ans` `#intergenerationnel`
- Prix / offres : `#gratuit` `#prixlibre` `#prix-libre` `#1euro` `#tarif-reduit` `#DE` (demandeurs d'emploi) `#-26ans` `#-30ans` `#solidaire` `#happy-hour`
- Source : `#agenda-ville` (agenda officiel) `#equipement-ville` `#openagenda` `#rna` `#rue-raisin` `#omss`
- Thème agenda Ville : la catégorie officielle de l'agenda est reprise telle quelle (`#noel` `#musique-classique` `#photographie` `#patrimoine` `#historique` `#design` `#astronomie`…)
- Politique / quartier : `#politique` `#reunion` `#debat` `#democratie` `#centre-social` `#amicale` `#mjc` `#quartier`
- `#hors-commune` : hors Saint-Étienne mais cité par une source locale (Zone 154, MAMC+)

## 4. Colonnes du CSV maître (`00_INDEX_MAITRE.csv`)

Encodage UTF-8 avec BOM, séparateur point-virgule.

| Colonne | Signification |
|---|---|
| ID | Identifiant unique (préfixe de catégorie + numéro) |
| Nom | Nom de l'activité, du lieu, de l'événement ou de l'offre |
| Categorie / Sous_Categorie | Voir § 2 |
| Tags | Étiquettes, voir § 3 |
| Adresse | Adresse telle que publiée par la source |
| Quartier | Quartier quand la source le donne, sinon code postal (`CP 42000` / `CP 42100`) |
| Jours_Horaires | Dates, jours et heures tels que publiés |
| Tarifs | Prix publiés, sinon « non communiqué / à vérifier » |
| Offres_Speciales_Ville_Age_DE | Réductions : Ville/habitants, âge (jeunes, seniors), demandeurs d'emploi, RSA, solidaire, gratuité |
| Type_Public | Public visé (tous publics, enfants, ados, adultes, 13-29 ans…) |
| Pct_Filles_Femmes / Pct_Garcons_Hommes | Part estimée femmes / hommes (voir § 5) |
| Pct_Enfants_Jeunes_Adultes_Seniors | Information sur l'âge : estimation nationale ou cible déclarée |
| Source_Estimation_Public | Source exacte de l'estimation, ou « Non mesuré » |
| Contact | Téléphone, e-mail ou site publiés |
| Source_URL | Lien de la source consultée |
| Plateforme_Source | Site, API ou document d'origine (et sa date) |

`10_Annuaire_Officiel_RNA_Saint_Etienne.csv` (BOM, `;`) contient : SIREN ; RNA (identifiant W…) ; Nom ; NAF ; Famille (regroupement de codes NAF) ; Adresse (siège ou établissement stéphanois) ; Siège à Saint-Étienne ; date de création ; lien annuaire-entreprises.data.gouv.fr.

## 5. Méthode des pourcentages de public (aucun chiffre local inventé)

Aucune source publique ne donne, lieu par lieu à Saint-Étienne, la part de filles, de garçons, d'enfants ou de seniors. Les colonnes % utilisent donc **uniquement** :

1. **Estimation nationale sourcée par type d'activité**, notée `Estimation (source : …)` :
   - Sport : INJEP-MEDES, recensement des licences 2024, part de femmes par fédération (ex. football 10,5 %, danse 85,9 %, équitation 85,7 %, gymnastique 85,1 %, randonnée 65,1 %, natation 55,4 %, escalade 46,4 %, judo 34,1 %, rugby 13,7 %). https://injep.fr/donnee/recensement-des-licences-et-clubs-sportifs-2024/
   - Arts amateurs : Insee, France portrait social 2022 (enquête Pratiques culturelles 2018). Arts graphiques et manuels 61 % de femmes ; poterie 78 % ; danse 71 % ; chant 61 % ; écriture 64 % ; instrumentistes 64 % d'hommes ; la moitié des pratiquants de théâtre ont moins de 37 ans ; 42 % des amateurs ont 15-40 ans. https://www.insee.fr/fr/statistiques/6535287?sommaire=6535307
   - Sorties culturelles : DEPS, Chiffres clés 2022. 84 % des 15-24 ans vont au cinéma dans l'année (63 % des 15 ans et plus) ; 34 % des 15 ans et plus vont au concert ; 44 % visitent un musée ou une exposition. https://www.culture.gouv.fr/content/download/321798/pdf_file/Chiffres-cles-2022-corrig%C3%A9.pdf
   - Yoga / fitness : INJEP, ENPPS 2020, chapitre 6. https://injep.fr/wp-content/uploads/2023/03/ENPPS_chap6_Fitness.pdf
   - Centres sociaux : SENACS 2025, plaquette nationale. 37 % des publics ont moins de 15 ans ; 34 % ont 26-59 ans ; 69 % des bénévoles sont des femmes. https://www.senacs.fr/files/plaquettes/2025/01.%20NATIONAL/SENACS-Plaquette%20Nationale.pdf
   - Partis politiques : CEVIPOF, Cahier n° 59 (PS, enquête 2011). Environ 30 % de femmes ; 38 % des adhérents ont 60 ans ou plus. C'est le seul parti documenté ici ; le chiffre est appliqué aux autres à titre indicatif. https://www.sciencespo.fr/cevipof/sites/sciencespo.fr.cevipof/files/cahier_59.pdf
2. **Cible déclarée** par la structure ou l'organisateur (ex. La Boge 13-29 ans, ESADSE 15-18 ans, Drôles de Jeux 22-46 ans, mention « Pour les enfants » sur l'agenda Ville).
3. Sinon **« Non mesuré »**.

Ces chiffres décrivent des moyennes nationales. Ce ne sont **pas** des comptages du public de chaque lieu.

## 6. Sources effectivement consultées

| Source | Utilisation | Lien |
|---|---|---|
| Agenda officiel Ville (281 événements, pages 0 à 9) | Fichier 01 | https://www.saint-etienne.fr/agenda |
| Annuaire et carte de la Ville (126 équipements, adresses via stratis-map) | 01 / 04 | https://www.saint-etienne.fr/annuaire-general |
| Google Maps (API Places : 14 lieux, notes, horaires) | 02 / 03 | voir lien Google Maps de chaque fiche |
| Guide des sports OMSS 2026-2027 (PDF officiel) | 06 | https://www.omss42.fr/wp-content/uploads/sites/24/2026/08/Inter-OMSS-2026_web.pdf |
| Rues des Artistes (41 lieux stéphanois) | 05 | https://assoruedesartistes.fr |
| Rue Raisin (fiches 2026-2027) | 03 | https://www.rueraisin.org/activites/hebdo.php |
| OpenAgenda / Opendatasoft | 07 | https://public.opendatasoft.com/explore/dataset/evenements-publics-openagenda/ |
| API officielle Recherche d'entreprises (associations, commune 42218) | 10 + extraits 03/04/06/08 | https://recherche-entreprises.api.gouv.fr |
| Annuaire Fédération des centres sociaux Loire / Haute-Loire (PDF) | 04 | — |
| Le Numéro Zéro (agenda alternatif) | 05 / 08 | https://lenumerozero.info/spip.php?page=agenda |
| uxco (top 12 bars, 20/03/2026) | 02 | https://www.uxco.com/fr/blog/top-12-bars-saint-etienne/ |
| Saint-Étienne Hors Cadre (fiches philo, couture, Ricote, Chez les Voisines) | 03 / 05 | https://www.saint-etienne-hors-cadre.fr |
| Remue-Méninges (programme oct. 2025) | 05 | https://www.remue-meninges.com/pdf/PROG-OCTOBRE-2025.pdf |
| Aussitôt Dit, Familya, EPE 42, TransAide, Self-Esteem Couture, Espace Boris Vian, guide Ville inclusive (NPF 42) | 03 / 06 | sites officiels et PDF Ville, vérifiés le 02/12/2026 |
| sainte-barbe.com et programme PDF Hors Cadre (29/10/2026) | 01 | https://www.sainte-barbe.com |
| Dystopia festival (site officiel + AURA Tourisme) | 07 | https://dystopia-festival.com/saint-etienne |
| Jardins familiaux Ville, Volpette, Métropole déchets, FNE Loire, Ferme en Chantier, Forges Lab 42, Mégarama | 01 / 05 / 06 | sites officiels, vérifiés le 03/12/2026 |
| Sites officiels : Le Fil, La Comédie, Le Méliès, Opéra, MAMC+, Climb Up, My Eden, Club Alpin, Mouss Club, La Bonne Mine, Le Solar, MJC des Tilleuls, Emmaüs, Croix-Rouge, partis | toutes | voir Source_URL |
| Shotgun, 42info, La Commune, Meetup, BlaBla, Entre Potes, OnVaSortir (pages publiques) | 02 / 07 | voir Source_URL |

## 7. Ce qui n'a PAS pu être consulté, et sites à vérifier ensuite

**Bloqués par une connexion (non contournés, volontairement) :**
- **Facebook** (pages et groupes privés) : « Curieux croqueurs de Sainté », groupes « Saint-Étienne sorties », « Bons plans Saint-Étienne », pages de bars et d'amicales. https://www.facebook.com/groups/
- **Instagram** : comptes des bars, de la Fabuleuse Cantine, Maison Hatier, @blablalanguage, galeries. https://www.instagram.com/
- **Entre Potes** : détail des 118 sorties et des groupes (L'Atelier du Dessin, Les tricoteurs stéphanois). https://www.entrepotes.fr
- **OnVaSortir** : détail des sorties (flux RSS limité à 1 élément). https://saint-etienne.onvasortir.com/
- **Meetup** : listes complètes des groupes (une seule page consultée). https://www.meetup.com/fr-FR/find/?location=fr--Saint-Etienne

**Non consultés ou incomplets (limite technique ou de temps) :**
- **Pages Jaunes** (annuaire des bars, restos, ateliers, écoles d'art) : non consulté, protection anti-robot probable. https://www.pagesjaunes.fr/annuaire/saint-etienne-42/
- **Google Maps** : seules 5 requêtes étaient possibles dans cette session (14 lieux). À faire : « cours de dessin », « poterie », « escape game », « bar karaoké », « salle de danse », « bowling » à Saint-Étienne.
- **Rues des Artistes** : la page 6 de l'API a expiré et le guide PDF n'a pas pu être téléchargé. https://assoruedesartistes.fr
- **Action Populaire (LFI)** : carte d'événements en JavaScript, non extraite. https://actionpopulaire.fr
- **Rassemblement national 42** : le site officiel renvoie une erreur (307). https://rassemblement-national42.fr
- **Ville** : outil « structures de proximité » et carte « lieux de pratiques artistiques » (JavaScript). https://www.saint-etienne.fr
- **Programmes individuels** des 39 amicales laïques et centres sociaux (horaires et tarifs de chaque activité) : à appeler, ou à consulter structure par structure.
- **Billetteries et agendas** non parcourus : HelloAsso (liste complète des assos stéphanoises) https://www.helloasso.com ; Billetweb https://www.billetweb.fr ; Eventbrite https://www.eventbrite.fr/d/france--saint-étienne/events/ ; Frimake ; Knockk ; Infolocale https://www.infolocale.fr ; Le Petit Bulletin https://www.petit-bulletin.fr/saint-etienne/ ; Zoomdici https://www.zoomdici.fr ; Forez-Info https://www.forez-info.com ; Agenda culturel https://www.agendaculturel.fr . **Saint-Étienne Hors Cadre** : quelques fiches consultées le 02/12/2026 (Philo en Magasin, Chez les Voisines, Ricote) ; le reste de l'agenda n'a pas été parcouru en entier. https://www.saint-etienne-hors-cadre.fr ; Le Progrès (sorties).
- **Tarifs de l'Opéra** : la page tarifs est datée de 2017-18, à vérifier. **Gratuité des piscines pour les demandeurs d'emploi** : affirmation non vérifiée, non reprise.
- **SENACS liste locale** : derrière une page de charte ; l'annuaire de la fédération a été utilisé à la place.
- **RNA** : l'API couvre les associations inscrites à SIRENE, pas tout le RNA. Les associations sans SIRET manquent. Le registre complet est sur data.gouv.fr (fichier « RNA waldec »).

## 8. Mise à jour du 2 décembre 2026

Ajout de trois thèmes vérifiés avec Mehdi le 02/12/2026, sans images et sans doublon de « Rue Raisin – Couture » (fiche déjà présente) :

1. **Philosophie / discussions** : Philo en Magasin, Aussitôt Dit, Atelier philo de la Médiathèque de La Cotonne, et une fiche dédiée aux cercles du Remue-Méninges (les fiches café / carte Rues des Artistes ont été enrichies, pas recréées).
2. **Couture / textile / accessoires** : Self-Esteem Couture, atelier boutique Chez les Voisines, atelier couture de l'Espace Boris Vian, Ricote (tricot / crochet). L'atelier aquarelle Chez les Voisines (temoty.fr) reste une fiche distincte, avec l'adresse recoupée.
3. **Couple / vie affective / sexualité** : Maison Familya, EPE 42, Nouveau Planning Familial de la Loire, TransAide.

Le programme PDF du Remue-Méninges utilisé est daté d'octobre 2025 : le calendrier 2026-2027 est à vérifier sur le site.

## 9. Mise à jour du 3 décembre 2026

Ajouts vérifiés le 03/12/2026 (heure de Paris), sans images :

1. **Sainte-Barbe 2026** (4 et 5 décembre) : nouvelle fiche du Village (place Waldeck-Rousseau) et d'une photo souvenir ; enrichissement des fiches agenda Ville déjà présentes (balades / run, défilé, feu d'artifice, bal des petits mineurs, Grand Bal au Fil, séance de ciné gratuite). Sources : sainte-barbe.com et le programme PDF (infos au 29/10/2026, susceptibles d'évoluer).
2. **Dystopia Saint-Étienne 2026** : fiche mise à jour d'après le site officiel (4 et 5 décembre, 18h-4h, 2 scènes, +40 artistes) — l'ancienne fourchette de dates 4-6/12 provenant d'OpenAgenda/Shotgun n'est plus reprise comme horaire officiel.
3. **Jardinage** : jardins familiaux (Ville, Volpette, Fédération 2 rue des Adieux), Handi Jardin 42, permis de végétaliser (annoncé printemps 2027, pas encore ouvert), concours des balcons, La Ferme en Chantier et ses sites (Denfert, Forêt Nourricière, Peyrard), compostage Métropole et FNE Loire / Maison de la Nature, Compostond. Non ajoutés faute de source actuelle : Incroyables Comestibles (traces 2016 seulement), Société d'Horticulture de la Loire (archives jusqu'en 1949), grainothèques des médiathèques (non attestées), jardins du site lepassejardins.org (pages inaccessibles).
4. **Cinéma** : Mégarama Chavanelle (ex-Camion Rouge) et Mégarama Jean-Jaurès (ex-Alhambra, toujours ouvert) ; Festival Face à Face 2026 (passé, annuel). Le Méliès, la Cinémathèque (équipement) et le Remue-Méninges ne sont pas recréés. Non encore vérifiés en détail : ciné-clubs (Amis du Méliès, UJM), cinéma plein air / itinérant, Le Majestic Firminy, Véo Saint-Chamond.

5. **Autres trous comblés** : Forges Lab 42 (ex-OpenFactory) et Repair Café, Seven Squares / escape games / Prison Island au STEEL, 1909 Escape Game, karting Fast & Green, Dérailleur (Ocivélo). Le balayage arts / bien-être / nature / spiritualité / cuisine / esport reste partiel (voir limites).

## 10. Mise à jour du 3 décembre 2026 au soir (balayage Google / Google Maps / agendas officiels)

Ajouts vérifiés le 03/12/2026 (heure de Paris, soir), sans images, après anti-doublon sur les 1 160 fiches alors présentes :

1. **Gaming / pop culture / bars insolites** : La Capsule (bar gaming/manga, ouvert le 25/02/2026), EVA Saint-Étienne (arène VR), La Cabine (speakeasy, horaires 2024 à reconfirmer), Japan Manga Wave 2027 (Parc Expo, 6–7/02/2027), Clash de Haches, Ze Box (karaoké box), karaoké box et salle de quiz de Seven Squares (fiches d'activité distinctes du centre déjà indexé), Eskap (escape urbain place Dorian). **Non ajouté** : 4Gamer (4 rue de la Richelandière) — SIRENE encore actif au 06/12/2025, pas d'annonce de fermeture, mais **aucune confirmation d'ouverture 2026 sur Google Maps** lors de cette passe. **Quiz Room Saint-Étienne est définitivement fermé** (quiz-room.com) : non ajouté.
2. **Événements à venir (déc. 2026 – printemps 2027)** : programme officiel du **Zénith** (sauf Bigflo & Oli déjà indexé, indiqué *Reporté* ; sauf *Putain de Renaud*, annulé) et du **Fil** (sauf le Grand Bal de la Sainte-Barbe déjà indexé, le concert d'Amandine Lourdel déjà passé le 03/12, et Guadal Tejaz *annulé*).
3. **Stand-up / scènes** : La Ricane (lieu + Vert de Rire Comedy Club 5 € les 3e jeudis, Cabaroke, Réveillon, spectacles hivernaux) ; Les Trois Ducs (lieu + Comedy Club, dates officielles).
4. **Sport** : PadelShot, Motiō Pilates (dans PadelShot), CrossFit / Hyrox Saint-Étienne, Run des Chipies (collectif féminin). Climb Up, Gaga Run Club et ASMSE Athlétisme existaient déjà (non recréés).
5. **Ateliers créatifs & cuisine** : CALI Café Céramique (3 rue Borie, ouvert été 2026), Cuizin (12 bis rue Jean-Servanton). Tuftage trouvé à Doizieux seulement (hors commune, non ajouté).
6. **Bien-être** : Spa L'Antidote (20 rue de la Ville, distinct du bar L'Antidote), H2O day-spa masculin (12 cours Fauriel), Hammam Le Cléopâtre, Tamayori (spa à poissons). Flottaison Nature d'O à Saint-Just-Saint-Rambert : article 2023 seulement, tarifs non recoupés en 2026, **non ajouté** (à vérifier).
7. **Brocantes / créateurs** : vide-grenier mensuel du Petit Chapelon, brocante de la place Chavanelle, boutique éphémère Marushop (jusqu'au 03/01/2027). Les chalets créatifs de la place Dorian existaient déjà.

Lieux déjà dans l'index et donc non recréés : Pile ou Face (bar à jeux, 10 rue de la République — horaires officiels désormais : mar.–mer. 18h–minuit, jeu.–ven. 16h30–1h, sam. 15h–1h, conso mini 4 €/h, source pileouface42.fr, à reporter plus tard si enrichissement), Lipopette Bar, Come-Back (karaoké), Seven Squares (fiche centre), 1909 Escape Game, Prison Island, marchés de Noël municipaux.

## 11. Limites et précautions

- Les horaires et prix changent souvent : vérifiez sur la `Source_URL` avant de vous déplacer.
- Les événements passés (débat Méliès 23/02/2026, meeting LFI 21/01/2026, réunion LO 19/11/2026) sont gardés et marqués « passé » pour montrer les rendez-vous récurrents.
- Les entrées RNA de l'index (catégories 03, 04, 06, 08) ne donnent ni horaires ni tarifs : ce sont des structures déclarées, à contacter.
- Les heures OpenAgenda sont données en UTC dans la source quand elles apparaissent ainsi (ajoutez 1 h en hiver pour l'heure de Paris).
