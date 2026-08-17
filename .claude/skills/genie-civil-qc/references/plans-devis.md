# Revue de plans et devis, extraction documentaire

Revue structurée et détection d'incohérences. Pour la matrice de revue et l'échelle de
gravité, voir la Méthode 3 du `SKILL.md`.

---

## 1. Règle de couverture

**Ne jamais se limiter aux premières pages.** Un devis de 200 pages contient ses clauses
critiques réparties sur l'ensemble ; les conditions particulières et les addendas modifient
souvent des clauses situées ailleurs dans le document. Parcourir l'intégralité avant de
conclure, et le dire si ce n'est pas possible.

Si un document est fourni partiellement, l'écrire explicitement : *« Revue effectuée sur les
pages X à Y seulement — les conclusions ne couvrent pas le reste du document. »*

## 2. Revue des plans

| Objet | À vérifier |
|---|---|
| **Cotes** | complétude, cohérence entre vues, chaîne de cotes qui ferme, unités |
| **Élévations** | radiers, couronnes, terrain existant et projeté, seuils de bâtiments, cohérence plan/profil |
| **Pentes** | valeur, sens, cohérence avec les élévations affichées aux extrémités |
| **Diamètres et matériaux** | cohérence avec le devis et le bordereau, disponibilité réelle du produit |
| **Détails types** | présents, référencés au bon endroit, applicables au cas réel |
| **Raccordements** | à l'existant, entre phases, entre disciplines |
| **Cohérence entre vues** | plan, profil, coupes et détails doivent dire la même chose |
| **Conflits** | croisements de réseaux, dégagements, empiètements (voir `reseaux.md`) |
| **Légendes et symboles** | complets et utilisés de façon uniforme |
| **Échelles et nord** | indiqués, cohérents entre feuilles |
| **Révisions** | indice à jour, nuage de révision, table des révisions cohérente |
| **Limites** | emprises, servitudes, limites de propriété, limites de contrat |

**Vérification la plus rentable** : recalculer les pentes à partir des élévations affichées.
`(élévation amont − élévation aval) / longueur` doit redonner la pente indiquée. L'écart
révèle immédiatement une élévation modifiée sans mise à jour de l'étiquette — le défaut le
plus fréquent et l'un des plus coûteux en chantier.

**Deuxième vérification la plus rentable** : comparer les élévations aux croisements entre la
vue en plan et le profil. Les deux vues divergent silencieusement lors des modifications.

## 3. Revue des devis

| Objet | À vérifier |
|---|---|
| **Matériaux** | spécifications complètes, produits réellement disponibles, équivalences permises |
| **Méthodes d'exécution** | réalistes, compatibles avec les contraintes du site |
| **Tolérances** | mesurables, atteignables, cohérentes entre articles |
| **Essais et contrôle** | quels essais, quelle fréquence, qui paie, qui exécute, critère d'acceptation |
| **Exigences de construction** | séquence, contraintes horaires, maintien de la circulation, accès |
| **Modalités de paiement** | unité de mesure, méthode de mesurage, ce qui est inclus ou exclu |
| **Responsabilités** | entrepreneur, surveillant, professionnel, propriétaire, services publics |
| **Garanties** | durée, portée, point de départ |
| **Conditions particulières** | elles priment souvent sur les clauses générales — les lire en premier |

**Piège du mesurage** : un article payé au mètre linéaire d'excavation qui ne précise pas si
le remblai, le blindage et la gestion des eaux sont inclus produira une réclamation. Vérifier
que chaque article du bordereau décrit sans ambiguïté ce qui est inclus dans son prix.

## 4. Cohérence entre documents

C'est le cœur d'une revue utile. Vérifier systématiquement les quatre croisements :

```
Plans  ↔  Devis          diamètres, matériaux, détails, méthodes
Plans  ↔  Bordereau      articles présents au plan mais absents du bordereau (et l'inverse)
Devis  ↔  Bordereau      unités de mesure, description, ce qui est inclus
Plans/Devis ↔ Rapports   hypothèses de conception vs recommandations géotechniques et hydrologiques
```

Quand une incohérence est trouvée, l'écrire avec le marqueur littéral :

```
CONTRADICTION PLAN/DEVIS
Plan  : feuille C-102, conduite pluviale 375 mm béton
Devis : article 3.2.4, conduites pluviales en PVC DR-35
Effet : diamètre intérieur, rugosité et capacité diffèrent ; le calcul hydraulique et
        le prix unitaire sont affectés.
Résolution proposée : confirmer le matériau retenu auprès du concepteur et harmoniser
        les deux documents ; refaire la vérification de capacité si le matériau change.
```

**Ne pas trancher soi-même** quel document a raison : établir quel document a préséance selon
la clause d'interprétation du contrat, et le signaler.

## 5. Ordre de préséance

La plupart des contrats de construction établissent un ordre de préséance entre documents
(addendas, conditions particulières, devis, plans, etc.). **Le trouver et le citer** avant de
résoudre une contradiction — c'est lui qui détermine la réponse, pas le jugement technique.

Si la clause de préséance n'est pas fournie : `DONNÉE MANQUANTE`, et signaler que la
résolution de la contradiction en dépend.

## 6. Extraction de quantités

Démarche :

1. Lister les articles du bordereau avec leur unité de mesure.
2. Pour chaque article, identifier la source de la quantité au plan.
3. Recalculer indépendamment — ne pas reprendre la quantité affichée.
4. Comparer et expliquer chaque écart.
5. Vérifier qu'aucun article du plan n'est absent du bordereau, et inversement.

Pièges fréquents : unités incohérentes (m vs m² vs m³) ; quantités qui se recoupent (une
excavation comptée à la fois dans un article de tranchée et dans un article de terrassement) ;
foisonnement et compaction non appliqués ; pertes et chutes ; travaux inclus dans un prix
global mais aussi payés à l'unité ; quantités provisoires vs fermes ; articles à taux
horaire sans quantité prévisionnelle.

Présenter le résultat en tableau : `Article | Unité | Quantité au bordereau | Quantité
recalculée | Écart | Commentaire`.

## 7. Comparaison de versions

Quand deux émissions d'un même document sont fournies :

1. Vérifier les indices de révision et les dates.
2. Lire la table des révisions — puis **la vérifier**, elle est souvent incomplète.
3. Comparer article par article ou feuille par feuille.
4. Distinguer les changements **de forme** (numérotation, formulation) des changements **de
   fond** (quantité, matériau, élévation, exigence, responsabilité).
5. Pour chaque changement de fond : quel est l'effet sur le coût, l'échéancier, la conception
   et la conformité ?

Signaler particulièrement les changements **non identifiés par un nuage de révision** : ce
sont ceux qui échappent aux soumissionnaires et génèrent des réclamations.

## 8. Livrable d'une revue

```
1. Portée de la revue      documents examinés, versions, dates, et ce qui n'a PAS été examiné
2. Résumé                  nombre de constats par gravité, et les 🔴 en une ligne chacun
3. Matrice de constats     Élément | Observation | Gravité | Impact | Action recommandée
4. Contradictions          chacune au format du §4
5. Données manquantes      ce qu'il faut obtenir pour compléter la revue
6. Questions au concepteur les points à clarifier avant d'aller plus loin
7. Niveau de confiance     🟢 / 🟡 / 🔴 avec justification
```

Le bloc **1. Portée** est essentiel : il délimite ce que la revue couvre et protège contre
l'interprétation qu'un document non examiné a été validé.
