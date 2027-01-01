---
description: "Offres aux donneurs d'ordre : rédiger, envoyer, accepter dans le portail ou par le bureau, et le dossier qui en découle."
---

# Offres

Une offre à un donneur d'ordre, dans la langue de celui-ci. Acceptée, elle devient un dossier, et ses lignes deviennent le forfait de ce dossier.

## Ouvrir l'écran

Cliquez sur **Offres** dans le menu de gauche. Vous voyez les offres avec leur numéro, date, donneur d'ordre, type d'expertise, navire, référence, validité, total et statut, et pour une offre acceptée le dossier qui en est issu. Le statut est brouillon, envoyée, acceptée, refusée ou expirée. Le statut apparaît sous forme d'étiquette colorée, comme sur l'offre elle-même et dans le portail des donneurs d'ordre : vert acceptée, rouge refusée, bleu envoyée, gris brouillon ou expirée.

Consulter demande le droit **Voir les factures** ; rédiger, envoyer et décider, le droit **Établir et émettre factures et notes de crédit**. L'administrateur règle ces droits sous **Administration**, **Rôles**.

![Offres avec les colonnes Valable jusqu'au et Statut et une offre par ligne](images/offertes-fr.png "Les offres")

## Offre

- **Nouvelle offre** crée un brouillon. Indiquez le donneur d'ordre, le site, le type d'expertise, la date et **Valable jusqu'au** (trente jours par défaut), et éventuellement le navire, le port, la référence et une description. La langue suit le donneur d'ordre. La devise se choisit parmi EUR, USD ou GBP, comme sur le dossier.
- **Navire** : choisissez un navire que Quaymark connaît déjà, ou **Nouveau navire…**. Pour un nouveau navire, indiquez le **Nom du navire**, le **Type** (navigation maritime ou intérieure) et le **Numéro OMI** ou le **Numéro ENI**. Le champ indique tout de suite si le numéro est correct, et s'il appartient déjà à un navire : Quaymark reprend alors ce navire. Si le navire n'est pas encore connu, laissez-le vide.
- **Ligne d'après les tarifs** prépare une ligne avec le forfait du type d'expertise, ou une heure au tarif horaire : indiquez alors le nombre d'heures estimées. Un [accord-cadre](relaties.md#accords-cadres) du donneur d'ordre est pris en compte. Si la devise de l'offre n'est pas l'euro, Quaymark convertit le tarif (en euros) au taux de référence du jour de la Banque centrale européenne (BCE), et indique le taux utilisé. Sans taux, aucune ligne n'est ajoutée : réessayez plus tard ou saisissez la ligne à la main. Si vous choisissez ensuite une autre devise, Quaymark ne reconvertit pas les lignes déjà présentes. Les lignes peuvent être ajoutées, modifiées et supprimées librement tant que l'offre est un brouillon.
- Après une modification, cliquez d'abord sur **Enregistrer** : **Aperçu (PDF)** et **Envoyer** réapparaissent ensuite. Une ligne en cours de saisie est enregistrée aussi.
- **Aperçu (PDF)** montre l'offre telle qu'elle part. La mise en page vient du modèle « Offre ». → [Modèles](sjablonen.md)

## Envoyer

**Envoyer** attribue son numéro à l'offre (par exemple O-HQ-2026-0001), crée le PDF avec son empreinte et annonce l'offre aux utilisateurs du portail du donneur d'ordre. Sous **Envoyer aussi le PDF à** figure l'adresse e-mail du donneur d'ordre ; videz-la si vous voulez uniquement le portail. L'e-mail dit que votre offre est jointe, jusqu'à quand et comment le donneur d'ordre l'accepte, et de quel bureau elle vient.

Ensuite les lignes sont figées. L'offre indique quand elle a été envoyée, à quelle adresse l'e-mail est parti et le statut chez le destinataire, par exemple **Remis** ou **Rejeté**. L'e-mail figure aussi sur la relation, sous **Journal**, onglet **E-mails**.

Un nouveau navire sans numéro OMI ou ENI bloque l'offre : le donneur d'ordre peut l'accepter dans le portail, et personne n'y ajoutera plus de numéro. Indiquez le numéro, choisissez un navire connu, ou laissez le navire vide.

## Renvoyer par e-mail

Si l'e-mail ne part pas, Quaymark indique pourquoi, par exemple une adresse e-mail erronée. S'il est rejeté, vous le voyez sur l'offre. L'offre est alors bien figée, avec son numéro et son PDF. Pour une offre envoyée et encore valable, le bouton **Renvoyer par e-mail** est affiché. Utilisez-le aussi si le donneur d'ordre a perdu l'e-mail. S'il n'est pas certain que l'e-mail soit parti, renvoyez-le à la même adresse : s'il était déjà parti, le donneur d'ordre n'en reçoit pas un deuxième.

1. Cliquez sur **Renvoyer par e-mail**.
2. Vérifiez l'adresse sous **À** et corrigez-la si nécessaire. Quaymark remplit l'adresse e-mail du donneur d'ordre.
3. Cliquez sur **Renvoyer par e-mail**.

L'e-mail part avec le même numéro et le même PDF. L'offre elle-même et sa validité ne changent pas, et les utilisateurs du portail ne reçoivent pas de deuxième notification. L'adresse ne vaut que pour cet e-mail : si l'adresse du donneur d'ordre est erronée, corrigez-la aussi dans sa relation. → [Relations](relaties.md)

## Accepter ou refuser

- Le donneur d'ordre peut accepter ou refuser l'offre dans le **portail des donneurs d'ordre**, tant qu'elle est valable. → [Portail des donneurs d'ordre](relaties.md#portail-des-donneurs-dordre)
- Si le donneur d'ordre répond dans le portail, la **cloche** de ceux qui peuvent voir les factures l'indique, avec le motif en cas de refus. Un clic ouvre le dossier de l'offre acceptée, ou l'offre refusée.
- Si le bureau a des conditions générales, le donneur d'ordre les accepte dans le portail en même temps que l'offre. → [Conditions dans le portail](opdrachtbevestiging.md#conditions-dans-le-portail)
- Si vous avez reçu la réponse par e-mail ou par téléphone, cliquez vous-même sur **Accepter** ou **Refuser**. Avec Refuser, vous pouvez indiquer un motif ; il figure ensuite sur l'offre.
- Accepter crée un **dossier** au statut Nouveau, avec le donneur d'ordre, le type d'expertise, le navire, le port et la référence. Quaymark reprend un navire connu (sur son numéro, ou sur un nom que porte un seul navire) ; un nouveau navire reçoit une fiche avec le numéro de l'offre. Une offre plus ancienne avec seulement un nom que Quaymark ne connaît pas devient un dossier sans navire ; le nom figure alors dans une note du **Journal** du dossier, et vous choisissez ou créez le navire dans le dossier. Vous choisissez ensuite l'expert et le planning dans le dossier.
- Les lignes de l'offre constituent le **forfait** du dossier : la proposition de facture les reprend, et l'indique.
- Une offre n'est traitée qu'une seule fois. Après **Valable jusqu'au**, elle est expirée et ne peut plus être acceptée.

## Voir aussi

- [Factures](facturen.md)
- [Relations](relaties.md#accords-cadres)
