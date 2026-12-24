---
description: "Les dommages sur l'ensemble des dossiers : par terminal, navire, cargaison, type d'expertise, port, donneur d'ordre, catégorie ou emplacement, avec une tendance par mois."
---

# Analyses

Cet écran montre où les dommages s'accumulent : à quel terminal, sur quel navire ou avec quelle cargaison une constatation revient le plus souvent, et avec quelle gravité.

![Analyses par terminal : les chiffres clés Dossiers et Constatations, le graphique par gravité et la tendance Par mois](images/analyses-fr.png "Analyses")

## Ouvrir l'écran

Cliquez dans le menu sur **Analyses**. Il faut pour cela le droit **Voir les analyses** ; les rôles Utilisateur et Administrateur l'ont par défaut. L'administrateur règle cela sous **Administration**, **Rôles**.

## Choisir ce que vous voyez

- **Regrouper par** : terminal, navire, cargaison, type d'expertise, port, donneur d'ordre, catégorie ou emplacement. Terminal et cargaison sont du texte libre sur le dossier : majuscules et espaces ne font pas de différence, et l'analyse montre l'écriture la plus utilisée.
- **Du** et **Au** : la période suit la date du dossier. C'est la date planifiée, sinon la date de la mission, sinon le jour de création du dossier. Par défaut les douze derniers mois.
- **Site** et **Type d'expertise** limitent les dossiers. Vide signifie tous.

## Ce qui compte

- Chaque constatation compte une fois. Si une constatation a été rectifiée, seule la dernière version compte, avec sa gravité.
- Les dossiers clôturés comptent ; les dossiers dans la corbeille non.
- Un dossier annulé ne compte pas. Un dossier nouveau ou planifié ne compte que s'il a des constatations : sans elles, rien n'a encore été inspecté, et ce n'est pas un dossier sans dommage. Un dossier en cours, en rapport ou clôturé compte toujours, même sans constatations.
- En regroupant par catégorie ou emplacement, un dossier compte dans chaque groupe où il a une constatation. Pour les autres regroupements, chaque dossier figure dans un seul groupe, même un dossier sans constatation.

## Chiffres clés et graphiques

En haut figurent **Dossiers**, **Constatations**, le nombre de constatations graves (et dans combien de dossiers) et le nombre moyen de constatations par dossier.

Le graphique **Constatations par …** montre par groupe le nombre de constatations, empilées par gravité : du gris (aucune) au rouge (grave). Les quinze plus grands groupes figurent séparément, le reste réuni sous **Autres**. Le graphique **Par mois** montre le nombre de dossiers, de constatations et de constatations graves par mois de la période, même pour un mois sans dossier.

## Le tableau

Le tableau montre chaque groupe avec le nombre de dossiers et de constatations par gravité. Double-cliquez sur une ligne : les dossiers de ce groupe apparaissent sous le tableau, avec un lien vers chaque dossier. Exportez le tableau vers Excel avec le bouton au-dessus du tableau.

## Demandez en langage courant

En haut à droite se trouve le bouton **Interrogez vos données** (une icône de barres). Tapez-y une question, comme *dommages par terminal à Anvers cette année*, et Quaymark affiche un tableau. Cet écran affiche une carte avec des exemples.

L'assistant répond à quatre types de questions :

- **Dommages regroupés** : constatations par terminal, navire, cargaison, type d'expertise, port, donneur d'ordre, catégorie ou emplacement, par gravité. Les mêmes chiffres que cet écran.
- **Dossiers** : une liste ou un comptage, par statut, donneur d'ordre, navire, port, expert, type d'expertise, site et période.
- **Délai jusqu'au rapport** : les jours entre la mission et le premier rapport émis, en moyenne, médiane, le plus court et le plus long.
- **Facturation** : facturé par donneur d'ordre ou par mois (hors TVA, notes de crédit déduites), ou les factures ouvertes et échues.

Bon à savoir :

- Le modèle de langage choisit seulement la question et les filtres ; Quaymark calcule lui-même. **Vos données ne vont pas au modèle de langage**, seulement votre question.
- Vous ne recevez que des questions sur ce que vous pouvez voir : la facturation seulement avec le droit **Voir les factures**.
- Si un nom ne trouve rien, le tableau le dit. Si un nom correspond à plusieurs donneurs d'ordre, navires ou experts, le tableau affiche les candidats : précisez alors.
- L'assistant fonctionne avec la **clé IA propre du bureau**. Demandez à ADM Concept comment la configurer.

## Délais

S'il existe des accords-cadres avec un délai, deux tableaux figurent sous l'analyse : **par donneur d'ordre** et **par type d'expertise**. Ils comptent les dossiers dont l'échéance tombe dans la période choisie, pour le site et le type d'expertise choisis.

- **Avec rapport** et **Dans les délais**, avec le pourcentage. Seuls les dossiers avec un rapport comptent dans le pourcentage.
- **Retard moyen** : de combien de jours ouvrables les rapports en retard l'étaient en moyenne.
- **En retard, sans rapport** : ce qui a dépassé le délai sans rapport. Cela ne compte pas encore dans le pourcentage, mais ne disparaît pas.

Le bouton d'export télécharge un tableau sous forme de fichier. → [Délai jusqu'au rapport](dossiers.md#delai-jusquau-rapport)

## Dans le portail des donneurs d'ordre

Le donneur d'ordre voit dans le portail des donneurs d'ordre les mêmes analyses sur ses propres dossiers, sous **Analyses**, sans regroupement par donneur d'ordre.

- Un dossier ne compte que lorsque son rapport est disponible pour le donneur d'ordre. Si **Données du bureau** indique que le rapport n'arrive dans le portail qu'après signature, seule une version signée compte. → [Données du bureau](bureaugegevens.md)
- Le donneur d'ordre voit les constatations telles qu'elles figuraient dans ce rapport. Ce que le bureau ajoute ou rectifie ensuite ne compte qu'avec la version suivante du rapport.
- Sous l'analyse, le donneur d'ordre voit par type d'expertise combien de ses rapports sont arrivés **dans les délais** selon l'accord-cadre, sur les mêmes dossiers.
