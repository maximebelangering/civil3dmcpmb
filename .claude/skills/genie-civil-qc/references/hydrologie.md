# Hydrologie

Estimation des débits et des volumes. Les **récurrences de conception**, les **coefficients
de ruissellement imposés** et les **débits de rejet autorisés** viennent des critères de
l'autorité compétente — jamais de la mémoire.

Module de calcul : `scripts/hydro.py` (méthode rationnelle, coefficient pondéré, Kirpich,
volume de rétention préliminaire).

---

## 1. Méthode rationnelle

```
Q = C · i · A / 360          [Q en m³/s, i en mm/h, A en ha]
```

Le facteur 360 assure la conversion mm/h × ha → m³/s.

**Trois hypothèses, souvent oubliées :**

1. L'intensité `i` est **uniforme sur tout le bassin** et **constante pendant une durée égale
   au temps de concentration**.
2. Le débit de pointe survient quand **tout le bassin contribue simultanément**, donc à
   t = tc.
3. La relation pluie-débit est **linéaire** — C est constant, indépendant de l'intensité et
   de l'humidité antécédente.

Ces hypothèses limitent la méthode aux **petits bassins** (usage courant : quelques dizaines
d'hectares au plus, seuil à confirmer avec les critères applicables). Au-delà, passer à un
modèle d'hydrogramme (voir `pcswmm.md`).

**Piège du bassin partiel** : lorsqu'une partie du bassin est très imperméable et proche de
l'exutoire, le débit de pointe peut provenir de cette sous-portion seule, avec un tc plus
court et donc une intensité plus forte. Vérifier le scénario « sous-bassin critique » en plus
du scénario « bassin complet », et retenir le plus grand des deux.

**La méthode rationnelle donne un débit de pointe, pas un volume.** Elle ne suffit pas à
dimensionner une rétention (voir §6).

## 2. Coefficient de ruissellement

Pondération par les aires :

```
C_pondéré = Σ(Cᵢ · Aᵢ) / Σ Aᵢ
```

Le coefficient dépend de la nature de la surface, de la pente, du type de sol et de la
récurrence considérée — **plusieurs jeux de critères municipaux majorent C pour les fortes
récurrences**, le sol étant alors saturé. Vérifier si le devis ou les critères applicables
imposent cette majoration.

Décomposer systématiquement le bassin par type de surface : toitures, stationnements et
chaussées, trottoirs, espaces gazonnés, espaces boisés, surfaces perméables aménagées.
Documenter chaque aire et sa source (plan d'aménagement, relevé, orthophoto).

> Ne jamais reprendre un C d'un autre projet sans vérifier qu'il correspond à la même
> autorité compétente, à la même récurrence et au même type de surface.

## 3. Temps de concentration

Le temps que met l'eau à parcourir le plus long chemin d'écoulement, du point hydrauliquement
le plus éloigné jusqu'à l'exutoire.

**Kirpich (version SI)** :

```
tc = 0,0195 · L^0,77 · S^(−0,385)          [tc en min, L en m, S en m/m]
```

Formule empirique établie sur de petits bassins **ruraux** à écoulement en rigole. En milieu
urbanisé elle **sous-estime généralement tc** — donc surestime i, donc surestime Q, ce qui
est conservateur pour une conduite mais **non conservateur pour un volume de rétention**.

**Approche par décomposition** (plus défendable en milieu urbain) : additionner les temps de
parcours des segments successifs du cheminement.

```
tc = t_ruissellement_de_surface + t_rigole/fossé + t_conduite
```

où le temps de parcours d'un segment est `t = L / V`, V venant de Manning appliqué au segment.

**Contrôles** : comparer au moins deux méthodes et expliquer l'écart. Vérifier que le
cheminement retenu est bien le plus long **en temps**, pas le plus long en distance — un
long parcours en conduite rapide peut être plus court en temps qu'un court parcours en
surface. Vérifier si un tc minimal est imposé par les critères applicables.

## 4. Courbes IDF

L'intensité se lit sur la courbe **Intensité-Durée-Fréquence** de la station représentative,
à la durée = tc et à la récurrence de conception.

À vérifier et documenter :

- Quelle **station** ? Sa distance et sa représentativité par rapport au site.
- Quelle **source et quelle édition** ? Les courbes sont révisées ; une version périmée est
  une non-conformité potentielle.
- Un **facteur de majoration pour les changements climatiques** est-il exigé par l'autorité
  compétente ? Si oui, lequel et sur quelles récurrences ?
- Les **récurrences de conception** applicables : réseau mineur, réseau majeur, ouvrage de
  rétention, surverse de sécurité — elles diffèrent, et chacune vient des critères municipaux.

> `DONNÉE MANQUANTE` est la bonne réponse si la station, l'édition des courbes ou la
> récurrence exigée n'est pas fournie. Ne pas inventer une intensité.

## 5. Hydrogrammes

Quand la méthode rationnelle ne suffit plus (bassin étendu, rétention à dimensionner,
plusieurs sous-bassins avec des tc différents, ouvrage en série), passer à un hydrogramme.

Éléments à définir : pluie de conception (hyétogramme), distribution temporelle, pertes
initiales et infiltration, transformation pluie-débit, propagation dans le réseau.

Chaque choix doit être déclaré et justifié — le résultat en dépend fortement.

## 6. Rétention et laminage

**Principe** : le bassin stocke la différence entre le débit entrant et le débit sortant
autorisé.

```
dV/dt = Q_entrant(t) − Q_sortant(h)
```

Le débit sortant dépend de la **charge h** dans le bassin, elle-même fonction du volume
stocké : c'est un problème couplé, qui se résout par **routage** à travers la courbe
hauteur-volume-débit de l'ouvrage.

**Méthode préliminaire** (`hydro.volume_retention`) : `V = (Q_e − Q_s) · durée`, à débits
constants. Elle donne un ordre de grandeur pour un prédimensionnement. **Elle ne remplace
pas un laminage réel** et ne doit jamais servir au dimensionnement final : elle ignore la
montée de la charge sur l'ouvrage de sortie et la forme de l'hydrogramme.

**Durée critique** : le volume maximal ne correspond pas nécessairement à la pluie la plus
intense. Une pluie longue et modérée génère souvent un volume supérieur à une pluie courte
et violente. **Tester plusieurs durées** et retenir l'enveloppe.

À vérifier sur tout ouvrage de rétention :

| Élément | Question |
|---|---|
| Débit de rejet autorisé | Quelle est la valeur exigée, et sur quelle base — débit préaménagement, débit unitaire imposé, capacité du récepteur ? |
| Volume utile | Entre quels niveaux — radier, niveau permanent, niveau de surverse ? |
| Courbe H-V | Est-elle issue de la géométrie réelle du bassin ou d'une approximation ? |
| Ouvrage de sortie | Contrôle courant, surverse de sécurité, transition entre les deux |
| Obstruction | Que se passe-t-il si l'orifice se bouche ? Y a-t-il une voie de sécurité ? |
| Surverse d'urgence | Où va l'eau au-delà de l'événement de conception, et quel dommage cause-t-elle ? |
| Sécurité | Pentes de talus, profondeur d'eau, clôture, accès |
| Entretien | Accès véhicule, sédimentation, fréquence de curage, qui en est responsable |
| Vidange | Temps de vidange — trop long nuit à la disponibilité du volume pour l'événement suivant |

## 7. Scénarios à présenter

Une analyse hydrologique complète compare au minimum :

| Scénario | Objet |
|---|---|
| **Existant** | conditions actuelles, débit de référence |
| **Projeté sans mesure** | effet brut de l'aménagement — démontre le besoin |
| **Projeté avec contrôle** | conception retenue, à comparer au débit autorisé |
| **Événement de conception** | récurrence exigée pour l'ouvrage |
| **Scénario critique** | durée ou combinaison la plus défavorable |

Présenter les résultats en tableau comparatif : débit de pointe, volume, niveau maximal
atteint, débit rejeté. La démonstration attendue par une municipalité est presque toujours
« le débit rejeté après aménagement ne dépasse pas la valeur autorisée » — c'est cette ligne
qui doit être lisible d'un coup d'œil.

## 8. Contrôles d'ordre de grandeur

- **Coefficient de ruissellement** : C > 0,95 est réservé aux surfaces totalement
  imperméables ; C < 0,1 est rare hors sol très perméable et boisé.
- **Débit spécifique** : rapporter Q à la superficie (L/s/ha) permet de comparer entre
  bassins et de repérer une aberration.
- **Bilan de volume** : le volume ruisselé ne peut pas dépasser le volume précipité sur la
  surface contributive. `V_max = i · durée · A`, à comparer au volume calculé.
- **Temps de concentration** : quelques minutes sur un petit bassin urbain, dizaines de
  minutes sur un bassin étendu. Un tc de 2 min ou de 5 h sur un bassin municipal signale une
  erreur de longueur ou de pente.
- **Cohérence Q-V** : un débit de pointe élevé avec un volume faible suppose un hydrogramme
  très pointu — vérifier que c'est physiquement plausible.
