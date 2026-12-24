---
description: "Les types d'expertise proposés par le bureau. Un nouveau bureau démarre avec un catalogue que vous adaptez ou complétez."
---

# Types d'expertise

Les types d'expertise proposés par le bureau. Un nouveau bureau démarre avec un catalogue que vous adaptez ou complétez.

## Ouvrir l'écran

En bas du menu, cliquez sur **Administration**, puis sur la tuile **Types d'expertise**.

## La liste

- Pour chaque type, vous voyez le code, le nom, le nombre de **champs** et de **points de contrôle**, la **navigation**, la langue par défaut du rapport et si le type est actif.
- Double-cliquez sur une ligne pour ouvrir le type. **Nouveau type d'expertise** en crée un.
- Un type ne peut pas être supprimé, car d'anciens dossiers y renvoient. Passez un type que vous ne proposez plus en **non actif**.
- **Ajouter les types d'expertise fluviale** n'apparaît que s'il en manque un, avec leur nombre entre parenthèses. Le bouton ajoute les types pour la navigation intérieure qui n'existent pas encore : jaugeage aux échelles, expertise de valeur, dommages, début et fin d'affrètement. Ce qui existe déjà reste inchangé. Un nouveau bureau les a d'emblée. Pour avoir le jaugeage dans le rapport, ajoutez `{{ijkmeting}}` à votre modèle de rapport (voir [Modèles](sjablonen.md)).

![La liste Types d'expertise avec le bouton Nouveau type d'expertise](images/soorten-survey-fr.png "Les types d'expertise")

## Type d'expertise

Un type d'expertise : ce qui est saisi dans le dossier et ce que l'expert vérifie sur place.

