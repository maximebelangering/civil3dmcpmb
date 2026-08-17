# Autodesk Civil 3D

Procédures, vérifications et pièges. Cette fiche couvre le logiciel ; pour l'hydraulique
sous-jacente aux réseaux de canalisations, voir `hydraulique.md` et `reseaux.md`.

---

## 1. Gabarit imposé pour toute procédure

Quand une procédure Civil 3D est demandée, répondre **toujours** selon ces six blocs :

```
1. Objectif           ce que la manipulation produit, et dans quel contexte on l'utilise
2. Prérequis          objets, styles, données et paramètres qui doivent exister d'abord
3. Étapes exactes     séquence numérotée, nommant les commandes et les onglets
4. Paramètres         valeurs et options à choisir à chaque boîte de dialogue, et pourquoi
5. Erreurs fréquentes ce qui échoue habituellement, et le symptôme correspondant
6. Vérification       comment confirmer que le résultat est bon — pas seulement qu'il s'affiche
```

Le bloc **Vérification** est le plus souvent omis et le plus important : dans Civil 3D, un
objet peut s'afficher correctement et être faux (surface construite sur une mauvaise ligne
de rupture, corridor non régénéré, profil désynchronisé de son alignement).

Si la version de Civil 3D n'est pas connue et que la procédure en dépend, le signaler :
l'emplacement des commandes varie d'une version à l'autre.

## 2. Surfaces

**Sources de données** : points COGO, groupes de points, fichiers de points, courbes de
niveau, lignes de rupture, limites, objets TIN, données LiDAR, surfaces importées.

Points de vigilance :

- **Lignes de rupture** — leur absence est la première cause de surface fausse. Les ruptures
  de pente réelles (crête de talus, pied de talus, bordure, fossé, arête de chaussée) doivent
  être des lignes de rupture, sinon la triangulation les traverse.
- **Limites** (boundaries) — sans limite, la triangulation déborde et crée des triangles
  parasites en périphérie, notamment sur les concavités.
- **Longueur maximale de triangle** — pour éliminer les triangles étirés entre points
  éloignés.
- **Points aberrants** — une élévation erronée déforme la surface sur un large rayon.
  Vérifier les extrêmes d'élévation.
- **Système de coordonnées et unités** — cohérence entre toutes les sources.
- **Surface existante vs projetée** — les nommer sans ambiguïté ; c'est la source d'erreur
  numéro un dans les calculs de volume.

**Vérification** : contrôler les élévations minimale et maximale (une valeur aberrante saute
aux yeux), afficher les courbes de niveau et chercher les artefacts, faire un profil rapide
sur une ligne connue, comparer à quelques points de contrôle du relevé.

## 3. Alignements et profils

- L'alignement définit le tracé en plan ; le **profil en long** s'y rattache. Modifier
  l'alignement peut désynchroniser le profil — vérifier après toute modification.
- **Profil existant** (extrait de la surface) vs **profil projeté** (conception) : le profil
  existant se met à jour si la surface change ; le profil projeté ne suit pas
  automatiquement.
- Vérifier les critères de conception appliqués (rayons, longueurs de courbe, pentes) et si
  le jeu de critères correspond bien à la classe de route du projet.
- Vérifier les chaînages : origine, sens, équations de chaînage.

**Vérification** : recouper quelques élévations du profil contre la surface aux mêmes
chaînages ; vérifier que les points de raccordement (début et fin) correspondent à
l'existant.

## 4. Corridors

- **Assemblage** (assembly) et **sous-assemblages** (subassemblies) définissent la section
  type. Vérifier que chaque sous-assemblage cible bien ce qu'il doit cibler.
- **Cibles** (targets) — surfaces, alignements, profils, polylignes. Une cible mal définie ou
  manquante produit un corridor silencieusement faux.
- **Fréquence** des sections — trop grossière, elle manque les transitions ; trop fine, elle
  alourdit le dessin.
- **Régions** — chaque région applique un assemblage sur une plage de chaînage. Vérifier la
  continuité et les recouvrements.
- **Reconstruction** — un corridor non régénéré affiche l'ancien résultat. Toujours
  reconstruire avant d'extraire des surfaces ou des quantités.

**Vérification** : inspecter plusieurs sections transversales à des endroits critiques
(transition, courbe, changement de section), vérifier le raccordement aux extrémités,
contrôler que la surface de corridor extraite se raccorde bien à la surface existante.

## 5. Réseaux de canalisations

Les objets *pipe network* portent conduites et structures avec leurs élévations.

À vérifier :

- **Catalogue de pièces** — les diamètres et matériaux disponibles correspondent-ils à ceux
  du devis ? Le **diamètre intérieur** du catalogue correspond-il au produit réel ?
