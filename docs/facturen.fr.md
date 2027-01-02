---
description: "Factures et notes de crédit : proposer une facture depuis un dossier, adapter le brouillon, l'émettre avec numéro et QR de paiement, et la corriger par une note de crédit."
---

# Factures

Toutes les factures et notes de crédit du bureau. Une facture se crée en général depuis le dossier, à partir du temps et des frais qui y sont encodés.

## Ouvrir l'écran

Cliquez sur **Factures** dans le menu de gauche. La liste montre les plus récentes en haut. Le statut apparaît sous forme d'étiquette colorée :

- **Brouillon** : pas encore de numéro, librement modifiable ;
- **Ouverte** : émise et pas encore entièrement payée ;
- **Échue** : la date d'échéance est passée et il reste un montant dû ;
- **Payée** : entièrement payée (voir [Paiements](betalingen.md)) ;
- **Créditée** : corrigée par une note de crédit.

Une note de crédit elle-même est **Émise**, avec un signe moins devant le montant : ainsi, un export totalise ce qui a réellement été facturé. La colonne **Solde dû** montre ce qui reste à payer sur une facture. Choisissez **À payer** dans **Statut** pour ne voir que les factures ouvertes et échues. Choisissez une année dans **Année** pour ne voir que les factures de cette année : le chiffre d'affaires de l'année, hors TVA, figure alors au-dessus de la liste. C'est le même montant que sur la carte du chiffre d'affaires du tableau de bord, et un clic sur cette carte ouvre la liste sur cette année. Le même statut figure sur la facture elle-même et dans l'onglet **Temps et frais** du dossier.

Consulter les factures demande le droit **Voir les factures** ; le rôle **Bureau** le donne. Les établir, les émettre et les envoyer demande le droit **Établir et émettre factures et notes de crédit**. L'administrateur règle ces droits sous **Administration**, **Rôles**.

![Factures avec Nouvelle facture et un Brouillon pour HQ-2026-0007](images/facturen-fr.png "Les factures")

## Proposer une facture depuis un dossier

1. Ouvrez le dossier et choisissez l'onglet **Temps et frais**.
2. Cliquez sur **Proposer une facture**.

Quaymark crée un brouillon pour le donneur d'ordre du dossier :

- si le type d'expertise a un **forfait**, une ligne avec ce montant ;
- sinon une ligne par expert avec ses heures multipliées par son tarif horaire, et une ligne distincte pour le supplément (week-end, jour férié ou nuit) lorsqu'il s'applique, le supplément de nuit uniquement pour les heures de nuit ;
- ensuite les frais marqués **Refacturer**.

La première ligne mentionne le navire et le port. Ils figurent aussi en haut de la facture, sous **Notre dossier**, pour que votre client voie tout de suite de quoi il s'agit.

Ce qui figure déjà sur une autre facture n'est pas repris. Les tarifs viennent de [Tarifs](tarieven.md). S'il manque un tarif horaire, la ligne est à 0,00 et Quaymark le signale.

Si Quaymark indique **Il n'y a rien à facturer**, le type d'expertise n'a pas de forfait, le dossier n'a pas de prestations ouvertes et aucuns frais ne sont sur **Refacturer**. Indiquez le forfait dans [Tarifs](tarieven.md), encodez les prestations ou mettez des frais sur **Refacturer**, puis proposez à nouveau la facture.

## Adapter le brouillon

Un brouillon n'a pas encore de numéro et se modifie librement : client, site, date, date de la prestation, langue, référence et lignes. **Ajouter une ligne** ajoute une ligne. La **devise** se choisit dans la même liste que sur le dossier. Un brouillon inutile se jette avec **Supprimer**, à droite en rouge.

Après une modification, cliquez d'abord sur **Enregistrer** : **Aperçu (PDF)**, **Émettre** et **Supprimer** réapparaissent ensuite. Une ligne en cours de saisie est enregistrée aussi.

Si vous retirez une ligne qui vient du dossier, Quaymark demande à l'enregistrement ce qu'il faut en faire, dans la fenêtre **Ne figure plus sur cette facture** :

