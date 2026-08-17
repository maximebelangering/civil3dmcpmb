# Hydraulique

Formules, paramètres à vérifier et contrôles d'ordre de grandeur. Aucune valeur seuil
réglementaire ici — pentes minimales, vitesses admissibles et récurrences viennent du devis
ou des critères de l'autorité compétente.

Module de calcul : `scripts/hydro.py` (Manning, conduite circulaire, hauteur normale,
capacité pleine et maximale, orifice, déversoir).

---

## 1. Continuité

```
Q = V · A                    [m³/s = m/s × m²]
```

En régime permanent, Q est conservé le long d'un tronçon sans apport ni fuite. Un changement
de section change la vitesse, pas le débit. C'est le premier contrôle à faire sur tout
schéma : le débit entre-t-il et sort-il de façon cohérente à chaque nœud ?

## 2. Manning — écoulement à surface libre

```
Q = (1/n) · A · R^(2/3) · S^(1/2)          V = Q/A          R = A/P
```

| Symbole | Grandeur | Unité |
|---|---|---|
| n | coefficient de rugosité | — |
| A | aire mouillée | m² |
| P | périmètre mouillé | m |
| R | rayon hydraulique | m |
| S | pente de la ligne d'énergie (≈ pente du radier en régime uniforme) | m/m |

**Hypothèse fondamentale : écoulement uniforme** — section, pente et débit constants, ligne
d'eau parallèle au radier. Cette hypothèse tombe près d'un changement de section, d'une
chute, d'un coude, d'un exutoire noyé ou d'un ressaut. Le signaler plutôt que d'appliquer
Manning mécaniquement.

**Sensibilité** : Q varie en 1/n et en √S. Une erreur de 20 % sur n donne 20 % sur Q ; une
erreur de 20 % sur S ne donne que 10 % sur Q. Le paramètre le plus sensible en pratique est
le **diamètre** : à pleine section, Q ∝ D^(8/3) — passer de 300 à 375 mm augmente la capacité
d'environ 75 %.

**Valeurs usuelles de n** (littérature, niveau 4 — à confirmer au devis) : béton lisse
0,011–0,013 ; béton courant 0,013 ; PVC 0,009–0,011 ; TBA 0,012–0,015 ; ponceau en tôle
ondulée 0,022–0,027 ; fossé engazonné 0,027–0,035 ; cours d'eau naturel 0,03–0,05. Le devis
prescrit souvent une valeur de conception unique, plus conservatrice que la valeur physique —
utiliser celle du devis, pas la plus favorable.

## 3. Géométrie d'une conduite circulaire

Avec θ l'angle au centre du secteur mouillé (rad) et y la hauteur d'eau :

```
θ = 2·arccos(1 − 2y/D)
A = (D²/8)·(θ − sin θ)        P = D·θ/2        T = D·sin(θ/2)
```

Section pleine : `A = πD²/4`, `P = πD`, `R = D/4`.

**Trois faits contre-intuitifs à retenir :**

1. À y/D = 0,5, le rayon hydraulique vaut exactement D/4 — le même qu'à section pleine. La
   vitesse à mi-hauteur égale donc la vitesse à pleine section.
2. Le **débit maximal** est atteint vers **y/D ≈ 0,938**, pas à section pleine : au-delà, le
   périmètre mouillé croît plus vite que l'aire. Q_max ≈ 1,08 × Q_pleine.
3. La **vitesse maximale** est atteinte vers y/D ≈ 0,81.

Conséquence : une conduite « pleine » n'est pas à sa capacité maximale, et un calcul de
hauteur normale admet deux racines pour Q entre Q_pleine et Q_max. `hydro.hauteur_normale`
retourne la racine sur la branche croissante, celle retenue en conception.

## 4. Bernoulli et pertes de charge

```
z₁ + p₁/γ + V₁²/2g  =  z₂ + p₂/γ + V₂²/2g + h_L
```

`h_L` = pertes linéaires + pertes singulières.

**Pertes linéaires — Darcy-Weisbach** (universelle, tous fluides) :

```
h_f = f · (L/D) · V²/(2g)
```

f depuis Colebrook-White ou l'abaque de Moody, en fonction de Re = VD/ν et de ε/D
(ν ≈ 1,31 × 10⁻⁶ m²/s à 10 °C).

**Pertes linéaires — Hazen-Williams** (conduites d'eau sous pression, usage courant en
aqueduc, unités SI) :

```
h_f = 10,67 · L · Q^1,852 / (C^1,852 · D^4,87)
```

C = coefficient de Hazen-Williams (valeurs de littérature : fonte neuve ≈ 130, fonte
vieillie 80–100, PVC ≈ 150). Valable pour l'eau à température ordinaire et Re turbulent
seulement — ne pas l'appliquer à un écoulement gravitaire partiellement rempli.

**Pertes singulières** :