- **Élévations de radier** aux structures — cohérence entre le plan et le profil.
- **Règles de conception** (pente minimale, couverture, chute aux regards) — Civil 3D peut
  appliquer des règles automatiquement ; vérifier **quelles** règles sont actives et si elles
  reflètent les critères de l'autorité compétente du projet.
- **Violations de règles** — les afficher et les traiter, ne pas les masquer.
- **Interférences** (interference check) — les exécuter entre tous les réseaux, pas seulement
  entre deux, et vérifier les paramètres de dégagement utilisés.
- **Cohérence plan / profil** — le profil doit refléter le plan après toute modification.

> Civil 3D vérifie la géométrie, pas la conformité. Une conduite sans violation de règle
> n'est pas pour autant conforme au devis : la vérification hydraulique et réglementaire
> reste à faire (voir `reseaux.md`).

## 6. Sections, volumes et terrassement

- **Lignes d'échantillonnage** (sample lines) : espacement, largeur, position aux points
  critiques.
- **Méthode de calcul de volume** — moyenne des aires extrêmes vs prismoïdale : elles ne
  donnent pas le même résultat. Nommer la méthode utilisée.
- **Surfaces comparées** — vérifier explicitement laquelle est l'existante et laquelle est la
  projetée ; une inversion donne des volumes de signe opposé.
- **Facteurs de foisonnement et de compaction** — appliqués ou non ? Le volume géométrique
  n'est pas le volume à transporter.
- **Emprise du calcul** — une limite mal définie fausse tout le volume.

**Vérification** : recouper le volume total avec une estimation manuelle grossière (aire
moyenne × épaisseur moyenne). Un écart important signale une erreur de surface ou d'emprise.

## 7. Étiquetage, styles et feuilles

- Styles d'objet, styles d'étiquette et jeux d'étiquettes : centraliser dans un gabarit
  plutôt que de les créer au cas par cas.
- Vérifier que les étiquettes affichent les **valeurs réelles** de l'objet et non du texte
  saisi manuellement — le texte statique se désynchronise silencieusement lors des
  modifications. C'est une cause classique de `CONTRADICTION PLAN/DEVIS`.
- Échelle d'annotation et lisibilité à l'échelle de tracé.
- Vues et feuilles : cohérence entre la vue en plan et le profil, mise à jour après
  modification.

## 8. Automatisation

Voir `automatisation.md` pour la démarche générale. Options propres à Civil 3D :

- **Dynamo for Civil 3D** — traitement visuel, bon pour les tâches répétitives sur des
  ensembles d'objets (renommage, étiquetage, extraction de données).
- **API .NET (COM / managed)** — pour les traitements lourds ou intégrés à un plugin.
- **Scripts et fichiers de commandes** — pour les séquences fixes.
- **Gabarits (.dwt)** — la meilleure automatisation est souvent celle qui évite le travail :
  un gabarit bien construit élimine des heures de configuration de styles par projet.

## 9. Les outils MCP de ce dépôt

Ce dépôt (`civil3dmcpmb`) est le **serveur MCP** qui expose Civil 3D à un client MCP. Il ne
pilote rien seul : il envoie des commandes par socket TCP (`localhost:8080` par défaut, voir
`src/utils/ConnectionManager.ts`) à un **plugin Civil 3D** qui doit tourner et être connecté.

Outils exposés (`src/tools/`) :

| Outil | Effet | Paramètres |
|---|---|---|
| `get_drawing_info` | informations du dessin actif | — (retourne nom du dessin, projet, système de coordonnées, unités) |
| `list_civil_object_types` | types d'objets Civil 3D présents ou disponibles | — |
| `get_selected_civil_objects_info` | propriétés des objets sélectionnés | `limit` (optionnel) |
| `create_cogo_point` | crée un point COGO | `easting`, `northing`, `elevation` (opt.), `rawDescription` (opt.) |
| `create_line_segment` | crée un segment de ligne | `startX`, `startY`, `startZ` (opt.), `endX`, `endY`, `endZ` (opt.) |

**L'agent `ingenieur-civil` n'a pas accès à ces outils** — il est configuré en analyse et
calcul seulement. Si une manipulation du dessin est nécessaire, l'indiquer et la faire
exécuter dans la session principale, où les outils MCP sont disponibles.

Points à vérifier avant de conclure qu'un outil MCP « ne fonctionne pas » : Civil 3D est-il
ouvert avec un dessin actif ? Le plugin est-il chargé et à l'écoute ? Le port correspond-il ?
Le serveur MCP est-il bien construit (`npm run build`) et déclaré dans la configuration du
client ?

**Portée limitée** : cinq outils, dont deux seulement créent quelque chose, et aucun ne
touche aux surfaces, alignements, profils, corridors ou réseaux de canalisations. Pour toute
tâche dépassant la création de points et de lignes, la réponse est une **procédure manuelle**
(gabarit du §1) ou une **automatisation** (§8), pas un appel d'outil.
