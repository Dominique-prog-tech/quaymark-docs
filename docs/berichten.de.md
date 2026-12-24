---
description: "Nachrichten pro Akte zwischen Auftraggeber und Büro: im Auftraggeberportal und auf der Akte, mit Anhängen, Lesebestätigung und der Glocke."
---

# Nachrichten

Ein Auftraggeber stellt seine Frage zu einer Akte im Auftraggeberportal, und das Büro antwortet auf der Akte selbst. So bleibt das ganze Gespräch bei der Akte, mit den Anhängen, und nicht in einem Postfach.

![Nachrichten: das Gespräch mit dem Auftraggeber über diese Akte, mit Gelesen am](images/berichten-de.png "Nachrichten")

## Die Registerkarte Nachrichten

Jede Akte mit einem Auftraggeber hat die Registerkarte **Nachrichten**. Lesen kann, wer Akten ansehen darf; Schreiben erfordert das Recht **Akten bearbeiten** (**Verwaltung**, **Rollen**).

- Schreiben Sie Ihre Nachricht und klicken Sie auf **Senden**. Fügen Sie bei Bedarf Anhänge hinzu: höchstens 5, je höchstens 10 MB (PDF, Foto, Word, Excel, Text oder E-Mail). Sie können mehrmals wählen; mit dem Kreuz entfernen Sie eine Datei. Wird eine Datei nicht angenommen, entfällt nur diese Datei, und die Seite sagt, warum.
- Die Nachrichten des Auftraggebers stehen links, die des Büros rechts. Unter Ihren eigenen Nachrichten steht **Gelesen am** mit dem Datum, oder **Noch nicht gelesen**.
- Eine Nachricht, die Sie noch nicht gelesen hatten, trägt das Etikett **Neu**. Das Öffnen der Registerkarte liest das Gespräch.
- Eine Nachricht wird nie geändert oder gelöscht. Einen Fehler berichtigen Sie mit einer neuen Nachricht.

Hat die Akte keinen Auftraggeber, gibt es niemanden zum Austausch. Wählen Sie zuerst einen Auftraggeber auf der Registerkarte **Allgemein**.

Hat der Auftraggeber keinen Zugang zum Auftraggeberportal oder nach seiner Einladung noch kein Passwort gewählt, sagt die Registerkarte das oben: Niemand sieht Ihre Nachricht, und es wird keine E-Mail versandt. Sind seine Portalbenachrichtigungen aus, sagt die Registerkarte, dass er keine E-Mail erhält. Der Link führt zum Datenblatt des Auftraggebers, wo Sie den Zugang regeln (Registerkarte **Auftraggeberportal**).

## Die Seite Nachrichten

Klicken Sie im Menü auf **Nachrichten** für jedes Gespräch mit einem Auftraggeber, das neueste zuerst, mit der letzten Nachricht und wie viele für Sie noch **Ungelesen** sind. Die Spalte **Status** zeigt **Wartet auf Antwort**, solange die letzte Nachricht vom Auftraggeber kommt, auch wenn sie schon jemand gelesen hat; nach Ihrer Antwort steht dort **Beantwortet**. Ein Klick auf eine Zeile öffnet die Registerkarte Nachrichten der Akte.

![Die Seite Nachrichten mit jedem Gespräch, der letzten Nachricht und der Zahl der ungelesenen](images/berichten-overzicht-de.png "Nachrichten")

## Die Glocke

Die Glocke oben rechts zeigt eine neue Nachricht eines Auftraggebers dem Sachverständigen der Akte und wer auf der Seite des Büros bereits in diesem Gespräch geschrieben hat. Hat die Akte keinen Sachverständigen und hat noch niemand geschrieben, sehen sie alle, die Akten bearbeiten dürfen. Das gilt auch, wenn keiner von ihnen die Glocke lesen kann, zum Beispiel ein Freiberufler oder jemand, dessen Konto deaktiviert ist. Ein Klick auf die Benachrichtigung öffnet das Gespräch.

## Was der Auftraggeber sieht

Im Auftraggeberportal steht das Gespräch unten auf der Seite der Akte, unter **Nachrichten**. Das Büro erscheint dort mit dem Namen des Mitarbeiters und dem Namen des Büros.

- Zu jeder Nachricht des Büros erhält der Auftraggeber eine E-Mail mit einem Link zum Portal. Der Text selbst steht nicht in der E-Mail: er bleibt hinter der Anmeldung mit Zwei-Faktor-Authentifizierung.
- Hat der Auftraggeber Ihre vorige Nachricht noch nicht gelesen und ging dazu in den letzten 24 Stunden schon eine E-Mail raus, erhält er für eine neue Nachricht keine zweite. Danach wieder.
- Die E-Mail folgt der Benachrichtigungseinstellung des Auftraggebers. → [Geschäftspartner](relaties.md#auftraggeberportal)

## Im Beweispaket

Das Gespräch gehört zum Beweispaket der Akte, im Ordner `nachrichten/`: `gespraech.json` und `gespraech.csv` (die Namen stehen in der Sprache der Akte) mit Absender, Zeit, Text und wann die andere Seite es gelesen hat, und die Anhänge. Jeder Anhang wird gegen seinen Fingerabdruck (SHA-256) nachgerechnet; stimmt einer nicht, erstellt Quaymark kein Paket. → [Akten](dossiers.md)
