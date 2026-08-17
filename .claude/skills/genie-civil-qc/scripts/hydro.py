#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Calculs hydrauliques et hydrologiques — vérification indépendante.

Module sans dépendance externe (Python 3.8+), destiné à *exécuter* les calculs
plutôt qu'à les estimer de tête. Toutes les entrées et sorties sont en unités SI,
sauf indication explicite dans la signature (p. ex. intensité en mm/h, superficie
en hectares pour la méthode rationnelle).

Ce module fournit des **formules**, pas des **critères de conception**. Aucune
valeur seuil réglementaire (pente minimale, vitesse d'auto-curage, couverture
minimale, coefficient de ruissellement imposé…) n'y est codée : ces valeurs
proviennent du devis du projet ou des critères de l'autorité compétente.

Utilisation en ligne de commande :

    python3 hydro.py --aide     # liste des fonctions et exemples
    python3 hydro.py --test     # cas de validation numérique

Utilisation comme module :

    >>> import hydro
    >>> round(hydro.capacite_pleine(0.013, 0.300, 0.01)["debit"], 6)
    0.096701
"""

from __future__ import annotations

import math
import sys

__all__ = [
    "G",
    "manning_debit",
    "conduite_circulaire",
    "capacite_pleine",
    "hauteur_normale",
    "methode_rationnelle",
    "temps_concentration_kirpich",
    "orifice",
    "deversoir_rectangulaire",
    "volume_retention",
]

#: Accélération gravitationnelle (m/s²).
G = 9.81


# ---------------------------------------------------------------------------
# Validation des entrées
# ---------------------------------------------------------------------------

def _positif(valeur: float, nom: str) -> float:
    """Valide qu'une grandeur est strictement positive et finie."""
    valeur = float(valeur)
    if not math.isfinite(valeur):
        raise ValueError(f"{nom} doit être un nombre fini (reçu : {valeur}).")
    if valeur <= 0:
        raise ValueError(f"{nom} doit être strictement positif (reçu : {valeur}).")
    return valeur


def _non_negatif(valeur: float, nom: str) -> float:
    """Valide qu'une grandeur est positive ou nulle et finie."""
    valeur = float(valeur)
    if not math.isfinite(valeur):
        raise ValueError(f"{nom} doit être un nombre fini (reçu : {valeur}).")
    if valeur < 0:
        raise ValueError(f"{nom} ne peut pas être négatif (reçu : {valeur}).")
    return valeur


# ---------------------------------------------------------------------------
# Écoulement à surface libre — Manning
# ---------------------------------------------------------------------------

def manning_debit(n: float, aire: float, rayon_hydraulique: float,
                  pente: float) -> dict:
    """Débit et vitesse par la formule de Manning (écoulement uniforme).

        Q = (1/n) · A · R^(2/3) · S^(1/2)          V = Q / A

    :param n: coefficient de rugosité de Manning (sans unité)
    :param aire: aire mouillée A (m²)
    :param rayon_hydraulique: rayon hydraulique R = A/P (m)
    :param pente: pente de la ligne d'énergie S (m/m, p. ex. 0.01 pour 1,0 %)
    :returns: dict ``debit`` (m³/s), ``vitesse`` (m/s)

    >>> r = manning_debit(0.013, 0.0706858, 0.075, 0.01)
    >>> round(r["debit"], 6), round(r["vitesse"], 6)
    (0.096701, 1.368036)
    """
    n = _positif(n, "n (Manning)")
    aire = _positif(aire, "aire mouillée")
    rayon_hydraulique = _positif(rayon_hydraulique, "rayon hydraulique")
    pente = _positif(pente, "pente")

    vitesse = (1.0 / n) * rayon_hydraulique ** (2.0 / 3.0) * math.sqrt(pente)
    return {"debit": vitesse * aire, "vitesse": vitesse}


