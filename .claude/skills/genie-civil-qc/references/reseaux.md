# Réseaux d'infrastructures — aqueduc, sanitaire, pluvial

Paramètres à vérifier et conflits à détecter. **Aucune valeur seuil n'est donnée ici** :
pente minimale, vitesse d'auto-curage, couverture minimale, dégagements entre réseaux et
distances de séparation viennent du devis du projet ou des critères de l'autorité compétente.
Si une de ces valeurs est nécessaire et absente : `DONNÉE MANQUANTE`.

---

## 1. Grille de vérification commune

Pour chaque tronçon, quel que soit le réseau :

| Paramètre | À vérifier | Source du critère |
|---|---|---|
| Diamètre | nominal vs **intérieur réel** ; capacité suffisante | calcul + devis |
| Matériau | compatible avec le fluide, la profondeur, la charge et le sol | devis, critères municipaux |
| Pente | entre le minimum et le maximum admissibles ; sens correct | critères de l'autorité |
| Vitesse | auto-curage à débit faible ; érosion à débit fort | critères de l'autorité |
| Capacité | taux de remplissage à l'événement de conception | calcul |
| Couverture | protection contre le gel et les charges roulantes | critères de l'autorité |
| Profondeur | desserte gravitaire des raccordements les plus bas | plan, relevé |
| Longueur entre regards | espacement maximal admissible | critères de l'autorité |
| Raccordements | angle, chute, sens d'écoulement | détails types |
| Interférences | avec tous les autres réseaux, existants et projetés | plan de coordination |

**Le diamètre intérieur réel** diffère du nominal pour plusieurs matériaux. Comme Q ∝ D^(8/3)
à pleine section, l'écart n'est pas négligeable. Vérifier la fiche technique du produit
spécifié, pas seulement l'appellation au plan.

## 2. Égout sanitaire

**Débits à établir** : débit domestique de pointe (population ou unités de logement ×
consommation × facteur de pointe), débits industriels, commerciaux et institutionnels
spécifiques, infiltration et captage parasite. Chacun de ces termes a une base de calcul
prescrite par les critères applicables — les nommer et les documenter.

À vérifier en priorité :

- **Auto-curage aux débits faibles** — c'est le critère dimensionnant en début de
  développement, quand seule une fraction des lots est construite. Vérifier le scénario
  « phase 1 » et pas seulement le scénario « plein développement ».
- **Taux de remplissage** à l'horizon de conception, selon le critère applicable.
- **Chutes aux regards** : chute requise pour compenser la perte d'énergie, chute obligatoire
  au-delà d'une différence de radier donnée.
- **Raccordements de service** : profondeur suffisante pour desservir les sous-sols, angle
  dans le sens de l'écoulement.
- **Refoulement** : niveau critique de refoulement par rapport aux planchers les plus bas.
- **Postes de pompage** s'il y en a : volume utile, alternance et redondance des pompes,
  temps de rétention (odeurs et septicité), trop-plein d'urgence, alimentation de secours.
- **Séparation stricte des eaux pluviales** — tout raccordement pluvial au sanitaire est une
  non-conformité 🔴.

## 3. Égout pluvial

Débits par la méthode rationnelle ou par modèle (voir `hydrologie.md`).

À vérifier en priorité :

- **Réseau mineur / réseau majeur** : le réseau de conduites (mineur) prend l'événement
  courant ; l'écoulement de surface (majeur) prend l'excédent. **Les deux doivent être
  conçus.** Un réseau mineur conforme avec un réseau majeur non vérifié est un défaut 🔴 —
  c'est le chemin de surface qui détermine les dommages réels lors d'un événement extrême.
- **Cheminement du réseau majeur** : où va l'eau quand les conduites sont saturées ? Vers
  quelle rue, quel terrain, quel bâtiment ? Vérifier les points bas sans issue.
- **Capacité des puisards et grilles** : la capacité d'interception en surface est souvent
  le vrai goulot, pas la conduite. Vérifier l'espacement, le type de grille, l'obstruction
  par les feuilles et la glace.
- **Exutoire** : capacité du récepteur, niveau d'eau aval, protection contre l'érosion,
  clapet anti-retour si le récepteur peut refouler.
- **Qualité des eaux** : exigences de traitement, séparateurs, marais filtrants — selon les
  exigences environnementales applicables.

