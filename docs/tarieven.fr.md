---
description: "Les tarifs du bureau : forfait ou tarif horaire par type d'expertise, tarif horaire par expert, et suppléments week-end, jour férié et nuit."
---

# Tarifs

Les tarifs avec lesquels Quaymark propose une facture. Montants hors TVA, en euros. Pour un dossier dans une autre devise, la proposition les convertit (voir [Factures](facturen.md#devises-etrangeres)).

## Ouvrir l'écran

En bas du menu, cliquez sur **Administration**, puis sur la tuile **Tarifs**. Seul l'administrateur du bureau voit cet écran.

![Tarifs avec Par type d'expertise, Par expert et Suppléments](images/tarieven-fr.png "Les tarifs")

## Par type d'expertise

Chaque type d'expertise reçoit un **Forfait** (un montant fixe par dossier) ou un **Tarif horaire**, pas les deux : si vous remplissez l'un, l'autre est désactivé sur cette ligne. Laissez les deux vides pour un type que vous ne facturez pas selon un tarif fixe.

## Par expert

Un expert peut avoir son propre **Tarif horaire**. Il prime sur le tarif horaire du type d'expertise. Vide signifie : le tarif horaire du type.

## Suppléments

Un supplément en pourcentage pour le **week-end**, un **jour férié** et la **nuit**. La nuit va de **Nuit à partir de** à **Nuit jusqu'à** (par défaut de 20:00 à 06:00). Le week-end et le jour férié s'appliquent à toute la prestation (le jour où elle commence), le supplément de nuit uniquement aux heures de nuit : une prestation de 18:00 à 21:00 reçoit une heure de supplément de nuit. Si deux s'appliquent, le plus élevé compte ; ils ne s'additionnent pas.

## Accords-cadres

Un donneur d'ordre avec ses propres accords reçoit ses tarifs sur la fiche de la relation, onglet Accords-cadres. Ils priment sur cette grille, y compris sur le tarif d'un expert. → [Accords-cadres](relaties.md#accords-cadres)

## Voir aussi

- [Dossiers](dossiers.md)
