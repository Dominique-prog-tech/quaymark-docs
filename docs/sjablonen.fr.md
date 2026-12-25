---
description: "Les documents Word avec lesquels Quaymark met en page les rapports du bureau, avec un document par langue (néerlandais, français, anglais, allemand)."
---

# Modèles

Les documents Word avec lesquels Quaymark met en page les rapports du bureau, avec un document par langue (néerlandais, français, anglais, allemand).

## Ouvrir l'écran

En bas du menu, cliquez sur **Administration**, puis sur la tuile **Modèles**.

## La liste

- Chaque bureau démarre avec un modèle **général** dans les quatre langues. Il vaut pour chaque type d'expertise. Ajoutez-y votre charte graphique ; votre logo s'insère comme champ.
- Le rapport d'un type d'expertise doit avoir une autre présentation ? Créez un modèle avec **Nouveau modèle de document** et choisissez le type d'expertise. Ce modèle prime sur le modèle général, par langue : sans document français, un rapport en français prend le modèle général français.
- La colonne **Documents** montre la version actuelle par langue. Une langue manquante saute ainsi aux yeux.
- Les trois **lettres types** (protestation, réserves, invitation à une expertise contradictoire) et les cinq **certificats** (quantité, poids, on-hire/off-hire, inspection des cales, qualité) ont chacun un modèle, indépendant du type d'expertise. L'expert rédige le texte de chaque lettre ; la déclaration d'un certificat figure dans le modèle. Un type d'expertise ne se choisit que pour le rapport : pour une lettre, un certificat, une facture ou une offre, Quaymark le refuse, car ils utilisent toujours leur modèle général.

