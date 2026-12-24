---
description: "Toutes les parties avec lesquelles le bureau travaille, dans une seule liste : donneurs d'ordre, armateurs, affréteurs, assureurs, P&I clubs, terminaux, agents, contre-experts, courtiers et correspondants."
---

# Relations

Toutes les parties avec lesquelles le bureau travaille, dans une seule liste : donneurs d'ordre, armateurs, affréteurs, assureurs, P&I clubs, terminaux, agents, contre-experts, courtiers et correspondants.

## Ouvrir l'écran

Dans le menu de gauche, cliquez sur **Relations**.

## La liste

- La colonne **Rôles** indique en quelle qualité une relation apparaît dans vos dossiers ; une relation peut avoir plusieurs rôles.
- La colonne **Actif** indique si une relation figure encore dans les listes de choix ; un tiret signifie inactive.
- Le **champ de recherche** cherche sur le nom, le rôle, la commune, le pays, le numéro d'entreprise, l'e-mail et le téléphone.
- Double-cliquez sur une ligne pour ouvrir la **fiche** ; la flèche en début de ligne l'ouvre dans un nouvel onglet. **Nouvelle relation** en crée une.
- La barre **Journal** à droite de la liste s'ouvre sur le journal de la ligne sur laquelle vous êtes : **Notes**, **Tâches**, **Pièces jointes**, **E-mails** et **Historique**, comme sur la fiche. Cliquez une fois sur une autre ligne et le journal suit : inutile d'ouvrir la relation pour voir ce qui y a été noté. La flèche en haut le referme.

![La liste Relations avec leurs Rôles et le bouton Nouvelle relation](images/relaties-lijst-fr.png "La liste Relations")

## Relation

Les données d'une relation.

![La relation Kaaimeeuw Rederij NV : Identité, Adresse et contact, et l'onglet Personnes de contact](images/relatie-fr.png "Une relation")

- **Identité** : type (entreprise ou personne), nom, numéro d'entreprise ou de TVA, rôles, langue, actif et le **Délai de paiement (jours)** de ce donneur d'ordre : chaque nouvelle facture à la relation reçoit ce délai ; vide = le délai de paiement du bureau. Un numéro d'entreprise n'apparaît qu'une fois par pays.
- **Rechercher dans la BCE** complète le nom et l'adresse depuis la Banque-Carrefour des Entreprises. Cela ne fonctionne que pour les entreprises belges.
- **Adresse et contact** : rue, code postal, commune, pays, e-mail, téléphone et une remarque. Quaymark n'enregistre pas une adresse e-mail incorrecte (par exemple une virgule au lieu d'un point).
- **E-mail pour les factures** : les factures et les rappels sont envoyés à cette adresse. Vide = l'adresse e-mail ordinaire.
- Une relation que vous n'utilisez plus passe en **non active** : elle disparaît des listes de choix des nouveaux dossiers, et les anciens dossiers continuent à l'afficher.

Une relation enregistrée a l'onglet **Personnes de contact** (nom, fonction, e-mail, téléphone, langue ; avec **⋯** en fin de ligne, vous en modifiez ou supprimez une, et la suppression est définitive) et le journal avec notes, tâches, pièces jointes, e-mails et historique. L'onglet **E-mails** montre les offres et les rappels de paiement qui sont partis, avec l'adresse et le statut chez le destinataire ; il demande le droit **Voir les factures**.

**Supprimer** déplace la relation vers la corbeille. Vous la restaurez sous **Administration**, **Corbeille**, avec **Restaurer** ; par défaut, seul l'administrateur peut le faire. Si vous ouvrez une relation qui se trouve dans la corbeille (par exemple depuis un ancien dossier), la fiche l'indique en haut et elle ne peut plus qu'être consultée.

