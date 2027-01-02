---
description: "Rechnungen und Rechnungskorrekturen: eine Rechnung aus einer Akte vorschlagen, den Entwurf anpassen, mit Nummer und Zahlungs-QR-Code ausstellen und mit einer Rechnungskorrektur berichtigen."
---

# Rechnungen

Alle Rechnungen und Rechnungskorrekturen des Büros. Eine Rechnung erstellen Sie meist aus der Akte, aus der Zeit und den Kosten, die darauf erfasst sind.

## Bildschirm öffnen

Klicken Sie im Menü links auf **Rechnungen**. Die Liste zeigt die neuesten oben. Der Status steht als farbiges Etikett:

- **Entwurf**: noch keine Nummer, frei änderbar;
- **Offen**: ausgestellt und noch nicht vollständig bezahlt;
- **Überfällig**: das Fälligkeitsdatum ist vorbei und es ist noch etwas offen;
- **Bezahlt**: vollständig bezahlt (siehe [Zahlungen](betalingen.md));
- **Storniert**: mit einer Rechnungskorrektur berichtigt.

Eine Rechnungskorrektur selbst steht auf **Ausgestellt**, mit einem Minuszeichen vor dem Betrag: So kommt ein Export auf den tatsächlich berechneten Betrag. Die Spalte **Offen** zeigt, was von einer Rechnung noch zu zahlen ist. Wählen Sie bei **Status** die Option **Unbezahlt**, um nur die offenen und überfälligen Rechnungen zu sehen. Wählen Sie bei **Jahr** ein Jahr, um nur die Rechnungen dieses Jahres zu sehen: Über der Liste steht dann der Umsatz dieses Jahres, netto. Es ist derselbe Betrag wie auf der Karte mit dem Umsatz in der Übersicht, und ein Klick auf diese Karte öffnet die Liste mit diesem Jahr. Derselbe Status steht auf der Rechnung selbst und auf der Registerkarte **Zeit und Kosten** der Akte.

Rechnungen ansehen erfordert das Recht **Rechnungen ansehen**; die Rolle **Büro** gibt es. Erstellen, Ausstellen und Senden erfordert das Recht **Rechnungen und Rechnungskorrekturen erstellen und ausstellen**. Diese Rechte regelt der Administrator unter **Verwaltung**, **Rollen**.

![Rechnungen mit Neue Rechnung und einem Entwurf für HQ-2026-0007](images/facturen-de.png "Die Rechnungen")

## Eine Rechnung aus einer Akte vorschlagen

1. Öffnen Sie die Akte und wählen Sie die Registerkarte **Zeit und Kosten**.
2. Klicken Sie auf **Rechnung vorschlagen**.

Quaymark erstellt einen Entwurf für den Auftraggeber der Akte:

- hat die Besichtigungsart eine **Pauschale**, eine Zeile mit diesem Betrag;
- sonst pro Sachverständigen eine Zeile mit seinen Stunden mal seinem Stundensatz, und eine eigene Zeile für den Zuschlag (Wochenende, Feiertag oder Nacht), wo er gilt, der Nachtzuschlag nur für die Stunden in der Nacht;
- danach die Kosten, die auf **Weiterberechnen** stehen.

Die erste Zeile nennt das Schiff und den Hafen. Sie stehen auch oben auf der Rechnung, unter **Unsere Akte**, damit Ihr Kunde sofort sieht, worum es geht.

Was bereits auf einer anderen Rechnung steht, zählt nicht mit. Die Tarife kommen aus [Tarife](tarieven.md). Fehlt ein Stundensatz, steht die Zeile auf 0,00 und Quaymark weist darauf hin.

Sagt Quaymark **Es gibt nichts zu fakturieren**, dann hat die Besichtigungsart keine Pauschale, die Akte keine offenen Leistungen und keine Kosten auf **Weiterberechnen**. Tragen Sie die Pauschale bei [Tarife](tarieven.md) ein, erfassen Sie die Leistungen oder setzen Sie Kosten auf **Weiterberechnen**, und schlagen Sie die Rechnung erneut vor.

## Den Entwurf anpassen

Ein Entwurf hat noch keine Nummer und lässt sich frei ändern: Kunde, Niederlassung, Datum, Leistungsdatum, Sprache, Referenz und Zeilen. **Zeile hinzufügen** fügt eine Zeile hinzu. Die **Währung** wählen Sie aus derselben Liste wie in der Akte. Einen Entwurf, den Sie nicht brauchen, verwerfen Sie mit **Löschen**, rechts in Rot.

Klicken Sie nach einer Änderung zuerst auf **Speichern**: Danach erscheinen **Vorschau (PDF)**, **Ausstellen** und **Löschen** wieder. Eine Zeile, an der Sie noch arbeiten, wird mitgespeichert.

Entfernen Sie eine Zeile, die aus der Akte kam, fragt Quaymark beim Speichern, was damit geschehen soll, im Fenster **Nicht mehr auf dieser Rechnung**:

