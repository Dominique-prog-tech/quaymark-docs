---
description: "Wie lange das Büro eine abgeschlossene Akte aufbewahrt, eine Akte nach ihrer Frist endgültig löschen, und abgelehnte Anfragen entfernen."
---

# Aufbewahrungsfristen

Wie lange das Büro eine abgeschlossene Akte aufbewahrt, und was nach Ablauf dieser Frist geschieht. Nur der Administrator des Büros sieht diesen Bildschirm.

## Bildschirm öffnen

Klicken Sie unten im Menü auf **Verwaltung** und dann auf die Kachel **Aufbewahrungsfristen**.

![Aufbewahrungsfristen mit der Frist pro Land, Frist abgelaufen, Abgelehnte Anfragen und dem Löschregister](images/bewaartermijnen-de.png "Aufbewahrungsfristen")

## Frist pro Land

Die Frist läuft ab dem Tag, an dem die Akte **abgeschlossen** wurde. Das Land der Niederlassung der Akte bestimmt, wie lange. Standard sind 7 Jahre für Belgien und die Niederlande und 10 Jahre für Frankreich und Deutschland; ein anderes Land erhält 10 Jahre. Geben Sie eine **Eigene Frist (Jahre)** ein und wählen Sie **Speichern**, um sie anzupassen; ein leeres Feld stellt den Standard wieder her.

Eine Besichtigungsart kann eine eigene Frist haben, die dann Vorrang hat (siehe [Besichtigungsarten](soorten-survey.md)). Wird eine Akte wieder geöffnet, entfällt ihr Abschlussdatum; beim erneuten Abschließen beginnt die Frist von vorn.

## Frist abgelaufen

Die Liste zeigt die abgeschlossenen Akten, deren Frist vorbei ist, die ältesten zuerst. Eine **rechtlich gesperrte** Akte erscheint nie dort, auch keine Akte, deren **verknüpfte Akte** gesperrt ist, zum Beispiel der On-hire bei einem Off-hire (siehe [Akten](dossiers.md)).

Nichts verschwindet von selbst. Haken Sie die Akten an, die gelöscht werden dürfen, und wählen Sie **Endgültig löschen**. Quaymark bittet um Bestätigung und prüft in diesem Moment erneut, ob die Frist wirklich abgelaufen ist.

Endgültig löschen entfernt die Akte mit allem, was dazugehört: Feststellungen, Beweise und Fotos, Berichte, Schreiben und Bescheinigungen, das Journal mit Notizen, Aufgaben, E-Mails und Anhängen, die Zeitleiste, Ansprüche und die Schadenschätzung. Auch ihr Verlauf wird gelöscht, auch der Verlauf dessen, was schon früher aus der Akte gelöscht wurde. Das lässt sich nicht rückgängig machen.

Was bleibt:

- **Rechnungen** und Rechnungskorrekturen, mit den Leistungen und Kosten: Sie folgen ihrer eigenen gesetzlichen Aufbewahrungspflicht;
- ein Anhang, der **Beleg einer Kostenposition** ist.

## Abgelehnte Anfragen

Eine Anfrage, die Sie abgelehnt haben (aus dem Auftraggeberportal oder von der Website) und aus der keine Akte wurde, erscheint in dieser Liste 12 Monate nach der Ablehnung. Eine Anfrage, über die Sie noch nicht entschieden oder die Sie angenommen haben, steht nie darin.

Auch hier verschwindet nichts von selbst: Haken Sie die Anfragen an und wählen Sie **Endgültig löschen**. Quaymark bittet um Bestätigung und prüft erneut, ob die Frist abgelaufen ist. Die Anfrage verschwindet mit den Daten des Anfragenden, ihren Anhängen, den E-Mails an den Anfragenden, der Annahme Ihrer Bedingungen und ihrem Verlauf. Auch im Aktionsprotokoll bleibt die E-Mail-Adresse des Anfragenden nicht stehen. Dies kann nicht rückgängig gemacht werden.

## Löschregister

Für jede gelöschte Akte hält das Register fest: die Nummer, die Besichtigungsart, das Abschlussdatum, die Frist, wann und von wem sie gelöscht wurde, und den **Fingerabdruck (SHA-256)** jedes herausgegebenen Berichts. So lässt sich später nachweisen, welcher Bericht existierte, auch wenn die Akte nicht mehr besteht. Das Register selbst wird nie gelöscht.

## Siehe auch

- [Akten](dossiers.md)
- [Besichtigungsarten](soorten-survey.md)