![La liste Modèles avec la colonne Pour le type d'expertise](images/sjablonen-fr.png "Les modèles")

## Modèle de rapport

Un modèle de rapport : les versions par langue et le document Word lui-même.

- Un onglet par langue avec les versions. **Modifier le document** ouvre le document dans l'éditeur ; **Rétablir** crée une nouvelle version avec le contenu d'une ancienne, rien n'est effacé. **Supprimer** n'apparaît que pour un modèle propre à un type d'expertise : le modèle général prend alors le relais. Un modèle général reste, car sans lui Quaymark ne peut plus créer ce document.
- Dans l'éditeur, vous placez les données fixes (navire, numéro de dossier, donneur d'ordre …) avec le panneau **Champs** à côté du document : cherchez un champ et cliquez pour l'insérer. L'onglet **Publipostage** montre les mêmes champs avec leur code. Un tableau à lignes (présents, constatations, check-list) s'insère avec le bouton **Insérer le tableau …**.
- Du navire, vous pouvez aussi insérer la **classe, l'année de construction, la GT et la DWT**, dans les rapports, lettres et certificats. Le modèle de rapport général d'un nouveau bureau les montre déjà ; dans un modèle que vous aviez déjà, vous les placez vous-même. Le pavillon apparaît comme nom du pays, dans la langue du document.
- **Votre logo** se charge une seule fois dans [Données du bureau](bureaugegevens.md#logo). Dans un modèle, c'est le champ **Logo du bureau**, aussi dans l'en-tête d'une page. Le modèle de rapport d'un nouveau bureau et tout autre modèle que vous n'avez jamais modifié le montrent automatiquement ; dans un modèle de rapport que vous aviez déjà et dans chaque modèle que vous avez adapté, vous insérez le champ vous-même.
- **Une image doit se trouver dans le document même** : insérez-la simplement dans l'éditeur ou dans Word. Quaymark refuse à l'enregistrement, avec la raison, une image qui renvoie seulement à une adresse web ou à un fichier de votre ordinateur (dans Word : *Lier au fichier*).
- Le champ **RapportSoort** donne le type d'une version émise (rapport préliminaire, rapport intermédiaire ou rapport final), dans la langue du rapport ; dans un aperçu, il reste vide. Le modèle général d'un nouveau bureau l'a déjà ; dans un modèle existant, ajoutez-le vous-même. Le champ **RapportVersie** donne le numéro de la version et, pour une révision, la version qu'elle remplace et le motif.
- La **table des matières** : le marqueur `{{inhoudstafel}}` la place dans le rapport. Si vous voulez la mettre en forme vous-même, retirez ce marqueur et choisissez dans l'éditeur **Références**, puis **Table des matières**. À la création d'un rapport, Quaymark met à jour les titres et les numéros de page.
- Ce qui varie selon le type d'expertise se place comme **marqueur** : du texte entre doubles accolades, tapé tel quel, comme `{{velden}}` ou `{{rubriek:conclusie}}`. Le panneau **Marqueurs** (en bas, cliquez pour le déplier) montre ceux que ce modèle peut utiliser. Il n'apparaît que pour le rapport : les lettres, les certificats, la facture et l'offre ne remplissent pas de marqueurs. Un champ spécifique (`{{veld:…}}`) n'est possible que dans un modèle pour un type d'expertise.
- Un champ numérique peut figurer dans une autre unité dans le rapport : `{{veld:hoeveelheid:LT}}` affiche le champ hoeveelheid en long tons. Les unités sont `t`, `kg`, `LT`, `ST`, `m3`, `L` et `bbl`. Entre poids et volume, ce n'est pas possible sans densité : Quaymark refuse un tel marqueur à l'enregistrement.
- `{{tijdlijn}}` place le statement of facts dans le rapport : le résumé et les événements. Sans événements, il ne reste rien.
- `{{schadebegroting}}` place l'estimation des dommages dans le rapport : les postes avec leur montant estimé et accepté, la dépréciation et le montant net, les totaux, la réserve proposée et l'accord s'il existe. Sans postes, il ne reste rien.
- `{{draftsurvey}}` place le draft survey dans le rapport : le résultat et le tableau avec mesure initiale et finale. Sans mesure, il ne reste rien.
- `{{ijkmeting}}` place le jaugeage aux échelles dans le rapport : le résultat et le tableau avec le certificat de jaugeage et les mesures avant et après. Sans jaugeage, il ne reste rien.
- `{{laytime}}` place le laytime dans le rapport : les conditions, le résultat et le tableau par période. Sans conditions, rien ne reste ; si le marqueur ne figure pas encore dans votre modèle de rapport, ajoutez-le.
- `{{fotobijlage}}` place les photos du dossier dans le rapport, quatre par page ; `{{fotobijlage:2}}` en place deux par page, plus grandes.
- `{{vergelijking}}` place la comparaison avec le dossier lié dans le rapport, par exemple un off-hire à côté de son on-hire, par emplacement à bord. Sans dossier lié, il ne reste rien. Voir [Dossiers](dossiers.md).
- `{{codes}}` place les codes scannés dans le rapport : type, code, numéro de la constatation, heure, source et chiffre de contrôle. Sans codes, il ne reste rien.
- `{{bunker}}` place l'expertise de soutes dans le rapport : par produit avant, après, livré et l'écart avec le bon de livraison, et le tableau par citerne. Sans sondage, rien ne reste.
- `{{aanbevelingen}}` place les points de la check-list présentant un défaut dans le rapport, par priorité : point, résultat, constatation et recommandation. Sans défaut, rien ne reste. Le tableau de la check-list a aussi une colonne avec la recommandation.
- `{{handtekeningen}}` place les signatures sur place dans le rapport : pour chaque signature la clause, la déclaration, l'image (ou le refus avec le motif), qui et quand, et l'empreinte de l'instantané. Sans signature, rien ne reste.
- `{{gezamenlijk}}` place les expertises contradictoires dans le rapport : pour chaque expertise enregistrée, la date, le lieu et la version, la position de chaque partie (qui, quand et le commentaire), et les participants. Sans expertise contradictoire enregistrée, il ne reste rien. Un bureau qui avait déjà un modèle ajoute lui-même le marqueur.
- Le modèle **Statement of facts** détermine la présentation de ce document, dans les quatre langues.
- Le modèle **Draft survey report** détermine la présentation de ce document, dans les quatre langues.
- Le modèle **Facture** détermine la présentation des factures et notes de crédit, dans les quatre langues. Le QR de paiement prend la place du champ BetaalQr. Les champs **Schip** et **Haven** montrent sur quoi porte la facture ; dans votre propre modèle d'avant 0.66.0, ajoutez-les vous-même. Voir [Factures](facturen.md).
- Le modèle d'une facture, d'une lettre, d'un certificat, du statement of facts, du draft survey report ou du constat contradictoire que vous n'avez **jamais modifié** suit Quaymark : si un modèle amélioré est fourni, il s'ajoute de lui-même comme nouvelle version, et l'ancienne reste dans la liste. Ce que vous avez enregistré vous-même reste en place. Le rapport et l'offre ne changent jamais d'eux-mêmes.
- **Enregistrer comme nouvelle version** vérifie le document et les marqueurs. Un marqueur inconnu est refusé, avec la raison. **Vérifier** ne regarde que les champs, pas les marqueurs.
- En bas, le panneau **Marqueurs** indique combien de parties la version enregistrée n'utilise pas encore, avec leur marqueur : par exemple une partie que Quaymark a ajoutée plus tard (une nouvelle partie n'arrive d'elle-même que dans le modèle d'un nouveau bureau). Un marqueur sans données ne laisse rien dans le rapport : l'ajouter est sans risque.

## Voir aussi

- [Textes standard](standaardteksten.md)
- [Types d'expertise](soorten-survey.md)