def conduite_circulaire(diametre: float, hauteur_eau: float) -> dict:
    """Géométrie d'écoulement partiel dans une conduite circulaire.

    Avec θ l'angle au centre du secteur mouillé (rad) :

        θ = 2·arccos(1 − 2y/D)
        A = (D²/8)·(θ − sin θ)      P = D·θ/2      T = D·sin(θ/2)

    :param diametre: diamètre intérieur D (m)
    :param hauteur_eau: hauteur d'eau y mesurée du radier (m), 0 ≤ y ≤ D
    :returns: dict ``aire`` (m²), ``perimetre_mouille`` (m),
        ``rayon_hydraulique`` (m), ``largeur_surface`` (m),
        ``angle`` (rad), ``taux_remplissage`` (y/D)

    >>> g = conduite_circulaire(0.300, 0.300)      # section pleine
    >>> round(g["aire"], 7), round(g["rayon_hydraulique"], 4)
    (0.0706858, 0.075)
    """
    diametre = _positif(diametre, "diamètre")
    hauteur_eau = _non_negatif(hauteur_eau, "hauteur d'eau")
    if hauteur_eau > diametre:
        raise ValueError(
            f"La hauteur d'eau ({hauteur_eau} m) dépasse le diamètre "
            f"({diametre} m) : la conduite est en charge, l'écoulement n'est "
            "plus à surface libre. Utiliser un calcul en charge."
        )

    if hauteur_eau == 0:
        return {
            "aire": 0.0, "perimetre_mouille": 0.0, "rayon_hydraulique": 0.0,
            "largeur_surface": 0.0, "angle": 0.0, "taux_remplissage": 0.0,
        }

    if hauteur_eau == diametre:
        aire = math.pi * diametre ** 2 / 4.0
        return {
            "aire": aire,
            "perimetre_mouille": math.pi * diametre,
            "rayon_hydraulique": diametre / 4.0,
            "largeur_surface": 0.0,
            "angle": 2.0 * math.pi,
            "taux_remplissage": 1.0,
        }

    # arccos borné pour absorber l'erreur d'arrondi en virgule flottante.
    argument = max(-1.0, min(1.0, 1.0 - 2.0 * hauteur_eau / diametre))
    angle = 2.0 * math.acos(argument)

    aire = (diametre ** 2 / 8.0) * (angle - math.sin(angle))
    perimetre = diametre * angle / 2.0

    return {
        "aire": aire,
        "perimetre_mouille": perimetre,
        "rayon_hydraulique": aire / perimetre,
        "largeur_surface": diametre * math.sin(angle / 2.0),
        "angle": angle,
        "taux_remplissage": hauteur_eau / diametre,
    }


def capacite_pleine(n: float, diametre: float, pente: float) -> dict:
    """Débit et vitesse à pleine section (R = D/4).

    Attention : la capacité **maximale** d'une conduite circulaire n'est pas à
    section pleine mais vers y/D ≈ 0,94 (voir :func:`capacite_maximale`).

    :param n: coefficient de Manning
    :param diametre: diamètre intérieur D (m)
    :param pente: pente S (m/m)
    :returns: dict ``debit`` (m³/s), ``vitesse`` (m/s), ``aire`` (m²)

    >>> r = capacite_pleine(0.013, 0.300, 0.01)
    >>> round(r["debit"], 6), round(r["vitesse"], 6)
    (0.096701, 1.368036)
    """
    geo = conduite_circulaire(diametre, diametre)
    res = manning_debit(n, geo["aire"], geo["rayon_hydraulique"], pente)
    res["aire"] = geo["aire"]
    return res


