---
description: "Experts freelance : leur fiche avec tarif horaire et régime de TVA, le rôle Freelance, et le décompte par période en autofacturation."
---

# Freelances

Un expert freelance travaille pour le bureau sur les dossiers qui lui sont attribués, et il est payé par période. Le bureau établit cette facture pour lui (**autofacturation**) : Quaymark reprend ses heures et ses propres frais dans un décompte, à son tarif, avec un numéro et un PDF.

Ce que le bureau facture au **donneur d'ordre** ne change pas : c'est toujours le tarif de l'écran [Tarifs](tarieven.md).

## Ouvrir l'écran

En bas du menu, cliquez sur **Administration**, puis sur la tuile **Freelances**. Seul l'administrateur du bureau voit cet écran.

![Freelances avec Code, Nom de l'entreprise, Tarif horaire (achat), Régime de TVA et Rôle](images/freelancers-fr.png "Les freelances")

La colonne **Rôle Freelance** affiche une coche si le freelance a déjà ce rôle, et sinon *Pas encore*.

**Pas encore au décompte** est le montant de son prochain décompte, hors TVA : ses prestations et ses propres frais jusqu'à aujourd'hui qui ne figurent encore sur aucun décompte. Si la colonne **Décompte** affiche quelque chose (*Pas d'accord*, *Données manquantes*, *Numéro de TVA manquant*, *Pas de tarif horaire* ou *Inactif*), Quaymark n'émet pas de décompte pour lui. Survolez-le : l'explication dit ce qu'il faut compléter sur sa fiche.

## Ajouter un freelance

Un freelance est un utilisateur du bureau. Un nouvel utilisateur est créé par ADM Concept : demandez-le à ADM Concept. Cliquez ensuite ici sur **Nouveau freelance**.

- **Utilisateur** : l'utilisateur du bureau. Quaymark propose un **Nom de l'entreprise** et un **Code** à partir de son nom.
- **Code** : 2 à 6 majuscules ou chiffres, unique dans le bureau. Il figure dans le numéro de chaque décompte : *SB-CODE-ANNÉE-001*. Après le premier décompte, il est figé, pour que les numéros restent une seule série.
- **Nom de l'entreprise**, **Numéro d'entreprise / TVA**, **Rue et numéro**, **Code postal**, **Commune**, **Pays** et **IBAN** : c'est ainsi que le freelance figure comme fournisseur sur le décompte. Vous choisissez le pays dans la liste. Quaymark vérifie les chiffres de contrôle d'un numéro d'entreprise belge et de l'IBAN ; un numéro d'entreprise étranger ne peut pas être vérifié. La rue, la commune et l'IBAN sont nécessaires pour établir un décompte ; en régime normal et en autoliquidation, le numéro de TVA aussi.
- **Tarif horaire (achat)** : ce que le bureau lui paie par heure.
- **Régime de TVA** : *Normal (21 %)*, *Franchise (petite entreprise)* ou *Autoliquidation (cocontractant)*. En franchise et en autoliquidation, la mention légale figure sur le décompte.
- **Accord d'autofacturation le** : la date à laquelle le freelance a accepté par écrit que le bureau établisse ses factures. Sans cette date, ou avec une date postérieure à la période, Quaymark n'émet pas de décompte.
- **Actif** : un freelance qui ne travaille plus pour le bureau passe en inactif. Ses décomptes restent conservés.

![La fiche d'un freelance avec Fournisseur et Accords](images/freelancer-fiche-fr.png "Un freelance")

## Le rôle Freelance

En haut de la fiche, vous voyez si le freelance a déjà le rôle. Cliquez sur **Donner le rôle Freelance** et confirmez.

Avec ce rôle, il ne voit dans l'application web que **Mon travail**, et dans l'application de terrain les dossiers qui lui sont attribués. Il y enregistre constatations, photos et son temps, comme tout expert. Ses autres rôles sont retirés, et sur l'écran **Rôles** il ne figure pas parmi les utilisateurs à qui vous pouvez donner un rôle. Sans ce rôle, il voit tout ce que voit un collaborateur du bureau.

Avec **Retirer le rôle Freelance**, il redevient un collaborateur ordinaire, avec le rôle Utilisateur. Sa fiche et ses décomptes restent. → [Mon travail](mijn-werk.md)

## Décomptes

Ouvrez l'onglet **Décomptes** de la fiche et choisissez une période avec **Du** et **Jusqu'au** (par défaut le mois précédent). Quaymark affiche la proposition : ses prestations et ses propres frais de cette période qui ne figurent encore sur aucun décompte. Les heures à son tarif horaire, les frais à leur montant, avec la TVA selon son régime.

![L'onglet Décomptes avec la proposition et les totaux](images/freelancer-afrekening-fr.png "Un décompte")

Cliquez sur **Émettre le décompte** et confirmez. Le décompte reçoit un numéro et un PDF avec une empreinte (SHA-256). Son contenu est figé : ces prestations et frais ne peuvent plus être modifiés ni supprimés, et ne figurent sur aucun second décompte. Un PDF qui ne correspond plus à son empreinte, Quaymark ne l'ouvre pas.

S'il manque quelque chose (l'accord, les données, un tarif horaire), l'écran le dit et le bouton reste désactivé.

Les décomptes émis figurent en dessous dans une liste, avec le total hors TVA et TVA comprise, qui les a émis et leur **PDF**. Vous pouvez y rechercher, trier et exporter. Le freelance voit le même PDF dans Mon travail.

## Sur le dossier

Dans l'onglet **Temps et frais** d'un dossier, la colonne **Saisi par** indique qui a saisi des frais. Une prestation ou des frais figurant sur un décompte prennent le statut *Repris au décompte* et ne peuvent plus être modifiés. Ce statut ne dit pas que le freelance est déjà payé. La facture au donneur d'ordre et le décompte du freelance sont indépendants l'un de l'autre. → [Dossiers](dossiers.md)

## Voir aussi

- [Mon travail](mijn-werk.md)
- [Comment établir le décompte d'un freelance ?](hoe/freelancer-afrekenen.md)
- [Tarifs](tarieven.md)
