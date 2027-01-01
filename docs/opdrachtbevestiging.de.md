---
description: "Der Auftraggeber bestätigt den Auftrag und die Allgemeinen Geschäftsbedingungen des Büros, über einen Link oder im Auftraggeberportal; mit dem Nachweis, wer, wann und welche Version."
---

# Auftragsbestätigung

Mit einer Auftragsbestätigung halten Sie fest, dass der Auftraggeber den Auftrag, den Tarif und die Allgemeinen Geschäftsbedingungen des Büros akzeptiert. Der Auftraggeber bestätigt über einen Link in einer E-Mail oder im Auftraggeberportal.

## Die Geschäftsbedingungen einrichten

Klicken Sie unten im Menü auf **Verwaltung** und dann auf die Kachel **Geschäftsbedingungen**. Diese Seite verlangt das Recht **Allgemeine Geschäftsbedingungen verwalten** (standardmäßig nur der Administrator; Sie geben es unter **Verwaltung**, **Rollen**).

1. Klicken Sie auf **Neue Version**. Der Text der gültigen Version steht bereits da, in jeder Sprache, die sie hat.
2. Passen Sie den Text an. Eine Sprache genügt: Eine leer gelassene Sprache zeigt den Text der ersten ausgefüllten Sprache.
3. Klicken Sie auf **Version speichern**.

Hat sich gegenüber der geltenden Fassung nichts geändert, legt Quaymark keine neue an: Eine Version, die nichts ändert, erhält keine Nummer. Die neue Version gilt für jede danach versendete Bestätigung. Eine Version wird nie geändert oder gelöscht: Der Auftraggeber akzeptiert immer eine bestimmte Version. Doppelklicken Sie auf eine Version, um ihren Text und ihren Fingerabdruck (SHA-256) zu sehen.

Ohne Geschäftsbedingungen kann keine Auftragsbestätigung versendet werden.

## Eine Bestätigung senden

Oben auf der Akte steht der Rahmen **Auftragsbestätigung** mit dem Stand der Akte.

1. Speichern Sie die Akte mit einem Auftraggeber.
2. Klicken Sie auf **Bestätigung senden**.
3. Wählen Sie den **Ansprechpartner** des Auftraggebers, oder wählen Sie **Andere Adresse** und füllen Sie die **E-Mail** aus.
4. Klicken Sie auf **Senden**.

Der Auftraggeber erhält eine E-Mail mit einem Link, mit dem Namen und der Antwortadresse Ihres Büros. Sie finden die E-Mail im Journal der Akte unter **E-Mails**. Der Link ist 14 Tage gültig. **Erneut senden** erstellt einen neuen Link und zieht den vorherigen zurück; **Zurückziehen** macht den Link ungültig, ohne einen neuen zu senden.

Die Bestätigung beschreibt den Auftrag: die Aktennummer, die Besichtigungsart, das Schiff, den Namen des Hafens, das Datum, die Referenz des Auftraggebers, den Tarif und die Beschreibung. Der Tarif stammt aus dem angenommenen Angebot, sonst aus der Rahmenvereinbarung mit dem Auftraggeber, sonst aus den Tarifen des Büros. Tarife und Rahmenvereinbarung sind in Euro, und so steht der Tarif auch in der Bestätigung. Ist die Währung der Akte nicht der Euro, kommt der Betrag in dieser Währung als Richtwert hinzu, mit dem EZB-Kurs des Tages: Die Rechnung rechnet später zum Kurs ihres eigenen Tages um. Ein Angebot steht bereits in der Währung der Akte. → [Tarife](tarieven.md)

## Was der Auftraggeber sieht

Der Link öffnet eine Seite mit dem Auftrag und den Allgemeinen Geschäftsbedingungen, in vier Sprachen. Der Auftraggeber gibt seinen vollständigen Namen ein, hakt an, dass er einverstanden ist, und klickt auf **Auftrag bestätigen**. Er kann auch **Ich bestätige diesen Auftrag nicht** wählen. Danach funktioniert der Link nicht mehr.

Hat der Auftraggeber Zugang zum Auftraggeberportal, sieht er dieselbe Bestätigung bei der Akte und kann auch dort bestätigen oder ablehnen. Danach zeigt das Portal bei der Akte, wer bestätigt oder nicht bestätigt hat, und wann. → [Wie gebe ich einem Auftraggeber Zugang?](hoe/klantenportaal.md)

## Bedingungen im Portal