def capacite_maximale(n: float, diametre: float, pente: float,
                      pas: int = 2000) -> dict:
    """Débit maximal d'une conduite circulaire à surface libre, et son y/D.

    Le débit croît jusqu'à y/D ≈ 0,938 puis redescend légèrement jusqu'à la
    section pleine : au-delà de ce point, le gain d'aire ne compense plus
    l'augmentation du périmètre mouillé.

    :returns: dict ``debit`` (m³/s), ``hauteur_eau`` (m), ``taux_remplissage``
    """
    diametre = _positif(diametre, "diamètre")
    meilleur = {"debit": -1.0, "hauteur_eau": 0.0, "taux_remplissage": 0.0}
    for i in range(1, pas + 1):
        y = diametre * i / pas
        geo = conduite_circulaire(diametre, y)
        q = manning_debit(n, geo["aire"], geo["rayon_hydraulique"], pente)["debit"]
        if q > meilleur["debit"]:
            meilleur = {
                "debit": q, "hauteur_eau": y, "taux_remplissage": y / diametre,
            }
    return meilleur


def hauteur_normale(n: float, diametre: float, pente: float, debit: float,
                    tolerance: float = 1e-10, iterations: int = 200) -> dict:
    """Hauteur normale dans une conduite circulaire, par bissection.

    Résout Q(y) = débit sur la branche croissante (0 < y ≤ y_max), qui est la
    racine physiquement retenue en conception.

    :param n: coefficient de Manning
    :param diametre: diamètre intérieur D (m)
    :param pente: pente S (m/m)
    :param debit: débit imposé Q (m³/s)
    :returns: dict ``hauteur_eau`` (m), ``taux_remplissage``, ``vitesse`` (m/s),
        ``aire`` (m²), ``rayon_hydraulique`` (m), ``iterations``
    :raises ValueError: si le débit dépasse la capacité maximale à surface libre
        (la conduite se met alors en charge — situation à signaler, pas à
        résoudre par ce calcul).

    >>> h = hauteur_normale(0.013, 0.300, 0.01, 0.05)
    >>> round(h["taux_remplissage"], 4)
    0.51
    """
    n = _positif(n, "n (Manning)")
    diametre = _positif(diametre, "diamètre")
    pente = _positif(pente, "pente")
    debit = _positif(debit, "débit")

    maxi = capacite_maximale(n, diametre, pente)
    if debit > maxi["debit"]:
        raise ValueError(
            f"Débit demandé ({debit:.4f} m³/s) supérieur à la capacité maximale "
            f"à surface libre ({maxi['debit']:.4f} m³/s à y/D = "
            f"{maxi['taux_remplissage']:.3f}) pour D = {diametre} m, "
            f"n = {n}, S = {pente}. La conduite serait en charge."
        )

    def q_de_y(y: float) -> float:
        geo = conduite_circulaire(diametre, y)
        if geo["aire"] <= 0:
            return 0.0
        return manning_debit(n, geo["aire"], geo["rayon_hydraulique"],
                             pente)["debit"]

    bas, haut = 0.0, maxi["hauteur_eau"]
    compte = 0
    for compte in range(1, iterations + 1):
        milieu = 0.5 * (bas + haut)
        if q_de_y(milieu) < debit:
            bas = milieu
        else:
            haut = milieu
        if haut - bas < tolerance:
            break

    y = 0.5 * (bas + haut)
    geo = conduite_circulaire(diametre, y)
    res = manning_debit(n, geo["aire"], geo["rayon_hydraulique"], pente)
    return {
        "hauteur_eau": y,
        "taux_remplissage": y / diametre,
        "vitesse": res["vitesse"],
        "debit_verifie": res["debit"],
        "aire": geo["aire"],
        "rayon_hydraulique": geo["rayon_hydraulique"],
        "iterations": compte,
    }


# ---------------------------------------------------------------------------
# Hydrologie
# ---------------------------------------------------------------------------

