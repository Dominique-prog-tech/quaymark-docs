---
description: "Die Eingänge aus dem Bankfeed den Rechnungen zugeordnet, automatisch, wo Verwendungszweck und Betrag stimmen, und Erinnerungen in drei Stufen."
---

# Zahlungen

Diese Seite zeigt, welche Rechnungen bezahlt sind und was noch offen ist. Die Buchungen auf dem Bankkonto des Büros kommen aus dem Bankfeed von ADM One.

## Seite öffnen

Klicken Sie im Menü auf **Zahlungen**. Ansehen erfordert das Recht **Rechnungen ansehen**; die Bank abrufen, zuordnen, erfassen und erinnern das Recht **Rechnungen und Rechnungskorrekturen erstellen und ausstellen**. Diese Rechte regelt der Administrator unter **Verwaltung**, **Rollen**.

![Zahlungen mit den offenen Beträgen und der Erinnerung je Rechnung](images/betalingen-de.png "Die Zahlungen")

## Die Bank verbinden

Der Administrator verbindet das Bankkonto des Büros im ADM One-Portal (Bank). Quaymark muss dafür nichts tun. Oben auf der Seite steht das verbundene Konto, für alle, die die Bank abrufen dürfen. Verlangt die Bank eine neue Verbindung (nach etwa 180 Tagen), steht das ebenfalls dort; bis dahin kommt nichts Neues herein.

Quaymark ruft die Buchungen beim Öffnen der Seite ab, höchstens alle fünf Minuten. **Jetzt abrufen** tut es sofort. War ADM One nicht erreichbar, sagt die Seite es, und Quaymark versucht es erneut, sobald Sie die Seite wieder öffnen.

## Automatisch zuordnen

Steht der strukturierte Verwendungszweck einer Rechnung in der Buchung und ist der Betrag genau der offene Betrag dieser Rechnung, ist die Rechnung sofort bezahlt. Auf der Rechnung steht dann **Vollständig bezahlt**, mit der Zahlung darunter. Haben Sie denselben Betrag bereits von Hand auf dieser Rechnung gebucht, ordnet Quaymark nicht von selbst zu: Die Buchung steht dann unter **Zu bearbeiten**.

## Zu bearbeiten

Die Eingänge, die noch nicht vollständig zugeordnet sind. Ordnen Sie nur einen Teil zu, bleibt der Eingang hier stehen, mit dem Rest als **Betrag**. Wo es geht, macht Quaymark einen **Vorschlag**:

- der Verwendungszweck stimmt, der Betrag aber nicht (eine Teilzahlung oder zu viel bezahlt);
- die Rechnungsnummer steht im Text der Überweisung;
- der Betrag ist genau der Saldo einer einzigen Rechnung eines Kunden mit diesem Namen;
- derselbe Betrag ist bereits von Hand auf dieser Rechnung gebucht. Ist es dieselbe Zahlung, wählen Sie **Beiseitelegen**. Ist es eine zweite Zahlung, wählen Sie **Zuordnen**; das Fenster erinnert Sie noch einmal daran;
- der Verwendungszweck weist auf eine Rechnung in einer anderen Währung. Zuordnen geht dann nicht: Erfassen Sie die Zahlung auf dieser Rechnung mit **Zahlung erfassen**, in der Rechnungswährung, und legen Sie die Buchung danach beiseite.

**Zuordnen** verbucht die Buchung auf die gewählte Rechnung. Sie können auch einen Teil des Betrags zuordnen und den Rest einer anderen Rechnung. Zuordnen geht nur mit einer Rechnung in derselben Währung wie die Buchung; die Spalte **Währung** zeigt sie. **Beiseitelegen** entfernt eine Buchung, die keine Kundenzahlung ist, zum Beispiel eine Rückzahlung oder eine Überweisung zwischen eigenen Konten. Quaymark fragt zuerst. Mit **Auch beiseitegelegte anzeigen** sehen Sie sie wieder, und **Zurückholen** bringt sie zurück unter Zu bearbeiten.

## Offen

Die ausgestellten Rechnungen mit einem Saldo, die älteste Fälligkeit zuerst, mit dem Status (**Offen** oder **Überfällig**, wie in der Liste [Rechnungen](facturen.md)) und den Tagen Verzug bei einer überfälligen Rechnung. Eine Rechnungskorrektur zu einer Rechnung zählt im Saldo mit.

