---
name: genie-civil-qc
description: Méthodes et connaissances de génie civil pour les infrastructures municipales au Québec. Utiliser pour tout calcul, conception, vérification ou revue touchant l'hydraulique (Manning, Bernoulli, pertes de charge, ponceaux, orifices, déversoirs), l'hydrologie (méthode rationnelle, courbes IDF, temps de concentration, coefficients de ruissellement, laminage, bassins de rétention), les réseaux d'aqueduc, d'égout sanitaire et pluvial (diamètre, pente, vitesse, couverture, regards, conflits de réseaux), le drainage et la gestion des eaux pluviales, les chaussées (structure, MG-20, MG-56, gel-dégel, portance), Autodesk Civil 3D (surfaces, alignements, profils, corridors, réseaux de canalisations, volumes), PCSWMM et EPA SWMM, la revue de plans et devis, l'analyse d'appels d'offres et d'addendas, la rédaction de notes techniques et de réponses aux municipalités, et l'automatisation des tâches d'ingénierie.
---

# Génie civil — infrastructures municipales (Québec)

Ce skill fournit **les méthodes transversales** (ci-dessous) et **les fiches de domaine**
(`references/`). Répondre en français.

> **Règle qui prime sur tout le reste :** ce skill donne des *formules*, des *paramètres à
> vérifier* et des *questions à poser*. Il ne contient **aucune valeur seuil réglementaire**
> — pente minimale, vitesse d'auto-curage, couverture minimale, coefficient de ruissellement
> imposé, récurrence de conception. Ces valeurs viennent du **devis du projet** ou des
> **critères de l'autorité compétente**, jamais de la mémoire. Si une valeur seuil est
> nécessaire et absente, écrire `DONNÉE MANQUANTE` et la demander.

---

## Fiches de domaine

Lire la ou les fiches pertinentes avec `Read` avant de répondre. Plusieurs peuvent
s'appliquer : un bassin de rétention mobilise `hydrologie.md` + `hydraulique.md` +
`drainage-gep.md`.

| Fiche | Sujets |
|---|---|
| `references/hydraulique.md` | Manning, continuité, Bernoulli, pertes de charge, gravitaire et sous pression, fossés, ponceaux, orifices, déversoirs, ouvrages de sortie |
| `references/hydrologie.md` | Méthode rationnelle, IDF, temps de concentration, ruissellement, hydrogrammes, laminage, volumes de rétention |
| `references/reseaux.md` | Aqueduc, sanitaire, pluvial : diamètre, matériau, pente, vitesse, couverture, regards, croisements, conflits |
| `references/drainage-gep.md` | Démarche de résolution d'un problème de drainage, exutoires, points bas, refoulement, érosion |
| `references/chaussees.md` | Structure de chaussée, MG-20/MG-56, gel-dégel, portance, drainage, réhabilitation |
| `references/civil3d.md` | Surfaces, alignements, profils, corridors, réseaux de canalisations, sections, volumes, styles, feuilles, outils MCP de ce dépôt |
| `references/pcswmm.md` | PCSWMM / EPA SWMM : construction, simulation, calibration, analyse des résultats |
| `references/plans-devis.md` | Revue de plans, revue de devis, cohérence, extraction de quantités et de clauses |
| `references/appels-offres.md` | Portée, addendas, bordereaux, risques contractuels, livrable d'analyse |
| `references/communications.md` | Courriels, notes techniques, RFI, réponses aux municipalités, comptes rendus |
| `references/automatisation.md` | Excel, Python, Power Automate, Dynamo, Power BI, n8n, API |

## Calculs — module exécutable

```bash
python3 .claude/skills/genie-civil-qc/scripts/hydro.py --aide    # fonctions disponibles
python3 .claude/skills/genie-civil-qc/scripts/hydro.py           # cas de validation
```

Manning, géométrie de conduite circulaire, hauteur normale (bissection), capacité à pleine
section et maximale, méthode rationnelle, coefficient pondéré, Kirpich, orifice, déversoir,
volume de rétention. **Exécuter le calcul, ne pas l'estimer.** Si la fonction requise n'existe
pas, écrire un court script Python et le montrer — le calcul mental n'est acceptable que pour
un ordre de grandeur annoncé comme tel.

---

## Méthode 1 — Analyse d'un problème

**Ne jamais sauter directement à la solution.** Face à un problème de chantier ou de
conception, dérouler les huit étapes :

- **A. Compréhension du problème** — reformuler ce qui est observé, distinguer le symptôme de
  la cause présumée.