```
h_s = K · V²/(2g)
```

K dépend de la singularité (coude, té, vanne, entrée, sortie, réduction). Dans un réseau
municipal court avec beaucoup de regards, les pertes singulières ne sont pas négligeables
devant les pertes linéaires — les compter.

## 5. Régime d'écoulement

```
Fr = V / √(g · D_h)          D_h = A/T  (profondeur hydraulique)
```

- Fr < 1 : **fluvial** (subcritique) — le contrôle est à l'aval
- Fr = 1 : **critique**
- Fr > 1 : **torrentiel** (supercritique) — le contrôle est à l'amont

Savoir où est le contrôle détermine dans quel sens calculer la ligne d'eau. Un passage
torrentiel → fluvial produit un **ressaut hydraulique** : dissipation d'énergie, remous,
risque d'érosion et de bruit. À identifier en sortie d'ouvrage.

Profondeur critique en canal rectangulaire : `y_c = (q²/g)^(1/3)` avec q = Q/largeur.

## 6. Ponceaux

Un ponceau fonctionne sous **contrôle à l'entrée** ou **contrôle à la sortie** — les deux se
calculent, et **la charge amont retenue est la plus grande des deux**.

| | Contrôle à l'entrée | Contrôle à la sortie |
|---|---|---|
| Ce qui limite | la géométrie de l'entrée | le frottement dans le conduit + le niveau aval |
| Écoulement | torrentiel dans le conduit | fluvial, souvent conduit plein |
| Paramètres dominants | forme et biseau de l'entrée, D, charge | L, n, D, niveau d'eau aval |

À vérifier systématiquement : charge amont admissible (débordement de la chaussée,
inondation de terrains en amont), niveau d'eau aval imposé par le milieu récepteur, vitesse
de sortie et protection contre l'érosion, transport de sédiments et de débris, passage du
poisson si le cours d'eau est visé par une exigence environnementale.

## 7. Ouvrages de contrôle

**Orifice** (contrôle de débit d'un bassin de rétention) :

```
Q = Cd · A · √(2gH)
```

H mesuré du **centre** de l'orifice à la surface libre. Cd ≈ 0,61 pour une arête vive — à
confirmer selon la géométrie réelle. Q ∝ √H : la variation de débit est faible sur la plage
de charge, ce qui rend l'orifice attrayant pour un contrôle serré. Attention au **risque
d'obstruction** : un petit orifice est un point de défaillance en exploitation.

**Déversoir rectangulaire à crête mince** :

```
Q = (2/3) · Cd · √(2g) · L · H^(3/2)  ≈  1,83 · L · H^(3/2)   (Cd = 0,62)
```

Q ∝ H^1,5 : le déversoir répond fortement à la charge, ce qui en fait un bon **ouvrage de
surverse de sécurité** plutôt qu'un organe de contrôle fin.

**Combinaison usuelle** : orifice pour le débit de contrôle courant + déversoir en surverse
pour l'événement extrême. Vérifier la continuité de la courbe hauteur-débit à la transition.

## 8. Contrôles d'ordre de grandeur

Avant de livrer un résultat, le passer au crible :

- **Vitesse** : un réseau municipal gravitaire tourne typiquement entre 0,6 et 3 m/s. Une
  vitesse de 0,1 m/s ou de 8 m/s signale presque toujours une erreur d'unité ou de pente.
- **Pente** : vérifier que S est en m/m et non en pourcentage. Une confusion 1 % ↔ 1 m/m
  donne un facteur 10 sur Q.
- **Diamètre** : mm ou m ? Une conduite de « 300 » saisie en mètres donne des débits absurdes.
- **Débit** : m³/s ou L/s ? Facteur 1000.
- **Taux de remplissage** : y/D > 1 est impossible à surface libre — la conduite est en
  charge, ce qui est une conclusion en soi, pas une erreur à contourner.
- **Cohérence amont-aval** : le débit doit croître vers l'aval, et la ligne d'énergie décroître.
- **Nombre de Froude** : Fr > 1 dans un réseau gravitaire municipal est inhabituel et mérite
  vérification.

## 9. Paramètres sensibles à déclarer

Toute note de calcul devrait nommer explicitement, avec leur source :

| Paramètre | Source attendue |
|---|---|
| n de Manning | devis ou critères municipaux |
| Pente de conception | plan de profil, relevé |
| Diamètre intérieur réel | fiche technique du matériau (≠ diamètre nominal) |
| Niveau d'eau aval | étude du milieu récepteur, cote d'inondation |
| Récurrence de conception | critères de l'autorité compétente |
| Cd des ouvrages de contrôle | géométrie réelle, littérature, essai |

Le **diamètre intérieur réel** est un piège fréquent : pour plusieurs matériaux, il diffère
du diamètre nominal, et Q ∝ D^(8/3) amplifie l'écart.
