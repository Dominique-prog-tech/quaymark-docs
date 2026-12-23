---
description: "Aufträge aus dem Auftraggeberportal und dem Webformular auf Ihrer Website: ansehen, annehmen oder ablehnen."
---

# Anfragen

Die Aufträge, die Auftraggeber im Auftraggeberportal gesendet haben oder die jemand über das Anfrageformular auf der Website des Büros gesendet hat. Eine Anfrage wird erst zur Akte, wenn das Büro sie annimmt.

## Bildschirm öffnen

Klicken Sie im Menü links auf **Anfragen**. Warten Anfragen, zeigt der Startbildschirm, wie viele.

## Die Liste

- Standardmäßig sehen Sie nur die Anfragen, die auf eine Entscheidung warten. Aktivieren Sie **Auch angenommene oder abgelehnte** für den Rest. Diese Auswahl bleibt erhalten, wenn Sie eine Anfrage öffnen und zur Liste zurückkehren.
- Doppelklicken Sie auf eine Zeile, um die Anfrage zu öffnen.
- Die Spalte **Quelle** zeigt, woher die Anfrage kommt: **Portal** oder **Website**. Eine Webanfrage hat noch keinen Auftraggeber: Die Spalte **Auftraggeber** zeigt dann, wer sie gesendet hat.

## Anfrage

Links steht, was der Auftraggeber ausgefüllt hat: wer die Anfrage gesendet hat, die Besichtigungsart, das Schiff, der Hafen und das Terminal, das gewünschte Datum, die Referenz, die Beschreibung und die Anhänge (zum Beispiel das Auftragsschreiben oder der Stauplan). Ein PDF öffnet sich in einem Fenster, eine andere Datei wird heruntergeladen.

