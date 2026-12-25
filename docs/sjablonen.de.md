---
description: "Die Word-Dokumente, mit denen Quaymark die Berichte des Büros gestaltet, mit einem Dokument pro Sprache (Niederländisch, Französisch, Englisch, Deutsch)."
---

# Vorlagen

Die Word-Dokumente, mit denen Quaymark die Berichte des Büros gestaltet, mit einem Dokument pro Sprache (Niederländisch, Französisch, Englisch, Deutsch).

## Bildschirm öffnen

Klicken Sie unten im Menü auf **Verwaltung** und dann auf die Kachel **Vorlagen**.

## Die Liste

- Jedes Büro startet mit einer **allgemeinen** Vorlage in den vier Sprachen. Sie gilt für jede Besichtigungsart. Fügen Sie Ihr Erscheinungsbild ein; Ihr Logo setzen Sie als Feld ein.
- Soll der Bericht einer Besichtigungsart anders aussehen? Legen Sie mit **Neue Dokumentvorlage** eine Vorlage an und wählen Sie die Besichtigungsart. Diese Vorlage hat Vorrang vor der allgemeinen, pro Sprache: Ohne französisches Dokument nimmt ein französischer Bericht die allgemeine französische Vorlage.
- Die Spalte **Dokumente** zeigt pro Sprache die aktuelle Version. Eine fehlende Sprache fällt so auf.
- Die drei **Standardschreiben** (Protest, Vorbehalt, Einladung zur gemeinsamen Besichtigung) und die fünf **Bescheinigungen** (Menge, Gewicht, On-Hire/Off-Hire, Laderaumbesichtigung, Qualität) haben je eine Vorlage, unabhängig von der Besichtigungsart. Den Text eines Schreibens verfasst der Sachverständige; die Erklärung einer Bescheinigung steht in der Vorlage. Eine Besichtigungsart kann nur beim Bericht gewählt werden: Bei einem Schreiben, einer Bescheinigung, einer Rechnung oder einem Angebot lehnt Quaymark sie ab, denn diese verwenden immer ihre allgemeine Vorlage.

![Vorlagen mit Für Besichtigungsart](images/sjablonen-de.png "Die Vorlagen")

## Berichtsvorlage

Eine Berichtsvorlage: die Versionen pro Sprache und das Word-Dokument selbst.

