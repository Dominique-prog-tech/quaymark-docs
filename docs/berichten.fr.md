---
description: "Messages par dossier entre donneur d'ordre et bureau : dans le portail des donneurs d'ordre et sur le dossier, avec pièces jointes, accusé de lecture et la cloche."
---

# Messages

Un donneur d'ordre pose sa question sur un dossier dans le portail des donneurs d'ordre, et le bureau répond sur le dossier lui-même. Toute la conversation reste ainsi avec le dossier, avec les pièces jointes, et non dans une boîte mail.

![L'onglet Messages d'un dossier : une question du donneur d'ordre et la réponse du bureau](images/berichten-fr.png "Messages")

## L'onglet Messages

Chaque dossier avec un donneur d'ordre a l'onglet **Messages**. Ceux qui peuvent voir les dossiers peuvent lire ; écrire demande le droit **Modifier les dossiers** (**Administration**, **Rôles**).

- Écrivez votre message et cliquez sur **Envoyer**. Ajoutez des pièces jointes si utile : 5 au maximum, de 10 Mo chacune au maximum (PDF, photo, Word, Excel, texte ou e-mail). Vous pouvez choisir plusieurs fois ; la croix retire un fichier. Si un fichier n'est pas accepté, seul ce fichier est écarté et l'écran indique pourquoi.
- Les messages du donneur d'ordre sont à gauche, ceux du bureau à droite. Sous vos propres messages figure **Lu le** avec la date, ou **Pas encore lu**.
- Un message que vous n'aviez pas encore lu porte le libellé **Nouveau**. Ouvrir l'onglet lit la conversation.
- Un message n'est jamais modifié ni supprimé. Une erreur se rectifie par un nouveau message.

Si le dossier n'a pas de donneur d'ordre, il n'y a personne avec qui échanger. Choisissez d'abord un donneur d'ordre dans l'onglet **Général**.

Si le donneur d'ordre n'a pas accès au portail des donneurs d'ordre, ou n'a pas encore choisi de mot de passe après son invitation, l'onglet l'indique en haut : personne ne voit votre message et aucun e-mail n'est envoyé. Si ses notifications du portail sont désactivées, l'onglet indique qu'il ne reçoit pas d'e-mail. Le lien mène à la fiche du donneur d'ordre, où vous réglez l'accès (onglet **Portail des donneurs d'ordre**).

## L'écran Messages

Cliquez dans le menu sur **Messages** pour chaque conversation avec un donneur d'ordre, la plus récente d'abord, avec le dernier message et le nombre encore **Non lus** pour vous. La colonne **Statut** indique **En attente de réponse** tant que le dernier message vient du donneur d'ordre, même si quelqu'un l'a déjà lu ; après votre réponse, elle indique **Répondu**. Un clic sur une ligne ouvre l'onglet Messages du dossier.

![L'écran Messages avec chaque conversation, le dernier message et le nombre de non lus](images/berichten-overzicht-fr.png "Messages")

## La cloche

La cloche en haut à droite montre un nouveau message d'un donneur d'ordre à l'expert du dossier et à qui, côté bureau, a déjà écrit dans cette conversation. Si le dossier n'a pas d'expert et que personne n'a encore écrit, tous ceux qui peuvent modifier les dossiers le voient. C'est aussi le cas si aucune de ces personnes ne peut lire la cloche, par exemple un freelance ou une personne dont le compte est désactivé. Un clic sur la notification ouvre la conversation.

## Ce que voit le donneur d'ordre

Dans le portail des donneurs d'ordre, la conversation figure en bas de la page du dossier, sous **Messages**. Le bureau y apparaît avec le nom du collaborateur et le nom du bureau.

- À chaque message du bureau, le donneur d'ordre reçoit un e-mail avec un lien vers le portail. Le texte lui-même n'est pas dans l'e-mail : il reste derrière la connexion avec vérification en deux étapes.
- Si le donneur d'ordre n'a pas encore lu votre message précédent et qu'un e-mail à ce sujet est déjà parti ces dernières 24 heures, il n'en reçoit pas de second pour un nouveau message. Ensuite, il en reçoit de nouveau un.
- L'e-mail suit la préférence de notification du donneur d'ordre. → [Relations](relaties.md#portail-des-donneurs-dordre)

## Dans le dossier de preuves

La conversation fait partie du dossier de preuves du dossier, dans le répertoire `messages/` : `conversation.json` et `conversation.csv` (les noms sont dans la langue du dossier) avec expéditeur, heure, texte et date de lecture par l'autre partie, et les pièces jointes. Chaque pièce jointe est vérifiée par rapport à son empreinte (SHA-256) ; si l'une ne correspond pas, Quaymark ne crée pas de dossier de preuves. → [Dossiers](dossiers.md)