- **Facturer plus tard** : le travail revient dans [À facturer](#a-facturer) et dans la prochaine proposition de ce dossier ;
- **Ne pas refacturer** : le travail ne revient plus dans À facturer. Des frais passent sur Ne pas refacturer ; des prestations restent liées à cette facture.

La **date de la prestation** est le jour où le travail a été fourni. Une facture issue de **Proposer une facture** reçoit le dernier jour des prestations qui y figurent ; sans prestations, le champ reste vide. La date figure sur la facture et est transmise via Peppol. Si le champ est vide, Quaymark vous avertit sur le brouillon, puis avant l'émission et avant l'envoi. Complétez la date avant d'émettre la facture ; ensuite, ce n'est plus possible. Pour un acompte, laissez le champ vide.

![Un Brouillon avec Client, Site, Lignes et Ajouter une ligne](images/factuur-fr.png "Un brouillon de facture")

La **TVA** est proposée selon le client :

- le même pays que le bureau : le taux normal ;
- un autre pays de l'UE, avec numéro de TVA : **autoliquidation** (le client paie la TVA) ;
- un autre pays de l'UE, sans numéro de TVA : le taux normal ;
- un pays hors UE : **hors champ**.

Si nécessaire, adaptez-la par ligne. La mention légale qui accompagne l'autoliquidation ou le hors champ figure sur la facture.

**Aperçu (PDF)** montre la facture telle qu'elle partira, avec APERÇU dessus. Rien n'est enregistré.

## Émettre

Il faut pour cela les [données du bureau](bureaugegevens.md) (nom, adresse, numéro de TVA et IBAN) et le pays du client sur sa [fiche relation](relaties.md). En cas d'autoliquidation, son numéro de TVA doit aussi figurer sur cette fiche.

Cliquez sur **Émettre** et confirmez. La facture reçoit alors :

- son **numéro**, par site et par année (F-HQ-2026-0001) ;
- son **échéance** selon le délai de paiement du donneur d'ordre (sur sa fiche relation), à défaut celui du bureau ;
- une **communication structurée** et un **QR de paiement** qu'une application bancaire peut scanner.

Le PDF est figé avec son empreinte (SHA-256). La facture ne peut ensuite plus être modifiée ni supprimée. Une facture ne peut pas être datée dans le futur, ni avant la dernière facture émise du même site. Si un collègue a modifié le brouillon entre-temps, Quaymark n'émet rien et montre le nouvel état : vérifiez-le et cliquez à nouveau.

## Envoyer par e-mail

Une facture ou une note de crédit émise s'envoie avec **Envoyer par e-mail** dans le bloc **Par e-mail**. Une adresse figure déjà sous **À** ; vous pouvez la modifier. Quaymark prend l'adresse à laquelle cette facture a été envoyée en dernier, sinon **E-mail pour les factures** sur la fiche relation du client, sinon son adresse ordinaire. Si le dernier e-mail à une adresse a été rejeté, Quaymark propose une autre adresse connue.

Le PDF est joint, avec un court texte dans la langue de la facture : le numéro et la date, et pour une facture ce qui **reste à payer**, l'échéance et la communication. Si elle est payée ou créditée, l'e-mail indique qu'il n'y a plus rien à payer. La fenêtre montre cette phrase avant l'envoi.

Chaque e-mail reste dans le bloc, avec l'adresse et le statut chez le destinataire : par exemple **Envoyé**, **Remis** ou **Rejeté**. S'il est rejeté, l'e-mail n'est pas arrivé : vérifiez l'adresse et renvoyez-le.

S'il n'est **pas certain** qu'un e-mail soit parti, parce qu'ADM One n'a pas répondu ou que Quaymark a redémarré pendant l'envoi, le bloc vous avertit. Renvoyez-le à la même adresse : s'il était déjà parti, le client n'en reçoit pas un deuxième. À une autre adresse, c'est un nouvel e-mail. Si vous n'avez pas besoin de le savoir, par exemple parce que l'adresse était erronée, cliquez sur **Fermer l'avertissement**. L'e-mail reste dans la liste avec la mention **Envoi incertain**.

Une version d'essai n'envoie pas d'e-mail à l'extérieur ; la fenêtre le signale alors.

## Envoyer via Peppol

Une facture ou une note de crédit émise peut être envoyée par voie électronique à la comptabilité du client avec **Envoyer via Peppol**. Quaymark vérifie d'abord que le client est sur le réseau Peppol. Son numéro de TVA est nécessaire : complétez-le sur sa [fiche relation](relaties.md).

Chaque tentative figure dans le bloc **Peppol** de la facture :

- **Acceptée** : la facture est partie. **Demander le statut** indique si elle a été livrée.
- **Refusée** : la raison est indiquée. Corrigez-la et renvoyez.
- **Inconnu** : pas de réponse claire. La facture est peut-être partie. Demandez le statut, ou renvoyez sans crainte : la même facture ne part pas deux fois.
- **Pas certain qu'elle soit partie** : ADM One n'a pas répondu, ou Quaymark a redémarré pendant l'envoi. Cliquez à nouveau sur **Envoyer via Peppol** et choisissez **Présenter à nouveau**. Si la facture était déjà partie, elle ne part pas une deuxième fois et vous le voyez dans le bloc.

Si le client n'est pas sur Peppol, envoyez la facture [par e-mail](#envoyer-par-e-mail).

## Devises étrangères

Une facture reçoit la devise du [dossier](dossiers.md). Si ce n'est pas l'euro :

- la **proposition** convertit les [tarifs](tarieven.md), exprimés en euros, dans la devise du dossier, au taux de référence de la Banque centrale européenne (BCE). Quaymark indique le taux utilisé. Les frais se saisissent dans la devise du dossier : ils ne sont pas convertis ;
- à l'**émission**, Quaymark fixe le taux de la date de facture : le dernier publié par la BCE ce jour-là ou avant. La facture mentionne la **contre-valeur en euros** : hors TVA, la TVA et TVA comprise, avec le taux et sa date. Le taux et la contre-valeur figurent aussi sur la facture dans Quaymark ;
- le **chiffre d'affaires** de la page d'accueil compte en euros, au taux de chaque facture ;
- la facture peut aussi partir par **Peppol** : la TVA y est alors aussi transmise en euros, au taux indiqué sur la facture. C'est le même montant que la contre-valeur sur la facture.

Sans taux (le taux de la BCE est momentanément indisponible), Quaymark n'émet pas la facture et le signale. Réessayez plus tard : Quaymark ne calcule jamais avec un taux estimé ou ancien. Une facture en euros n'est pas concernée.

## Corriger par une note de crédit

Une erreur sur une facture émise se corrige avec **Créer une note de crédit**. Un brouillon de note de crédit est créé pour le montant total. Ce n'est qu'après son émission que la facture est créditée et que ses prestations et frais sont libérés pour une nouvelle facture.

La note de crédit porte la date d'aujourd'hui. Vous pouvez la modifier, mais pas choisir un jour antérieur à la date de la facture. Le même jour est accepté.

## Une facture indépendante

**Nouvelle facture** dans la liste crée une facture sans temps ni frais, par exemple pour un acompte.

## À facturer

Le travail de chaque dossier qui ne figure encore sur aucune facture : les prestations ouvertes, les frais à refacturer et le forfait des dossiers terminés, en estimation hors TVA, dans la devise du dossier. L'estimation calcule comme la proposition de facture, avec les suppléments de week-end, de nuit et des jours fériés du pays du site. Pour un dossier dans une autre devise que l'euro, l'estimation convertit les tarifs au taux du jour, comme la proposition. S'il n'y a pas de taux aujourd'hui, l'estimation reste vide et la liste l'indique ; le tableau de bord affiche alors **pas de taux** à côté de cette devise. Ouvrez la liste avec **À facturer** sur cette page, ou avec la carte **À facturer** du tableau de bord.

- La plus grande estimation est en haut.
- Un clic sur une ligne ouvre l'onglet **Temps et frais** du dossier : c'est là que vous proposez la facture. → [Proposer une facture depuis un dossier](#proposer-une-facture-depuis-un-dossier)

## Voir aussi

- [Données du bureau](bureaugegevens.md)
- [Tarifs](tarieven.md)
- [Modèles](sjablonen.md)
