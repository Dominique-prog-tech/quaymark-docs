---
description: "Le donneur d'ordre confirme la mission et les conditions générales du bureau, par un lien ou dans le portail des donneurs d'ordre ; avec la preuve de qui, quand et quelle version."
---

# Confirmation de mission

Avec une confirmation de mission, vous établissez que le donneur d'ordre accepte la mission, le tarif et les conditions générales du bureau. Le donneur d'ordre confirme par un lien dans un e-mail, ou dans le portail des donneurs d'ordre.

## Définir les conditions générales

En bas du menu, cliquez sur **Administration**, puis sur la tuile **Conditions générales**. Cet écran demande le droit **Gérer les conditions générales** (par défaut, seul l'administrateur ; vous le donnez sous **Administration**, **Rôles**).

1. Cliquez sur **Nouvelle version**. Le texte de la version en vigueur est déjà prêt, dans chaque langue qu'elle comporte.
2. Adaptez le texte. Une seule langue suffit : une langue laissée vide affiche le texte de la première langue remplie.
3. Cliquez sur **Enregistrer la version**.

Si rien n'a changé par rapport à la version en vigueur, Quaymark n'en enregistre pas de nouvelle : une version qui ne change rien ne reçoit pas de numéro. La nouvelle version s'applique à chaque confirmation envoyée ensuite. Une version n'est jamais modifiée ni supprimée : le donneur d'ordre accepte toujours une version précise. Double-cliquez sur une version pour voir son texte et son empreinte (SHA-256).

Sans conditions générales, aucune confirmation de mission ne peut partir.

## Envoyer une confirmation

En haut de la fiche du dossier se trouve le cadre **Confirmation de mission**, avec l'état du dossier.

1. Enregistrez le dossier avec un donneur d'ordre.
2. Cliquez sur **Envoyer la confirmation**.
3. Choisissez la **Personne de contact** du donneur d'ordre, ou choisissez **Autre adresse** et remplissez l'**E-mail**.
4. Cliquez sur **Envoyer**.

Le donneur d'ordre reçoit un e-mail avec un lien, avec le nom et l'adresse de réponse de votre bureau. Vous retrouvez l'e-mail dans le journal du dossier, sous **E-mails**. Le lien est valable 14 jours. **Renvoyer** crée un nouveau lien et retire le précédent ; **Retirer** invalide le lien sans en envoyer un nouveau.

La confirmation décrit la mission : le numéro de dossier, le type d'expertise, le navire, le nom du port, la date, la référence du donneur d'ordre, le tarif et la description. Le tarif provient de l'offre acceptée, sinon de l'accord-cadre avec le donneur d'ordre, sinon des tarifs du bureau. Les tarifs et l'accord-cadre sont en euros, et le tarif figure ainsi dans la confirmation. Si la devise du dossier n'est pas l'euro, le montant dans cette devise est ajouté à titre indicatif, avec le taux de la BCE du jour : la facture convertit plus tard au taux de son propre jour. Une offre est déjà dans la devise du dossier. → [Tarifs](tarieven.md)

## Ce que voit le donneur d'ordre

Le lien ouvre une page avec la mission et les conditions générales, en quatre langues. Le donneur d'ordre tape son nom complet, coche qu'il est d'accord et clique sur **Confirmer la mission**. Il peut aussi choisir **Je ne confirme pas cette mission**. Ensuite, le lien ne fonctionne plus.

Si le donneur d'ordre a accès au portail des donneurs d'ordre, il voit la même confirmation dans le dossier et peut aussi y confirmer ou refuser. Ensuite, le portail indique dans le dossier qui a confirmé ou non, et quand. → [Comment donner accès à un donneur d'ordre ?](hoe/klantenportaal.md)

## Conditions dans le portail

Si le bureau a des conditions générales, le donneur d'ordre les accepte aussi lorsqu'il envoie une **Nouvelle mission** ou **Accepte** une offre dans le portail des donneurs d'ordre. La version en vigueur figure sous le formulaire, dans la langue du donneur d'ordre. Il coche **J'accepte les conditions générales** ; sans cette case cochée, il ne peut ni envoyer ni accepter. Si vous enregistrez entre-temps une nouvelle version, le portail indique que les conditions ont changé et affiche le nouveau texte. Il accepte alors cette version.

Quaymark conserve la version qu'il a acceptée, avec son empreinte, son compte, sa langue et le moment. Vous le voyez sur la fiche de la demande et dans le cadre **Confirmation de mission** du dossier, à côté de **Confirmée par l'offre** ou **Confirmée par la demande**. Si le bureau n'a pas de conditions générales, rien ne change. Une offre que vous acceptez vous-même, et une demande ou une offre antérieure au 14 décembre 2026, ne portent pas d'acceptation des conditions.

## L'état du dossier

- **Non envoyée** : aucune confirmation n'a encore été envoyée.
- **Envoyée** : le donneur d'ordre n'a pas encore répondu.
- **E-mail non parti** : l'e-mail avec le lien a été refusé ou retenu, ou ADM One était injoignable. Le message affiché à l'envoi en donne la raison. Le lien lui-même fonctionne : transmettez-le vous-même, ou cliquez sur **Renvoyer**.
- **E-mail incertain** : ADM One n'a pas répondu, ou Quaymark a redémarré pendant l'envoi. Cliquez sur **Renvoyer** et choisissez la même adresse. Le lien reste alors le même et, si l'e-mail était déjà parti, le donneur d'ordre n'en reçoit pas un deuxième. Si la mission a changé entre-temps, un nouvel e-mail part avec un nouveau lien. Un montant dans une autre devise garde le taux de la première tentative.
- **Acceptée** : avec le nom tapé par le donneur d'ordre, l'heure, le canal (par le lien ou dans le portail des donneurs d'ordre) et la version des conditions.
- **Refusée** : le donneur d'ordre ne confirme pas cette mission. Prenez contact et envoyez au besoin une nouvelle confirmation.
- **Expirée** : le lien a expiré après 14 jours sans réponse.
- **Retirée** : le bureau a retiré le lien.
- **Confirmée par l'offre** ou **Confirmée par la demande** : le dossier est issu d'une offre acceptée par le donneur d'ordre, ou d'une demande dans le portail des donneurs d'ordre. L'explication à côté de l'état indique laquelle des deux. Une confirmation séparée n'est alors pas nécessaire. Une demande via le [formulaire web](aanvragen.md#formulaire-web) ne compte pas : ce formulaire est anonyme, n'importe qui peut le remplir. Un tel dossier commence comme non confirmé ; envoyez une confirmation à la personne qui l'a introduite. → [Offres](offertes.md), [Demandes](aanvragen.md)

Chaque acceptation ou refus apparaît aussi comme note dans le journal du dossier.

## Ce qui est conservé

Quaymark conserve ce que le donneur d'ordre a vu (la mission et la version des conditions, avec une empreinte), et pour une réponse par le lien le nom, l'heure, l'adresse IP, le navigateur et l'empreinte de la page affichée. Dans le portail des donneurs d'ordre, c'est le compte du donneur d'ordre. Tout cela est uniquement ajouté, jamais modifié. Si un dossier est effacé après son délai de conservation, sa confirmation l'est aussi. → [Délais de conservation](bewaartermijnen.md)

## Émettre un rapport sans confirmation

Si le dossier n'a pas de confirmation acceptée, l'onglet **Rapport** affiche un avertissement. À l'émission, Quaymark demande une **Justification** : pourquoi émettez-vous quand même le rapport ? Elle est conservée avec votre nom et l'heure, et figure ensuite dans le cadre **Confirmation de mission**. Cliquez sur **Continuer l'émission** pour poursuivre. → [Dossiers](dossiers.md)

## Voir aussi

- [Dossiers](dossiers.md)
- [Offres](offertes.md)
- [Tarifs](tarieven.md)
