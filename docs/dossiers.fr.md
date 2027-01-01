---
description: "La liste de travail du bureau : une ligne par mission."
---

# Dossiers

La liste de travail du bureau : une ligne par mission.

## Ouvrir l'écran

Dans le menu de gauche, cliquez sur **Dossiers**.

## La liste

- Le filtre **Statut** dans la barre d'outils affiche par défaut les dossiers **ouverts** ; une tuile de statut du tableau de bord ouvre la liste avec ce statut. Choisissez **Tous** pour voir aussi les dossiers clôturés et annulés, ou un seul statut. **Rapport en retard ou à risque** affiche les dossiers sans rapport dont le délai expire ou est dépassé ; la carte **Délais** du tableau de bord ouvre la même liste.
- Le filtre **Site** (seulement pour un bureau de plus d'un site) et le filtre **Expert** limitent encore la liste. **Tout le monde** affiche les dossiers de tous les experts, **Mes dossiers** les dossiers dont vous êtes l'expert ; vous pouvez aussi choisir un collègue. Si vous ouvrez un dossier, le bouton **Dossiers** en haut de la fiche vous ramène à la même liste, avec les mêmes choix (le bouton Retour de votre navigateur aussi). Les choix figurent dans l'adresse de la page : un favori les mémorise.
- La colonne **Référence donneur d'ordre** affiche le numéro que le donneur d'ordre a donné à la mission ; le champ de recherche trouve aussi un dossier par ce numéro.
- Le **champ de recherche** cherche dans toutes les colonnes : numéro, type d'expertise, navire, donneur d'ordre, port, expert, planning et statut. Il cherche aussi dans les codes scannés, qui ne sont pas affichés en colonne. Un numéro de conteneur se trouve aussi avec des espaces.
- Double-cliquez sur une ligne pour ouvrir le **dossier** ; la flèche en début de ligne l'ouvre dans un nouvel onglet. **Nouveau dossier** en crée un.
- La barre **Journal** à droite de la liste s'ouvre sur le journal de la ligne sur laquelle vous êtes : **Notes**, **Tâches**, **Pièces jointes**, **E-mails** et **Historique**, comme dans le dossier lui-même. Cliquez une fois sur une autre ligne et le journal suit : inutile d'ouvrir le dossier pour voir ce qui y a été noté. La flèche en haut le referme.
- Le bouton d'export télécharge la liste sous forme de fichier.
- La colonne **Rapport pour le** indique la date à laquelle le rapport doit être prêt selon l'accord-cadre, avec l'état. → [Délai jusqu'au rapport](#delai-jusquau-rapport)

![La liste Dossiers avec le choix Statut et le bouton Nouveau dossier](images/dossiers-lijst-fr.png "La liste Dossiers")

## Dossier

Une mission : ce qui est demandé, où et quand, et ce que l'expert constate sur place.

![Le dossier HQ-2026-0003 sur l'onglet Général, avec Mission, Lieu et planning, Conditions et personnes présentes](images/dossier-fr.png "Un dossier")

- **Mission** : site, type d'expertise, donneur d'ordre, expert, référence, date, **Langue du rapport** et, après le premier enregistrement, le statut. Un nouveau dossier commence à Nouveau ; avec un expert et un moment prévu, il passe de lui-même à Planifié, et sans eux à nouveau à Nouveau, comme dans le planning. Le **numéro de dossier** (code du site, année, numéro d'ordre) est attribué au premier enregistrement ; le site est ensuite fixé. La langue suit le type d'expertise, ou le donneur d'ordre si le type d'expertise est réglé ainsi.
- **Lieu et planning** : navire, port, terminal ou quai, **Prévu le** et **Prévu jusqu'au**, devise et description. Les heures sont celles du site ; si votre bureau a des sites dans plus d'un fuseau horaire, le fuseau figure après le libellé. Si l'expert est absent à ce moment, si c'est un jour férié ou si un autre dossier tombe en même temps, Quaymark avertit ; vous pouvez enregistrer quand même. Si le dossier vient d'une demande du portail des donneurs d'ordre, le souhait du donneur d'ordre figure sous **Prévu le** (**Souhaité par le donneur d'ordre**). Si le dossier provient d'une offre acceptée, la devise est fixée : les montants de l'offre sont dans sa devise.
- **Conditions et personnes présentes** : **À bord de** et **À bord jusqu'à**, météo, mer, visibilité, poste d'amarrage et les personnes présentes lors de l'expertise. **Ajouter une personne présente** en ajoute une, avec son nom, sa fonction et sa partie. Les jours et heures à bord figurent dans le rapport comme date de l'expertise. Si vous ne les indiquez pas, le rapport prend les jours des constatations, et sans constatations le planning. **Dossier lié** renvoie à un dossier antérieur du même navire, par exemple l'on-hire d'un off-hire. Si vous choisissez ensuite un autre navire, Quaymark supprime ce lien et l'indique. Ce bloc apparaît après le premier enregistrement.
- **Données de l'expertise** : les champs propres au type d'expertise choisi ; le bloc n'apparaît que si ce type a des champs propres. Un champ obligatoire doit être rempli lorsque vous mettez le dossier au statut Rapport ou que vous le clôturez. Si l'expert signale dans l'application de terrain que le travail sur place est terminé et qu'un tel champ est encore vide, le bloc indique en haut quel champ il vous reste à remplir. Sous un nombre figure la façon dont il apparaît **dans le rapport**. Un nombre avec un seul point ou une seule virgule suivi d'exactement trois chiffres (28.452) est ambigu et est refusé : écrivez les milliers sans signe (28452) et un nombre décimal avec un chiffre de plus (28,4520). Si vous choisissez un autre type, les valeurs des champs inconnus du nouveau type sont perdues à l'enregistrement.

Un dossier enregistré a ces onglets : **Parties**, **Documents** (dans des répertoires, ceux du navire et les documents de bord), **Travail de terrain** (constatations, check-list, dommages, expertise contradictoire, signatures et codes), **Calculs** (draft survey, jaugeage, soutes, chronologie et laytime : uniquement ce que le type d'expertise prévoit), **Messages**, **Temps et frais**, **Rapport** et le **Journal** (notes, tâches, pièces jointes, e-mails et historique). Un groupe affiche ses parties sous forme de petits onglets en dessous. Le bureau choisit par type d'expertise les onglets qu'affiche un dossier. → [Types d'expertise](soorten-survey.md#type-dexpertise)

**Parties** : les relations avec leur rôle (armateur, P&I club, contre-expert …) et leur référence. **Ajouter une partie** en ajoute une ; avec **⋯** en fin de ligne, vous modifiez le rôle et la référence, ou supprimez la partie. Pour chaque partie, vous choisissez aussi une **personne de contact** parmi celles de cette relation (facultatif). L'onglet affiche son nom, son e-mail et son téléphone ; dans le rapport ne figure que son nom, entre parenthèses après la partie. Si la personne de contact disparaît ensuite de la relation, son nom reste sur la partie, avec *(supprimé)*. Si vous modifiez ensuite la partie, la fenêtre indique que cette personne n'y figure plus : choisissez-en une autre ou laissez le champ vide. À l'enregistrement, elle disparaît de la partie.

### Clôturé ou annulé

Si vous passez un dossier à **Clôturé**, Quaymark affiche d'abord ce qui reste ouvert : aucun rapport émis, un rapport qui n'a encore été envoyé à personne, du travail pas encore facturé (avec le montant estimé, comme dans [À facturer](facturen.md) ; s'il n'y a pas de taux aujourd'hui pour la devise du dossier, Quaymark indique que le montant est inconnu ; sans le droit de consulter les factures, vous voyez seulement qu'il reste du travail à facturer, sans montant), des tâches ouvertes dans le journal, une signature encore en cours. Vous choisissez **Clôturer quand même**, ou **Annuler** pour terminer d'abord ; le statut reste alors inchangé. Si vous avez aussi modifié autre chose sur la fiche, enregistrez-le d'abord : la clôture n'enregistre que le statut. S'il n'y a rien d'ouvert, le dossier se clôture directement.

Un dossier **clôturé** ou **annulé** est figé. Un encadré en haut l'indique, avec le **Statut**. Les blocs de l'onglet **Général** et les **Parties** ne sont plus que consultables, et **Envoyer la confirmation** et **Supprimer** n'apparaissent plus. S'il faut tout de même modifier quelque chose, remettez le statut en arrière (par exemple sur Rapport) et cliquez sur **Enregistrer** : le dossier est alors de nouveau ouvert. Le clôturer à nouveau fixe une nouvelle date de clôture, et chaque étape figure dans l'historique.

Le **Journal**, **Temps et frais**, les **réclamations** de l'onglet Dommages et l'onglet **Rapport** restent utilisables (l'estimation des dommages non) : émettre un rapport reste possible pour un dossier clôturé, et le bouton de langue de l'onglet Rapport modifie la langue du rapport.

### Travail non enregistré

- Si vous quittez un dossier avec des modifications non enregistrées, Quaymark vous le demande d'abord.
- Si un collègue travaille en même temps sur le même dossier, Quaymark n'enregistre que ce que vous avez modifié. Ce que l'autre a modifié est conservé et le message le cite. Si vous avez tous deux modifié le même champ, rien n'est enregistré : notez votre modification, rechargez la page et refaites-la.
- Quaymark garde toutes les trente secondes un brouillon du texte du rapport, d'une mesure du draft survey et des sondages de l'expertise de soutes. Si votre navigateur ou votre connexion s'est interrompu, l'écran indique à votre retour qu'il reste du travail non enregistré. **Récupérer** le remet en place, **Supprimer** l'efface. Un brouillon n'est pas encore enregistré : cliquez ensuite sur **Enregistrer**. Vous seul voyez votre brouillon.
- **Si l'internet se coupe un instant** pendant que vous tapez, Quaymark transmet quand même votre texte et vos chiffres dès que la connexion revient. S'il n'est pas certain que tout est arrivé, une barre en haut vous demande de vérifier ce que vous avez saisi ces trente dernières secondes. Si vous avez cliqué sur un bouton pendant ce temps, la barre le nomme : vérifiez si l'action a eu lieu et, sinon, cliquez à nouveau.

### Instructions de travail et statut opérationnel

- Si le type d'expertise a des **instructions de travail**, elles figurent en haut du dossier, avec les données du dossier complétées (navire, port, terminal …). Ce que le dossier ne sait pas figure entre crochets. → [Types d'expertise](soorten-survey.md#type-dexpertise)
- **Statut opérationnel** : où en est la mission, à côté de l'étape du travail : par exemple en attente du navire, chargement, déchargement ou en suspens. Il figure en badge en haut, après le statut dans la liste (« Rapport · Chargement ») et dans le planning. La liste se gère dans [Listes de choix](categorieen-en-plaatsen.md).

### Délai jusqu'au rapport

Si l'[accord-cadre](relaties.md#accords-cadres) avec le donneur d'ordre prévoit un délai, le haut du dossier affiche **Rapport pour le** avec la date et l'état :

- **Encore 2 jours ouvrables**, **Aujourd'hui** ou **1 jour ouvrable de retard**, tant qu'il n'y a pas de rapport. Orange à partir du dernier jour ouvrable avant, rouge quand le délai est dépassé.
- **Dans les délais** ou **… de retard** dès que le premier rapport est émis.

Le délai court à partir de la fin de l'inspection planifiée, en jours ouvrables sans week-end ni jours fériés du pays du site. Si vous replanifiez le dossier, la date suit. Un dossier clôturé ou annulé sans rapport n'a plus de délai.

L'**expert** du dossier reçoit une notification sur la cloche le dernier jour ouvrable avant et quand le délai est dépassé. Si Quaymark ne peut pas récupérer les jours fériés, il compte sans eux et le signale : la date tombe alors plus tôt, jamais plus tard.

### Constatations

Une **constatation** est ajoutée, jamais modifiée ni supprimée. Une erreur se corrige avec **Rectifier**, sous **⋯** en fin de ligne, et un motif : l'ancienne version reste visible, barrée. La nouvelle version garde le numéro, l'emplacement et l'heure de l'original. Ses photos suivent, à l'écran comme dans le rapport. Au survol, une photo affiche l'heure, la position GPS et l'empreinte (SHA-256) enregistrées par l'appareil lors de la prise de vue. Si l'horloge de l'appareil était en avance, l'heure de réception compte et l'heure de l'appareil reste conservée : le label **horloge de l'appareil en avance** l'indique, avec les deux heures. Cela vaut aussi pour les photos et les autres pièces de l'application de terrain.

À **Constaté le**, indiquez le jour et l'heure de la constatation même, pas de l'encodage. Le champ est obligatoire et ne peut pas être dans le futur. Si vous encodez plus tard, le moment de l'encodage figure en dessous. Si la constatation concerne un point de la check-list, choisissez-le à **Point de contrôle**.

Si l'application de terrain a commencé à envoyer une photo qui n'est pas encore entièrement reçue, **Encore en route depuis l'application de terrain** figure en haut : le fichier, la part reçue, l'expert avec son appareil et le début de l'envoi. L'application de terrain termine dès que l'appareil a une connexion ; un rapport émis entre-temps ne contient pas la photo.

Si le chargement s'est interrompu au bureau, la mention **Chargement interrompu au bureau. Ajoutez à nouveau le fichier.** apparaît. **Retirer** enlève ce message.

Un dossier **clôturé** ou **annulé** ne reçoit plus de travail de terrain : ni constatations, ni réponses à la check-list, ni photos, ni signatures, pas même depuis l'application de terrain. Ce qui existe reste visible. Les calculs (draft survey, jaugeage aux échelles, expertise de soutes, chronologie et laytime) ne peuvent alors plus qu'être consultés.

![L'onglet Constatations par emplacement à bord, avec Catégorie, Gravité, Description, photo et le bouton Nouvelle constatation](images/dossier-vaststellingen-fr.png "Les constatations et leur photo")

### Photos dans le rapport

**Retirer du rapport**, sous **⋯** à côté d'une photo, l'écarte de l'annexe photographique du rapport, avec un motif. La photo reste conservée comme preuve et reçoit l'étiquette **Hors rapport** ; **Remettre dans le rapport** la rétablit. C'est encore possible dans un dossier clôturé. Les photos reçoivent un numéro continu dans le rapport, et le tableau des constatations cite ces numéros. Si une photo porte l'étiquette **Impossible dans le rapport**, elle est d'un format que le rapport ne peut pas afficher (HEIC, d'un iPhone). Retirez-la du rapport et ajoutez-la à nouveau en JPEG.

### Photos chargées au bureau

Sans application de terrain, vous ajoutez les photos au bureau à une constatation : **Ajouter des photos** sous **⋯** en fin de ligne, ou juste après **Nouvelle constatation**. Uniquement JPEG et PNG, jusqu'à 40 à la fois. Quaymark regarde le contenu du fichier : convertissez d'abord une photo HEIC ou WebP, changer son nom ne suffit pas. La fenêtre montre l'avancement. Vous pouvez continuer à travailler ; ne fermez simplement pas encore le navigateur. Une photo déjà présente à la constatation est ignorée.

- L'**heure de prise de vue** et le **GPS** proviennent de la photo. La légende du rapport indique alors « selon l'appareil photo ».
- Sans heure de prise de vue, le rapport indique **chargée le** avec le moment du chargement.
- Ces photos reçoivent aussi une empreinte et sont uniquement ajoutées. Elles sont toutefois une preuve plus faible qu'une photo de l'application de terrain : l'heure vient de l'horloge de l'appareil.

### Annoter les photos

**Annoter**, sous **⋯** à côté d'une photo, l'ouvre en grand, avec des outils : **Flèche**, **Ovale**, **Rectangle**, **Trait libre**, **Texte** et **Cote** (un trait avec une étiquette, par exemple 1,2 m), en rouge, jaune, blanc ou noir. Pour un texte ou une cote, tapez d'abord le texte dans **Texte ou cote**, puis cliquez ou faites glisser sur la photo. **Annuler** retire la dernière forme, **Tout effacer** toutes les formes.

![La page Annoter : les boutons Flèche, Ovale et Cote, et sur la photo une flèche, un ovale, une cote et un texte](images/foto-annoteren-fr.png "Annoter")

**Enregistrer** crée une nouvelle version ; la photo reçoit l'étiquette **annotée**. L'original reste intact : Quaymark conserve les formes et en dessine une image propre, avec sa propre empreinte. Le rapport montre la version annotée ; la légende indique qu'elle est annotée et garde l'empreinte de l'original. **Revenir à l'original** remet la photo originale dans le rapport ; l'annotation reste conservée comme version antérieure. Le dossier de preuves contient l'original et chaque version de l'annotation, en image et en formes. Si rien n'a changé, Enregistrer ne crée pas de version. Si vous quittez la page avec des formes non enregistrées, Quaymark vous le demande d'abord. Vous revenez ensuite à l'onglet d'où vous venez (Constatations ou Check-list).

### Check-list

La **check-list** affiche pour chaque point la dernière réponse, par qui et quand. Le type d'expertise détermine l'échelle : **Conforme**, **Non conforme** et **S.o.** pour un contrôle, ou un état en quatre niveaux (**Bon**, **Correct**, **Médiocre**, **Mauvais**, et **S.o.**) pour une expertise d'état. En haut figure le nombre de points présentant un défaut, par priorité. Vous choisissez la réponse avec les boutons à gauche du point. Un point obligatoire porte l'étiquette **Obligatoire** ; si tous les points le sont, c'est indiqué une seule fois en haut.

Une bonne réponse s'enregistre d'un clic. En cas de défaut (**Non conforme**, **Médiocre** ou **Mauvais**), vous complétez la **Constatation**, la **Recommandation** et la **Priorité** : **Immédiat, avant le départ**, **Dans les 3 mois**, **Au prochain entretien** ou **Pour information**. **Insérer un constat standard** remplit les trois champs avec un texte standard du type d'expertise, dans la langue du dossier ; adaptez-les ensuite. **Nouvelle constatation** en fait une constatation. Si vous cliquez sur la réponse d'un autre point alors qu'une constatation est encore ouverte, celle-ci est enregistrée en même temps.

Chaque réponse reste conservée sous **Réponses précédentes**. Sur place, l'expert répond dans l'application de terrain, avec la même échelle et les mêmes constats standard, et prend des photos à un point répondu ([La check-list](veldapp/checklist.md#une-photo-a-un-point)). Les défauts apparaissent dans le rapport avec le marqueur `{{aanbevelingen}}` (voir [Modèles](sjablonen.md)).

Un deuxième clic sur une bonne réponse déjà enregistrée n'enregistre rien ; sur un défaut, il ouvre le constat pour l'adapter. Si une constatation existe déjà pour le point, le défaut l'affiche, au lieu de **Nouvelle constatation**. La dernière réponse est la dernière donnée, même si une réponse de l'application de terrain arrive plus tard.

Les photos d'un point figurent en dessous, y compris celles d'une réponse précédente, et c'est ainsi qu'elles vont dans le rapport. Avec **⋯** à côté d'une photo, vous la retirez du rapport ou l'annotez, comme pour une constatation. **Photo obligatoire** passe au rouge tant que la photo manque ; un point sur **S.o.** ne demande pas de photo. Au bureau, vous en ajoutez avec **Ajouter des photos** sous **⋯** en fin de ligne.

![L'onglet Check-list avec un état par point et trois défauts avec leur priorité](images/dossier-checklist-fr.png "La check-list")

### Rapport

L'onglet **Rapport** comporte quatre sous-onglets : **Texte** (les rubriques), **Émission** (contrôle, double contrôle, versions et signature), **Lettres et certificats** et **Dossier de preuves**. Dans le sous-onglet **Texte**, vous rédigez le texte du rapport par rubrique, avec une mise en forme simple, et insérez les textes standard du bureau. **Enregistrer les rubriques** les enregistre. Si un collègue a enregistré la même rubrique entre-temps, son texte figure sous l'éditeur et le vôtre reste dans l'éditeur jusqu'à ce que vous enregistriez à nouveau. Un tableau collé depuis Excel ou Word reste un tableau. Quaymark retire une image collée, avec un message : ajoutez une photo à une constatation. À côté, **Aperçu (PDF)** montre le rapport dans une fenêtre et **Rapport (Word)** le télécharge en fichier Word, chaque fois avec le texte enregistré. Chaque page de cet aperçu porte en diagonale **PROJET** (dans la langue du rapport) : il ne passe ainsi jamais pour un rapport émis, même si quelqu'un transmet une seule page. Si le modèle de rapport n'affiche pas une rubrique, l'onglet le signale.

![L'onglet Rapport avec Lettres et certificats, Dossier de preuves et les rubriques Introduction et Méthode](images/dossier-rapport-fr.png "L'onglet Rapport")

### Phrases standard et emplacements à compléter

- Un texte standard avec **Remplir automatiquement** arrive à l'ouverture de l'onglet dans une rubrique vide, avec les données du dossier. Il n'est pas encore enregistré : complétez les emplacements et choisissez **Enregistrer les rubriques**. → [Textes standard](standaardteksten.md)
- Un texte entre crochets, comme **[lieu]**, est un **emplacement à compléter**. Tant qu'il en reste un dans le rapport, celui-ci n'est pas émis : l'écran indique la rubrique. Une référence comme [1] ne compte pas.

### Expertise contradictoire

Dans l'onglet **Contradictoire**, vous consignez une expertise contradictoire : qui était présent pour quelle partie, et quelles constatations vous partagez.

![L'onglet Contradictoire de HQ-2026-0003 avec une expertise contradictoire, ses participants et le bouton Figer le constat](images/dossier-gezamenlijk-fr.png "L'onglet Contradictoire")

1. Cliquez sur **Nouvelle expertise**. Indiquez la date et l'heure, à l'heure du site, ainsi que le lieu et une remarque.
2. Ajoutez les participants. **Un par partie** prépare une ligne pour chaque partie du dossier ; vous indiquez le nom et la fonction. Laissez sans partie ceux qui ne représentaient personne (le capitaine, le bureau). Si quelqu'un n'était finalement pas là, décochez **Présent**.
3. Choisissez les **constatations partagées**. Le numéro est celui du rapport. Enregistrez.
4. De retour dans l'onglet : **Figer le constat** crée le document *Constat contradictoire*, avec son empreinte (SHA-256). Il figure parmi les documents du dossier et accompagne le dossier de preuves. **Aperçu (PDF)** le montre d'abord, sans rien enregistrer.

Un clic sur le titre d'une expertise l'ouvre pour la modifier. Ensuite, chaque partie d'un participant présent se prononce : **d'accord**, **d'accord sous réserve** (avec un commentaire) ou **pas d'accord**.

- **Envoyer le lien** (sous **⋯** à côté de la partie) envoie un lien à la partie (via ADM One). Elle lit le constat contradictoire, choisit sa position et confirme avec son nom et une case à cocher. La réponse apparaît d'elle-même dans l'onglet et dans le journal. Si l'e-mail ne part pas, vous en voyez la raison, et la mention **non envoyé** figure derrière l'adresse de cette partie. **Nouveau lien** envoie un nouveau lien. Si la mention **Envoi incertain** s'affiche, cliquez sur **Nouveau lien** et gardez la même adresse : le même lien est renvoyé et, si l'e-mail était déjà parti, la partie n'en reçoit pas un deuxième. Si une partie répond **pas d'accord** sans explication, l'onglet vous dit de lui demander pourquoi.
- **Enregistrer la réponse** (aussi sous **⋯**) consigne une réponse que le bureau a reçue autrement, par exemple sur la version papier signée. Indiquez qui a répondu et choisissez la position ; en cas de réserve, le commentaire est obligatoire. À **Version signée (pdf ou photo)**, vous ajoutez la pièce signée, jusqu'à 15 Mo.

Si vous modifiez l'expertise après avoir figé le constat, cliquez sur **Figer une nouvelle version**. D'ici là, **Envoyer le lien** et **Enregistrer la réponse** refusent, et une fois la nouvelle version figée, un lien vers la version précédente ne fonctionne plus. Une réponse appartient à la version que la partie a vue : sur une nouvelle version, elle répond à nouveau. L'onglet le signale tant que l'expertise diffère de la dernière version figée, et les positions suivent les parties de cette version. Si une constatation partagée a été rectifiée, **Figer le constat** refuse jusqu'à ce que vous enregistriez la nouvelle version sous **Modifier** ; elle y est déjà cochée. Un dossier clôturé ou annulé ne reçoit plus de nouvelle expertise contradictoire et aucune n'est modifiée ; figer, envoyer des liens et enregistrer des positions reste possible.

### Signatures

Sur place, l'expert fait signer une déclaration au capitaine, au second capitaine ou au terminal : dans l'application de terrain avec **Signer** sur la carte **Signatures** ([Faire signer](veldapp/laten-tekenen.md)), ou au bureau dans l'onglet **Signatures** avec **Faire signer** (par exemple sur une tablette au comptoir).

1. Indiquez le **Nom du signataire**, choisissez la **Fonction** et éventuellement la partie au nom de laquelle il signe.
2. Choisissez la **Clause** : **Pour réception, sans reconnaissance de responsabilité** (par défaut), **Pour accord** ou **Vu**. La déclaration s'affiche dans la langue du dossier, avec les constatations de ce moment.
3. Faites signer sous **Signez ci-dessous** (**Recommencer** efface la zone) et cliquez sur **Enregistrer la signature**. S'il refuse, cochez **Refuse de signer**, indiquez le **Motif du refus** et cliquez sur **Enregistrer le refus**.

Si vous quittez la page alors qu'une signature ou une saisie est en cours, Quaymark vous le demande d'abord. Un dossier clôturé ne peut plus être signé : la page l'indique en haut.

![La page Faire signer avec la déclaration, les constatations et la zone de signature](images/dossier-tekenen-fr.png "Faire signer")

Une signature est uniquement ajoutée, jamais modifiée. Quaymark conserve ce qui a été signé : la déclaration et la liste des constatations de ce moment (l'**instantané**, avec son empreinte), l'image de la signature avec l'heure et, sur l'appareil, la position. Une constatation ajoutée ou rectifiée ensuite ne change pas une signature donnée. Dans l'application de terrain, cela fonctionne sans réseau : la signature part dès qu'il y a une connexion.

L'onglet **Signatures** les affiche toutes, avec l'image ou le refus. Sous **Constatations au moment de la signature** figure l'instantané, aussi en fichier. Une constatation rectifiée depuis y figure barrée, et **Depuis la signature** compte les rectifiées et les nouvelles : vous demandez alors peut-être une nouvelle signature. Quaymark recalcule l'empreinte de l'image et de l'instantané ; si l'une ne correspond plus, un message rouge l'indique. Survolez l'image pour l'heure, la position GPS et l'empreinte. Dans le rapport, elles apparaissent avec le marqueur `{{handtekeningen}}` (voir [Modèles](sjablonen.md)), et elles font partie du dossier de preuves.

![L'onglet Signatures de HQ-2026-0003 avec une signature et un refus](images/dossier-handtekeningen-fr.png "L'onglet Signatures")

### Documents de bord

À bord, l'expert enregistre le plan de chargement, le manifeste de cargaison, le journal de bord, un bon de livraison ou un certificat dans l'application de terrain, avec **Ajouter** sur la carte **Documents de bord** ([Consigner à bord](veldapp/aan-boord.md#documents-de-bord)). Il choisit le type, photographie les pages, choisit un pdf ou un fichier de l'appareil, ou filme une courte vidéo (une photo ou un pdf 50 Mo au maximum, une vidéo 200 Mo au maximum). Chaque fichier devient une preuve comme une photo : avec l'heure, le lieu et l'empreinte (SHA-256) du moment de l'ajout, et il entre dans la file d'attente même sans réseau.

Au bureau, ils figurent dans l'onglet **Documents de bord**, avec le type, qui et quand. Une photo montre une miniature, un pdf s'ouvre, une vidéo se lit dans le navigateur. Ils ne sont jamais modifiés ni supprimés. Ils n'entrent pas dans l'annexe photographique du rapport, mais bien dans le dossier de preuves, avec leur type dans le manifeste. Un document que l'application de terrain n'a pas encore entièrement envoyé figure en haut sous **Encore en route depuis l'application de terrain**.

Si un document est arrivé par e-mail, ajoutez-le au bureau avec **Ajouter un document** : choisissez le type, éventuellement une description, et les fichiers (photos des pages, un pdf ou une vidéo). Jusqu'à 50 Mo par fichier, une vidéo jusqu'à 200 Mo. C'est aussi une preuve avec une empreinte ; l'onglet, le dossier de preuves et les données de preuve indiquent **au bureau**. Survolez un fichier pour l'heure, la position GPS et l'empreinte.

![Documents de bord de HQ-2026-0003 : un plan de chargement et un manifeste de cargaison](images/dossier-boorddocumenten-fr.png "Documents de bord")

### Codes

L'expert scanne des codes-barres et QR dans l'application de terrain : **Scanner** sur la carte **Codes** ([Consigner à bord](veldapp/aan-boord.md#codes)). Il choisit le type (conteneur, scellé, échantillon ou autre code) et scanne avec la caméra, fait lire le code depuis une photo ou le saisit. Il peut lier le code à une constatation ou le laisser au dossier. Sans réseau, il attend sur l'appareil.

- Un **numéro de conteneur** (ISO 6346) comporte 4 lettres, la dernière U, J ou Z, et 7 chiffres ; l'application l'écrit en majuscules sans espaces. Si le chiffre de contrôle est faux, l'application avertit et l'expert peut enregistrer quand même : le code reçoit la marque **Incorrect**.
- Corriger un code scanné en fait un code saisi : la colonne **Source** dit honnêtement comment il est arrivé.
- Au bureau, vous saisissez un code avec **Ajouter un code** (par exemple un numéro de conteneur tiré d'un document) : type, code et éventuellement la constatation. Un numéro de conteneur est contrôlé aussitôt ; un chiffre de contrôle erroné avertit, l'enregistrement reste possible. La source est alors **Saisi à la main · au bureau**.
- Un code lié à une constatation rectifiée figure sous la nouvelle version, dans l'onglet et dans le rapport.

Au bureau, l'onglet **Codes** affiche chaque code avec son type, son chiffre de contrôle, sa constatation, l'heure, la source et qui l'a enregistré. Un code n'est jamais modifié ni supprimé.

![Codes de HQ-2026-0003 avec Chiffre de contrôle, Incorrect et Source](images/dossier-codes-fr.png "Codes")

Dans le rapport, les codes d'une constatation figurent entre parenthèses après sa description ; `{{codes}}` place le tableau complet dans le rapport (voir [Modèles](sjablonen.md)). Dans le dossier de preuves, ils figurent dans `codes/codes.csv` et `codes/codes.json`, chacun avec l'empreinte de sa ligne.

### Rapport dans une autre langue

Les textes du rapport existent **par langue**. En haut de l'onglet Rapport, vous choisissez à **Rapport en :** la langue du rapport : un clic sur une langue change la langue du dossier et l'enregistre. Une coche indique les langues qui ont déjà du texte. Si vous avez du texte non enregistré, enregistrez d'abord les rubriques.

S'il existe déjà du texte dans une autre langue, **Traduire depuis : …** propose une traduction par rubrique, à côté du texte source. La mise en forme est conservée, et les termes du [glossaire](woordenlijst.md) du bureau servent de traduction imposée. Choisissez par rubrique **Reprendre**, **Ajouter à la fin** ou **Ignorer**, puis **Enregistrer les rubriques**. Rien n'entre automatiquement dans le rapport.

La traduction utilise la clé IA du bureau et demande son autorisation, comme le projet de rapport. Seuls les textes des rubriques sont traduits : les constatations et les remarques de la check-list restent dans leur langue d'origine.

### Contrôle du rapport

Dans l'onglet **Rapport**, partie **Émission**, le bloc **Contrôle du rapport** compare le rapport au dossier :

- **Heures** : des constatations ou photos en dehors des jours d'expertise (la veille ou le lendemain sont admis), une date du sinistre postérieure à l'expertise, et dans la chronologie une fin avant son début ou un moment dans le futur.
- **Navire** : un numéro OMI non valable, ou un autre nom de navire (m.v., MV, MT …) ou un autre numéro OMI dans le texte d'une rubrique.
- **Poids** : un poids dans les champs ou dans le texte qui s'écarte de plus de 0,5 % de la cargaison du draft survey, et des chiffres inhabituels dans le draft survey même (voir [Draft survey](#draft-survey)).
- **Exhaustivité** : des rubriques que le modèle affiche mais qui sont vides (même si elles contiennent du texte dans une autre langue), des champs et points de check-list obligatoires sans réponse, une photo obligatoire manquante, une mesure manquante ou incomplète (draft survey, jaugeage aux échelles ou les sondages d'une expertise de soutes), et pour un dossier lié des constatations sans appréciation.

Le contrôle ne refuse rien. Si vous émettez avec des remarques, la fenêtre les affiche et vous cochez **J'ai vu ces remarques et j'émets quand même** ; les remarques sont enregistrées avec la version. **Contrôler à nouveau** relance le contrôle, par exemple après une correction.

### Émettre et envoyer le rapport

**Émettre le rapport** (onglet **Rapport**, partie **Émission**, à partir du statut Rapport) ouvre une seule fenêtre avec tout ce que l'émission demande. En haut figure ce qui l'empêche (un emplacement ouvert dans une phrase type, une image manquante, des rubriques non enregistrées), tout à la fois : corrigez-le et rouvrez la fenêtre. Si le type d'expertise demande l'approbation d'un second expert, le bouton n'apparaît qu'après cette approbation (voir [Double contrôle](#double-controle)). Vous choisissez le **Type de rapport** : rapport préliminaire, rapport intermédiaire ou rapport final ; Quaymark propose le type de la version précédente, la première fois le rapport final. Pour une révision, la fenêtre demande le motif, sans confirmation de mission acceptée une justification, et avec des remarques du contrôle la case indiquant que vous les avez vues. Si l'application de terrain a encore une photo ou un document en route, la fenêtre le signale aussi. L'émission fige le rapport comme version 1, avec son empreinte (SHA-256) : il ne change plus jamais. Quaymark demande ensuite si vous voulez envoyer le rapport tout de suite : **Envoyer** ou **Pas maintenant**. Une fois que le donneur d'ordre a reçu la première version, de vous ou via le portail, Quaymark propose de clôturer le dossier. Corriger = **Émettre une nouvelle version**. Le type figure dans la liste des versions, dans le nom du PDF, dans l'objet de l'e-mail et dans le portail des donneurs d'ordre ; dans le rapport lui-même, ajoutez le champ **RapportSoort** (voir [Modèles](sjablonen.md)). **Envoyer** envoie une version émise en PDF au donneur d'ordre et, si vous le souhaitez, à d'autres parties ; chaque e-mail est conservé dans le journal, dans l'onglet **E-mails** (voir [Envoyer le rapport](#envoyer-le-rapport)). Si la version est signée, le PDF signé est joint, comme dans le portail des donneurs d'ordre ; la fenêtre indique quel PDF part, et avertit si vous envoyez une version remplacée par une plus récente. Enregistrez d'abord les rubriques : une version ne reprend que le texte enregistré. Émettre et envoyer demande le droit **Émettre et envoyer rapports, lettres et certificats** ; les rôles **Expert** et **Bureau** le donnent. Sans ce droit, vous préparez le rapport et un collègue l'émet.

**Une nouvelle version** demande un motif. Rédigez-le pour votre client : il le lit dans le rapport, dans l'e-mail et dans le portail des donneurs d'ordre, avec la version remplacée. Si votre propre modèle de rapport n'affiche pas le champ **RapportVersie**, le motif ne figure pas dans le rapport ; la fenêtre le signale. Les motifs des versions antérieures à 0.66.0 restent au bureau.

### Envoyer le rapport

**Envoyer** figure à côté de chaque version dans **Versions émises** (onglet **Rapport**, partie **Émission**). Dans la fenêtre, le donneur d'ordre figure déjà parmi les **Destinataires**.

- **Depuis le dossier…** ajoute une partie du dossier : avec l'adresse de sa personne de contact, sinon avec celle de la relation.
- **Ajouter un destinataire** ajoute une ligne vide pour une autre adresse.

L'**Objet** et le **Message** sont déjà remplis : le type de rapport, le navire, la référence et votre numéro de dossier dans l'objet, le navire et le port dans le texte, le nom de votre bureau en bas, et pour une révision ce qu'elle remplace et pourquoi. Vous les adaptez librement.

10 destinataires au maximum par envoi. Si une adresse figure deux fois, elle reçoit un seul e-mail.

Chaque destinataire reçoit son propre e-mail, avec le même objet, le même texte et le même PDF : personne ne voit les autres adresses. Si l'envoi échoue pour un destinataire, par exemple à cause d'une adresse non valide, les autres e-mails partent quand même. La fenêtre reste alors ouverte avec uniquement ceux qui n'ont rien reçu, avec le motif en dessous : corrigez l'adresse et cliquez à nouveau sur **Envoyer**, sans envoyer deux fois le même e-mail à personne.

La fenêtre indique la taille du PDF. Une pièce jointe fait 10 Mo au maximum ; Quaymark n'envoie pas une version plus lourde. Émettez alors une nouvelle version : les photos y sont réduites, les originaux restent conservés. Si elle est encore trop lourde, retirez des photos du rapport, ou partagez le rapport via le portail des donneurs d'ordre.

La colonne **Envoyé** indique pour chaque destinataire où en est son e-mail : **En file d'attente**, **Envoyé**, **Retardé**, **Remis**, **Rejeté** (avec le motif en dessous), **Échec** ou **Retenu** (votre bureau ne peut pas encore envoyer d'e-mails à l'extérieur). Quaymark le demande à ADM One chaque fois que vous ouvrez l'onglet ; **Actualiser le statut** le demande à nouveau. Si ADM One ne répond pas, la colonne indique **Statut inconnu**. Si le donneur d'ordre n'a reçu qu'un e-mail du portail, elle indique **Signalé via le portail le**, avec la date et l'heure. Pour la version la plus récente, Quaymark avertit avec **Pas encore envoyé**, ou avec **Échec de l'e-mail du portail**. **Envoi incertain** et **E-mail du portail incertain** signifient qu'ADM One n'a pas répondu, ou que Quaymark a redémarré pendant l'envoi. La fenêtre **Envoyer** mentionne ces adresses. Renvoyez à la même adresse : qui a déjà reçu l'e-mail n'en reçoit pas un deuxième, sauf si le rapport a été signé entre-temps.

### Faire signer le rapport

Si votre bureau a un contrat OKSign dans ADM One, vous faites signer une version émise avec une signature qualifiée, par eID ou itsme. Cela se fait dans la partie **Signature (OKSign)** de l'onglet **Rapport**, partie **Émission**. Si votre bureau n'a pas de contrat, cette partie l'indique : demandez-le à ADM Concept.

1. Cliquez sur **Faire signer** à côté de la version. L'expert du dossier signe ; pour un type d'expertise en double contrôle, la personne qui a approuvé le rapport signe aussi.
2. Indiquez le numéro de GSM de chaque signataire (OKSign l'exige ; Quaymark le retient pour la prochaine fois) et cliquez sur **Envoyer à OKSign**.
3. Chaque signataire voit à côté de la version son propre bouton **Signer maintenant**. Il ouvre la page de signature d'OKSign. Le signataire reçoit aussi une notification sur la cloche. Un freelance signe via **Mon travail**.
4. Dès que tout le monde a signé, la version signée arrive d'elle-même (tous les quarts d'heure, ou tout de suite avec **Actualiser**). La version est alors **Signé**, avec **PDF signé**.

![La partie Signature (OKSign) avec une version signée et une version encore à signer](images/rapport-ondertekening-fr.png "Signature")

La version émise elle-même ne change pas. Quaymark ajoute à la fin une page de signature avec le numéro du dossier, la version et l'empreinte (SHA-256) de cette version, et fait signer l'ensemble. Le PDF signé reçoit sa propre empreinte et fait partie du dossier de preuves. Tant que tout le monde n'a pas signé, vous pouvez **Retirer** la demande ; vous pouvez ensuite refaire signer.

Ce que le donneur d'ordre voit dans le portail des donneurs d'ordre dépend du réglage **Rapport dans le portail seulement après signature via OKSign** dans les [données du bureau](bureaugegevens.md) : désactivé, il voit chaque version émise tout de suite, et la version signée dès qu'elle existe. Activé, seulement une fois signée, et c'est seulement alors qu'il reçoit la notification.

### Double contrôle

Pour un type d'expertise avec la case **Double contrôle** cochée (voir [Types d'expertise](soorten-survey.md)), un rapport ne peut être émis qu'après l'approbation d'un second expert. L'onglet Rapport affiche alors le bloc **Double contrôle**.

![Le bloc Double contrôle dans l'onglet Rapport de ZB-2026-0002, avec Relecture demandée par Demo Surveyor](images/dossier-vier-ogen-fr.png "Double contrôle")

- **Demander une relecture** soumet le rapport à un collègue, avec une remarque si vous le souhaitez. Sur l'écran d'accueil, il apparaît alors sous **En attente de relecture**, chez ceux qui peuvent faire la relecture.
- Peut approuver un collègue ayant le droit d'émettre des rapports, mais pas l'expert du dossier ni celui qui a demandé la relecture. Il consulte l'**Aperçu (PDF)** et choisit **Approuver**, ou **Renvoyer** avec ce qu'il faut adapter. Celui qui a demandé la relecture reçoit la réponse sur la cloche.
- Une approbation vaut pour le rapport tel qu'il était à ce moment. Si quelque chose qui figure dans le rapport change ensuite (un texte de rubrique, un champ, une photo masquée, le modèle), elle tombe et vous demandez une nouvelle relecture. Le bloc l'indique, et **Émettre le rapport** ne réapparaît qu'après une nouvelle approbation.
- Chaque étape est conservée, avec qui, quand et l'empreinte du contenu approuvé ou renvoyé.

### Proposer un projet

**Proposer un projet** (onglet Rapport) fait rédiger par l'IA une proposition par rubrique à partir des données du dossier : constatations, check-list, champs, circonstances et notes vocales. Chaque proposition figure sous sa rubrique ; vous choisissez **Reprendre**, **Ajouter à la fin** ou **Ignorer**, puis vous enregistrez comme d'habitude. Cela utilise la clé IA de votre bureau et seulement si l'administrateur l'autorise dans le portail ADM One.

Deux éléments sont transmis pour rendre la proposition plus juste :

- **Les photos de l'annexe photographique**, avec leur numéro (40 au maximum). L'IA décrit uniquement ce qui est clairement visible et peut renvoyer à une photo, par exemple « (photo 3) ». Les photos masquées et les documents de bord ne sont pas transmis. Pour cela, l'administrateur doit aussi autoriser **Scans, photos et PDF** dans ADM One ; sinon la proposition est faite sans photos et l'onglet Rapport l'indique.
- **Vos rapports précédents** du même type d'expertise et pour le même donneur d'ordre (sans donneur d'ordre : aucun) : les rubriques des trois derniers rapports émis, uniquement comme exemple de style et de structure. L'IA n'en reprend aucun fait.

Sous le bouton figure ce sur quoi la proposition s'est appuyée. Votre propre texte dans les rubriques n'est pas transmis.

### Notes vocales

À bord, vous dictez une note au lieu de la taper. Dans l'application de terrain, touchez **Dicter** sur la carte **Notes** ([Consigner à bord](veldapp/aan-boord.md#notes-vocales)) : l'appareil transcrit la parole aussitôt. Choisissez la langue dans laquelle vous parlez et, si vous le souhaitez, la rubrique du rapport. Corrigez ensuite le texte et enregistrez. Sans réseau, la note attend sur l'appareil, comme une constatation. Seul le texte est envoyé à Quaymark, avec l'heure et le lieu de l'enregistrement ; le son n'est pas conservé. La carte **Notes** de l'application de terrain montre aussi ce qui est déjà envoyé.

Au bureau, les notes figurent dans l'onglet **Rapport**, au-dessus des rubriques.

![La carte Notes vocales de HQ-2026-0003 avec une note en anglais et une en néerlandais](images/dossier-spraaknotities-fr.png "Notes vocales")

- **Rubrique** : le choix de l'expert, une proposition de l'IA ou votre propre choix. Vous pouvez toujours la modifier.
- **Ajouter à la rubrique** place le texte à la fin de cette rubrique. Il n'entre dans le rapport qu'après **Enregistrer les rubriques**, et la note reçoit alors la mention *Ajoutée*.
- **Préparer les notes (IA)** propose une rubrique pour les notes qui n'en ont pas, et traduit dans la langue du rapport ce qui est dans une autre langue. La traduction figure sous l'original ; **Ajouter à la rubrique** prend alors la traduction. Sans IA, vous pouvez **Ajouter l'original**.

Les notes servent aussi à **Proposer un projet** et figurent dans le dossier de preuves, avec l'empreinte du texte.

### Comparaison avec un dossier précédent

Si le dossier est **lié** à un dossier précédent (p. ex. l'on-hire d'un off-hire), l'onglet Constatations montre par emplacement ce que ce dossier y a constaté. Donnez votre appréciation par constatation : **Existait déjà** ou **Nouveau**. Le rapport montre la comparaison par emplacement à bord, avec les numéros de photo et votre appréciation ; sans appréciation, rien n'est ajouté. Si le type d'expertise a son propre modèle, la comparaison ne figure dans le rapport que si ce modèle contient le marqueur `{{vergelijking}}` (voir [Modèles](sjablonen.md)).

![Les constatations de l'off-hire ZB-2026-0002 face à ZB-2026-0001, avec Existait déjà et Nouveau](images/dossier-vergelijking-fr.png "La comparaison avec un dossier précédent")

### Lettres et certificats

**Nouvelle lettre** et **Nouveau certificat** (onglet **Rapport**, partie **Lettres et certificats**) créent une lettre type ou un certificat dans la langue du dossier. **Aperçu (PDF)** le montre d'abord ; **Émettre** le fige avec son empreinte. Un certificat reçoit alors un numéro de la série du site (C-HQ-2026-0001). Remplacez dans une lettre chaque champ entre [crochets] : sinon l'émission est impossible. Une lettre comporte en bas une zone où le destinataire signe pour réception, sans reconnaître de responsabilité. S'il manque l'adresse de votre bureau, l'écran avertit, avec un lien vers les [données du bureau](bureaugegevens.md).

Si vous choisissez un autre type en haut, Quaymark remplit à nouveau l'objet, le texte et la cargaison ; la date et le destinataire restent. Si vous avez écrit ou modifié quelque chose vous-même, Quaymark demande d'abord si cela peut être perdu. Un certificat n'est possible qu'à partir du statut En cours : si le dossier est encore Nouveau ou Planifié, l'écran le dit en haut, et l'aperçu est déjà possible. Une quantité saisie prend la notation du dossier (12,500 en anglais, 12 500 en français).

Il y a trois lettres et cinq certificats. Un certificat (sauf celui de qualité) indique le jour et l'heure auxquels l'expert a fait le constat : ce champ est obligatoire et ne peut pas être dans le futur. Chaque certificat a ses propres champs :

- **Certificat de quantité** et **Certificat de poids** : **Constaté le (heure locale)**, la **Méthode** (obligatoire), et par ligne une description, une quantité et une unité.
- **Certificat on-hire/off-hire** : **Livraison ou restitution le (heure locale)**, **On-hire ou off-hire** (suit le type d'expertise), l'**État à bord** (obligatoire) et les quantités de combustible à bord.
- **Certificat d'inspection des cales** : **Inspecté le (heure locale)**, les **Cargaisons précédentes** (les trois dernières, la plus récente d'abord), le **Nettoyage des cales**, une **Constatation** et un **Avis** par cale, et l'avis général : aptes ou non aptes au chargement de la cargaison mentionnée. Un avis n'est jamais prérempli. C'est sur ce certificat que la notice of readiness (NOR) du capitaine est acceptée ou refusée.
- **Certificat de qualité** : les résultats d'une analyse, avec par ligne le **Paramètre**, la **Méthode**, le **Résultat**, l'**Unité** et la **Spécification** (la valeur limite). Au-dessus, vous indiquez l'**Échantillonnage** (où et quand), le **Laboratoire** et le **Rapport du laboratoire**.

Vous ne devez pas recopier une quantité : **Reprendre d'un champ du dossier** reprend un champ numérique rempli, **Du draft survey** le poids de la cargaison (certificat de quantité ou de poids) et **De l'expertise de soutes** la quantité par produit (certificat de quantité ou on-hire/off-hire).

Si votre bureau utilise son propre modèle pour un certificat et qu'il y manque un de ces champs, l'écran indique lequel. Ajoutez-les sous [Modèles](sjablonen.md). Un modèle que votre bureau n'a jamais modifié est mis à jour par Quaymark.

![Une nouvelle lettre de protestation pour HQ-2026-0003 avec Aperçu (PDF) et Émettre](images/dossier-brief-fr.png "Une nouvelle lettre")

Si une quantité est exprimée dans une autre unité que celle demandée par le client, par exemple en tonnes métriques alors que la charte-partie utilise la long ton, **Convertir** (sous **⋯** à côté de la ligne) la convertit (tonne, kilogramme, long ton, short ton, mètre cube, litre, baril). D'un volume vers un poids, Quaymark demande la densité. La quantité convertie s'ajoute comme nouvelle ligne sous l'originale.

### Dommages

L'onglet **Dommages** assure le suivi d'un dossier de sinistre : les **réclamations** et l'**estimation des dommages**.

![Dommages de HQ-2026-0003 avec Réclamations, Estimation des dommages, Réserve proposée et Enregistrer l'accord](images/dossier-schade-fr.png "Dommages")

- Un dossier peut avoir **plusieurs réclamations**, par exemple une auprès de l'assureur corps et une auprès du P&I club. **Ajouter une réclamation** ouvre une page propre avec l'assureur ou le P&I club, le numéro de police et de réclamation, la date de déclaration et les montants réclamé, reconnu et payé. Le reconnu ne peut dépasser le réclamé, le payé ne peut dépasser le reconnu. Pour une nouvelle réclamation, l'assureur et le P&I club sont déjà remplis si le dossier a une partie avec ce rôle, ou un donneur d'ordre avec ce rôle.
- **Changer le statut** (en haut à droite de l'historique) ajoute une étape à l'**historique** : déclarée, en cours, reconnue, contestée, réglée ou rejetée, avec une date et un commentaire. Une étape reste conservée ; réglée ou rejetée fixe aussi la date de règlement. Le statut actuel ne figure pas dans le choix. Une réclamation avec un historique ne peut plus être supprimée : le bouton **Supprimer** disparaît alors (mettez la réclamation sur rejetée).
- L'**estimation des dommages** se compose de postes : description, catégorie (réparation, remplacement, main-d'œuvre, tiers, produit de la vente, autre), réparateur, numéro de devis et le devis. Vous choisissez le devis parmi les documents du dossier : ajoutez-le d'abord là. **Voir** ouvre un pdf, **Télécharger** récupère un autre fichier. Par poste, le montant **estimé** et **accepté** et la **dépréciation** du neuf pour vieux en pour cent. Net = le montant accepté (sinon l'estimé) moins la dépréciation. Ce que rapporte une vente, par exemple de ferraille ou de cargaison endommagée, va dans la catégorie **Produit de la vente (à déduire)** : indiquez un montant positif, Quaymark le déduit du total. Montants hors TVA, dans la devise du dossier. Sous l'estimation figurent les totaux : estimé, accepté ou estimé, dépréciation et net.
- **Réserve proposée** : si vous la laissez vide, le total net s'applique.
- **Enregistrer l'accord** fige l'estimation telle qu'elle est, avec la partie avec qui l'accord a été conclu (par exemple l'assureur et le contre-expert). La fenêtre montre d'abord la réserve qui sera figée. Ensuite, plus aucun poste ne peut être ajouté ou modifié. **Retirer l'accord** le permet à nouveau et demande un motif ; l'accord et le retrait restent tous deux conservés.
- Dans le rapport, l'estimation vient avec le marqueur `{{schadebegroting}}` (voir [Modèles](sjablonen.md)).
- Pour un dossier **clôturé** ou **annulé**, l'estimation des dommages est figée : plus de postes, de réserve ni d'accord, jusqu'à ce que vous remettiez le statut du dossier en arrière. Les **réclamations** restent modifiables, même après la clôture : le suivi d'une réclamation dure souvent des mois.

### Draft survey

Pour un type d'expertise avec la case **Draft survey** cochée (voir [Types d'expertise](soorten-survey.md)), le dossier reçoit l'onglet **Draft survey** : la mesure initiale (avant le chargement ou le déchargement) et la mesure finale (après), côte à côte, et le poids de la cargaison.

![Draft survey de HQ-2026-0004 avec Mesure initiale, Mesure finale et le résultat Chargé](images/dossier-draft-fr.png "Draft survey")

Un clic sur **Mesure initiale** ou **Mesure finale** dans l'en-tête du tableau ouvre la page de cette mesure. Saisissez :

- la **Date de la mesure** (vide = le jour planifié) : l'instrument de mesure de cette mesure, par exemple l'hydromètre, est vérifié à cette date ;
- les six **tirants d'eau** : avant, milieu et arrière, à bâbord et à tribord ;
- le **navire** : la LBP et les distances des marques de tirant d'eau aux perpendiculaires (avant et milieu positifs si la marque est en arrière de la perpendiculaire ou du maître-couple, arrière positif si la marque est en avant de la perpendiculaire arrière), et la **Tôle de quille (mm)** si les tables du navire sont établies hors membres (moulded draft) ;
- l'**eau** : la densité de l'eau du bassin (hydromètre) et la densité des tables (généralement 1,025) ;
- les **valeurs hydrostatiques** : dès que les tirants d'eau sont saisis, Quaymark affiche le tirant moyen (quarter mean ; avec une tôle de quille, le tirant après correction de quille) auquel vous relevez dans les tables du navire le déplacement, le TPC, le LCF et le MTC un demi-mètre au-dessus et en dessous. Reprenez le LCF tel que la table le donne, et choisissez à **Mesuré depuis** le maître-couple ou la perpendiculaire arrière (AP) et, depuis le maître-couple, à **Positif signifie** vers l'arrière ou vers l'avant. Quaymark convertit et indique en dessous la valeur utilisée ; le rapport montre le LCF utilisé pour le calcul et, s'il a été saisi autrement, aussi la valeur de la table. Si le LCF est inhabituellement loin du maître-couple, le champ demande si la table ne mesure pas depuis la perpendiculaire arrière ;
- les **déductions** : ballast, eau douce, combustible, huile de graissage et autres, en tonnes ; facultativement le navire lège, pour la constante.

![La mesure initiale de HQ-2026-0004 avec le calcul à côté](images/dossier-draft-meting-fr.png "Une mesure")

Le **calcul** à côté suit chaque modification : les tirants d'eau aux perpendiculaires, l'assiette, la flexion, le quarter mean, la première et la seconde correction d'assiette, la correction de densité, les déductions et le déplacement net. Une mesure finale reprend le navire et l'eau de la mesure initiale. Dès que les deux mesures sont complètes, la différence du déplacement net est le poids de la cargaison : chargée s'il a augmenté, déchargée s'il a diminué.

Si un chiffre est inhabituel, un avertissement apparaît à côté du calcul, dans l'onglet et dans le contrôle du rapport : bâbord et tribord qui diffèrent de plus de 0,50 m, une grande flexion (plus que la LBP divisée par 600), un LCF loin du maître-couple, des valeurs de MTC qui semblent inversées, ou une constante négative. Vérifiez alors la lecture. Quaymark ne refuse rien : un navire qui a de la gîte, cela existe.

Quaymark garde toutes les trente secondes un brouillon de ce que vous saisissez sans l'avoir enregistré. → [Travail non enregistré](#travail-non-enregistre)

**Draft survey report (PDF)** affiche le document ; **Émettre le draft survey report** (lorsque les deux mesures sont complètes) le fige avec son empreinte, avec les lettres et certificats du dossier, et dans le dossier de preuves. Le document prévoit la signature du capitaine. Si vous ouvrez ensuite une mesure, elle indique en haut que le rapport a déjà été émis : après une modification, émettez une nouvelle version. Dans le rapport, le draft survey vient avec le marqueur `{{draftsurvey}}` (voir [Modèles](sjablonen.md)).

Sous la mesure se trouve le bloc **Instruments de mesure** : choisissez le densimètre avec lequel vous avez mesuré la densité et cliquez sur **Choisir l'instrument**. Quaymark enregistre l'instrument avec l'étalonnage valable le jour de la mesure (la **Date de la mesure**, à défaut le jour prévu). S'il était expiré, ou si l'instrument n'en avait pas, un avertissement apparaît ; Quaymark ne refuse rien. L'instrument figure dans le rapport sous le draft survey. → [Instruments de mesure](meetapparatuur.md#lors-dune-mesure)

Chaque étape intermédiaire est arrondie à trois décimales, et l'étape suivante calcule avec cette valeur arrondie, comme sur papier : chaque ligne découle ainsi de la précédente, et la cargaison est exactement la différence des deux déplacements nets. Les remarques des mesures figurent sous le tableau. Après l'émission, l'onglet affiche **Émis le** avec la date, qui, le PDF et l'empreinte ; si vous modifiez ensuite une mesure, il avertit que le rapport émis contient d'autres chiffres.

### Jaugeage aux échelles

Pour un type d'expertise avec la case **Jaugeage aux échelles** (voir [Types d'expertise](soorten-survey.md)), le dossier reçoit l'onglet **Jaugeage** : déterminer la cargaison d'un bateau de navigation intérieure avec les échelles de jauge et le certificat de jaugeage du bateau.

![Jaugeage de HQ-2026-0008 avec Avant, Après et le résultat Chargé](images/dossier-ijkmeting-fr.png "Jaugeage")

- Avant et après le chargement ou le déchargement, saisissez les **échelles de jauge**, en cm : avant et arrière, à bâbord et à tribord. Avec le milieu, il y en a six ; le milieu se saisit par paire, ou pas du tout.
- Saisissez la **densité** de l'eau (le certificat de jaugeage vaut pour l'eau douce, 1,000) et les **déductions** : ballast, eau douce et combustible, en tonnes.
- **Enregistrer** enregistre ce jaugeage. Le tableau en dessous montre l'enfoncement moyen, le déplacement selon le barème (calculé proportionnellement entre deux lignes), après la densité, les déductions et le poids net, chaque poids en tonnes ; les remarques des jaugeages figurent en dessous. Chaque jaugeage a son propre bouton. Si ce que vous avez saisi diffère de ce qui est enregistré, la mention **Non enregistré** apparaît à côté du jaugeage ; à droite figurent la date et l'auteur du dernier enregistrement. L'enfoncement moyen est arrondi au millimètre et chaque tonnage au kilogramme, et l'étape suivante calcule avec cette valeur arrondie, comme sur papier.
- La différence entre avant et après est le poids de la cargaison : chargé si elle a augmenté, déchargé si elle a diminué.

En haut figure le certificat de jaugeage du bateau, avec un lien vers le bateau. Si le bateau n'a pas encore de certificat, ou si l'enfoncement moyen sort du barème, Quaymark ne calcule pas et dit pourquoi. Vérifiez alors les enfoncements, ou complétez le barème du bateau. À l'enregistrement, un jaugeage reprend le certificat du bateau et calcule avec celui-ci. Si le bateau reçoit plus tard un autre certificat, le jaugeage reste le même et l'indique ; dans un dossier ouvert, il calcule avec le nouveau dès que vous l'enregistrez à nouveau. Un jaugeage sans certificat (enregistré quand le bateau n'en avait pas encore) n'a pas de poids tant que vous ne l'enregistrez pas à nouveau. Si le certificat était déjà expiré le jour du jaugeage, c'est indiqué au jaugeage. Dans le rapport, le jaugeage vient avec le marqueur `{{ijkmeting}}` (voir [Modèles](sjablonen.md)).

### Expertise de soutes

Pour un type d'expertise avec la case **Expertise de soutes** (voir [Types d'expertise](soorten-survey.md)), le dossier reçoit l'onglet **Soutes**. Vous sondez chaque soute du navire avant et après le soutage ; Quaymark calcule le poids et compare la livraison au bon de livraison (BDN). Pour un on-hire ou un off-hire, il n'y a pas de livraison : vous sondez une seule fois, avec **Sondages à bord**, et l'onglet montre par produit ce qui est **À bord**.

![Soutes de HQ-2026-0007 avec le résultat par produit, le bon de livraison et les sondages](images/dossier-bunker-fr.png "Soutes")

- **Sondages avant** et **Sondages après** (pour un dossier ouvert, si vous pouvez le modifier) ouvrent une page avec une ligne par soute : produit, méthode (sondage ou creux), la valeur mesurée, la correction d'assiette et de gîte de la table, le **volume** que vous relevez dans la table de jaugeage au sondage corrigé, et la température. À **Sondé le**, indiquez le jour et l'heure des sondages mêmes, pas de l'encodage ; le champ est obligatoire. Les soutes viennent du navire (onglet Cales et citernes) ; ajoutez-y une soute manquante.
- La **densité à 15 °C** vient du bon de livraison du produit. Si le combustible déjà à bord (le ROB) était différent, indiquez aussi sur le bon de livraison la **Densité ROB** : elle vaut pour les sondages avant la livraison. Après la livraison, le combustible déjà présent dans une soute garde sa propre densité ; si l'ancien et le nouveau combustible se mélangent, Quaymark prend la moyenne pondérée. L'onglet marque la densité du ROB d'un ᴿ et celle du bon d'un ᴮ, et le rapport indique la densité ROB utilisée. Si une soute diffère (par exemple une valeur de labo propre), indiquez-la sur cette soute : elle prime toujours.
- Quaymark calcule par soute le **VCF** selon ASTM D1250 table 54B, le volume à 15 °C et le poids dans l'air (volume à 15 °C × (densité − 0,0011)). Si vous utilisez un VCF de votre propre table, indiquez-le avec un motif ; il reçoit un astérisque dans le rapport.
- **Enregistrer** ajoute un nouveau sondage par soute modifiée. Le précédent est conservé, avec qui et quand. Quaymark vérifie d'abord toutes les lignes et les enregistre ensuite ensemble. Si l'une est incorrecte, rien n'est enregistré et l'écran indique laquelle. Dans une ligne incomplète, indiquez le volume et la température, ou videz-la. Quaymark garde un brouillon de ce que vous n'avez pas encore enregistré. → [Travail non enregistré](#travail-non-enregistre)
- Par produit, l'onglet montre avant, après et la quantité **livrée**, et face au bon de livraison l'écart en tonnes et en pourcentage. Si une soute n'est sondée qu'à un seul moment, l'onglet le dit : le livré n'est alors pas correct pour ce produit. Si un sondage est incomplet, l'onglet indique **Non calculable** au lieu d'un nombre. Si rien n'a été ajouté et qu'il n'y a pas de bon de livraison pour le produit, l'onglet indique **Pas de livraison**, avec le petit écart à côté : il vient de la température ou de la consommation. Sous le bon de livraison, les sondages qui comptent figurent dans un seul tableau, par soute d'abord avant puis après.

![Les sondages après le soutage de HQ-2026-0007, une ligne par soute](images/dossier-bunker-peilingen-fr.png "Sondages")

Sur place, l'expert sonde dans l'application de terrain : la carte **Expertise de soutes** du dossier montre les soutes par moment ([Consigner à bord](veldapp/aan-boord.md#expertise-de-soutes)), avec une estimation en tonnes. Il y ajoute une soute que le navire n'avait pas encore. Sans réseau, les sondages attendent sur l'appareil.

Sous les sondages se trouve le bloc **Instruments de mesure**, pour **Sondages avant** et **Sondages après** : choisissez le thermomètre et le ruban de sondage utilisés. Quaymark les enregistre avec leur étalonnage au jour indiqué à **Sondé le** ; un étalonnage expiré donne un avertissement. Ils figurent dans le rapport sous l'expertise de soutes, et leurs certificats sont joints au dossier de preuves. → [Instruments de mesure](meetapparatuur.md#lors-dune-mesure)

Dans le rapport, `{{bunker}}` place le résultat et le tableau par soute (voir [Modèles](sjablonen.md)). Sur le **certificat de quantité**, **De l'expertise de soutes** reprend la quantité livrée par produit, et sur le **certificat on-hire/off-hire** ce qui est à bord.

### Chronologie

L'onglet **Chronologie** est le statement of facts du dossier : les événements de l'escale, à l'heure locale du port. Si le port n'a pas de fuseau horaire (voir [Ports](havens.md)), c'est celui du site qui vaut. Avec **Ajouter un événement**, vous choisissez le moment, l'événement (arrivée en rade, NOR remise, NOR acceptée, NOR refusée, amarré, panneaux ouverts, début et fin du chargement ou déchargement, interruption, reprise, panneaux fermés, documents à bord, départ, livraison au début de l'affrètement, restitution à la fin de l'affrètement, ou autre) et une remarque. Un événement peut être modifié ou supprimé par la suite avec **Modifier** ou **Supprimer** sous **⋯** à côté de la ligne ; l'historique garde qui a modifié quoi.

![Chronologie de ZB-2026-0003 avec Ajouter un événement, De la NOR au début et Émettre le statement of facts](images/dossier-tijdlijn-fr.png "La chronologie")

En haut, les tuiles du résumé calculent : le temps de la NOR au début, la durée du chargement ou déchargement, les interruptions (d'une interruption à sa reprise), le temps de travail net et le séjour au port. S'il manque un événement pour une durée, un tiret s'affiche, pas zéro.

**Statement of facts (PDF)** montre le document dans une fenêtre ; **Émettre le statement of facts** le fige avec son empreinte, parmi les lettres et certificats du dossier, et dans le dossier de preuves. Chaque ligne indique aussi le jour de la semaine, et en bas figurent des zones où le capitaine, l'agent et le terminal signent pour réception. Si la chronologie est incomplète, Quaymark le dit lors de l'émission ; ce message ne figure pas sur le document. Après l'émission, l'onglet affiche **Émis le** avec la date, l'auteur, le PDF et l'empreinte ; si vous modifiez ensuite un événement, il avertit que le statement of facts émis contient d'autres heures. Dans le rapport, la chronologie vient avec le marqueur `{{tijdlijn}}` (voir [Modèles](sjablonen.md)).

### Laytime

L'onglet **Laytime** calcule le laytime et les surestaries à partir de la chronologie, selon les conditions de la charte-partie. Si vous modifiez la chronologie, l'onglet se recalcule aussitôt.

- **Temps alloué** : un nombre d'heures fixe, ou une quantité divisée par une cadence par jour. Si le dossier a un draft survey, Quaymark propose la quantité.
- **Mode de calcul** : SHINC (chaque jour compte), SHEX (sans dimanches ni jours fériés) ou SSHEX (sans samedis non plus). Les jours fériés sont ceux du pays du port. Un jour exclu ne compte pas, même si l'on a travaillé (even if used), sauf si vous cochez **Sauf si utilisé**. Les jours comptent dans le fuseau horaire du port (voir [Ports](havens.md)), sinon dans celui du site. Dès la première émission du rapport, les jours fériés sont figés : une révision du rapport et cet onglet comptent ensuite avec les mêmes jours fériés, même si la liste change plus tard. L'onglet l'indique alors.
- **Week-end à partir du** (avec SHEX et SSHEX) : un week-end propre au lieu de jours calendaires entiers, par exemple du samedi 12:00 au lundi 08:00 (Saturday afternoon excepted) ou à partir du vendredi 17:00. Choisissez le jour et l'heure de début, et à **Jusqu'au lundi à** l'heure de fin (vide = 00:00). Il remplace le samedi et le dimanche ; les jours fériés restent des jours entiers. La croix revient aux jours calendaires entiers.
- **Sauf si utilisé** (unless used, avec SHEX et SSHEX) : le temps exclu pendant lequel on a travaillé compte quand même. Le travail est le temps entre le premier début et la dernière fin du chargement ou du déchargement, hors des interruptions de la chronologie, y compris celles que vous faites compter. Le temps réellement utilisé compte ; le tableau par période l'affiche comme **Exclu, travaillé**.
- **Début** : la NOR (remise ou acceptée) plus le délai en heures, ou un moment que vous saisissez. Si la chronologie contient une **NOR refusée**, seule une NOR postérieure compte ; s'il n'y en a pas, Quaymark ne calcule pas et demande une nouvelle NOR ou un début fixe. Avec **Unless sooner commenced**, le laytime commence au début du chargement ou du déchargement s'il est intervenu avant la NOR et le délai (même sans NOR valable) ; le résultat le signale. La fin est la dernière fin de chargement ou de déchargement de la chronologie.
- Les **interruptions** de la chronologie ne comptent pas ; cochez celles qui comptent quand même.
- **Une fois en surestaries, toujours en surestaries** : après le laytime, chaque jour exclu compte en surestaries. Vous pouvez le décocher.
- **Surestaries par jour** et **despatch par jour** (vide = la moitié des surestaries), dans la devise de votre choix. **Despatch sur** : le temps de travail économisé (working time saved) ou tout le temps économisé (all time saved : jusqu'à l'expiration du laytime, jours exclus compris).

Le résultat se recalcule pendant la saisie : alloué, utilisé, surestaries ou despatch avec le montant, et un tableau par période avec le motif pour lequel elle compte ou non. **Enregistrer** fixe les conditions. Le rapport calcule avec les conditions enregistrées : si ce que vous avez saisi en diffère, la mention **Non enregistré** apparaît à côté du bouton, et à droite la date et l'auteur du dernier enregistrement. S'il manque la NOR ou la fin dans la chronologie, Quaymark le signale et ne calcule pas. Dans le rapport, le laytime figure avec le marqueur `{{laytime}}` (voir [Modèles](sjablonen.md)).

### Temps et frais

Dans l'onglet **Temps et frais**, vous encodez les **prestations** (qui, de quand à quand, à l'heure du site) et les **frais** (déplacement, séjour, laboratoire, tiers) du dossier. Vous choisissez le justificatif des frais parmi les documents du dossier, ou vous le chargez directement dans la fenêtre (jusqu'à 15 Mo) ; il figure alors aussi parmi les documents. Les frais marqués **Refacturer** figurent sur la facture. **Modifier** et **Supprimer** se trouvent sous **⋯** à côté d'une ligne qui ne figure encore sur aucune facture ni aucun décompte. **Proposer une facture** en fait un brouillon de facture ; voir [Factures](facturen.md). Ce qui figure sur une facture est figé. La colonne **Estimé (EUR)** est une estimation : heures × taux horaire × supplément (week-end, nuit ou jour férié du pays du site), comme la facture la calcule ; le supplément de nuit ne vaut que pour les heures de nuit, et la colonne **Supplément** indique alors pour combien d'heures ; les tarifs sont en EUR et la facture convertit dans la devise du dossier. Les totaux figurent en bas ; chaque facture affiche sa propre devise. La grille **Factures**, **Proposer une facture** et la colonne **Estimé (EUR)** ne sont visibles que pour qui peut voir les factures ; sans ce droit, l'onglet montre les prestations et les frais.

Dans l'application de terrain, l'expert enregistre son temps sur la carte **Temps** du dossier ([Enregistrer le temps](veldapp/tijd.md)) : **Démarrer le chrono** avec un type de travail (**À bord**, **Temps de trajet**, **Temps d'attente**, **Rapport**), et **Arrêter le chrono** ouvre la fenêtre pour vérifier début et fin, avec une remarque. **Saisir du temps** fait de même à la main. Un seul chrono tourne à la fois ; il continue si l'application se ferme. Après l'enregistrement, la prestation apparaît ici, avec le type dans la langue du dossier comme description. Si le chrono a tourné plus de 12 heures, l'application demande d'abord de vérifier.

![Temps et frais de ZB-2026-0003 avec Proposer une facture, Prestations et Frais](images/dossier-tijd-kosten-fr.png "Temps et frais")

### Journal et historique

Le **Journal** d'un dossier a les onglets **Notes**, **Tâches**, **Pièces jointes**, **E-mails** et **Historique**. L'onglet **E-mails** montre ce qui est parti par e-mail au sujet de ce dossier : le moment, à qui, l'objet et l'état chez le destinataire. Un e-mail qui n'est pas parti y figure aussi. Un clic sur un objet affiche le texte, et **Afficher les e-mails plus anciens** en charge davantage. Une facture envoyée par e-mail se trouve sur la facture elle-même.

L'historique montre qui a modifié quoi et quand, avec l'ancienne et la nouvelle valeur. Les éléments du dossier y figurent aussi : parties, chronologie, jaugeage aux échelles, draft survey, laytime, bons de livraison, prestations et frais. Pour une telle modification, la première ligne, **Élément**, dit de quoi il s'agit, par exemple *Jaugeage aux échelles · Après*. Si la modification vient de l'application de terrain, une ligne **Source** : *Application de terrain* s'y ajoute. C'est le cas pour un autre statut, les conditions et personnes présentes, une prestation, un événement de la chronologie et un instrument de mesure choisi. Ce qui est modifié au bureau ne reçoit pas cette ligne. D'un jaugeage ou des conditions d'un laytime, vous ne voyez que ce qui a changé. Un élément supprimé reste visible, avec *(supprimé)*. Les dates et heures sont à votre heure.

### Mes tâches

L'écran **Mes tâches** dans le menu montre toutes les tâches ouvertes à votre nom, pour l'ensemble des dossiers, navires et relations. Double-cliquez sur une ligne pour ouvrir la fiche ; avec **Marquer comme terminée** sous **⋯**, la tâche disparaît de la liste.

Vous créez une tâche sur la fiche même : onglet **Journal**, **Tâches**. Si vous choisissez un collègue sous **Assignée à**, elle figure dans sa liste. Un rappel apparaît au moment choisi près de la cloche en haut à droite.

### Dossier de preuves

**Dossier de preuves (ZIP)** (onglet **Rapport**, partie **Dossier de preuves**) fournit un ZIP à vérifier sans Quaymark : les photos originales de l'appareil (y compris les photos masquées, avec le motif), un manifeste, les rapports émis et un `LISEZMOI.txt` avec les commandes (`shasum`, `certutil`). Les répertoires et fichiers portent un nom dans la langue du dossier, par exemple `preuves/` ou `evidence/`. Chaque fichier est revérifié à l'emballage ; si l'un ne correspond plus, aucun dossier de preuves n'est créé. Avec beaucoup de photos, cela prend quelques minutes ; vous pouvez continuer à travailler, et le téléchargement démarre tout seul. La liste de l'onglet montre chaque dossier de preuves, avec quand et par qui il a été créé, le contenu, la taille et l'empreinte (SHA-256). Celle-ci figure aussi dans le journal.

### Aperçu du rapport

**Rapport (PDF)** et **Rapport (Word)** (onglet **Général**, sous **Plus…**) créent le rapport à partir des données enregistrées, avec le modèle de rapport de ce type d'expertise (sinon le modèle général) et dans la langue du rapport. C'est un aperçu : rien n'est enregistré ni envoyé. Enregistrez d'abord, sinon vos dernières modifications n'y figurent pas.

### Copier

**Copier** (onglet **Général**, sous **Plus…**) crée un nouveau dossier avec le même donneur d'ordre, type d'expertise, expert et port. Il reçoit tout de suite son propre numéro. Dans la fenêtre, vous choisissez ce qui est encore repris :

- **Navire** : le même navire, ou un autre, par exemple un navire jumeau. Avec le même navire, Quaymark lie les deux dossiers ; avec un autre, non.
- **Reprendre les parties et leurs personnes de contact (sans leur référence)** est coché.
- **Reprendre le texte du rapport** n'est pas coché, et n'apparaît que si vous pouvez modifier les textes de rapport. Relisez un texte repris avant d'émettre le rapport.

Le planning, les constatations, les réponses et les données de la visite ne sont pas repris. La **référence du donneur d'ordre** non plus : chaque mission reçoit son propre numéro du donneur d'ordre.

Si vous créez ainsi un off-hire à partir d'un on-hire, modifiez d'abord le **type d'expertise** et cliquez sur **Enregistrer**, avant de remplir quoi que ce soit. Un autre type d'expertise a d'autres champs et une autre check-list.

### Bloquer juridiquement

**Bloquer juridiquement** (onglet **Général**, sous **Plus…**, administrateur seulement) conserve un dossier pour un litige ou une réclamation. Indiquez un motif. Tant que le dossier est bloqué, il ne peut pas aller à la corbeille, et ses documents, pièces jointes, notes, tâches et parties ne sont pas supprimés, pas plus que ses calculs (événements de la chronologie, bons de livraison, mesures, laytime, instruments de mesure liés), ses réclamations et les postes de son estimation des dommages. La modification reste possible. **Lever le blocage** demande aussi un motif ; la fenêtre montre qui a bloqué ou levé, et quand. Un dossier bloqué n'est pas non plus supprimé après son [délai de conservation](bewaartermijnen.md).

Si un dossier lié est bloqué, par exemple l'on-hire de cet off-hire, ce dossier est lui aussi conservé après son délai de conservation, tant que ce blocage dure.

### Supprimer

**Supprimer** déplace le dossier vers la corbeille. Un dossier clôturé, annulé ou bloqué ne peut pas y aller. Vous le récupérez avec **Restaurer** dans la **Corbeille**, sous **Administration** ; par défaut, seul l'administrateur le peut. Si vous ouvrez un dossier qui se trouve dans la corbeille, vous pouvez seulement le consulter. Le bouton **Vers la corbeille** vous mène à l'endroit où le restaurer.

## À partir d'un document

Si la mission arrive par e-mail ou en pdf, Quaymark pré-remplit un nouveau dossier. C'est possible si le bureau a activé l'analyse de documents dans le portail ADM One (IA, Analyse de documents) ; cela utilise la clé IA du bureau.

1. Cliquez sur **Nouveau dossier**. En haut se trouve le cadre **Remplir à partir d'un document**.
2. Cliquez sur **Lire le document**. Choisissez un fichier (pdf, JPEG, PNG ou WebP, 20 Mo maximum), ou collez le texte de l'e-mail.
3. Cliquez sur **Lire le document**. Après quelques secondes, la proposition est dans le formulaire : type d'expertise, donneur d'ordre, référence, navire, port, terminal, moment prévu (uniquement si la mission indique un jour et une heure), description et langue du rapport. Chaque champ rempli reçoit un ✦ devant son nom.
4. Vérifiez tout et cliquez sur **Enregistrer**. Le dossier n'existe qu'à ce moment. Le document est joint au dossier.

Ce que Quaymark n'a pas pu relier figure dans le cadre :

- un donneur d'ordre absent de vos relations : Quaymark ne le crée pas lui-même. Choisissez le donneur d'ordre ou créez d'abord la relation. → [Relations](relaties.md)
- un navire qui n'existe pas encore : il est créé à l'enregistrement, avec le nom lu et le numéro OMI ou ENI. Si Quaymark n'a pas lu de numéro, indiquez en dessous le **Type** et le **Numéro OMI** ou le **Numéro ENI**. **Ne pas créer** l'écarte ; si vous choisissez vous-même un navire, c'est celui-là qui compte ;
- un port absent de vos ports, ou un jour souhaité sans heure. Quaymark reconnaît un port dans toutes les langues : « Antwerpen » trouve Anvers.

Dès que le donneur d'ordre et le navire sont choisis, le formulaire affiche déjà avant l'enregistrement les conflits d'intérêts possibles et le tarif applicable (l'accord-cadre avec le donneur d'ordre, sinon les tarifs du bureau). Si la devise du dossier n'est pas l'euro, le tarif est en euros avec le montant dans cette devise à titre indicatif, comme dans la [confirmation de mission](opdrachtbevestiging.md). Cela vaut pour chaque nouveau dossier. Le tarif n'est visible que pour qui peut voir les factures.

## Conflits d'intérêts

Un expert ne peut pas intervenir pour les deux parties. Quaymark avertit en haut du dossier si le bureau travaille, dans un autre dossier avec **le même navire** ou **le même numéro de réclamation ou de police**, pour un autre donneur d'ordre, et que ce donneur d'ordre est partie dans ce dossier (ou que votre donneur d'ordre est partie dans l'autre). Les dossiers ouverts comptent, ainsi que ceux clôturés au cours des douze derniers mois ; les dossiers annulés non.

- L'en-tête affiche alors **Conflit d'intérêts ?**, et le haut du dossier les autres dossiers avec leur donneur d'ordre.
- S'il n'y a pas de conflit, cliquez sur **Pas de conflit** et expliquez pourquoi (par exemple : autre dommage, les deux parties informées). C'est conservé avec votre nom et l'heure, et ne peut pas être modifié. C'est la preuve d'indépendance qu'un donneur d'ordre ou une accréditation peut demander.
- Le travail n'est pas bloqué : l'avertissement reste affiché jusqu'à sa justification.
- Sur une demande du portail des donneurs d'ordre aussi, Quaymark avertit dès avant l'acceptation. → [Demandes](aanvragen.md#demande)

## Réclamations

L'écran **Réclamations** du menu affiche les réclamations de tous les dossiers, avec leur dossier, navire, assureur, montants et statut.

![La liste Réclamations avec le choix Aussi clôturées](images/claims-fr.png "La liste Réclamations")

- Par défaut, seules les réclamations **ouvertes** s'affichent. Cochez **Aussi clôturées** pour les réclamations réglées et rejetées.
- Double-cliquez sur une ligne pour ouvrir la réclamation. Le lien en haut et **Annuler** vous ramènent à cette liste. Une nouvelle réclamation se crée dans le dossier, onglet **Dommages**.

## Voir aussi

- [Navires](schepen.md)
- [Relations](relaties.md)
- [Modèles](sjablonen.md)
