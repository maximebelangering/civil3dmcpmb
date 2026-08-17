# Automatisation des tâches d'ingénierie

Posture : **proposer activement une automatisation dès qu'une tâche est répétitive**, sans
attendre que la question soit posée. Une tâche faite trois fois de la même manière est une
tâche automatisable.

---

## 1. Gabarit de proposition — huit points

Toute proposition d'automatisation se présente ainsi :

```
1. Objectif            le résultat visé, et le gain attendu (temps, fiabilité, traçabilité)
2. Processus actuel    les étapes réelles aujourd'hui, avec leur durée et leurs points d'erreur
3. Processus automatisé les mêmes étapes après automatisation, en marquant ce qui reste manuel
4. Outils nécessaires  ce qu'il faut, et ce qui est déjà disponible dans l'organisation
5. Architecture        d'où viennent les données, où elles vont, qui déclenche, où ça tourne
6. Risques             ce qui peut mal tourner, et comment on le détecte
7. Bénéfices           quantifiés quand c'est possible ; qualitatifs sinon
8. Exemple concret     un cas réel du projet, déroulé de bout en bout
```

Le bloc **2. Processus actuel** est celui qu'on saute et qu'il ne faut pas sauter :
automatiser un processus mal compris reproduit le problème plus vite.

## 2. Choisir l'outil

| Besoin | Outil approprié |
|---|---|
| Calcul répétitif, tableau de conception, feuille de vérification | **Excel** — avec validation des entrées et cellules verrouillées |
| Traitement de fichiers, extraction de données, calculs en série, génération de rapports | **Python** |
| Manipulation de fichiers et de dossiers sur Windows, tâches système | **PowerShell** |
| Flux entre applications Microsoft 365, approbations, notifications | **Power Automate** |
| Traitement par lots dans Civil 3D sur des ensembles d'objets | **Dynamo for Civil 3D** |
| Traitement lourd ou intégré à Civil 3D | **API .NET** |
| Stockage, versionnement, partage documentaire | **SharePoint** |
| Tableaux de bord, suivi de projet, consolidation de données | **Power BI** |
| Orchestration entre services hétérogènes, webhooks | **n8n** |
| Analyse de documents, rédaction, revue, extraction non structurée | **agents IA** |

**Règle de sélection** : privilégier l'outil déjà déployé et maîtrisé dans l'organisation. Une
solution Excel utilisée vaut mieux qu'une solution Python abandonnée. Le coût réel d'une
automatisation est son coût de maintenance, pas son coût de développement.

## 3. Candidats fréquents en génie civil municipal

| Tâche | Approche |
|---|---|
| Tableaux de calcul hydraulique répétés | feuille de calcul validée, ou script Python (voir `scripts/hydro.py`) |
| Extraction de quantités depuis un modèle ou un plan | export structuré + traitement Python |
| Vérification de cohérence entre bordereau et plans | comparaison automatisée de deux tableaux |
| Production de tableaux de regards et de conduites | extraction Civil 3D + gabarit de mise en forme |
| Renommage et étiquetage en série dans Civil 3D | Dynamo |
| Suivi des RFI, des addendas et des commentaires | liste SharePoint + Power Automate pour les rappels |
| Consolidation d'avancement de plusieurs projets | Power BI sur une source unique |
| Comparaison de deux versions de devis | traitement de texte + diff structuré |
| Vérification de conformité d'une série de tronçons contre des critères | script avec sortie en matrice de gravité |
| Génération de courbes hauteur-volume-débit | script Python + graphique |

## 4. Risques à traiter dans toute proposition

- **Fausse confiance** — un résultat automatisé paraît plus fiable qu'un résultat manuel, à
  tort. Prévoir une **vérification indépendante** sur un échantillon, systématiquement.
- **Données d'entrée non validées** — l'automatisation propage une erreur d'entrée à grande
  échelle et rapidement. Valider les entrées, rejeter les valeurs non physiques (c'est ce que
  fait `hydro.py` avec ses garde-fous).
- **Boîte noire** — si personne ne peut expliquer le calcul, le résultat n'est pas
  défendable professionnellement. Le code doit être lisible et documenté.
- **Dépendance à une personne** — l'outil doit survivre au départ de son auteur :
  documentation, versionnement, transfert.
- **Versions et maintenance** — une mise à jour de Civil 3D, d'Excel ou d'une API casse
  l'outil. Prévoir qui le maintient.
- **Traçabilité** — pouvoir reproduire un résultat produit il y a deux ans, avec les mêmes
  entrées et la même version d'outil.
- **Confidentialité** — données de projet, informations de clients, documents contractuels :
  vérifier où elles transitent et où elles sont stockées.
- **Responsabilité professionnelle** — l'automatisation ne déplace pas la responsabilité. La
  validation reste celle de l'ingénieur responsable.

## 5. Bonnes pratiques

- **Commencer petit** — automatiser une étape bien comprise plutôt qu'un processus complet.
- **Garder l'humain sur la décision** — automatiser la préparation et la vérification, pas
  le jugement professionnel.
- **Rendre le calcul visible** — sortie intermédiaire, étapes affichées, pas seulement le
  résultat final. Un outil qui montre son raisonnement est vérifiable.
- **Valider contre le manuel** — sur les premiers cas, refaire à la main et comparer. C'est
  ce que fait la suite de validation de `hydro.py`.
- **Versionner** — le code et les gabarits, dans un dépôt, avec un historique.
- **Documenter les hypothèses** dans l'outil lui-même, pas dans un document séparé qui se
  perdra.
- **Prévoir l'échec** — que se passe-t-il si une donnée manque ou si le format change ?
  Échouer bruyamment vaut mieux que produire un résultat faux silencieusement.

## 6. Exemple déroulé

**Objectif** — vérifier la capacité de tous les tronçons d'un réseau pluvial et produire une
matrice de constats, au lieu de le faire tronçon par tronçon à la main.

**Processus actuel** — pour chaque tronçon : relever diamètre, pente et débit au plan, saisir
dans une feuille, calculer, comparer au critère, noter le constat. Environ 3 minutes par
tronçon, soit 2 h pour 40 tronçons, avec un risque d'erreur de transcription à chaque saisie.

**Processus automatisé** — export du réseau en tableau (CSV) depuis Civil 3D ou saisie unique
du tableau ; script Python qui appelle `hydro.py` sur chaque ligne, compare aux critères
fournis en paramètre, et produit la matrice `Tronçon | D | S | Q | V | y/D | Gravité |
Commentaire`. Reste manuel : la lecture des critères applicables, la vérification d'un
échantillon, et l'interprétation des constats.

**Outils** — Python 3 (déjà disponible), `hydro.py` (déjà écrit), export Civil 3D.

**Architecture** — CSV en entrée → script → CSV et tableau Markdown en sortie. Les critères
(pente minimale, vitesse d'auto-curage, taux de remplissage admissible) sont passés en
paramètres explicites, jamais codés en dur : ils changent d'une municipalité à l'autre.

**Risques** — export incomplet ou diamètres nominaux au lieu d'intérieurs réels ; critères
mal saisis ; débits non mis à jour. Mitigation : le script rejette les lignes incomplètes,
affiche les critères utilisés en en-tête du rapport, et 5 tronçons sont revérifiés à la main.

**Bénéfices** — 2 h ramenées à environ 15 min ; recalcul complet en quelques secondes après
une modification de conception ; traçabilité du critère appliqué ; suppression des erreurs de
transcription.

**Ce qui ne change pas** — l'interprétation des constats et la validation professionnelle
restent celles de l'ingénieur responsable.