L'onglet **Dossiers** affiche les dossiers où la relation apparaît : comme donneur d'ordre ou comme partie, avec son **rôle** (donneur d'ordre, armateur, P&I club …), les plus récents d'abord. Un clic sur une ligne ouvre le dossier. L'onglet apparaît pour qui peut voir les dossiers ; un dossier dans la corbeille n'y figure pas.

## Portail des donneurs d'ordre

Un donneur d'ordre peut suivre lui-même ses dossiers dans le portail des donneurs d'ordre. Pour cela, vous donnez accès à une personne de contact de la relation. Vous ne voyez l'onglet **Portail des donneurs d'ordre** de la fiche qu'avec le droit **Donner et retirer l'accès au portail des donneurs d'ordre**. Par défaut, seul l'administrateur a ce droit ; il l'accorde sous **Administration**, **Rôles**.

- **Qui** : une personne de contact avec une seule adresse e-mail. Si la personne n'y figure pas encore, ajoutez-la d'abord dans l'onglet **Personnes de contact**.
- **Inviter** : choisissez la personne de contact et cliquez sur **Inviter**. Elle reçoit un e-mail, dans sa langue ou à défaut celle de la relation, avec un lien pour choisir elle-même son mot de passe. Le lien est valable 7 jours. À la première connexion, elle active la vérification en deux étapes : sans elle, personne n'entre dans le portail.
- **Statut** : *Invité* (pas encore de mot de passe), *Actif* ou *Désactivé*, et si la vérification en deux étapes est activée. **Inviter à nouveau** envoie un nouveau lien ; le précédent expire.
- **Retirer l'accès** est toujours possible. Si la personne de contact est connectée à ce moment-là, cette session s'arrête dans les cinq minutes. Les deux actions se trouvent sous **⋯** en fin de ligne. Si la relation est dans la corbeille, vous ne pouvez plus inviter personne ; retirer un accès reste possible.
- **Notifications par e-mail aux utilisateurs du portail** est activé par défaut : un e-mail lors d'une décision sur une demande, lorsqu'un dossier est planifié, déplacé ou annulé, lors de l'envoi d'une offre ou d'un message du bureau, et lors de l'émission d'un rapport, d'une lettre, d'un certificat, d'une facture ou d'une note de crédit. Désactivez-le ici pour cette relation ; chaque utilisateur peut aussi le désactiver lui-même. → [Demandes](aanvragen.md#notifications-au-donneur-dordre)

Ce que la personne de contact voit dans le portail :

- **Mes dossiers** : les dossiers dont cette relation est donneur d'ordre, avec le type d'expertise, le navire, le port (par son nom, comme dans la liste des ports), sa propre référence, le statut et la date prévue des travaux. Si le donneur d'ordre a demandé une date que le bureau n'a pas encore confirmée, le dossier affiche **Souhaité le** cette date, **pas encore confirmé**. Pas un dossier dans la corbeille. En haut, le donneur d'ordre recherche par numéro, navire, numéro OMI ou ENI, port, sa propre référence ou numéro de certificat, et par le numéro de police ou de réclamation d'une réclamation à laquelle il est lui-même partie. Si Quaymark a trouvé le dossier grâce à un tel numéro, celui-ci s'affiche. Avec **Tout** et **En cours**, il choisit si les dossiers clôturés et annulés figurent dans la liste ; la recherche porte toujours sur tous les dossiers. Une étiquette **Nouveau rapport** ou **2 nouveaux messages** reste sur le dossier jusqu'à ce qu'il l'ouvre ; après 30 jours, **Nouveau rapport** disparaît de lui-même.
- Pour chaque dossier, les versions **émises** du rapport avec leur type (préliminaire, intermédiaire ou final) et les lettres et certificats émis avec leur type (par exemple Certificat de quantité), en PDF. Jamais un aperçu ni un brouillon. Chaque fichier est d'abord vérifié par rapport à son empreinte. Pour une nouvelle version, le portail indique quelle version elle remplace et pourquoi. **Télécharger** enregistre le PDF sous un nom reconnaissable, par exemple `HQ-2026-0003 v2 NOORDSTER.pdf`.
- **Nouvelle mission** : envoyer une mission, avec pièces jointes. Elle arrive au bureau sous forme de demande et figure sous **Mes demandes** jusqu'à la décision du bureau. → [Demandes](aanvragen.md)
- **Mes factures** : les factures et notes de crédit émises au nom de cette relation, avec leur PDF ; une note de crédit en négatif, avec la facture qu'elle corrige. Pas un brouillon. Le portail n'indique pas si une facture est payée.
- **Analyses** : les constatations des rapports de ses dossiers, comptées par terminal, navire, cargaison, type d'expertise, port, catégorie ou emplacement. Un dossier ne compte qu'avec un rapport que le donneur d'ordre voit déjà, et selon l'état de ce rapport. → [Analyses](analyses.md#dans-le-portail-des-donneurs-dordre)
- Par dossier, la **date convenue** pour le rapport, si l'accord-cadre prévoit un délai ; sous **Analyses**, aussi combien de rapports sont arrivés dans les délais.
- **Messages** en bas d'un dossier : la conversation avec le bureau, avec pièces jointes. À chaque message du bureau, la personne de contact reçoit un e-mail avec un lien. → [Messages](berichten.md#ce-que-voit-le-donneur-dordre)
- Pas d'expert, d'heures, de frais, de constatations ni de photos : ils figurent dans le rapport.

## Accords-cadres

Avec un donneur d'ordre régulier, un bureau convient souvent de tarifs propres. Vous les enregistrez dans l'onglet **Accords-cadres** (visible avec le droit **Voir les factures**).

- **Nouvel accord-cadre** : choisissez **Valable du** et éventuellement **Valable jusqu'au**, et indiquez par type d'expertise un **forfait** ou un **tarif horaire**. À côté de chaque champ figure ce que le bureau facture sans accord. Une ligne vide suit la grille tarifaire du bureau.
- Ce qui ne figure pas dans l'accord suit la [grille tarifaire du bureau](tarieven.md), de même que les suppléments de week-end, de jour férié et de nuit.
- Le **tarif horaire de l'accord prime** sur le tarif propre d'un expert : le donneur d'ordre paie ce qui est convenu, quel que soit l'expert.
- Un dossier suit l'accord en vigueur à la **date de la mission**. Ainsi, le tarif d'un dossier en cours ne change pas lorsqu'un nouvel accord entre en vigueur.
- Deux accords d'un même donneur d'ordre ne peuvent pas se chevaucher.
- Un **délai** est le nombre de jours ouvrables dans lequel le premier rapport doit être émis, compté à partir de la fin de l'inspection planifiée (sans planification : la date de la mission). Le samedi, le dimanche et les jours fériés du pays du site ne comptent pas. La première ligne, **Tous les types d'expertise**, vaut pour tout l'accord ; un délai propre à un type prime. Un accord peut aussi n'avoir qu'un délai, sans tarifs propres.
- Avec un délai, Quaymark indique pour quand le rapport doit être prêt : [dans la liste des dossiers et sur le dossier](dossiers.md#delai-jusquau-rapport), sur la cloche de l'expert, sur le [tableau de bord](aan-de-slag.md) et dans les [analyses](analyses.md#delais).
- La proposition de facture, l'estimation dans l'onglet **Temps et frais** et le tableau de bord calculent avec l'accord. La proposition de facture l'indique aussi.
- Seule la personne qui gère les tarifs peut modifier ou supprimer un accord, avec **⋯** en fin de ligne. Pour une relation dans la corbeille, les accords ne peuvent plus qu'être consultés.

## Voir aussi

- [Dossiers](dossiers.md)