Hat das Büro Allgemeine Geschäftsbedingungen, akzeptiert der Auftraggeber sie auch, wenn er im Auftraggeberportal einen **Neuen Auftrag** sendet oder ein Angebot **Annimmt**. Die geltende Version steht unter dem Formular, in der Sprache des Auftraggebers. Er setzt das Häkchen bei **Ich akzeptiere die Allgemeinen Geschäftsbedingungen**; ohne Häkchen kann er weder senden noch annehmen. Legen Sie inzwischen eine neue Version fest, sagt das Portal, dass die Bedingungen geändert wurden, und zeigt den neuen Text. Er akzeptiert dann diese Version.

Quaymark speichert, welche Version er akzeptiert hat, mit ihrem Fingerabdruck, seinem Konto, seiner Sprache und dem Zeitpunkt. Sie sehen es auf der Anfrage und im Rahmen **Auftragsbestätigung** der Akte, bei **Durch Angebot bestätigt** oder **Durch Anfrage bestätigt**. Hat das Büro keine Geschäftsbedingungen, ändert sich nichts. Ein Angebot, das Sie selbst annehmen, und eine Anfrage oder ein Angebot von vor dem 14. Dezember 2026 tragen keine Annahme der Bedingungen.

## Der Stand der Akte

- **Nicht versendet**: Es wurde noch keine Bestätigung versendet.
- **Versendet**: Der Auftraggeber hat noch nicht geantwortet.
- **E-Mail nicht versendet**: Die E-Mail mit dem Link wurde abgelehnt oder zurückgehalten, oder ADM One war nicht erreichbar. Die Meldung beim Senden nennt den Grund. Der Link selbst funktioniert: Geben Sie ihn selbst weiter, oder klicken Sie auf **Erneut senden**.
- **E-Mail unsicher**: ADM One hat nicht geantwortet, oder Quaymark wurde während des Sendens neu gestartet. Klicken Sie auf **Erneut senden** und wählen Sie dieselbe Adresse. Der Link bleibt dann derselbe, und war die E-Mail schon gesendet, erhält der Auftraggeber keine zweite. Hat sich der Auftrag inzwischen geändert, geht eine neue E-Mail mit einem neuen Link hinaus. Ein Betrag in einer anderen Währung behält den Kurs des ersten Versuchs.
- **Angenommen**: mit dem Namen, den der Auftraggeber eingegeben hat, der Uhrzeit, dem Weg (über den Link oder im Auftraggeberportal) und der Version der Bedingungen.
- **Abgelehnt**: Der Auftraggeber bestätigt diesen Auftrag nicht. Nehmen Sie Kontakt auf und senden Sie bei Bedarf eine neue Bestätigung.
- **Abgelaufen**: Der Link ist nach 14 Tagen ohne Antwort abgelaufen.
- **Zurückgezogen**: Das Büro hat den Link zurückgezogen.
- **Durch Angebot bestätigt** oder **Durch Anfrage bestätigt**: Die Akte entstand aus einem Angebot, das der Auftraggeber angenommen hat, oder aus einer Anfrage im Auftraggeberportal. Die Erklärung neben dem Stand sagt, welche der beiden. Eine eigene Bestätigung ist dann nicht nötig. Eine Anfrage über das [Webformular](aanvragen.md#webformular) zählt nicht: Dieses Formular ist anonym, jeder kann es ausfüllen. Eine solche Akte beginnt als nicht bestätigt; senden Sie der einreichenden Person eine Bestätigung. → [Angebote](offertes.md), [Anfragen](aanvragen.md)

Jede Annahme oder Ablehnung erscheint auch als Notiz im Journal der Akte.

## Was gespeichert wird

Quaymark speichert, was der Auftraggeber zu sehen bekam (den Auftrag und die Version der Bedingungen, mit einem Fingerabdruck), und bei einer Antwort über den Link den Namen, die Uhrzeit, die IP-Adresse, den Browser und den Fingerabdruck der angezeigten Seite. Im Auftraggeberportal ist es das Konto des Auftraggebers. All dies wird nur hinzugefügt, nie geändert. Wird eine Akte nach ihrer Aufbewahrungsfrist gelöscht, geht ihre Bestätigung mit. → [Aufbewahrungsfristen](bewaartermijnen.md)

## Einen Bericht ohne Bestätigung herausgeben

Hat die Akte keine angenommene Bestätigung, zeigt die Registerkarte **Bericht** eine Warnung. Bei der Herausgabe verlangt Quaymark eine **Begründung**: Warum geben Sie den Bericht trotzdem heraus? Sie wird mit Ihrem Namen und der Uhrzeit gespeichert und steht danach im Rahmen **Auftragsbestätigung**. Klicken Sie auf **Mit der Herausgabe fortfahren**, um weiterzumachen. → [Akten](dossiers.md)

## Siehe auch

- [Akten](dossiers.md)
- [Angebote](offertes.md)
- [Tarife](tarieven.md)