def methode_rationnelle(coefficient: float, intensite: float,
                        superficie: float) -> dict:
    """Débit de pointe par la méthode rationnelle.

        Q = C · i · A / 360

    :param coefficient: coefficient de ruissellement C (0 < C ≤ 1)
    :param intensite: intensité de pluie i (mm/h), lue sur la courbe IDF au
        temps de concentration et pour la récurrence de conception
    :param superficie: superficie contributive A (hectares)
    :returns: dict ``debit`` (m³/s), ``debit_l_s`` (L/s)

    Le facteur 360 assure la cohérence mm/h × ha → m³/s.

    >>> round(methode_rationnelle(0.85, 100.0, 2.0)["debit"], 4)
    0.4722
    """
    coefficient = _positif(coefficient, "coefficient de ruissellement C")
    if coefficient > 1.0:
        raise ValueError(
            f"Le coefficient de ruissellement C doit être ≤ 1 (reçu : {coefficient})."
        )
    intensite = _positif(intensite, "intensité de pluie")
    superficie = _positif(superficie, "superficie contributive")

    debit = coefficient * intensite * superficie / 360.0
    return {"debit": debit, "debit_l_s": debit * 1000.0}


def coefficient_pondere(surfaces: list) -> dict:
    """Coefficient de ruissellement pondéré par les aires.

        C_pondéré = Σ(Cᵢ · Aᵢ) / Σ Aᵢ

    :param surfaces: liste de tuples ``(coefficient, superficie_ha)``
    :returns: dict ``coefficient``, ``superficie_totale`` (ha)

    >>> r = coefficient_pondere([(0.90, 1.5), (0.25, 2.5)])
    >>> round(r["coefficient"], 4), r["superficie_totale"]
    (0.4938, 4.0)
    """
    if not surfaces:
        raise ValueError("La liste des surfaces est vide.")

    somme_ca = 0.0
    somme_a = 0.0
    for i, item in enumerate(surfaces, start=1):
        coefficient, aire = item
        coefficient = _positif(coefficient, f"coefficient de la surface {i}")
        if coefficient > 1.0:
            raise ValueError(
                f"Le coefficient de la surface {i} doit être ≤ 1 "
                f"(reçu : {coefficient})."
            )
        aire = _positif(aire, f"superficie de la surface {i}")
        somme_ca += coefficient * aire
        somme_a += aire

    return {"coefficient": somme_ca / somme_a, "superficie_totale": somme_a}


def temps_concentration_kirpich(longueur: float, denivele: float) -> dict:
    """Temps de concentration par la formule de Kirpich (version SI).

        tc = 0,0195 · L^0,77 · S^(−0,385)      [tc en minutes]

    :param longueur: longueur du plus long chemin d'écoulement L (m)
    :param denivele: dénivelé sur ce chemin (m)
    :returns: dict ``tc_min`` (minutes), ``tc_s`` (secondes), ``pente`` (m/m)

    Limites : formule empirique établie sur de petits bassins ruraux à
    écoulement en rigole. En milieu urbanisé, elle sous-estime généralement tc
    et doit être comparée à une autre méthode ou à un cheminement décomposé
    (ruissellement de surface + rigole + conduite).

    >>> r = temps_concentration_kirpich(300.0, 3.0)
    >>> round(r["tc_min"], 3)
    9.277
    """
    longueur = _positif(longueur, "longueur du chemin d'écoulement")
    denivele = _positif(denivele, "dénivelé")

    pente = denivele / longueur
    tc_min = 0.0195 * longueur ** 0.77 * pente ** -0.385
    return {"tc_min": tc_min, "tc_s": tc_min * 60.0, "pente": pente}


# ---------------------------------------------------------------------------
# Ouvrages de contrôle
# ---------------------------------------------------------------------------

def orifice(coefficient: float, aire: float, charge: float) -> dict:
    """Débit à travers un orifice noyé ou dénoyé.

        Q = Cd · A · √(2·g·H)

    :param coefficient: coefficient de débit Cd (≈ 0,61 pour un orifice à
        arête vive ; à confirmer selon la géométrie réelle de l'ouvrage)
    :param aire: aire de l'orifice A (m²)
    :param charge: charge H mesurée du centre de l'orifice à la surface libre (m)
    :returns: dict ``debit`` (m³/s), ``debit_l_s`` (L/s), ``vitesse`` (m/s)

    >>> import math
    >>> a = math.pi * 0.100 ** 2 / 4
    >>> round(orifice(0.61, a, 1.0)["debit_l_s"], 3)
    21.221
    """
    coefficient = _positif(coefficient, "coefficient de débit Cd")
    aire = _positif(aire, "aire de l'orifice")
    charge = _positif(charge, "charge H")

    vitesse = coefficient * math.sqrt(2.0 * G * charge)
    debit = vitesse * aire
    return {"debit": debit, "debit_l_s": debit * 1000.0, "vitesse": vitesse}


