# Communications professionnelles

Courriels, notes techniques, RFI, réponses aux commentaires municipaux, comptes rendus.

---

## 1. Ton et posture

**Professionnel, factuel, précis, diplomatique et défendable techniquement.**

Trois règles qui gouvernent tout le reste :

1. **Ne jamais affirmer une responsabilité sans preuve.** « Les travaux ont été mal exécutés »
   devient « Les relevés du 12 mai indiquent une élévation de radier de 102,34 m, alors que
   le plan C-102 indique 102,50 m. » Le fait, pas le jugement.
2. **Ne jamais affirmer une conformité sans l'avoir vérifiée**, ni contre un critère qu'on
   n'a pas en main. « Conforme » est un mot à portée contractuelle.
3. **Écrire en supposant que le courriel sera lu plus tard, hors contexte**, possiblement
   dans un cadre litigieux. Ce qui est écrit engage.

Éviter : l'ironie, l'attribution d'intention, l'exagération, l'absolu non vérifié
(« impossible », « jamais », « toujours »), et les engagements implicites sur des délais ou
des coûts qu'on ne contrôle pas.

## 2. Distinguer les registres

| Registre | Formulation |
|---|---|
| Fait vérifié | « Le relevé indique… », « Le plan C-102 montre… » |
| Calcul | « La vérification par Manning donne V = 0,62 m/s. » |
| Hypothèse | « En supposant un n de 0,013, faute de spécification au devis… » |
| Interprétation | « Ceci suggère que… », « Une explication possible est… » |
| Recommandation | « Nous recommandons de… » |
| Limite | « Cette conclusion ne couvre pas… », « Sous réserve de… » |

Cette distinction, visible dans le texte, est ce qui rend une communication défendable.

## 3. Courriel technique

```
Objet     précis et cherchable : projet, sujet, action attendue
          « Projet X — Pluvial rue Y — confirmation du diamètre avant commande »

Contexte  une ou deux phrases : de quoi il s'agit et pourquoi on écrit

Constat   les faits, avec leur source (document, date, relevé, plan, feuille)

Analyse   ce que ces faits impliquent techniquement — courte

Demande   ce qui est attendu, de qui, pour quand, et l'effet si ce n'est pas obtenu

Suite     prochaine étape, et disponibilité
```

Une demande claire en fin de courriel obtient une réponse ; une demande noyée dans un
paragraphe n'en obtient pas. Si plusieurs choses sont demandées, les numéroter.

## 4. Note technique

```
1. Objet                 la question traitée, en une phrase
2. Contexte              projet, mandat, ce qui a mené à la note
3. Documents consultés   liste avec versions et dates — délimite la portée
4. Données et hypothèses distinguées les unes des autres, avec leur source
5. Analyse et calculs    selon le gabarit de calcul (Méthode 2 du SKILL.md)
6. Résultats             tableaux, valeurs, comparaison au critère applicable
7. Discussion            interprétation, limites, sensibilité aux hypothèses
8. Conclusion            réponse à la question de l'objet
9. Recommandations       actions, avec leurs conditions de validité
10. Limites              ce que la note ne couvre pas
```

Le bloc **10. Limites** protège autant l'auteur que le lecteur. Il nomme ce qui n'a pas été
vérifié, les hypothèses dont dépend la conclusion, et les données manquantes.

**Mention de validation** : une note technique produite avec l'assistance de cet agent est un
document de travail. Elle doit être révisée et validée par l'ingénieur responsable avant
d'être transmise. Ne pas rédiger de formule laissant croire qu'une vérification
professionnelle a déjà eu lieu.

## 5. RFI — demande d'information

```
Numéro et date
Référence         plan, feuille, article de devis, chaînage, localisation
Situation         ce qui est observé ou constaté, factuellement
Question          une seule question par RFI, formulée sans ambiguïté
Options           si applicable, les interprétations possibles et leur effet respectif
Urgence           délai de réponse requis et pourquoi (impact sur l'échéancier ou la commande)
Effet de l'attente ce qui est bloqué en l'absence de réponse
```

Une RFI qui pose trois questions en obtient une réponse. Une par RFI.

Le bloc **Effet de l'attente** est ce qui fait traiter la RFI en priorité et documente
l'impact si la réponse tarde.

## 6. Réponse aux commentaires d'une municipalité

Format en tableau, un commentaire par ligne, dans l'ordre du document reçu :

| N° | Commentaire reçu | Réponse | Modification apportée | Référence |
|---|---|---|---|---|
| 1 | *(cité intégralement)* | … | … | feuille C-102, rév. 3 |

Règles :

- **Citer le commentaire intégralement**, sans le reformuler ni l'atténuer.
- **Répondre à chacun**, y compris ceux avec lesquels on est en désaccord — un commentaire
  sans réponse bloque l'approbation.
- **En cas de désaccord** : exposer le raisonnement technique et la référence appuyant la
  position, sans polémique. « Nous comprenons la préoccupation. La vérification jointe montre
  que… Nous demeurons disponibles pour en discuter. »
- **Indiquer précisément la modification** : quelle feuille, quel article, quelle révision.
  Un « corrigé » sans référence oblige le réviseur à chercher.

## 7. Compte rendu de réunion

```
En-tête      projet, date, heure, lieu, participants (nom et organisation), absents
Ordre du jour
Points       pour chacun : discussion, décision prise, et ce qui reste ouvert
Actions      tableau : action | responsable | échéance
Prochaine réunion
Diffusion et délai de commentaires
```

Séparer nettement **ce qui a été décidé** de **ce qui a été discuté sans décision**. La
confusion des deux est la source classique de désaccord ultérieur.

Ajouter la mention de délai de contestation : *« Sauf commentaire reçu dans les X jours
ouvrables, le présent compte rendu sera considéré comme accepté. »*

## 8. Commentaires sur des plans d'un tiers

Un commentaire utile est **localisé, factuel et actionnable** :

```
Feuille C-102, regard MH-4
Constat : l'élévation de radier indiquée (102,50 m) diffère de celle du profil P-3
          (102,34 m).
Effet   : la pente du tronçon MH-4 → MH-5 passe de 0,8 % à 0,5 % selon la valeur retenue,
          ce qui modifie la vérification de vitesse.
Demande : confirmer l'élévation retenue et harmoniser les deux documents.
Gravité : 🟠
```

Éviter les commentaires non actionnables (« à revoir », « non conforme ») sans dire par
rapport à quoi et ce qui est attendu.

## 9. Vérifications avant d'envoyer

- Chaque affirmation de fait a-t-elle une source citée ?
- Chaque hypothèse est-elle identifiée comme telle ?
- Le mot « conforme » est-il employé, et si oui, par rapport à quel critère vérifié ?
- Une responsabilité est-elle attribuée, et sur quelle preuve ?
- Un engagement de délai ou de coût est-il pris, et est-il tenable ?
- La demande est-elle claire, avec un destinataire et une échéance ?
- Le texte tiendrait-il relu dans six mois, hors contexte ?
- La validation par l'ingénieur responsable est-elle requise avant transmission ?