**Zahlung erfassen** ist für eine Zahlung, die nicht im Bankfeed steht: bar, auf ein anderes Konto oder verrechnet. Geben Sie unter **Bemerkung** an, wie bezahlt wurde.

Hat jemand anders inzwischen etwas auf derselben Rechnung gebucht, speichert Quaymark nichts und das Fenster zeigt den neuen Saldo. Ihre Eingaben bleiben stehen. Prüfen Sie, ob es dieselbe Zahlung ist: Wenn ja, wählen Sie **Abbrechen**; wenn nein, speichern Sie erneut. Bei **Zuordnen** ist es genauso.

## Erinnerungen

Nach der Anzahl Tage aus [Firmendaten](bureaugegevens.md) (standardmäßig 7, 21 und 35 nach Fälligkeit) erscheint bei der Rechnung **Erinnerung senden**, danach **Zweite Erinnerung senden** und **Mahnung senden**. Zwischen zwei Stufen liegt mindestens der Unterschied zwischen ihren Fristen (standardmäßig 14 Tage), auch wenn Sie spät mit dem Erinnern beginnen. Eine Erinnerung geht nie von selbst hinaus: nur mit einem Klick und danach **Senden** im Fenster. Darf Ihr Büro noch keine E-Mails nach außen senden, sagt Quaymark, dass die Erinnerung zurückgehalten wurde.

Das Fenster zeigt bei **An** die Adresse; Sie können sie ändern. Quaymark nimmt die Adresse, an die die Rechnung oder ihre Erinnerung zuletzt ging, sonst **E-Mail für Rechnungen** im [Datenblatt des Geschäftspartners](relaties.md), sonst die gewöhnliche Adresse. Kam die letzte E-Mail an eine Adresse zurück, schlägt Quaymark eine andere bekannte Adresse vor.

Die E-Mail geht über ADM One, in der Sprache der Rechnung, mit der Rechnung als PDF, dem offenen Betrag, dem Konto und dem strukturierten Verwendungszweck. Jede Stufe ist einmal pro Rechnung möglich.

Die Spalte **Erinnerung** zeigt die letzte Stufe, mit Datum, Adresse und dem Stand beim Empfänger, zum Beispiel **Zugestellt** oder **Abgewiesen**. Die E-Mail steht auch beim Geschäftspartner, unter **Journal**, Registerkarte **E-Mails**.

Antwortet ADM One nicht, ist es nicht sicher, ob die Erinnerung gesendet wurde, und die Schaltfläche bleibt stehen. Öffnen Sie das Fenster später erneut: Es nennt den vorigen Versuch und schlägt dieselbe Adresse vor. Klicken Sie auf **Senden**: Quaymark prüft zuerst bei ADM One, ob die Erinnerung schon gesendet ist. Wenn ja, speichert es nur den Schritt und der Kunde erhält keine zweite E-Mail. Kann ADM One das nicht sagen, wird nichts gesendet und Sie versuchen es später erneut. Sagt das Fenster, dass die Erinnerung schon gesendet wurde, speichert **Senden** nur den Schritt.

## Bearbeitet

Die zugeordneten Zahlungen, mit dem Kunden, der Währung, der Bemerkung und dem Namen der Person, die sie zugeordnet hat. Ein Doppelklick öffnet die Rechnung. Bei mehr als 200 zeigt die Liste die letzten 200, und der Titel sagt das. **Rückgängig machen** macht eine falsche Zuordnung rückgängig: Die Zahlung zählt nicht mehr und die Buchung erscheint wieder unter Zu bearbeiten. Die Zahlung bleibt gespeichert, mit dem Namen der Person, die sie rückgängig gemacht hat.

Steht dieselbe Zahlung zweimal auf einer Rechnung? Suchen Sie die Rechnungsnummer unter **Bearbeitet** und wählen Sie **Rückgängig machen** bei der von Hand erfassten Zahlung. Die Zahlung von der Bank lassen Sie stehen.

## Siehe auch

- [Rechnungen](facturen.md)
- [Firmendaten](bureaugegevens.md)
- [Geschäftspartner](relaties.md)