def deversoir_rectangulaire(coefficient: float, largeur: float,
                            charge: float) -> dict:
    """Débit sur un déversoir rectangulaire à crête mince, sans contraction.

        Q = (2/3) · Cd · √(2g) · L · H^(3/2)

    :param coefficient: coefficient de débit Cd (≈ 0,62 pour une crête mince ;
        à confirmer selon la géométrie réelle)
    :param largeur: largeur de la crête L (m)
    :param charge: charge au-dessus de la crête H (m)
    :returns: dict ``debit`` (m³/s), ``debit_l_s`` (L/s), ``coefficient_global``

    ``coefficient_global`` est le C de la forme condensée Q = C·L·H^1,5
    (≈ 1,83 avec Cd = 0,62), utile pour recouper un calcul de tiers.

    >>> round(deversoir_rectangulaire(0.62, 1.0, 0.30)["debit"], 4)
    0.3008
    """
    coefficient = _positif(coefficient, "coefficient de débit Cd")
    largeur = _positif(largeur, "largeur de la crête")
    charge = _positif(charge, "charge H")

    global_c = (2.0 / 3.0) * coefficient * math.sqrt(2.0 * G)
    debit = global_c * largeur * charge ** 1.5
    return {
        "debit": debit,
        "debit_l_s": debit * 1000.0,
        "coefficient_global": global_c,
    }


def volume_retention(debit_entrant: float, debit_sortant: float,
                     duree: float) -> dict:
    """Volume de rétention par bilan simplifié à débits constants.

        V = (Q_entrant − Q_sortant) · durée

    :param debit_entrant: débit entrant moyen (m³/s)
    :param debit_sortant: débit sortant autorisé (m³/s)
    :param duree: durée de l'événement (s)
    :returns: dict ``volume`` (m³), ``ecart_debit`` (m³/s)

    **Méthode préliminaire seulement.** Elle suppose des débits constants et
    ignore la variation de la charge sur l'ouvrage de sortie. Pour le
    dimensionnement final, faire un laminage réel (routage du hydrogramme à
    travers la courbe hauteur-volume-débit) — voir ``references/hydrologie.md``.

    >>> round(volume_retention(0.472, 0.050, 1800.0)["volume"], 1)
    759.6
    """
    debit_entrant = _positif(debit_entrant, "débit entrant")
    debit_sortant = _non_negatif(debit_sortant, "débit sortant")
    duree = _positif(duree, "durée")

    if debit_sortant >= debit_entrant:
        raise ValueError(
            f"Le débit sortant ({debit_sortant} m³/s) est supérieur ou égal au "
            f"débit entrant ({debit_entrant} m³/s) : aucune rétention requise "
            "selon ce bilan. Vérifier les données d'entrée."
        )

    ecart = debit_entrant - debit_sortant
    return {"volume": ecart * duree, "ecart_debit": ecart}


# ---------------------------------------------------------------------------
# Aide et validation
# ---------------------------------------------------------------------------

