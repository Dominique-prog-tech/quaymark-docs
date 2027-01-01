---
description: "Angebote an Auftraggeber: erstellen, senden, im Portal oder vom Büro annehmen, und die Akte, die daraus folgt."
---

# Angebote

Ein Angebot an einen Auftraggeber, in dessen Sprache. Angenommen wird es zur Akte, und seine Zeilen werden die Pauschale dieser Akte.

## Bildschirm öffnen

Klicken Sie im Menü links auf **Angebote**. Sie sehen die Angebote mit Nummer, Datum, Auftraggeber, Besichtigungsart, Schiff, Referenz, Gültigkeit, Summe und Status, und bei einem angenommenen Angebot die Akte, die daraus entstand. Der Status ist Entwurf, gesendet, angenommen, abgelehnt oder abgelaufen. Der Status erscheint als farbiges Etikett, wie im Angebot selbst und im Auftraggeberportal: grün angenommen, rot abgelehnt, blau gesendet, grau Entwurf oder abgelaufen.

Ansehen erfordert das Recht **Rechnungen ansehen**; erstellen, senden und entscheiden das Recht **Rechnungen und Rechnungskorrekturen erstellen und ausstellen**. Diese Rechte regelt der Administrator unter **Verwaltung**, **Rollen**.

![Angebote mit den Spalten Gültig bis und Status und einem Angebot pro Zeile](images/offertes-de.png "Die Angebote")

## Angebot

