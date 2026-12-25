---
description: "Le planning par expert : planifier les dossiers en les glissant, absences, jours fériés, avertissements et votre propre agenda."
---

# Planning

Qui fait quel dossier, et quand : une colonne par expert, avec les dossiers sous forme de blocs dans le temps.

## Ouvrir l'écran

Cliquez sur **Planning** dans le menu de gauche. Vous voyez le jour même ; en haut à droite, vous choisissez un jour, une semaine de travail ou une semaine, et les flèches permettent de naviguer.

Planifier et saisir des absences demande le droit **Planifier et saisir les absences** ; avec le seul droit **Voir le planning**, on ne fait que consulter. L'administrateur règle ces droits sous **Administration**, **Rôles**.

Le planning s'actualise chaque minute. Si vous déplacez un dossier qu'un collègue a déjà déplacé entre-temps, rien ne se passe : Quaymark affiche le nouveau planning et vous demande de glisser à nouveau si vous le voulez encore.

![Planning avec À planifier, Ajouter une absence et la colonne de Demo Surveyor](images/planning-fr.png "Le planning")

## À planifier

À gauche figurent les dossiers ouverts sans expert ou sans horaire, avec leur numéro, statut, type d'expertise, navire, port et expert (s'il est déjà choisi), et l'horaire s'il est déjà connu. Double-cliquez sur une carte pour ouvrir le dossier. À partir de six cartes, un champ de recherche apparaît au-dessus : par numéro, navire, type d'expertise, port ou expert.

## Planifier un dossier

Glissez une carte depuis **À planifier** vers la colonne d'un expert et l'heure à laquelle le travail commence. Le dossier reçoit cet expert et cet horaire, et un dossier au statut **Nouveau** passe à **Planifié**. Un autre statut reste inchangé.

Vous pouvez aussi saisir l'horaire sur la fiche du dossier : **Prévu le** et **Prévu jusqu'au**.

## Déplacer et heure de fin

- Déplacez un bloc vers une autre heure, un autre jour ou un autre expert.
- Étirez un bloc pour modifier l'heure de fin. Sans heure de fin, un dossier occupe deux heures au planning.
- Cliquez sur un bloc pour **Ouvrir le dossier** ou **Remettre dans À planifier** : l'horaire disparaît, l'expert reste, et un dossier au statut **Planifié** redevient **Nouveau**.

Chaque dossier figure à l'heure de son site, comme sur la fiche.