Hat der Auftraggeber beim Senden die Geschäftsbedingungen akzeptiert, zeigt die Zeile **Geschäftsbedingungen**, welche Version von wem und wann akzeptiert wurde. → [Bedingungen im Portal](opdrachtbevestiging.md#bedingungen-im-portal)

- **Annehmen**: Wählen Sie die Niederlassung, das Schiff, den Sachverständigen, den Termin und die Berichtssprache. Beim Schiff schlägt Quaymark ein vorhandenes Schiff vor, wenn IMO-Nummer, ENI-Nummer oder Name übereinstimmen; sonst ein neues Schiff aus den Daten der Anfrage. Hatte die Anfrage keine IMO- oder ENI-Nummer (der Auftraggeber muss sie nicht ausfüllen), geben Sie bei einem neuen Schiff die **Art** und die **IMO-Nummer** oder **ENI-Nummer** ein; ohne Nummer legt Quaymark kein Schiff an. Gehört die Nummer bereits zu einem Schiff, sagt das Feld es und Quaymark übernimmt dieses Schiff. Der gewünschte Termin ist bereits ausgefüllt. Mit einem Sachverständigen und einem Termin wird die Akte **Geplant**, sonst **Neu**. Quaymark legt dann die Akte an, kopiert die Anhänge in die Registerkarte **Dokumente** und sendet dem Auftraggeber eine E-Mail. Fehlt noch etwas (die Niederlassung, oder bei einer Webanfrage der Auftraggeber oder die Besichtigungsart), sagt eine Meldung oben im Formular, was; Quaymark legt dann noch nichts an.
- Liegt der Auftraggeber der Anfrage im Papierkorb, erstellt **Annehmen** keine Akte. Stellen Sie zuerst die Beziehung wieder her, oder wählen Sie **Ablehnen**.
- Arbeitet das Büro mit diesem Schiff für einen anderen Auftraggeber und ist dieser Auftraggeber dort Partei, erscheint über **Annehmen** eine Warnung. → [Interessenkonflikte](dossiers.md#interessenkonflikte)
- **Ablehnen** verlangt einen Grund. Der Auftraggeber sieht ihn im Portal und in der E-Mail. **Standardgrund einfügen** setzt einen festen Satz in das Feld (kein Sachverständiger verfügbar, außerhalb unseres Einsatzgebiets, Besichtigungsart nicht im Angebot, Interessenkonflikt, unzureichende Angaben), in der Sprache des Auftraggebers; das Fenster sagt, in welcher. Sie können mehrere wählen und den Text danach anpassen.
- Entscheiden erfordert das Recht, Akten zu bearbeiten. Über eine Anfrage wird nur einmal entschieden: Klicken zwei Kollegen gleichzeitig, erfährt der zweite, dass bereits entschieden wurde.

## Webformular

Das Büro kann ein Anfrageformular auf seine eigene Website stellen. Wer es ausfüllt, braucht kein Konto. Das Formular sendet die Daten an Quaymark, und eine halbe Minute später steht die Anfrage auf dieser Seite, mit dem Abzeichen **Website** und einer Meldung an der Glocke oben rechts. Da das Formular anonym ist, zählt eine solche Anfrage nicht als Bestätigung: Die Akte beginnt als nicht bestätigt, und Sie senden der einreichenden Person eine [Auftragsbestätigung](opdrachtbevestiging.md).

- **Einrichten**: Fragen Sie ADM-Concept nach einem Website-Schlüssel für Ihr Büro und geben Sie ihn Ihrem Webentwickler mit der technischen Erklärung unter <https://platform.digitalcloud.be/docs/leads-contactformulier>. → [Wie stelle ich ein Anfrageformular auf unsere Website?](hoe/aanvraagformulier.md)
- **Die Felder**: Name, E-Mail, Telefon, Firma, Betreff und Nachricht kommen immer mit. Soll Quaymark auch Schiff, Hafen oder Besichtigungsart ausfüllen, geben Sie den Feldern einen der Namen unten (Groß- und Kleinschreibung, Akzente und Leerzeichen zählen nicht). Alles andere und ein Wert, der nicht stimmt (eine falsche IMO-Nummer, ein Hafen, der kein UN/LOCODE ist), kommt in die Beschreibung. Es geht nichts verloren.

| Feld | Feldname (einer davon) | Wert |
|---|---|---|
| Schiff | Schiff, Schiffsname, schip, ship, navire | der Name |
| IMO | imo, IMO-Nummer | 7 Ziffern, geprüft |
| ENI | eni, ENI-Nummer | 8 Ziffern |
| Hafen | Hafen, haven, port, locode | UN/LOCODE, z. B. BEANR |
| Terminal | terminal, Kai, Liegeplatz, kaai, quai | freier Text |
| Besichtigungsart | Besichtigungsart, soort survey, survey type, type d'expertise | der Code oder Name einer Besichtigungsart |
| Wunschtermin | Wunschtermin, gewenste datum, preferred date, date souhaitée | 20/11/2026 oder 2026-11-20 14:30, in der Zeit des Büros |
| Referenz | Referenz, referentie, reference, référence | die Referenz des Anfragenden |

- **Der Auftraggeber**: Beim **Annehmen** wählen Sie den Auftraggeber. Hat eine Beziehung oder ein Kontakt dieselbe E-Mail-Adresse wie der Anfragende, wird diese Beziehung vorgeschlagen. Sie können eine andere wählen, oder **Neue Beziehung** legt eine aus den Daten des Anfragenden an (eine Firma mit dem Anfragenden als Kontakt oder eine Person). Wurde die Besichtigungsart nicht erkannt, wählen Sie sie hier ebenfalls.
- **Der Anfragende** erhält eine E-Mail, wenn die Anfrage angenommen oder abgelehnt wird, in der Sprache des Formulars. Diese E-Mail hat keinen Link: Er hat keinen Zugang zum Portal.

## Benachrichtigungen an den Auftraggeber

Die Portalbenutzer des Auftraggebers erhalten eine E-Mail, wenn ihre Anfrage angenommen oder abgelehnt wird, wenn eine Akte geplant oder verschoben wird, wenn das Büro ein Angebot oder eine Nachricht sendet und wenn ein Bericht, Brief, Zertifikat oder eine Rechnung ausgestellt wird. Die E-Mail enthält keinen Anhang, nur einen Link zum Portal. Sie schalten das pro Beziehung auf der Registerkarte Auftraggeberportal aus; jeder Benutzer kann es auch selbst ausschalten (ist es für die Beziehung aus, sagt die Seite Benachrichtigungen im Portal das). Jede gesendete Benachrichtigung steht im Journal der Akte.

## Siehe auch

- [Beziehungen](relaties.md#auftraggeberportal)
- [Akten](dossiers.md)
