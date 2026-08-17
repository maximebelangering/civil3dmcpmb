# Drainage et gestion des eaux pluviales

Démarche de résolution. Pour les calculs, voir `hydrologie.md` (débits, volumes) et
`hydraulique.md` (capacités, ouvrages de contrôle).

---

## 1. Démarche en dix étapes

Face à un problème de drainage — accumulation d'eau, refoulement, érosion, plainte de
riverain, exigence municipale — dérouler les dix étapes dans l'ordre. **Ne pas sauter à la
solution** : la majorité des problèmes de drainage mal résolus le sont parce que l'exutoire
ou le chemin d'écoulement réel n'a jamais été identifié.

1. **Identifier la zone contributive** — d'où vient l'eau, réellement ? Délimiter le bassin
   à partir de la topographie, pas de la limite de propriété. Inclure les apports externes :
   terrains voisins, chaussées en amont, toitures, débordements d'un autre réseau.
2. **Déterminer les chemins d'écoulement** — en surface et en conduite. Tracer le
   cheminement réel, y compris quand le réseau est saturé.
3. **Identifier les points bas** — et surtout ceux **sans exutoire** (cuvettes fermées). Un
   point bas sans issue est une inondation en attente.
4. **Identifier les exutoires** — où l'eau sort-elle du système ? Quelle est la capacité du
   récepteur ? Peut-il refouler ?
5. **Déterminer les débits** — par récurrence, pour le réseau mineur et le réseau majeur.
6. **Vérifier les capacités** — conduites, fossés, ponceaux, puisards et grilles, ouvrages de
   contrôle, exutoire. Identifier le **maillon le plus faible** : c'est lui qui gouverne.
7. **Analyser les contraintes** — élévations imposées, services existants, emprise
   disponible, servitudes, propriété des terrains, milieux sensibles, arbres, exigences
   d'approbation.
8. **Proposer plusieurs solutions** — au moins deux, idéalement trois, incluant les options
   non structurales (réaménagement du terrain, contrôle à la source) et non seulement
   l'augmentation de diamètre.
9. **Comparer les solutions** — tableau de la Méthode 5 du `SKILL.md`.
10. **Recommander** — avec justification, conditions de validité, et ce qui reste à vérifier.

## 2. Critères d'évaluation

Toute solution de drainage se juge sur neuf axes, pas seulement sur la capacité hydraulique :

| Critère | Question à poser |
|---|---|
| **Sécurité** | Profondeur et vitesse d'eau en surface, risque pour les piétons et les véhicules, sécurité des talus et des ouvrages |
| **Entretien** | Qui entretient ? À quelle fréquence ? Avec quel accès ? Une solution non entretenue est une solution qui échoue |
| **Constructibilité** | Réalisable avec les moyens usuels, dans l'emprise disponible, sans interrompre les services |
| **Coût** | Immobilisation **et** cycle de vie — les deux, séparément |
| **Réglementation** | Conforme aux critères de l'autorité compétente et aux exigences environnementales ; approbation obtenable |
| **Résilience** | Comportement au-delà de l'événement de conception ; défaillance progressive plutôt que brutale |
| **Refoulement** | Risque de refoulement vers les bâtiments ; niveau critique par rapport aux planchers les plus bas |
| **Surcharge** | Effet sur l'aval — ne pas déplacer le problème chez le voisin |
| **Érosion** | Vitesses de sortie, protection des exutoires, stabilité des talus et du lit récepteur |

## 3. Ne pas déplacer le problème

Vérification obligatoire à chaque proposition : **quel est l'effet sur l'aval ?**

Augmenter la capacité d'une conduite accélère l'évacuation et **augmente le débit de pointe à
l'aval**. Si l'aval est déjà à capacité, la solution transfère l'inondation d'un point à un
autre — et engage la responsabilité de celui qui l'a conçue.

Toujours vérifier : capacité de l'aval après intervention, débit rejeté par rapport au débit
autorisé, effet cumulatif avec les autres développements du secteur, et propriété des
terrains recevant l'écoulement.