- **Neues Angebot** legt einen Entwurf an. Geben Sie Auftraggeber, Niederlassung, Besichtigungsart, Datum und **Gültig bis** (standardmäßig dreißig Tage) ein, und gegebenenfalls Schiff, Hafen, Referenz und eine Beschreibung. Die Sprache folgt dem Auftraggeber. Die Währung wählen Sie aus EUR, USD oder GBP, wie in der Akte.
- **Schiff**: Wählen Sie ein Schiff, das Quaymark bereits kennt, oder **Neues Schiff…**. Bei einem neuen Schiff geben Sie den **Namen des Schiffes**, die **Art** (Seeschifffahrt oder Binnenschifffahrt) und die **IMO-Nummer** oder **ENI-Nummer** ein. Das Feld sagt sofort, ob die Nummer stimmt und ob sie bereits zu einem Schiff gehört: Dann übernimmt Quaymark dieses Schiff. Ist das Schiff noch nicht bekannt, lassen Sie es leer.
- **Zeile aus den Tarifen** bereitet eine Zeile mit der Pauschale der Besichtigungsart vor, oder eine Stunde zum Stundensatz: Geben Sie dann die geschätzten Stunden ein. Eine [Rahmenvereinbarung](relaties.md#rahmenvereinbarungen) des Auftraggebers wird berücksichtigt. Ist die Währung des Angebots nicht der Euro, rechnet Quaymark den Tarif (in Euro) zum heutigen Referenzkurs der Europäischen Zentralbank (EZB) um und nennt den verwendeten Kurs. Ohne Kurs wird keine Zeile hinzugefügt: Versuchen Sie es später erneut oder erfassen Sie die Zeile von Hand. Wählen Sie danach eine andere Währung, rechnet Quaymark die vorhandenen Zeilen nicht erneut um. Zeilen können frei hinzugefügt, geändert und gelöscht werden, solange das Angebot ein Entwurf ist.
- Klicken Sie nach einer Änderung zuerst auf **Speichern**: Danach erscheinen **Vorschau (PDF)** und **Senden** wieder. Eine Zeile, an der Sie noch arbeiten, wird mitgespeichert.
- **Vorschau (PDF)** zeigt das Angebot so, wie es versendet wird. Das Layout stammt aus der Vorlage „Angebot“. → [Vorlagen](sjablonen.md)

## Senden

**Senden** vergibt die Nummer (zum Beispiel O-HQ-2026-0001), erstellt das PDF mit Fingerabdruck und kündigt das Angebot den Portalbenutzern des Auftraggebers an. Bei **PDF auch mailen an** steht die E-Mail-Adresse des Auftraggebers; leeren Sie das Feld, wenn Sie nur das Portal möchten. Die E-Mail sagt, dass Ihr Angebot beiliegt, bis wann und wie der Auftraggeber es annimmt und von welchem Büro es kommt.

Danach sind die Zeilen fest. Das Angebot zeigt, wann es gesendet wurde, an welche Adresse die E-Mail ging und den Stand beim Empfänger, zum Beispiel **Zugestellt** oder **Abgewiesen**. Die E-Mail steht auch beim Geschäftspartner, unter **Journal**, Registerkarte **E-Mails**.

Ein neues Schiff ohne IMO- oder ENI-Nummer hält das Angebot auf: Der Auftraggeber kann es im Portal annehmen, und dann fügt niemand mehr eine Nummer hinzu. Geben Sie die Nummer ein, wählen Sie ein bekanntes Schiff oder lassen Sie das Schiff leer.

## Erneut mailen

Geht die E-Mail nicht hinaus, sagt Quaymark warum, zum Beispiel wegen einer falschen E-Mail-Adresse. Wird sie abgewiesen, sehen Sie das im Angebot. Das Angebot ist dann trotzdem fest, mit seiner Nummer und seinem PDF. Bei einem gesendeten, noch gültigen Angebot steht die Schaltfläche **Erneut mailen**. Verwenden Sie sie auch, wenn der Auftraggeber die E-Mail verloren hat. Ist es nicht sicher, ob die E-Mail gesendet wurde, mailen Sie erneut an dieselbe Adresse: War sie schon gesendet, erhält der Auftraggeber keine zweite.

1. Klicken Sie auf **Erneut mailen**.
2. Prüfen Sie die Adresse bei **An** und korrigieren Sie sie bei Bedarf. Quaymark trägt die E-Mail-Adresse des Auftraggebers ein.
3. Klicken Sie auf **Erneut mailen**.

Die E-Mail geht mit derselben Nummer und demselben PDF hinaus. Das Angebot selbst und seine Gültigkeit ändern sich nicht, und die Portalbenutzer erhalten keine zweite Benachrichtigung. Die Adresse gilt nur für diese E-Mail: Ist die Adresse des Auftraggebers falsch, korrigieren Sie sie auch in seinem Datenblatt. → [Geschäftspartner](relaties.md)

## Annehmen oder ablehnen

- Der Auftraggeber kann das Angebot im **Auftraggeberportal** annehmen oder ablehnen, solange es gültig ist. → [Auftraggeberportal](relaties.md#auftraggeberportal)
- Antwortet der Auftraggeber im Portal, steht das bei der **Glocke** aller, die Rechnungen ansehen dürfen, bei einer Ablehnung mit dem Grund. Ein Klick öffnet die Akte des angenommenen Angebots oder das abgelehnte Angebot.
- Hat das Büro Geschäftsbedingungen, akzeptiert der Auftraggeber sie im Portal zusammen mit dem Angebot. → [Bedingungen im Portal](opdrachtbevestiging.md#bedingungen-im-portal)
- Haben Sie die Antwort per E-Mail oder Telefon erhalten, klicken Sie selbst auf **Annehmen** oder **Ablehnen**. Bei Ablehnen können Sie einen Grund angeben; er steht danach auf dem Angebot.
- Annehmen legt eine **Akte** mit dem Status Neu an, mit Auftraggeber, Besichtigungsart, Schiff, Hafen und Referenz. Ein bekanntes Schiff übernimmt Quaymark (über die Nummer oder über einen Namen, den nur ein Schiff trägt); ein neues Schiff erhält ein Datenblatt mit der Nummer aus dem Angebot. Ein älteres Angebot mit nur einem Namen, den Quaymark nicht kennt, wird zu einer Akte ohne Schiff; der Name steht dann in einer Notiz im **Journal** der Akte, und Sie wählen oder legen das Schiff in der Akte an. Den Sachverständigen und die Planung wählen Sie danach in der Akte.
- Die Zeilen des Angebots sind die **Pauschale** der Akte: Der Rechnungsvorschlag übernimmt sie und weist darauf hin.
- Über ein Angebot wird nur einmal entschieden. Nach **Gültig bis** ist es abgelaufen und kann nicht mehr angenommen werden.

## Siehe auch

- [Rechnungen](facturen.md)
- [Geschäftspartner](relaties.md#rahmenvereinbarungen)