- **Général** : code, ordre dans les listes, actif, et le nom par langue. Une langue suffit : une case vide affiche en gris le texte qui sera utilisé, à savoir la première langue remplie. Le code est fixé dès que des dossiers utilisent ce type, et tant qu'un modèle de rapport distinct existe pour ce type (choisissez d'abord **Supprimer** sur ce modèle).
- **Langue par défaut du rapport** : la langue du rapport d'un nouveau dossier de ce type. Avec **Langue du donneur d'ordre**, le dossier suit la langue de son donneur d'ordre, jusqu'à ce que vous choisissiez une langue dans le dossier même. Les types pour la navigation intérieure sont réglés ainsi dès le départ.
- **Double contrôle** : coché, un rapport de ce type n'est émis qu'après l'approbation d'un second expert. Voir [Dossiers](dossiers.md#double-controle).
- **Habilitations requises** : les habilitations que l'expert doit avoir de valides (par exemple IIMS ou ADR). Le planning et le dossier avertissent sinon. Voir [Habilitations](bevoegdheden.md).
- **Délai de conservation (ans)** : combien de temps un dossier clôturé de ce type est conservé. Vide = le délai du pays du site. Voir [Délais de conservation](bewaartermijnen.md).
- **Draft survey** : coché, les dossiers de ce type reçoivent l'onglet Draft survey avec mesure initiale et finale. Voir [Dossiers](dossiers.md#draft-survey).
- **Expertise de soutes** : coché, les dossiers de ce type reçoivent l'onglet Soutes avec les sondages avant et après, le bon de livraison et le calcul en tonnes. Voir [Dossiers](dossiers.md#expertise-de-soutes).
- **Jaugeage aux échelles** : coché, les dossiers de ce type reçoivent l'onglet Jaugeage avec les échelles avant et après et le certificat de jaugeage du bateau. Voir [Dossiers](dossiers.md#jaugeage-aux-echelles).
- **Navigation** : maritime, fluviale ou les deux. Dans un dossier, les types qui correspondent au bateau figurent en tête, et le dossier avertit pour un type destiné à l'autre navigation. Il ne refuse pas.
- **Échelle de la check-list** : **conforme / non conforme / s.o.** pour un contrôle, ou un **état** (bon / correct / médiocre / mauvais / s.o.) pour une expertise d'état. Les réponses existantes restent telles qu'elles ont été données.
- **Champs** : les données qu'un dossier de ce type reçoit en plus des champs fixes. Un champ a une **clé** (minuscules, chiffres et _, fixe après l'enregistrement, car les dossiers y conservent leurs valeurs), un type (texte, nombre, date, oui/non, choix ou tableau), un libellé par langue, une unité et un caractère obligatoire ou non. Pour un **choix**, indiquez un choix par ligne, avec les langues à la suite : `aanvaring; abordage; collision; Kollision`. L'écran, le rapport et l'application de terrain affichent le choix dans leur langue. Le premier mot est conservé dans le dossier : ne le modifiez pas si des dossiers l'utilisent déjà. Un **tableau** a des colonnes et éventuellement des lignes fixes, par exemple une ligne par cale. Si la clé contient *ruim*, *hold*, *cale* ou *laderaum*, le tableau reçoit dans un dossier une ligne par cale du navire ; avec *tank* ou *soute*, une ligne par citerne (voir [Navires](schepen.md)). Un champ pour lequel un dossier a déjà une valeur ne peut pas être supprimé ; rendez-le facultatif si vous n'en avez plus besoin.
- **Check-list** : les points auxquels l'expert répond sur place, chacun avec une clé, un libellé, et l'obligation ou non d'une réponse ou d'une photo. Le lien **Constats standard** ouvre pour chaque point enregistré les défauts courants, chacun avec une constatation, une recommandation et une priorité. Une langue suffit. S'il manque une langue, la colonne **Langues** indique laquelle : un dossier dans cette langue reçoit le texte de la première langue remplie, y compris dans le rapport. L'expert en insère un d'un geste dans sa réponse ; une réponse donnée ne change pas si vous les modifiez ensuite. Les nouveaux points reçoivent ce lien après **Enregistrer**.
- **Rubriques** : les blocs de texte du rapport (introduction, observations, conclusion …). L'expert les rédige dans l'onglet Rapport du dossier ; un modèle de rapport les affiche avec le marqueur de la colonne voisine. Un nouveau type d'expertise démarre avec les cinq rubriques standard. Une rubrique sous laquelle un dossier en cours de ce type a du texte ne peut pas être supprimée : gardez-la jusqu'à la clôture de ces dossiers, ou videz d'abord le texte.
- **Instructions de travail** (onglet distinct) : ce que l'expert fait pour ce type de mission, une étape par ligne. Une langue suffit. Chaque dossier de ce type les affiche en haut, dans la langue de l'utilisateur, avec les mêmes marqueurs que les [textes standard](standaardteksten.md) complétés.
- **Onglets** (onglet distinct) : les onglets qu'affiche un dossier de ce type. Constatations, check-list, dommages, contradictoire, signatures, documents de bord, codes, chronologie et laytime peuvent être désactivés ; le laytime se calcule à partir de la chronologie et disparaît avec elle. Ce qui y figurait reste enregistré (aussi dans le rapport et le dossier de preuves) et revient dès que vous le réactivez.
- Sous **⋯** à côté d'un champ, d'un point, d'une rubrique ou d'un constat standard : **Modifier**, **Monter**, **Descendre** et **Supprimer** ; un double-clic l'ouvre aussi. L'ordre de la liste est celui du dossier, de l'application de terrain et du rapport. Les modifications des champs, de la check-list et des rubriques ne comptent qu'après **Enregistrer** ; **Annuler** les défait.

![La page Constats standard avec les colonnes Constatation, Recommandation et Priorité](images/standaardbevindingen-fr.png "Constats standard")

L'onglet **Historique** montre qui a modifié quoi.

## Voir aussi

- [Modèles](sjablonen.md)
- [Listes de choix](categorieen-en-plaatsen.md)