## 4. Contrôle à la source

À considérer avant d'augmenter les diamètres, et souvent exigé par l'autorité compétente :

toitures vertes, citernes et barils, pavage perméable, tranchées et puits d'infiltration,
noues et fossés engazonnés, jardins de pluie, bassins secs et humides, marais filtrants,
déconnexion des gouttières, réduction de l'imperméabilisation.

Pour chaque mesure d'infiltration, vérifier — c'est là que ces solutions échouent :

- **Perméabilité réelle du sol** et niveau de la nappe (donnée géotechnique, pas une
  hypothèse) ;
- **Colmatage** dans le temps, et donc régime d'entretien ;
- **Comportement en hiver** — gel, sel de déglaçage, accumulation de neige ;
- **Proximité des fondations** et risque d'infiltration vers les sous-sols ;
- **Qualité de l'eau infiltrée** et protection de la nappe ;
- **Propriété et responsabilité de l'entretien** à long terme — une mesure sur terrain privé
  suppose un mécanisme contractuel de pérennité.

## 5. Réseau mineur et réseau majeur

| | Réseau mineur | Réseau majeur |
|---|---|---|
| Constitué de | conduites, puisards, regards | rues, fossés, servitudes, surfaces |
| Prend en charge | l'événement courant | l'excédent, l'événement rare |
| Conçu pour | une récurrence faible | une récurrence élevée |
| Critère | capacité de conduite | profondeur et vitesse d'eau tolérables en surface, protection des bâtiments |

**Les deux doivent être conçus et vérifiés.** Une conception qui ne traite que le réseau
mineur est incomplète : c'est le comportement du réseau majeur qui détermine les dommages
réels lors d'un événement extrême, et donc l'exposition du client.

Vérifications propres au réseau majeur : le cheminement de surface existe-t-il réellement et
est-il continu jusqu'à un exutoire ? Quelle est la profondeur d'eau maximale à la rue ? Les
seuils des bâtiments sont-ils au-dessus ? Y a-t-il des cuvettes fermées sur le parcours ? Les
servitudes de drainage nécessaires sont-elles établies ?

## 6. Diagnostic d'un problème existant

Quand le problème est déjà survenu, chercher la cause avant de concevoir la correction. Les
causes les plus fréquentes, à écarter méthodiquement :

- **capacité insuffisante** de la conduite, du fossé ou du ponceau ;
- **obstruction** — sédiments, racines, débris, glace, écrasement, conduite effondrée ;
- **pente inversée ou nulle** — souvent un tassement postérieur à la construction ;
- **raccordement manquant, erroné ou inversé** ;
- **exutoire noyé** par le récepteur ;
- **apport non prévu** — développement en amont, raccordement clandestin, drain agricole ;
- **captage insuffisant en surface** — puisards trop espacés, grilles obstruées, dépression
  de chaussée mal positionnée ;
- **point bas sans exutoire** créé par un aménagement postérieur.

Vérifications terrain à demander : relevé topographique des élévations réelles, inspection
télévisée des conduites, essai de fumée ou de colorant pour tracer les raccordements,
observation pendant un événement pluvieux réel, historique des plaintes et des interventions
d'entretien.

> Un diagnostic fondé uniquement sur les plans « tels que construits » est fragile : ces
> plans peuvent différer de la réalité. Le dire explicitement et recommander la vérification
> terrain.

## 7. Données requises

Avant de conclure sur un problème de drainage :

topographie existante à une précision suffisante ; plans des réseaux existants et leur degré
de fiabilité ; niveaux d'eau au récepteur, y compris en crue ; rapport géotechnique (sol,
nappe, perméabilité) ; critères de conception de l'autorité compétente ; récurrences exigées ;
débit de rejet autorisé ; limites de propriété et servitudes existantes ; historique des
événements et des plaintes ; développements projetés en amont et en aval.

Toute donnée absente de cette liste et nécessaire à la conclusion : `DONNÉE MANQUANTE`, avec
la raison de sa nécessité.