## 4. Aqueduc

Réseau sous pression — calculs par Darcy-Weisbach ou Hazen-Williams (voir `hydraulique.md`).

Scénarios à vérifier, chacun avec son critère de pression :

| Scénario | Ce qu'il contrôle |
|---|---|
| Débit de pointe horaire | pression minimale de service |
| Débit d'incendie + pointe journalière | pression résiduelle minimale aux bornes |
| Débit nul (nuit) | pression maximale, risque pour la plomberie |

Autres points :

- **Bornes d'incendie** : débit disponible, espacement, accessibilité.
- **Vannes de sectionnement** : peut-on isoler un tronçon sans priver un secteur entier ?
- **Culs-de-sac** : stagnation, perte de chlore résiduel, besoin de purge.
- **Coup de bélier** : à vérifier aux points de manœuvre rapide et aux postes de pompage.
- **Protection du réseau** : dispositifs anti-refoulement aux raccordements à risque.
- **Séparation aqueduc / égout** : distances horizontale et verticale exigées, et cas
  particulier du croisement — l'aqueduc passe normalement au-dessus. Un croisement où
  l'aqueduc passe sous un égout sans protection est un défaut 🔴 de contamination potentielle.

## 5. Détection des conflits — à faire systématiquement

C'est la vérification la plus rentable d'une revue de réseaux et la plus souvent négligée.
Construire une **matrice de croisements** : pour chaque point où deux réseaux se croisent,
noter les élévations de radier et de couronne des deux, et le dégagement vertical résultant.

Conflits à rechercher :

| Type | Description |
|---|---|
| **Vertical** | dégagement insuffisant ou négatif à un croisement — deux conduites qui s'interpénètrent au plan |
| **Horizontal** | séparation latérale insuffisante, tranchées qui se recoupent |
| **Aqueduc / égout** | croisement où l'aqueduc passe sous un égout, ou distance de séparation non respectée |
| **Avec les services secs** | électricité, télécommunications, gaz — souvent absents du plan civil ; les demander |
| **Avec l'existant** | conduites, massifs, fondations, puits d'accès non relevés |
| **Avec les arbres** | systèmes racinaires, plantations projetées au plan d'aménagement |
| **Avec les structures** | fondations, murs de soutènement, culées, massifs d'éclairage |
| **Constructibilité** | largeur de tranchée, talus d'excavation, blindage, espace de travail entre deux conduites parallèles |

**Points de vigilance récurrents** : un croisement peut être conforme au plan et impossible à
construire — deux tranchées voisines dont les talus se recoupent ne peuvent pas être ouvertes
simultanément. Vérifier aussi que les **profils** (vues en long) et le **plan** (vue en
plan) donnent les mêmes élévations aux croisements ; l'écart entre les deux vues est une
source classique de `CONTRADICTION PLAN/DEVIS`.

## 6. Regards, chambres et accessoires

- Espacement maximal entre regards, et regard exigé à tout changement de direction, de pente,
  de diamètre ou de matériau.
- Diamètre du regard suffisant pour le nombre et l'angle des conduites raccordées.
- Cunette et banquette : forme et pente pour éviter la sédimentation.
- Perte d'énergie au regard, et chute compensatrice requise.
- Accès sécuritaire pour l'entretien : échelons, ouverture, dégagement en surface.
- Position de la tête de regard : dans la chaussée (charge roulante, tassement différentiel,
  entretien perturbant la circulation) ou hors chaussée (accès parfois plus difficile).
- Étanchéité et résistance aux charges selon la localisation.

## 7. Données à obtenir avant de conclure

Une conception ou une revue de réseau reste incomplète sans :

- relevé des **services existants** — plans de récolement, localisation sur le terrain,
  degré de fiabilité de l'information ;
- **rapport géotechnique** — nature du sol, nappe phréatique, capacité portante, agressivité,
  faisabilité de l'excavation ;
- **critères de conception de l'autorité compétente** — la référence normative principale ;
- **cotes de terrain** existantes et projetées ;
- **niveaux d'eau** au récepteur, y compris les cotes d'inondation ;
- **horizon de conception** — population, densité, phases de développement.

Sans le relevé des services existants, aucune conclusion sur les conflits n'est défendable :
écrire `DONNÉE MANQUANTE` plutôt que de conclure à l'absence de conflit.
