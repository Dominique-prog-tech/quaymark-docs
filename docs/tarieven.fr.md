---
description: "Les tarifs du bureau : forfait ou tarif horaire par type d'expertise, tarif horaire par expert, et suppléments week-end, jour férié et nuit."
---

# Tarifs

Les tarifs avec lesquels Quaymark propose une facture. Montants hors TVA, en euros. Pour un dossier dans une autre devise, la proposition les convertit (voir [Factures](facturen.md#devises-etrangeres)).

## Ouvrir l'écran

En bas du menu, cliquez sur **Administration**, puis sur la tuile **Tarifs**. Seul l'administrateur du bureau voit cet écran.

![Tarifs avec Grille tarifaire, Par type d'expertise, Par expert et Suppléments](images/tarieven-fr.png "Les tarifs")

## Grilles tarifaires

En haut figure la **Grille tarifaire** affichée. La première grille vaut **Depuis le début** ; celle qui s'applique aujourd'hui porte **(en vigueur)**, et sous le choix figure sa période de validité.

Vos tarifs changent à une date donnée ? Créez une nouvelle grille :

1. Cliquez sur **Nouveaux tarifs à partir du…** et choisissez le jour où ils entrent en vigueur. Quaymark propose le premier jour du mois suivant.
2. Cliquez sur **Créer**. La nouvelle grille commence comme une copie des tarifs en vigueur ce jour-là.
3. Adaptez les montants et cliquez sur **Enregistrer**.

Un dossier est calculé avec la grille de la **date de sa mission**, et sans date avec celle du jour de sa création. Un dossier arrivé en décembre garde ainsi les tarifs de décembre, même s'il n'est facturé qu'en janvier. Une offre est calculée avec la grille de sa date. L'accord-cadre du donneur d'ordre est choisi au même jour.

Une grille reste modifiable. Une grille qui n'est pas encore en vigueur peut être supprimée avec **Supprimer** : les dossiers sont alors calculés avec la grille précédente. La première grille et une grille déjà en vigueur restent. Si vous choisissez un jour déjà passé, la fenêtre vous avertit : un dossier dont la mission date de ce jour ou après recevra les nouveaux tarifs à sa prochaine proposition de facture. Une facture émise ne change jamais.

## Par type d'expertise

Chaque type d'expertise reçoit un **Forfait** (un montant fixe par dossier) ou un **Tarif horaire**, pas les deux : si vous remplissez l'un, l'autre est désactivé sur cette ligne. Laissez les deux vides pour un type que vous ne facturez pas selon un tarif fixe.

## Par expert

Un expert peut avoir son propre **Tarif horaire**. Il prime sur le tarif horaire du type d'expertise. Vide signifie : le tarif horaire du type. Un expert qui n'est plus actif n'y figure encore que si un tarif est rempli pour lui.

## Suppléments

Un supplément en pourcentage pour le **week-end**, un **jour férié** et la **nuit**. La nuit va de **Nuit à partir de** à **Nuit jusqu'à** (par défaut de 20:00 à 06:00). Le week-end et le jour férié s'appliquent à toute la prestation (le jour où elle commence), le supplément de nuit uniquement aux heures de nuit : une prestation de 18:00 à 21:00 reçoit une heure de supplément de nuit. Si deux s'appliquent, le plus élevé compte ; ils ne s'additionnent pas.

## Accords-cadres

Un donneur d'ordre avec des accords spécifiques reçoit ses tarifs sur la fiche de la relation, onglet Accords-cadres. Ils priment sur cette grille, y compris sur le tarif d'un expert. → [Accords-cadres](relaties.md#accords-cadres)

## Voir aussi

- [Dossiers](dossiers.md)