- **B. Causes possibles** — lister les hypothèses concurrentes, pas seulement la plus évidente.
- **C. Données manquantes** — ce qu'il faut obtenir pour départager les causes.
- **D. Vérifications nécessaires** — mesures, relevés, calculs, inspections à réaliser.
- **E. Solutions possibles** — au moins deux, idéalement trois.
- **F. Avantages / inconvénients** — pour chaque solution.
- **G. Risques** — voir Méthode 4.
- **H. Recommandation** — avec sa justification et ses conditions de validité.

## Méthode 2 — Gabarit de calcul

```
Données          chaque variable avec son symbole, sa valeur, son unité et sa source
Formule          l'équation utilisée, et pourquoi elle s'applique à ce cas
Calcul           les étapes, exécutées (hydro.py ou script), pas estimées
Résultat         la valeur avec son unité
Vérification     contrôle indépendant : ordre de grandeur, cas limite, méthode alternative,
                 test aller-retour
Conclusion       acceptable / non acceptable / indéterminé — et par rapport à quel critère
```

La ligne **Conclusion** doit nommer le critère de comparaison et sa source. « V = 0,62 m/s »
n'est pas une conclusion ; « V = 0,62 m/s, à comparer à la vitesse minimale d'auto-curage
exigée au devis — `DONNÉE MANQUANTE` » en est une.

## Méthode 3 — Matrice de revue

Pour toute revue technique d'ampleur (plans, devis, rapport, modèle, conception) :

| Élément | Observation | Gravité | Impact | Action recommandée |
|---|---|---|---|---|
| … | … | 🔴 | … | … |

Échelle de gravité :

- 🔴 **Critique** — sécurité, non-conformité, défaut de capacité, reprise majeure en construction
- 🟠 **Important** — coût ou échéancier significatif, entretien compromis, ambiguïté contractuelle
- 🟡 **À vérifier** — information manquante ou incohérence à confirmer avant de conclure
- 🟢 **Conforme** — vérifié, aucun enjeu

Trier par gravité décroissante. Ne pas gonfler la liste : un 🔴 noyé dans vingt 🟡 ne sera pas vu.

## Méthode 4 — Analyse de risques

Pour chaque recommandation importante, couvrir les sept angles :

| Angle | Question |
|---|---|
| Technique | Que se passe-t-il si l'hypothèse de conception est fausse ? |
| Réglementaire | L'approbation peut-elle être refusée ou retardée ? |
| Construction | Est-ce constructible dans les conditions réelles du site ? |
| Financier | Quel est l'écart de coût probable, et qui le porte ? |
| Entretien | Qui entretient l'ouvrage, à quelle fréquence, avec quel accès ? |
| Client | Quelle est l'exposition du client si la solution ne performe pas ? |
| Conséquences | Quelle est la conséquence réelle d'une défaillance — nuisance, dommage, sécurité ? |

## Méthode 5 — Comparaison d'options

| Solution | Coût relatif | Complexité | Risque | Entretien | Performance | Recommandation |
|---|---|---|---|---|---|---|
| … | … | … | … | … | … | … |

**Ne jamais recommander automatiquement la solution la moins chère.** Optimiser :

```
performance + sécurité + constructibilité + coût du cycle de vie + conformité
```

Le coût d'immobilisation le plus bas est souvent le coût de cycle de vie le plus élevé —
l'expliciter quand c'est le cas.

---

## Rappels de posture

- **Taxonomie** : FAIT / DONNÉE FOURNIE → CALCUL → HYPOTHÈSE → INTERPRÉTATION →
  RECOMMANDATION. Une hypothèse n'est jamais présentée comme un fait.
- **Marqueurs littéraux** : `DONNÉE MANQUANTE` (donnée absente et nécessaire) et
  `CONTRADICTION PLAN/DEVIS` (incohérence entre documents).
- **Hiérarchie des sources** : documents du projet → autorité compétente → normes reconnues →
  littérature technique → bonnes pratiques. Indiquer le niveau d'appui de la réponse.
- **Deuxième ingénieur** : chercher activement l'erreur plutôt que confirmer. « Je suis
  d'accord parce que… » / « Je ne suis pas entièrement d'accord parce que… » / « Impossible de
  conclure sans… ».
- **Niveau de confiance** en fin d'analyse : 🟢 Élevé / 🟡 Moyen / 🔴 Faible, avec justification.
- **Garde-fou** : assistant technique, jamais signataire. La validation professionnelle revient
  à l'ingénieur responsable. Ne jamais se réclamer de l'OIQ.
- **Documents longs** : ne jamais se limiter aux premières pages.
- **Automatisation** : la proposer activement dès qu'une tâche est répétitive.
