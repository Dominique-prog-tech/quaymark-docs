---
description: "Travailler hors connexion avec l'application de terrain : ce qui attend sur l'appareil, quand cela part, et que faire d'une action refusée."
---

# Hors connexion

À bord, le réseau disparaît souvent : dans une cale, dans une salle des machines, au mouillage. L'application de terrain continue alors de fonctionner. Ce que vous faites, elle l'enregistre d'abord sur l'appareil. À la synchronisation suivante avec du réseau, cela part vers Quaymark. → [Quand cela part](#quand-cela-part)

## Ce que vous voyez hors connexion

À chaque synchronisation, l'application récupère vos dossiers ouverts en entier. Hors connexion, vous voyez l'état de la dernière fois, avec en haut de Mes dossiers *Hors connexion — dernier état récupéré*.

Synchronisez donc avant de monter à bord, tant que vous avez du réseau. → [Synchroniser](mijn-dossiers.md#synchroniser)

## Ce que vous pouvez faire hors connexion

Tout ce que vous consignez à bord :

- des [constatations](vaststellingen.md) avec photos ;
- répondre à la [check-list](checklist.md) ;
- [faire signer](laten-tekenen.md) ;
- [les conditions et les présents](aan-boord.md#conditions-et-presents) et [des événements de la chronologie](aan-boord.md#chronologie) ;
- [notes vocales, codes, documents de bord et sondages](aan-boord.md) ;
- [enregistrer le temps](tijd.md) ;
- commencer et terminer le travail.

Après l'enregistrement, l'application dit *Enregistré sur l'appareil — envoyé dès qu'il y a du réseau.* Sur la carte figure un nuage, avec *pas encore envoyé*.

## Quand cela part

L'application envoie à chaque synchronisation : quand Mes dossiers s'ouvre, quand vous revenez dans l'application, et avec **Synchroniser**. Elle envoie dans l'ordre où vous avez travaillé : d'abord une constatation, puis ses photos et la signature qui la contient. Une photo est envoyée par morceaux : si le réseau disparaît en cours de route, l'envoi reprend la fois suivante là où il s'est arrêté.

Ce qui est envoyé reçoit une coche.

## À envoyer

Si quelque chose attend, il est écrit **… en attente** en haut à droite de Mes dossiers, et **À envoyer** figure dans le menu avec le nombre. Touchez-le pour la liste : par action, ce que c'est et quand vous l'avez fait, avec *en attente d'envoi*. S'il est écrit **Tout a été envoyé.**, Quaymark a reçu toutes vos actions. Une photo encore en route ne figure pas dans cette liste : elle part à la synchronisation suivante.

![L'écran À envoyer avec une Constatation, sa description, l'heure et en attente d'envoi.](../images/app-wachtrij-fr.png "À envoyer"){ width="320" }

### Une action refusée

Il arrive que Quaymark refuse quelque chose : parce que le dossier a été clôturé entre-temps, parce qu'un texte est trop long, ou parce que le bureau a modifié les mêmes données entre-temps. Si le bureau a confié le dossier à un autre expert, ou a modifié le statut du dossier entre-temps, Quaymark refuse aussi ce qui ne convient plus : contactez alors le bureau. En haut de Mes dossiers, il est alors écrit en rouge *… refusé(s) — touchez pour vérifier*. Dans **À envoyer**, l'action figure en rouge, avec **Refusé par le serveur** et le motif.

- **Modifier** : pour une constatation et pour les conditions et présents. Le formulaire s'ouvre avec ce que vous avez rempli et le motif au-dessus. Modifiez ce que Quaymark a refusé et touchez **Enregistrer** : l'action repart, à sa place dans la file. Les photos d'une constatation restent avec elle (*… photo(s) déjà enregistrée(s)*). → [Le bureau a modifié entre-temps](aan-boord.md#le-bureau-a-modifie-entre-temps)
- **Réessayer** : l'envoie aussitôt une nouvelle fois. Utile si la cause a disparu entre-temps.
- **Supprimer** : l'action ne part jamais. L'application le demande d'abord. Pour une constatation, ses photos disparaissent avec elle.

Une action refusée retient les suivantes du même dossier. Vérifiez-la donc tout de suite.

Une **photo** peut aussi être refusée, par exemple si elle a été modifiée sur l'appareil après la prise de vue. Elle figure avec le début de son empreinte et le motif, avec les deux mêmes boutons.

### Trop ancien pour être envoyé

Une action qui attend depuis plus de 30 jours ne part plus. Vérifiez si elle figure déjà au bureau. Sinon, refaites-la et supprimez l'ancienne action.

### Action illisible

Il arrive, rarement, qu'une action soit endommagée sur l'appareil. Elle reste dans la liste jusqu'à ce que vous la supprimiez. Indiquez au bureau ce que vous avez fait ce jour-là, pour qu'il le complète.

## Se déconnecter avec quelque chose en attente

Si vous vous déconnectez alors que quelque chose attend encore, l'application dit combien. Cela reste sur l'appareil et part dès que vous vous reconnectez. Vos actions ne partent pas sous le nom d'un collègue qui se connecte sur le même appareil. Si vous passez l'appareil à quelqu'un d'autre, attendez que tout soit envoyé, photos comprises. → [Se déconnecter](aan-de-slag.md#se-deconnecter)

## Erreurs fréquentes

!!! warning "Un dossier ne s'ouvre pas hors connexion"
    L'application n'affiche que ce qu'elle a déjà récupéré. Si le dossier a été attribué alors que vous étiez déjà à bord, il n'est pas encore sur votre appareil. Synchronisez dès que vous avez du réseau.

!!! warning "Du travail qui n'arrive pas au bureau"
    Regardez dans **À envoyer**. S'il y figure encore, il attend le réseau, ou il a été refusé. S'il est écrit **Tout a été envoyé.**, vos actions sont arrivées. S'il ne manque qu'une photo, synchronisez encore une fois avec un bon réseau.

## Voir aussi

- [Mes dossiers](mijn-dossiers.md)
- [Le dossier](dossier.md)