- **Später abrechnen**: Die Arbeit erscheint wieder unter [Zu fakturieren](#zu-fakturieren) und im nächsten Vorschlag dieser Akte;
- **Nicht weiterberechnen**: Die Arbeit erscheint nicht mehr unter Zu fakturieren. Kosten werden auf Nicht weiterberechnen gesetzt; Leistungen bleiben dieser Rechnung zugeordnet.

Das **Leistungsdatum** ist der Tag, an dem die Arbeit erbracht wurde. Eine Rechnung aus **Rechnung vorschlagen** erhält den letzten Tag der Leistungen darauf; ohne Leistungen bleibt das Feld leer. Das Datum steht auf der Rechnung und wird über Peppol mitgesendet. Ist das Feld leer, warnt Quaymark Sie im Entwurf sowie vor dem Ausstellen und vor dem Senden. Tragen Sie das Datum ein, bevor Sie die Rechnung ausstellen; danach geht es nicht mehr. Bei einer Anzahlung lassen Sie das Feld leer.

![Ein Entwurf mit Kunde, Niederlassung, Zeilen und Zeile hinzufügen](images/factuur-de.png "Ein Rechnungsentwurf")

Die **USt.** wird nach dem Kunden vorgeschlagen:

- dasselbe Land wie das Büro: der Normalsatz;
- ein anderes EU-Land, mit USt-IdNr.: **Reverse Charge** (der Kunde zahlt die USt.);
- ein anderes EU-Land, ohne USt-IdNr.: der Normalsatz;
- ein Land außerhalb der EU: **nicht steuerbar**.

Passen Sie sie bei Bedarf pro Zeile an. Der gesetzliche Hinweis zu Reverse Charge oder zur Nichtsteuerbarkeit steht auf der Rechnung.

**Vorschau (PDF)** zeigt die Rechnung so, wie sie verschickt wird, mit VORSCHAU darauf. Es wird nichts gespeichert.

## Ausstellen

Dafür sind die [Firmendaten](bureaugegevens.md) nötig (Name, Adresse, USt-IdNr. und IBAN) und das Land des Kunden in seinem [Datenblatt](relaties.md). Bei Reverse Charge gehört auch seine USt-IdNr. in dieses Datenblatt.

Klicken Sie auf **Ausstellen** und bestätigen Sie. Die Rechnung erhält dann:

- ihre **Nummer**, pro Niederlassung und Jahr (F-HQ-2026-0001);
- ihr **Fälligkeitsdatum** nach dem Zahlungsziel des Auftraggebers (in seinem Datenblatt), sonst dem des Büros;
- einen **strukturierten Verwendungszweck** und einen **Zahlungs-QR-Code**, den eine Banking-App scannen kann.

Die PDF wird mit ihrem Fingerabdruck (SHA-256) festgelegt. Danach kann die Rechnung nicht mehr geändert oder gelöscht werden. Eine Rechnung darf nicht in der Zukunft liegen und nicht vor der zuletzt ausgestellten Rechnung derselben Niederlassung. Hat ein Kollege den Entwurf inzwischen geändert, stellt Quaymark nichts aus und zeigt den neuen Stand: Prüfen Sie ihn und klicken Sie erneut.

## Per E-Mail senden

Eine ausgestellte Rechnung oder Rechnungskorrektur senden Sie mit **Per E-Mail senden** im Block **Per E-Mail**. Bei **An** steht schon eine Adresse; Sie können sie ändern. Quaymark nimmt die Adresse, an die diese Rechnung zuletzt ging, sonst **E-Mail für Rechnungen** im Datenblatt des Kunden, sonst seine gewöhnliche Adresse. Kam die letzte E-Mail an eine Adresse zurück, schlägt Quaymark eine andere bekannte Adresse vor.

Das PDF wird angehängt, mit einem kurzen Text in der Sprache der Rechnung: Nummer und Datum, bei einer Rechnung auch, was **noch zu zahlen** ist, die Fälligkeit und der Verwendungszweck. Ist sie bezahlt oder storniert, sagt die E-Mail, dass nichts mehr zu zahlen ist. Das Fenster zeigt diesen Satz vor dem Senden.

Jede E-Mail bleibt im Block stehen, mit der Adresse und dem Stand beim Empfänger: zum Beispiel **Versendet**, **Zugestellt** oder **Abgewiesen**. Wurde sie abgewiesen, kam die E-Mail nicht an: Prüfen Sie die Adresse und senden Sie sie erneut.

Ist es **nicht sicher**, ob eine E-Mail gesendet wurde, weil ADM One nicht geantwortet hat oder Quaymark während des Sendens neu gestartet wurde, warnt der Block. Senden Sie sie erneut an dieselbe Adresse: War sie schon gesendet, erhält der Kunde keine zweite. An eine andere Adresse ist es eine neue E-Mail. Müssen Sie es nicht wissen, zum Beispiel weil die Adresse falsch war, klicken Sie auf **Warnung schließen**. Die E-Mail bleibt in der Liste als **Versand unsicher** stehen.

Eine Testversion mailt nicht nach außen; das Fenster sagt es dann.

## Über Peppol senden

Eine ausgestellte Rechnung oder Rechnungskorrektur können Sie mit **Über Peppol senden** elektronisch an die Buchhaltung des Kunden schicken. Quaymark prüft zuerst, ob der Kunde im Peppol-Netzwerk ist. Dafür ist seine USt-IdNr. nötig: Tragen Sie sie in seinem [Datenblatt](relaties.md) ein.

Jeder Versuch steht im Block **Peppol** der Rechnung:

- **Angenommen**: Die Rechnung ist verschickt. **Status abfragen** zeigt, ob sie zugestellt wurde.
- **Abgelehnt**: Der Grund steht dabei. Beheben Sie ihn und senden Sie erneut.
- **Unbekannt**: Es kam keine klare Antwort. Die Rechnung ist vielleicht verschickt. Fragen Sie den Status ab oder senden Sie einfach erneut: Dieselbe Rechnung geht nie zweimal raus.
- **Nicht sicher, ob gesendet**: ADM One hat nicht geantwortet, oder Quaymark wurde während des Sendens neu gestartet. Klicken Sie erneut auf **Über Peppol senden** und wählen Sie **Erneut anbieten**. War die Rechnung schon gesendet, geht sie kein zweites Mal raus, und Sie sehen das im Block.

Ist der Kunde nicht bei Peppol, senden Sie die Rechnung [per E-Mail](#per-e-mail-senden).

## Fremdwährungen

Eine Rechnung erhält die Währung der [Akte](dossiers.md). Ist das nicht der Euro, dann:

- rechnet der **Vorschlag** die [Tarife](tarieven.md), die in Euro geführt werden, zum Referenzkurs der Europäischen Zentralbank (EZB) in die Währung der Akte um. Quaymark nennt den verwendeten Kurs. Kosten erfassen Sie in der Währung der Akte: Sie werden nicht umgerechnet;
- legt Quaymark beim **Ausstellen** den Kurs des Rechnungsdatums fest: den letzten, den die EZB an diesem Tag oder davor veröffentlicht hat. Auf der Rechnung steht der **Gegenwert in Euro**: netto, die USt. und brutto, mit dem Kurs und seinem Datum. Kurs und Gegenwert stehen auch auf der Rechnung in Quaymark;
- zählt der **Umsatz** auf der Startseite in Euro, zum Kurs jeder Rechnung;
- kann die Rechnung auch über **Peppol** gehen: Die USt. wird dann auch in Euro mitgesendet, zum Kurs auf der Rechnung. Das ist derselbe Betrag wie der Gegenwert auf der Rechnung.

Ohne Kurs (der EZB-Kurs ist vorübergehend nicht verfügbar) stellt Quaymark die Rechnung nicht aus und sagt es. Versuchen Sie es später erneut: Quaymark rechnet nie mit einem geschätzten oder alten Kurs. Eine Rechnung in Euro ist nicht betroffen.

## Mit einer Rechnungskorrektur berichtigen

Einen Fehler auf einer ausgestellten Rechnung berichtigen Sie mit **Rechnungskorrektur erstellen**. Es entsteht ein Entwurf über den vollen Betrag. Erst nach dessen Ausstellung ist die Rechnung storniert, und ihre Leistungen und Kosten werden für eine neue Rechnung wieder frei.

Die Rechnungskorrektur erhält das heutige Datum. Sie können es ändern, aber nicht auf einen Tag vor dem Rechnungsdatum. Derselbe Tag ist erlaubt.

## Eine separate Rechnung

**Neue Rechnung** in der Liste erstellt eine Rechnung ohne Zeit oder Kosten, zum Beispiel für eine Anzahlung.

## Zu fakturieren

Die Arbeit jeder Akte, die noch auf keiner Rechnung steht: die offenen Leistungen, die weiterzuberechnenden Kosten und die Pauschale abgeschlossener Akten, als Schätzung ohne USt., in der Währung der Akte. Die Schätzung rechnet wie der Rechnungsvorschlag, mit den Zuschlägen für Wochenende, Nacht und die Feiertage des Landes der Niederlassung. Bei einer Akte in einer anderen Währung als dem Euro rechnet die Schätzung die Tarife zum heutigen Kurs um, wie der Vorschlag. Gibt es heute keinen Kurs, bleibt die Schätzung leer und die Liste sagt es; auf der Übersicht steht dann **kein Kurs** bei dieser Währung. Öffnen Sie die Liste mit **Zu fakturieren** auf dieser Seite oder mit der Karte **Zu fakturieren** auf der Übersicht.

- Die größte Schätzung steht oben.
- Ein Klick auf eine Zeile öffnet die Registerkarte **Zeit und Kosten** der Akte: Dort schlagen Sie die Rechnung vor. → [Eine Rechnung aus einer Akte vorschlagen](#eine-rechnung-aus-einer-akte-vorschlagen)

## Siehe auch

- [Firmendaten](bureaugegevens.md)
- [Tarife](tarieven.md)
- [Vorlagen](sjablonen.md)