- Pro Sprache eine Registerkarte mit den Versionen. **Dokument bearbeiten** öffnet das Dokument im Editor; **Zurücksetzen** erstellt eine neue Version mit dem Inhalt einer alten, nichts wird gelöscht. **Löschen** gibt es nur bei einer Vorlage für eine einzelne Besichtigungsart: Danach übernimmt die allgemeine. Eine allgemeine Vorlage bleibt, denn ohne sie kann Quaymark dieses Dokument nicht mehr erstellen.
- Im Editor setzen Sie die festen Daten (Schiff, Aktennummer, Auftraggeber …) mit dem Bereich **Felder** neben dem Dokument: Suchen Sie ein Feld und klicken Sie, um es einzufügen. Die Registerkarte **Seriendruck** zeigt dieselben Felder mit ihrem Code. Eine Tabelle mit Zeilen (Anwesende, Feststellungen, Checkliste) fügen Sie mit der Schaltfläche **Tabelle … einfügen** ein.
- Vom Schiff können Sie auch **Klasse, Baujahr, GT und DWT** einfügen, in Berichte, Schreiben und Bescheinigungen. Die allgemeine Berichtsvorlage eines neuen Büros zeigt sie bereits; in einer Vorlage, die Sie schon hatten, setzen Sie sie selbst. Die Flagge erscheint als Name des Landes, in der Sprache des Dokuments.
- **Ihr Logo** laden Sie einmal bei [Firmendaten](bureaugegevens.md#logo) hoch. In einer Vorlage ist es das Feld **Firmenlogo**, auch in der Kopfzeile einer Seite. Die Berichtsvorlage eines neuen Büros und jede andere Vorlage, die Sie nie geändert haben, zeigen es automatisch; in eine Berichtsvorlage, die Sie schon hatten, und in jede Vorlage, die Sie selbst angepasst haben, fügen Sie das Feld selbst ein.
- **Ein Bild gehört in das Dokument selbst**: Fügen Sie es im Editor oder in Word einfach ein. Ein Bild, das nur auf eine Webadresse oder eine Datei auf Ihrem Computer verweist (in Word: *Mit Datei verknüpfen*), lehnt Quaymark beim Speichern mit Angabe des Grundes ab.
- Das Feld **RapportSoort** gibt die Art einer herausgegebenen Version an (vorläufiger Bericht, Zwischenbericht oder Abschlussbericht), in der Sprache des Berichts; in einer Vorschau bleibt es leer. Die allgemeine Vorlage eines neuen Büros hat es bereits; in einer bestehenden Vorlage fügen Sie es selbst ein. Das Feld **RapportVersie** gibt die Nummer der Version an und bei einer Überarbeitung, welche Version sie ersetzt und warum.
- Das **Inhaltsverzeichnis**: Die Markierung `{{inhoudstafel}}` setzt es in den Bericht. Möchten Sie es selbst gestalten, entfernen Sie diese Markierung und wählen Sie im Editor **Verweise**, dann **Inhaltsverzeichnis**. Beim Erstellen eines Berichts aktualisiert Quaymark die Überschriften und die Seitenzahlen.
- Was je Besichtigungsart verschieden ist, setzen Sie als **Markierung**: Text zwischen doppelten geschweiften Klammern, wörtlich getippt, wie `{{velden}}` oder `{{rubriek:conclusie}}`. Das Feld **Markierungen** (unten, zum Aufklappen anklicken) zeigt, welche diese Vorlage verwenden darf. Es erscheint nur beim Bericht: Schreiben, Bescheinigungen, die Rechnung und das Angebot füllen keine Markierungen aus. Ein eigenes Feld (`{{veld:…}}`) geht nur in einer Vorlage für eine Besichtigungsart.
- Ein Zahlenfeld kann in einer anderen Einheit im Bericht erscheinen: `{{veld:hoeveelheid:LT}}` zeigt das Feld hoeveelheid in Long Tons. Die Einheiten sind `t`, `kg`, `LT`, `ST`, `m3`, `L` und `bbl`. Zwischen Gewicht und Volumen geht das nicht ohne Dichte: Eine solche Markierung lehnt Quaymark beim Speichern ab.
- `{{tijdlijn}}` setzt das Statement of Facts in den Bericht: die Zusammenfassung und die Ereignisse. Ohne Ereignisse bleibt nichts stehen.
- `{{schadebegroting}}` setzt die Schadenschätzung in den Bericht: die Posten mit geschätztem und akzeptiertem Betrag, dem Abzug und dem Nettobetrag, die Summen, die empfohlene Reserve und die Einigung, falls es eine gibt. Ohne Posten bleibt nichts stehen.
- `{{draftsurvey}}` setzt den Draft Survey in den Bericht: das Ergebnis und die Tabelle mit Anfangs- und Endmessung. Ohne Messung bleibt nichts stehen.
- `{{ijkmeting}}` setzt die Eichaufnahme in den Bericht: das Ergebnis und die Tabelle mit dem Eichschein und den Messungen vorher und nachher. Ohne Eichaufnahme bleibt nichts stehen.
- `{{laytime}}` setzt die Liegezeit in den Bericht: die Bedingungen, das Ergebnis und die Tabelle je Zeitraum. Ohne Bedingungen bleibt nichts stehen; steht die Markierung noch nicht in Ihrer Berichtsvorlage, fügen Sie sie hinzu.
- `{{fotobijlage}}` setzt die Fotos der Akte in den Bericht, vier pro Seite; `{{fotobijlage:2}}` setzt zwei pro Seite, größer.
- `{{vergelijking}}` setzt den Vergleich mit der verknüpften Akte in den Bericht, zum Beispiel einen Off-hire neben seinem On-hire, je Ort an Bord. Ohne verknüpfte Akte bleibt nichts stehen. Siehe [Akten](dossiers.md).
- `{{codes}}` setzt die gescannten Codes in den Bericht: Art, Code, die Nummer der Feststellung, Zeit, Quelle und Prüfziffer. Ohne Codes bleibt nichts stehen.
- `{{bunker}}` setzt den Bunker Survey in den Bericht: je Produkt vorher, nachher, geliefert und die Differenz zum Lieferschein, und die Tabelle je Tank. Ohne Peilung bleibt nichts stehen.
- `{{aanbevelingen}}` setzt die Punkte der Checkliste mit einem Mangel in den Bericht, nach Priorität: Punkt, Ergebnis, Befund und Empfehlung. Ohne Mangel bleibt nichts stehen. Die Tabelle der Checkliste hat auch eine Spalte mit der Empfehlung.
- `{{handtekeningen}}` setzt die Unterschriften vor Ort in den Bericht: je Unterschrift die Klausel, die Erklärung, das Bild (oder die Verweigerung mit dem Grund), wer und wann, und den Fingerabdruck der Momentaufnahme. Ohne Unterschrift bleibt nichts stehen.
- `{{gezamenlijk}}` setzt die gemeinsamen Besichtigungen in den Bericht: für jede festgehaltene Besichtigung Datum, Ort und Version, den Standpunkt jeder Partei (wer, wann und die Erläuterung), und die Teilnehmer. Ohne festgehaltene gemeinsame Besichtigung bleibt nichts stehen. Ein Büro, das schon eine Vorlage hatte, fügt die Markierung selbst hinzu.
- Die Vorlage **Statement of Facts** bestimmt das Aussehen dieses Dokuments, in den vier Sprachen.
- Die Vorlage **Draft Survey Report** bestimmt das Aussehen dieses Dokuments, in den vier Sprachen.
- Die Vorlage **Rechnung** bestimmt das Aussehen der Rechnungen und Rechnungskorrekturen, in den vier Sprachen. Der Zahlungs-QR-Code steht an der Stelle des Feldes BetaalQr. Die Felder **Schip** und **Haven** zeigen, worum es in der Rechnung geht; in einer eigenen Vorlage von vor 0.66.0 fügen Sie sie selbst ein. Siehe [Rechnungen](facturen.md).
- Die Vorlage einer Rechnung, eines Schreibens, einer Bescheinigung, des Statement of Facts, des Draft Survey Report oder der gemeinsamen Feststellung, die Sie **nie geändert** haben, folgt Quaymark: Wird eine verbesserte Vorlage mitgeliefert, kommt sie von selbst als neue Version hinzu, und die alte bleibt in der Liste. Was Sie selbst gespeichert haben, bleibt bestehen. Der Bericht und das Angebot ändern sich nie von selbst.
- **Als neue Version speichern** prüft das Dokument und die Markierungen. Eine unbekannte Markierung wird mit Begründung abgelehnt. **Prüfen** sieht nur die Felder, nicht die Markierungen.
- Unten zeigt das Feld **Markierungen**, wie viele Abschnitte die gespeicherte Version noch nicht verwendet, mit ihrer Markierung: zum Beispiel einen Abschnitt, den Quaymark später hinzugefügt hat (ein neuer Abschnitt kommt nur in die Vorlage eines neuen Büros von selbst). Eine Markierung ohne Daten hinterlässt nichts im Bericht: Sie hinzuzufügen ist unbedenklich.

## Siehe auch

- [Standardtexte](standaardteksten.md)
- [Besichtigungsarten](soorten-survey.md)