Si le donneur d'ordre suit ses dossiers dans le portail, il reçoit un e-mail sur l'heure prévue, dix minutes après votre dernière modification. Vous pouvez donc encore déplacer : il reçoit au plus un e-mail, avec la différence par rapport à la dernière heure qu'il a reçue. Si vous déplacez un dossier, le retirez du planning ou l'annulez, l'e-mail le dit aussi. → [Notifications au donneur d'ordre](aanvragen.md#notifications-au-donneur-dordre)

Le planning affiche les heures de 06:00 à 20:00. Si les jours affichés contiennent quelque chose de plus tôt ou de plus tard, comme un navire qui arrive la nuit ou une garde, il ajoute ces heures, en gris ; si cela passe minuit, toute la journée.

## Colonnes

Chaque utilisateur du bureau a une colonne. Avec **Choisir les colonnes**, vous retirez du planning les personnes qui ne se déplacent jamais, comme l'administration. Ce choix vaut pour tout le bureau. Si une mission ou une garde leur est attribuée, la colonne réapparaît d'elle-même.

Un dossier d'une personne dont le compte est désactivé figure dans la colonne **Non attribué**. Glissez-le vers la colonne d'un collègue.

## Absences

**Ajouter une absence** enregistre un congé, une maladie, une formation ou une autre absence, pour un utilisateur, d'un jour jusqu'à un jour inclus. Elle figure en haut de la colonne de cet utilisateur. Cliquez dessus et choisissez **Modifier l'absence** pour la modifier ou la supprimer ; une absence supprimée se trouve dans la corbeille (**Administration**, **Corbeille**), avec le nom, le type et les jours. Une maladie est une donnée de santé : les collègues qui ne planifient pas voient seulement **Absent**, sans remarque. L'utilisateur lui-même et ceux qui planifient voient le type et la remarque.

Si des missions tombent déjà ces jours-là, un message en haut les cite après l'enregistrement. Un clic sur une mission affiche son jour.

## Jours fériés

Les jours fériés légaux du pays de vos sites y figurent d'office, en haut de chaque colonne. Si Quaymark ne connaît pas les jours fériés d'un pays, le planning l'indique au-dessus du calendrier. S'ils arrivent plus tard, il l'indique aussi et se complète tout seul.

## Avertissements

Si un dossier tombe sur une absence de l'expert, un jour férié ou un autre dossier du même expert, c'est permis : un navire n'attend pas la fin d'un jour férié, et deux courtes missions dans le même port vont ensemble. Le bloc devient alors rouge, et le planning indique pourquoi.

Si le type d'expertise exige une habilitation que l'expert n'a pas de valide ce jour-là, le planning avertit de la même manière. Voir [Habilitations](bevoegdheden.md).

Vous recevez les mêmes avertissements sur la fiche d'un dossier et lorsque vous acceptez une demande, dès que vous choisissez un expert et une date.

## Mon agenda

En haut du planning se trouve le bloc **Mon agenda**. Il place vos propres dossiers planifiés et vos gardes dans votre agenda Google ou Microsoft (Outlook).

1. Cliquez sur **Connecter avec Google** ou **Connecter avec Microsoft**.
2. Connectez-vous et donnez votre autorisation. Vous revenez ensuite automatiquement au planning.
3. Votre compte contient maintenant un agenda séparé **Quaymark**.

Ce qu'il contient :

- **Chaque dossier dont vous êtes l'expert**, dès qu'il a une heure, de **Prévu le** à **Prévu jusqu'au** (sans heure de fin, deux heures). Le titre est le numéro et le type d'expertise ; la description mentionne le navire, le port et un lien vers le dossier. Le donneur d'ordre et les montants n'y figurent pas.
- **Vos gardes**, avec le site.
- D'un mois en arrière à douze mois en avant. Un dossier clôturé reste ; un dossier annulé ou supprimé disparaît.

Quaymark met votre agenda à jour après chaque modification du planning, d'un dossier ou des gardes. **Mettre à jour** le fait immédiatement. Cela fonctionne dans un seul sens : ce que vous modifiez dans Google ou Outlook sur un rendez-vous de Quaymark ne revient pas, et la mise à jour suivante le rétablit.

Les heures sont en heure belge. Si un site se trouve dans un autre fuseau horaire, son heure locale figure dans la description.

Le bloc vous avertit lorsque vous seul pouvez résoudre un problème :

- **Autorisation expirée** : reconnectez-vous avec le bouton du message. D'ici là, votre agenda n'est plus mis à jour.
- **Votre agenda deviendrait vide** : si vous aviez au moins dix rendez-vous et qu'il n'y en a soudain plus aucun, Quaymark ne le transmet qu'après votre confirmation.

**Déconnecter** vide d'abord l'agenda Quaymark, puis rompt la connexion. Vous supprimez vous-même l'agenda vide dans Google ou Outlook.

## Dans l'application de terrain

L'expert voit son planning dans l'application de terrain, même sans réseau : les dossiers ouverts qui lui sont attribués, par jour (**Antérieur (encore ouvert)**, **Aujourd'hui**, **Demain**, **Cette semaine**, **Plus tard**, **Non planifié**). Chaque dossier indique la plage horaire à l'heure du site, le navire, le port et le terminal. **Itinéraire** ouvre l'application de cartes de l'appareil sur le terminal et le port. → [Mes dossiers dans l'application de terrain](veldapp/mijn-dossiers.md)

## Voir aussi

- [Dossiers](dossiers.md)
- [Comment planifier un dossier ?](hoe/dossier-plannen.md)