AIDE = """\
hydro.py — calculs hydrauliques et hydrologiques (unités SI)

ÉCOULEMENT À SURFACE LIBRE
  manning_debit(n, aire, rayon_hydraulique, pente)     -> debit, vitesse
  conduite_circulaire(diametre, hauteur_eau)           -> aire, perimetre_mouille,
                                                          rayon_hydraulique,
                                                          largeur_surface, angle
  capacite_pleine(n, diametre, pente)                  -> debit, vitesse, aire
  capacite_maximale(n, diametre, pente)                -> debit, hauteur_eau
  hauteur_normale(n, diametre, pente, debit)           -> hauteur_eau,
                                                          taux_remplissage, vitesse

HYDROLOGIE
  methode_rationnelle(coefficient, intensite, superficie)   C, mm/h, ha -> m³/s
  coefficient_pondere([(C1, A1), (C2, A2), ...])            -> C pondéré
  temps_concentration_kirpich(longueur, denivele)           m, m -> minutes

OUVRAGES DE CONTRÔLE
  orifice(coefficient, aire, charge)                        -> debit, vitesse
  deversoir_rectangulaire(coefficient, largeur, charge)     -> debit
  volume_retention(debit_entrant, debit_sortant, duree)     -> volume (m³)

EXEMPLE
  python3 -c "
  import sys; sys.path.insert(0, '.claude/skills/genie-civil-qc/scripts')
  import hydro
  r = hydro.capacite_pleine(n=0.013, diametre=0.375, pente=0.008)
  print(f\\"Q = {r['debit']*1000:.1f} L/s, V = {r['vitesse']:.2f} m/s\\")
  "

RAPPEL
  Ce module donne des formules, pas des critères de conception. Les valeurs
  seuils (pente minimale, vitesse d'auto-curage, couverture, C imposé) doivent
  venir du devis du projet ou des critères de l'autorité compétente.
"""


def _verifier(nom: str, obtenu: float, attendu: float,
              tolerance: float = 1e-4) -> bool:
    """Compare une valeur calculée à une valeur de référence."""
    ecart = abs(obtenu - attendu)
    relatif = ecart / abs(attendu) if attendu else ecart
    ok = relatif <= tolerance
    marque = "OK  " if ok else "ÉCHEC"
    print(f"  [{marque}] {nom}: obtenu {obtenu:.6g}, attendu {attendu:.6g} "
          f"(écart relatif {relatif:.2e})")
    return ok


