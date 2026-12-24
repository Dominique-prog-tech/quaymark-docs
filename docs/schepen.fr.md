---
description: "Les navires sur lesquels le bureau réalise des expertises, navigation maritime et intérieure."
---

# Navires

Les navires sur lesquels le bureau réalise des expertises, navigation maritime et intérieure.

## Ouvrir l'écran

Dans le menu de gauche, cliquez sur **Navires**.

## La liste

- **Numéro** est le numéro OMI d'un navire de mer ou le numéro ENI d'un bateau de navigation intérieure.
- Le **champ de recherche** cherche sur le nom, le numéro, le type de navigation, le type de navire, le pavillon et l'année de construction (colonne **Construit en**).
- Double-cliquez sur une ligne pour ouvrir la **fiche** ; la flèche en début de ligne l'ouvre dans un nouvel onglet. **Nouveau navire** en crée un.
- La barre **Journal** à droite de la liste s'ouvre sur le journal de la ligne sur laquelle vous êtes : **Notes**, **Tâches**, **Pièces jointes** et **Historique**, comme sur la fiche. Cliquez une fois sur une autre ligne et le journal suit : inutile d'ouvrir le navire pour voir ce qui y a été noté. La flèche en haut le referme.

![La liste Navires avec le bouton Nouveau navire](images/schepen-lijst-fr.png "La liste Navires")

## Navire

Les données d'un navire.

![Le navire KAAIMEEUW et ses Caractéristiques](images/schip-fr.png "Un navire")

- **Navire** : type (maritime ou intérieure), nom, numéro OMI, numéro ENI et pavillon. Un navire de mer a un **numéro OMI** (7 chiffres, le dernier est un chiffre de contrôle), un bateau de navigation intérieure un **numéro ENI** (8 chiffres). Chaque numéro n'apparaît qu'une fois, corbeille comprise.
- **Caractéristiques** : type de navire, société de classification, année de construction, jauge brute, port en lourd, nombre de cales et nombre de citernes. Le nombre de cales ou de citernes détermine combien de lignes vides un tableau par cale ou par citerne reçoit dans un dossier, sauf si le navire tient à jour ses cales et citernes (voir plus bas).
- Un navire que vous n'utilisez plus passe en **non actif** : il disparaît de la liste de choix des nouveaux dossiers et d'une demande (sauf si le numéro de la demande correspond). La colonne **Actif** de la liste l'indique.
- Si vous ouvrez un navire qui se trouve dans la corbeille (par exemple depuis un ancien dossier), la fiche l'indique en haut et il ne peut plus qu'être consulté.

Un navire enregistré a l'onglet **Documents** (plans, certificats, tables, en répertoires) et le journal. Ces documents apparaissent aussi dans chaque dossier du navire, sous **Du navire**. **Supprimer** déplace le navire vers la corbeille. L'administrateur le remet en place sous **Administration**, **Corbeille**, avec **Restaurer**. Un nouveau navire reçoit aussitôt les [répertoires standard](standaardmappen.md) du bureau, même s'il est créé depuis un dossier, une demande ou une offre.

L'onglet **Historique des expertises** affiche tous les dossiers du navire, les plus récents d'abord : date, type d'expertise, donneur d'ordre, port et statut. Un on-hire et son off-hire se citent mutuellement sous **Dossier lié** (voir le bloc Conditions et présents d'un [dossier](dossiers.md#dossier)). Un clic sur une ligne ouvre le dossier.

## Cales et citernes

L'onglet **Cales et citernes** conserve par navire les cales et citernes, pour qu'une visite suivante les réutilise :

![Cales et citernes du KAAIMEEUW avec Préremplir depuis les nombres, Capacité et Table de jaugeage](images/schip-ruimen-fr.png "Cales et citernes")

- un **Nom** (Cale 1, Citerne 3P) et un **Type** : cale, citerne à cargaison, ballast, soute à combustible ou autre ;
- la **Capacité** avec son unité (m³, L, bbl, t, kg, LT ou ST) ;
- la **Table de jaugeage** : une pièce jointe du navire (onglet Documents), par exemple la table d'une citerne. Un clic sur le nom l'ouvre : un PDF dans une fenêtre, un autre fichier en téléchargement. Si le document est dans la corbeille, la liste affiche **Document plus disponible** : restaurez-le ou choisissez une autre table de jaugeage. Si la table ne figure pas encore parmi les documents, vous la chargez directement dans la fenêtre ;
- une **Remarque**.

**Préremplir depuis les nombres** crée Cale 1 jusqu'au nombre de cales, et Citerne 1 jusqu'au nombre de citernes, tels qu'indiqués dans l'onglet Général. Un nom qui existe déjà est ignoré. Sous **⋯** sur une ligne se trouvent **Modifier**, **Monter** et **Descendre** (une place plus haut ou plus bas dans la liste) et **Supprimer** ; un double-clic sur une ligne l'ouvre aussi.

Un certificat d'inspection des cales sur un dossier de ce navire reçoit directement une ligne par cale. Il en va de même pour un tableau par cale ou par citerne (voir [Types d'expertise](soorten-survey.md)) : une ligne par cale ou citerne de cette liste, dans cet ordre, avec le nom dans la première colonne si elle est de type texte. Si vous choisissez un autre navire sur le dossier avant d'avoir rien rempli, les lignes suivent le nouveau navire ; ce que vous avez déjà rempli reste.

## Certificat de jaugeage

Un bateau de navigation intérieure a l'onglet **Certificat de jaugeage** : le **numéro**, **Valable jusqu'au** et le **barème de jaugeage**, avec pour chaque enfoncement (cm) le déplacement (tonnes). Le jaugeage d'un dossier calcule avec (voir [Dossiers](dossiers.md#jaugeage-aux-echelles)).

![Certificat de jaugeage du JOHANNA-W avec Numéro du certificat, Valable jusqu'au et le Barème de jaugeage](images/schip-ijkbrief-fr.png "Certificat de jaugeage")

Collez le barème en deux colonnes depuis un tableur, une ligne par enfoncement ; une ligne d'en-tête est permise. Quaymark le lit aussitôt et montre le nombre de lignes et l'étendue, ou la ligne illisible. À côté figure le barème tel que Quaymark le lit. L'enfoncement et le déplacement doivent être croissants, sinon **Enregistrer** n'est pas possible. Un certificat expiré donne ici un avertissement. En haut figure quand et par qui le certificat a été enregistré ; une modification pas encore enregistrée affiche **Non enregistré**. Un jaugeage déjà enregistré continue de calculer avec le certificat de l'époque : si vous modifiez le certificat, aucun jaugeage enregistré ne change (voir [Dossiers](dossiers.md#jaugeage-aux-echelles)). Un nombre avec un seul point ou une seule virgule suivi d'exactement trois chiffres (1.052) peut être un séparateur de milliers ou trois décimales : Quaymark refuse alors la ligne, sauf si le barème montre ailleurs quel signe est le séparateur décimal. Écrivez un tel nombre sans séparateur de milliers (1052).

## Voir aussi

- [Dossiers](dossiers.md)
