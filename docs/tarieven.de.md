---
description: "Die Tarife des Büros: Pauschale oder Stundensatz pro Besichtigungsart, Stundensatz pro Sachverständigen, und Zuschläge für Wochenende, Feiertag und Nacht."
---

# Tarife

Die Tarife, mit denen Quaymark eine Rechnung vorschlägt. Beträge ohne USt., in Euro. Für eine Akte in einer anderen Währung rechnet der Vorschlag sie um (siehe [Rechnungen](facturen.md#fremdwahrungen)).

## Bildschirm öffnen

Klicken Sie unten im Menü auf **Verwaltung** und dann auf die Kachel **Tarife**. Nur der Administrator des Büros sieht diesen Bildschirm.

![Tarife mit Tarifliste, Pro Besichtigungsart, Pro Sachverständigen und Zuschläge](images/tarieven-de.png "Die Tarife")

## Tariflisten

Oben steht die **Tarifliste**, die Sie sehen. Die erste Liste gilt **Von Anfang an**; die Liste, die heute gilt, trägt **(gilt jetzt)**, und unter der Auswahl steht, von wann bis wann sie gilt.

Ändern sich Ihre Tarife an einem bestimmten Tag, legen Sie eine neue Liste an:

1. Klicken Sie auf **Neue Tarife ab …** und wählen Sie den Tag, an dem sie gelten. Quaymark schlägt den ersten Tag des nächsten Monats vor.
2. Klicken Sie auf **Anlegen**. Die neue Liste beginnt als Kopie der an diesem Tag geltenden Tarife.
3. Passen Sie die Beträge an und klicken Sie auf **Speichern**.

Eine Akte rechnet mit der Liste ihres **Auftragsdatums**, ohne Datum mit der Liste des Tages, an dem sie angelegt wurde. Eine Akte, die im Dezember einging, behält so die Tarife vom Dezember, auch wenn sie erst im Januar fakturiert wird. Ein Angebot rechnet mit der Liste seines Datums. Die Rahmenvereinbarung des Auftraggebers wird am selben Tag gewählt.

Eine Liste bleibt änderbar. Eine Liste, die noch nicht gilt, können Sie mit **Löschen** entfernen: Akten rechnen dann mit der Liste davor. Die erste Liste und eine Liste, die schon gilt, bleiben. Wählen Sie einen Tag, der schon vorbei ist, warnt das Fenster: Eine Akte mit einem Auftragsdatum ab diesem Tag erhält die neuen Tarife beim nächsten Rechnungsvorschlag. Eine ausgestellte Rechnung ändert sich nie.

## Pro Besichtigungsart

Jede Besichtigungsart erhält eine **Pauschale** (einen festen Betrag pro Akte) oder einen **Stundensatz**, nicht beides: Füllen Sie das eine aus, ist das andere in dieser Zeile deaktiviert. Lassen Sie beide leer für eine Art, die Sie nicht nach einem festen Tarif fakturieren.

## Pro Sachverständigen

Ein Sachverständiger kann einen eigenen **Stundensatz** haben. Er gilt vor dem Stundensatz der Besichtigungsart. Leer bedeutet: der Stundensatz der Art. Ein Sachverständiger, der nicht mehr aktiv ist, steht nur noch dort, wenn für ihn ein Satz eingetragen ist.

## Zuschläge

Ein Zuschlag in Prozent für das **Wochenende**, einen **Feiertag** und die **Nacht**. Die Nacht läuft von **Nacht ab** bis **Nacht bis** (standardmäßig von 20:00 bis 06:00). Wochenende und Feiertag gelten für die ganze Leistung (der Tag, an dem sie beginnt), der Nachtzuschlag nur für die Stunden in der Nacht: Eine Leistung von 18:00 bis 21:00 erhält eine Stunde Nachtzuschlag. Gelten zwei, zählt der höchste; sie werden nicht addiert.

## Rahmenvereinbarungen

Ein Auftraggeber mit eigenen Vereinbarungen erhält seine Tarife auf dem Datenblatt des Geschäftspartners, Registerkarte Rahmenvereinbarungen. Sie gehen dieser Tabelle vor, auch dem Tarif eines Sachverständigen. → [Rahmenvereinbarungen](relaties.md#rahmenvereinbarungen)

## Siehe auch

- [Akten](dossiers.md)