def auto_test() -> int:
    """Cas de validation numérique. Retourne le nombre d'échecs."""
    echecs = 0
    print("Validation de hydro.py\n")

    print("1. Manning — conduite 300 mm, n = 0,013, S = 1,0 %, section pleine")
    pleine = capacite_pleine(0.013, 0.300, 0.01)
    echecs += not _verifier("Q pleine (m³/s)", pleine["debit"], 0.0967008)
    echecs += not _verifier("V pleine (m/s)", pleine["vitesse"], 1.3680357)
    echecs += not _verifier("A pleine (m²)", pleine["aire"], 0.0706858)

    print("\n2. Géométrie — mi-hauteur : A = πD²/8, R = D/4")
    demi = conduite_circulaire(0.300, 0.150)
    echecs += not _verifier("A à y/D = 0,5 (m²)", demi["aire"],
                            math.pi * 0.300 ** 2 / 8.0)
    echecs += not _verifier("R à y/D = 0,5 (m)", demi["rayon_hydraulique"], 0.075)
    echecs += not _verifier("Largeur de surface (m)", demi["largeur_surface"], 0.300)

    print("\n3. Capacité maximale — atteinte vers y/D ≈ 0,938, non à section pleine")
    maxi = capacite_maximale(0.013, 0.300, 0.01)
    echecs += not _verifier("y/D au débit maximal", maxi["taux_remplissage"],
                            0.938, tolerance=5e-3)
    if maxi["debit"] > pleine["debit"]:
        print("  [OK  ] Q_max > Q_pleine (comportement attendu)")
    else:
        print("  [ÉCHEC] Q_max devrait dépasser Q_pleine")
        echecs += 1

    print("\n4. Hauteur normale — test aller-retour (bissection)")
    for q_cible in (0.010, 0.050, 0.090):
        h = hauteur_normale(0.013, 0.300, 0.01, q_cible)
        geo = conduite_circulaire(0.300, h["hauteur_eau"])
        q_retour = manning_debit(0.013, geo["aire"],
                                 geo["rayon_hydraulique"], 0.01)["debit"]
        echecs += not _verifier(
            f"Q réinjecté pour Q = {q_cible} m³/s (y/D = "
            f"{h['taux_remplissage']:.3f})", q_retour, q_cible, tolerance=1e-6)

    print("\n5. Méthode rationnelle — C = 0,85, i = 100 mm/h, A = 2,0 ha")
    echecs += not _verifier("Q (m³/s)",
                            methode_rationnelle(0.85, 100.0, 2.0)["debit"],
                            0.472222)

    print("\n6. Coefficient pondéré — 1,5 ha à 0,90 et 2,5 ha à 0,25")
    echecs += not _verifier("C pondéré",
                            coefficient_pondere([(0.90, 1.5), (0.25, 2.5)])["coefficient"],
                            (0.90 * 1.5 + 0.25 * 2.5) / 4.0)

    print("\n7. Kirpich — L = 300 m, dénivelé = 3 m (S = 1,0 %)")
    attendu_kirpich = 0.0195 * 300.0 ** 0.77 * 0.01 ** -0.385
    echecs += not _verifier("tc (min)",
                            temps_concentration_kirpich(300.0, 3.0)["tc_min"],
                            attendu_kirpich)

    print("\n8. Orifice — Cd = 0,61, D = 100 mm, H = 1,0 m")
    aire_orifice = math.pi * 0.100 ** 2 / 4.0
    echecs += not _verifier("Q (L/s)", orifice(0.61, aire_orifice, 1.0)["debit_l_s"],
                            0.61 * aire_orifice * math.sqrt(2 * G * 1.0) * 1000.0)

    print("\n9. Déversoir rectangulaire — Cd = 0,62 -> C global ≈ 1,83")
    dev = deversoir_rectangulaire(0.62, 1.0, 0.30)
    echecs += not _verifier("Coefficient global", dev["coefficient_global"],
                            1.8308, tolerance=1e-3)
    echecs += not _verifier("Q (m³/s)", dev["debit"],
                            dev["coefficient_global"] * 1.0 * 0.30 ** 1.5)

    print("\n10. Volume de rétention — 0,472 -> 0,050 m³/s pendant 30 min")
    echecs += not _verifier("V (m³)",
                            volume_retention(0.472, 0.050, 1800.0)["volume"],
                            (0.472 - 0.050) * 1800.0)

    print("\n11. Validation des entrées — les valeurs non physiques sont rejetées")
    cas = [
        ("pente nulle", lambda: capacite_pleine(0.013, 0.300, 0.0)),
        ("n négatif", lambda: capacite_pleine(-0.013, 0.300, 0.01)),
        ("y > D", lambda: conduite_circulaire(0.300, 0.400)),
        ("C > 1", lambda: methode_rationnelle(1.5, 100.0, 2.0)),
        ("Q > capacité maximale", lambda: hauteur_normale(0.013, 0.300, 0.01, 5.0)),
        ("sortant ≥ entrant", lambda: volume_retention(0.05, 0.10, 600.0)),
    ]
    for nom, fonction in cas:
        try:
            fonction()
        except ValueError:
            print(f"  [OK  ] {nom} : ValueError levée")
        else:
            print(f"  [ÉCHEC] {nom} : aucune erreur levée")
            echecs += 1

    print("\n12. Doctests — les exemples des docstrings donnent bien ces valeurs")
    import doctest
    resultat = doctest.testmod(sys.modules[__name__], verbose=False)
    if resultat.failed:
        print(f"  [ÉCHEC] {resultat.failed} doctest(s) en échec "
              f"sur {resultat.attempted}")
        echecs += resultat.failed
    else:
        print(f"  [OK  ] {resultat.attempted} doctests passent")

    print()
    if echecs:
        print(f"RÉSULTAT : {echecs} échec(s).")
    else:
        print("RÉSULTAT : tous les cas de validation passent.")
    return echecs


def main(argv: list) -> int:
    if "--aide" in argv or "-h" in argv or "--help" in argv:
        print(AIDE)
        return 0
    return 1 if auto_test() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
