---
description: "Les recettes du flux bancaire lettrées sur les factures, automatiquement quand la communication et le montant correspondent, et des rappels en trois étapes."
---

# Paiements

Cet écran montre quelles factures sont payées et ce qui reste dû. Les opérations sur le compte bancaire du bureau viennent du flux bancaire d'ADM One.

## Ouvrir l'écran

Dans le menu, cliquez sur **Paiements**. Consulter demande le droit **Voir les factures** ; interroger la banque, lettrer, enregistrer et rappeler, le droit **Établir et émettre factures et notes de crédit**. L'administrateur règle ces droits sous **Administration**, **Rôles**.

![Paiements avec ce qui reste ouvert et le Rappel par facture](images/betalingen-fr.png "Les paiements")

## Lier la banque

L'administrateur lie le compte bancaire du bureau dans le portail ADM One (Banque). Quaymark n'a rien à faire pour cela. En haut de l'écran figure le compte lié, pour ceux qui peuvent interroger la banque. Si la banque demande de relier à nouveau (après environ 180 jours), c'est indiqué aussi ; d'ici là, rien de nouveau n'arrive.

Quaymark récupère les opérations à l'ouverture de l'écran, au plus toutes les cinq minutes. **Récupérer maintenant** le fait immédiatement. Si ADM One n'était pas joignable, l'écran l'indique et Quaymark réessaie dès que vous rouvrez l'écran.

## Lettrage automatique

Si la communication structurée d'une facture figure dans l'opération et que le montant est exactement le solde de cette facture, la facture est payée immédiatement. La facture indique alors **Entièrement payée**, avec le paiement en dessous. Si vous avez déjà enregistré le même montant à la main sur cette facture, Quaymark ne lettre pas tout seul : l'opération se trouve alors sous **À traiter**.

## À traiter

Les recettes qui ne sont pas encore entièrement lettrées. Si vous n'en lettrez qu'une partie, la recette reste ici avec le reste comme **Montant**. Quand c'est possible, Quaymark fait une **Proposition** :

- la communication correspond, mais pas le montant (paiement partiel, ou trop payé) ;
- le numéro de facture figure dans le texte du virement ;
- le montant est exactement le solde d'une seule facture d'un client portant ce nom ;
- le même montant a déjà été enregistré à la main sur cette facture. S'il s'agit du même paiement, choisissez **Écarter**. S'il s'agit d'un deuxième paiement, choisissez **Lettrer** ; la fenêtre vous le rappelle encore une fois ;
- la communication désigne une facture dans une autre devise. Le lettrage est alors impossible : enregistrez le paiement sur cette facture avec **Enregistrer un paiement**, dans la devise de la facture, puis écartez l'opération.

**Lettrer** impute l'opération sur la facture choisie. Vous pouvez aussi imputer une partie du montant et le reste sur une autre facture. Le lettrage ne se fait qu'avec une facture dans la même devise que l'opération ; la colonne **Devise** l'indique. **Écarter** retire une opération qui n'est pas un paiement de client, par exemple un remboursement ou un virement entre vos propres comptes. Quaymark demande d'abord confirmation. Avec **Afficher aussi les écartées**, vous la revoyez, et **Rétablir** la remet sous À traiter.

## Ouvert

Les factures émises avec un solde, l'échéance la plus ancienne en premier, avec le statut (**Ouverte** ou **Échue**, comme dans la liste [Factures](facturen.md)) et les jours de retard pour une facture échue. Une note de crédit sur une facture est prise en compte dans le solde.

**Enregistrer un paiement** sert pour un paiement absent du flux bancaire : en espèces, sur un autre compte ou par compensation. Indiquez sous **Remarque** comment le paiement a été fait.

Si un collègue a enregistré quelque chose entre-temps sur la même facture, Quaymark n'enregistre rien et la fenêtre montre le nouveau solde. Votre saisie est conservée. Vérifiez s'il s'agit du même paiement : si oui, choisissez **Annuler** ; sinon, enregistrez à nouveau. Il en va de même avec **Lettrer**.

## Rappels

Après le nombre de jours indiqué dans [Données du bureau](bureaugegevens.md) (par défaut 7, 21 et 35 après l'échéance), la facture affiche **Envoyer : Rappel**, puis **Envoyer : Deuxième rappel** et **Envoyer : Mise en demeure**. Entre deux étapes, il y a au moins la différence entre leurs délais (14 jours par défaut), même si vous commencez tard à rappeler. Un rappel ne part jamais tout seul : uniquement d'un clic, puis avec **Envoyer** dans la fenêtre. Si votre bureau ne peut pas encore envoyer d'e-mails à l'extérieur, Quaymark indique que le rappel a été retenu.

La fenêtre montre l'adresse sous **À** ; vous pouvez la modifier. Quaymark prend l'adresse à laquelle la facture ou son rappel a été envoyé en dernier, sinon **E-mail pour les factures** sur la [fiche relation](relaties.md), sinon l'adresse ordinaire. Si le dernier e-mail à une adresse a été rejeté, Quaymark propose une autre adresse connue.

L'e-mail part via ADM One, dans la langue de la facture, avec la facture en PDF, le montant dû, le compte et la communication structurée. Chaque étape est possible une fois par facture.

La colonne **Rappel** montre la dernière étape, avec la date, l'adresse et le statut chez le destinataire, par exemple **Remis** ou **Rejeté**. L'e-mail figure aussi sur la relation, sous **Journal**, onglet **E-mails**.

Si ADM One ne répond pas, il n'est pas certain que le rappel soit parti et le bouton reste affiché. Rouvrez la fenêtre plus tard : elle mentionne la tentative précédente et propose la même adresse. Cliquez sur **Envoyer** : Quaymark vérifie d'abord auprès d'ADM One si le rappel est déjà parti. Si c'est le cas, il enregistre seulement l'étape et le client ne reçoit pas de deuxième e-mail. Si ADM One ne peut pas le dire, rien ne part et vous réessayez plus tard. Si la fenêtre indique que le rappel est déjà parti, **Envoyer** enregistre seulement l'étape.

## Traité

Les paiements lettrés, avec le client, la devise, la remarque et le nom de la personne qui les a lettrés. Un double-clic ouvre la facture. Au-delà de 200, la liste affiche les 200 derniers et le titre le dit. **Défaire le lettrage** corrige un mauvais lettrage : le paiement ne compte plus et l'opération revient sous À traiter. Le paiement reste conservé, avec le nom de la personne qui l'a défait.

Le même paiement figure deux fois sur une facture ? Cherchez le numéro de facture sous **Traité** et choisissez **Défaire le lettrage** pour le paiement saisi à la main. Laissez celui qui vient de la banque.

## Voir aussi

- [Factures](facturen.md)
- [Données du bureau](bureaugegevens.md)
- [Relations](relaties.md)
