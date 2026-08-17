# PCSWMM / EPA SWMM

Construction, simulation et analyse de modèles hydrologiques-hydrauliques. Pour la théorie
sous-jacente, voir `hydrologie.md` et `hydraulique.md`.

---

## 1. Ce que le modèle représente

| Objet SWMM | Représente |
|---|---|
| **Sous-bassin** (subcatchment) | surface contributive productrice de ruissellement |
| **Nœud** (junction) | regard, point de raccordement |
| **Conduite** (conduit) | conduite, fossé, canal |
| **Exutoire** (outfall) | point de sortie, avec sa condition limite |
| **Réservoir** (storage) | bassin de rétention, avec sa courbe hauteur-volume |
| **Orifice / déversoir / vanne** | ouvrage de contrôle |
| **Pompe** | station de pompage, avec sa courbe |
| **Déversoir latéral** (divider) | répartition de débit |

## 2. Construction d'un modèle — paramètres et leur source

**Sous-bassins** : superficie, largeur caractéristique, pente moyenne, pourcentage
imperméable, coefficients de Manning pour les surfaces perméable et imperméable, stockage de
dépression, modèle d'infiltration (Horton, Green-Ampt ou SCS) avec ses paramètres, pourcentage
d'imperméable sans stockage de dépression, exutoire du sous-bassin.

La **largeur** est le paramètre le plus mal compris : c'est un paramètre de calage du temps
de réponse, pas une dimension physique mesurable. La discrétisation (nombre et taille des
sous-bassins) influence fortement le résultat — la documenter et la justifier.

