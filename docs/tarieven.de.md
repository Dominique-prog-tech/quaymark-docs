---
description: "Die Tarife des Büros: Pauschale oder Stundensatz pro Besichtigungsart, Stundensatz pro Sachverständigen, und Zuschläge für Wochenende, Feiertag und Nacht."
---

# Tarife

Die Tarife, mit denen Quaymark eine Rechnung vorschlägt. Beträge ohne MwSt., in Euro. Für eine Akte in einer anderen Währung rechnet der Vorschlag sie um (siehe [Rechnungen](facturen.md#fremdwahrungen)).

## Bildschirm öffnen

Klicken Sie unten im Menü auf **Verwaltung** und dann auf die Kachel **Tarife**. Nur der Administrator des Büros sieht diesen Bildschirm.

![Tarife mit Pro Besichtigungsart, Pro Sachverständigen und Zuschläge](images/tarieven-de.png "Die Tarife")

## Pro Besichtigungsart

Jede Besichtigungsart erhält eine **Pauschale** (einen festen Betrag pro Akte) oder einen **Stundensatz**, nicht beides: Füllen Sie das eine aus, ist das andere in dieser Zeile deaktiviert. Lassen Sie beide leer für eine Art, die Sie nicht nach einem festen Tarif abrechnen.

## Pro Sachverständigen

Ein Sachverständiger kann einen eigenen **Stundensatz** haben. Er gilt vor dem Stundensatz der Besichtigungsart. Leer bedeutet: der Stundensatz der Art.

## Zuschläge

Ein Zuschlag in Prozent für das **Wochenende**, einen **Feiertag** und die **Nacht**. Die Nacht läuft von **Nacht ab** bis **Nacht bis** (standardmäßig von 20:00 bis 06:00). Wochenende und Feiertag gelten für die ganze Leistung (der Tag, an dem sie beginnt), der Nachtzuschlag nur für die Stunden in der Nacht: Eine Leistung von 18:00 bis 21:00 erhält eine Stunde Nachtzuschlag. Gelten zwei, zählt der höchste; sie werden nicht addiert.

## Rahmenvereinbarungen

Ein Auftraggeber mit eigenen Vereinbarungen erhält seine Tarife im Datensatz der Beziehung, Registerkarte Rahmenvereinbarungen. Sie gehen dieser Tabelle vor, auch dem Tarif eines Sachverständigen. → [Rahmenvereinbarungen](relaties.md#rahmenvereinbarungen)

## Siehe auch

- [Akten](dossiers.md)