**Nœuds** : élévation du radier, profondeur maximale (jusqu'au terrain), aire de stockage au
nœud, débit d'apport externe.

**Conduites** : nœuds amont et aval, forme et dimensions, longueur, n de Manning, décalages
de radier (offsets) aux deux extrémités, pertes d'entrée et de sortie, clapet anti-retour.

**Exutoires** : type de condition limite — libre, à niveau fixe, marée, ou courbe. **La
condition limite aval gouverne le comportement de tout le réseau amont** en régime dynamique.
Une condition limite arbitraire invalide l'analyse de surcharge.

**Réservoirs** : courbe hauteur-volume issue de la géométrie réelle, élévation du radier,
profondeur maximale, évaporation et infiltration si pertinentes.

> Chaque paramètre doit avoir une source déclarée : plan, relevé, catalogue, essai, critère
> municipal, ou hypothèse de calage. Un paramètre sans source est une hypothèse — l'étiqueter
> comme telle.

## 3. Pluies et hyétogrammes

À définir et documenter : source des données (station, édition des courbes IDF), récurrences
simulées, durées simulées, pas de temps, distribution temporelle (Chicago, SCS, historique
observé, uniforme), conditions antécédentes d'humidité, et facteur de changements climatiques
si exigé.

**Tester plusieurs durées.** La durée qui produit le débit de pointe maximal n'est pas celle
qui produit le volume maximal — la première dimensionne les conduites, la seconde dimensionne
la rétention. Retenir l'enveloppe.

## 4. Paramètres de simulation

- **Modèle de propagation** : *steady flow*, *kinematic wave* ou **dynamic wave**. Seule
  l'onde dynamique représente la mise en charge, le refoulement, l'influence aval et les
  effets de stockage dans le réseau. **Pour une analyse de surcharge, l'onde dynamique est
  obligatoire** — un modèle en onde cinématique ne peut pas mettre une conduite en charge.
- **Pas de temps** de routage : trop grand, il provoque de l'instabilité numérique et une
  erreur de continuité élevée.
- **Durée de simulation** : suffisante pour que le système se vide complètement, sinon le
  volume stocké fausse le bilan.
- **Tolérances de convergence** et options de stabilité.

## 5. Contrôle de qualité du modèle — avant d'interpréter quoi que ce soit

**Erreur de continuité** (*continuity error*), pour le ruissellement et pour le routage : une
erreur élevée invalide les résultats. C'est le premier chiffre à regarder, avant tout autre.
Si elle est élevée, réduire le pas de temps et chercher les instabilités avant d'analyser
quoi que ce soit d'autre.

Contrôles structurels à passer systématiquement :

| Contrôle | Ce qu'on cherche |
|---|---|
| Nœuds orphelins | nœud sans conduite raccordée |
| Radiers incohérents | radier de conduite sous le radier du nœud, ou pente inversée non voulue |
| Longueurs aberrantes | conduite de longueur nulle ou sans commune mesure avec le plan |
| Superficies | somme des sous-bassins vs superficie réelle du secteur |
| Doublons | conduite ou nœud saisi deux fois |
| Exutoires multiples | des exutoires non voulus qui vident le système silencieusement |
| Diamètres | cohérence avec le plan et le devis |
| Pourcentages imperméables | plausibilité par type d'occupation du sol |

## 6. Analyse des résultats

Ce qu'il faut chercher, dans cet ordre :

1. **Erreur de continuité** — si elle est inacceptable, arrêter ici.
2. **Nœuds en surcharge** — durée et hauteur de la mise en charge.
3. **Nœuds en débordement** (*flooding*) — volume débordé, durée, et **où va cette eau dans
   la réalité** (le modèle la perd ou la stocke ; le terrain ne le fait pas).
4. **Conduites à capacité** — rapport débit/capacité, durée à pleine section.
5. **Vitesses** — trop faibles (sédimentation) ou trop élevées (érosion).
6. **Niveaux d'eau maximaux** aux nœuds — à comparer aux élévations de terrain et surtout aux
   **niveaux critiques de refoulement** vers les bâtiments.
7. **Débits et volumes à l'exutoire** — à comparer au débit autorisé.
8. **Comportement des ouvrages de contrôle** — l'orifice et le déversoir se comportent-ils
   comme prévu, la transition entre les deux est-elle continue ?

## 7. Incohérences physiques à repérer

Un modèle qui tourne n'est pas un modèle juste. Signaux d'alarme :

- niveau d'eau au-dessus du terrain naturel sans débordement rapporté ;
- débit qui **diminue** vers l'aval sans dérivation, sans stockage et sans pompage ;
- vitesses très élevées dans une conduite à faible pente ;
- oscillations de niveau ou de débit d'un pas de temps à l'autre — instabilité numérique,
  pas un phénomène physique ;
- volume ruisselé supérieur au volume précipité sur la surface contributive ;
- conduite qui ne se met jamais en charge alors que le débit dépasse sa capacité à pleine
  section — vérifier le modèle de propagation ;
- bassin de rétention qui ne se remplit jamais — vérifier son raccordement et sa courbe H-V ;
- exutoire dont le niveau ne varie pas alors qu'il devrait être influencé.

## 8. Calibration

Une calibration exige des **données observées** : niveaux mesurés, débits mesurés, laisses de
crue, historique de plaintes et de débordements, événements pluvieux documentés.

Sans données observées, **le modèle n'est pas calibré** — le dire explicitement, et présenter
les résultats comme une simulation fondée sur des paramètres de littérature plutôt que comme
une prédiction. C'est une distinction qui change la portée des conclusions et la manière de
les formuler dans un rapport.

Paramètres généralement ajustés en calibration : largeur des sous-bassins, pourcentage
imperméable, paramètres d'infiltration, stockage de dépression, n de Manning. Ajuster dans
des plages physiquement défendables, et documenter chaque écart par rapport à la valeur
initiale.

## 9. Comparaison de scénarios

Présenter un tableau comparatif plutôt qu'une série de rapports :

| Scénario | Q pointe à l'exutoire | Volume rejeté | Nœuds en débordement | Volume débordé | Niveau max critique |
|---|---|---|---|---|---|
| Existant | | | | | |
| Projeté sans mesure | | | | | |
| Projeté avec contrôle | | | | | |

**Ne changer qu'une variable à la fois** entre deux scénarios, sinon l'effet observé n'est pas
attribuable. Nommer explicitement ce qui diffère entre chaque paire de scénarios.

## 10. Limites à déclarer dans un rapport

Le modèle est une représentation simplifiée. À déclarer systématiquement : discrétisation
retenue et son effet, paramètres non calibrés et leur origine, condition limite aval et sa
justification, hypothèses sur les apports externes, absence de représentation de certains
phénomènes (neige, glace, obstruction, apports parasites), et incertitude sur les données
d'entrée (plans tels que construits non vérifiés, relevés partiels).

Un rapport de modélisation sans section « limites et hypothèses » n'est pas défendable.
