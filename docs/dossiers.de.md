---
description: "Die Arbeitsliste des Büros: eine Zeile pro Auftrag."
---

# Akten

Die Arbeitsliste des Büros: eine Zeile pro Auftrag.

## Bildschirm öffnen

Klicken Sie im Menü links auf **Akten**.

## Die Liste

- Der Filter **Status** in der Symbolleiste zeigt standardmäßig die **offenen** Akten; eine Statuskachel auf der Übersicht öffnet die Liste mit diesem Status. Wählen Sie **Alle**, um auch abgeschlossene und stornierte Akten zu sehen, oder einen einzelnen Status.
- Der Filter **Niederlassung** (nur bei einem Büro mit mehr als einer Niederlassung) und der Filter **Sachverständiger** schränken die Liste weiter ein. **Meine Akten** zeigt die Akten, bei denen Sie der Sachverständige sind; Sie können auch einen Kollegen wählen. Öffnen Sie eine Akte, bringt Sie die Schaltfläche **Akten** oben auf der Karte zur selben Liste zurück, mit derselben Auswahl (die Zurück-Taste Ihres Browsers auch). Die Auswahl steht in der Adresse der Seite: Ein Lesezeichen merkt sie sich.
- Die Spalte **Referenz Auftraggeber** zeigt die Nummer, die der Auftraggeber dem Auftrag gegeben hat; das Suchfeld findet eine Akte auch darüber.
- Das **Suchfeld** sucht in allen Spalten: Nummer, Besichtigungsart, Schiff, Auftraggeber, Hafen, Sachverständiger, Planung, Status und die gescannten Codes (die nicht als Spalte angezeigt werden) (eine Containernummer findet man auch mit Leerzeichen).
- Doppelklicken Sie auf eine Zeile, um die **Akte** zu öffnen; der Pfeil am Zeilenanfang öffnet sie in einem neuen Tab. **Neue Akte** legt eine an.
- Die Leiste **Journal** rechts neben der Liste öffnet das Journal der Zeile, auf der Sie stehen: **Notizen**, **Aufgaben**, **Anhänge** und **Verlauf**, wie in der Akte selbst. Klicken Sie einmal auf eine andere Zeile, und das Journal folgt: Sie müssen die Akte nicht öffnen, um zu sehen, was dazu notiert ist. Der Pfeil oben schließt sie wieder.
- Die Export-Schaltfläche lädt die Liste als Datei herunter.
- Die Spalte **Bericht bis** zeigt das Datum, bis zu dem der Bericht laut Rahmenvereinbarung vorliegen muss, mit dem Stand. → [Frist bis zum Bericht](#frist-bis-zum-bericht)

![Liste der Akten mit Status und Neue Akte](images/dossiers-lijst-de.png "Die Liste der Akten")

## Akte

Ein Auftrag: was verlangt wird, wo und wann, und was der Sachverständige vor Ort feststellt.

![Akte HQ-2026-0003 mit Allgemein, Auftrag, Ort und Planung, Umstände und Anwesende](images/dossier-de.png "Eine Akte")

- **Auftrag**: Niederlassung, Besichtigungsart, Auftraggeber, Sachverständiger, Referenz, Datum, Berichtssprache und nach dem ersten Speichern der Status. Eine neue Akte beginnt mit Neu; mit einem Sachverständigen und einem geplanten Zeitpunkt wird sie von selbst Geplant, ohne diese wieder Neu, wie in der Planung. Die **Aktennummer** (Niederlassungscode, Jahr, laufende Nummer) wird beim ersten Speichern vergeben; danach steht die Niederlassung fest.
- **Ort und Planung**: Schiff, Hafen, Terminal oder Kai, der geplante Zeitpunkt (in der Zeitzone der Niederlassung), Währung und Beschreibung. Stammt die Akte aus einem angenommenen Angebot, steht die Währung fest: Die Angebotsbeträge sind in dessen Währung.
- **Umstände und Anwesende**: Wetter, See, Sicht, Liegeplatz und wer bei der Besichtigung anwesend war. **Verknüpfte Akte** verweist auf eine frühere Akte desselben Schiffs, zum Beispiel On-hire zu Off-hire. Dieser Block erscheint nach dem ersten Speichern.
- **Besichtigungsdaten**: die Felder der gewählten Besichtigungsart; der Block erscheint nur, wenn diese Art eigene Felder hat. Ein Pflichtfeld muss ab dem Status Berichterstellung ausgefüllt sein. Wählen Sie eine andere Art, gehen beim Speichern die Werte von Feldern verloren, die die neue Art nicht kennt.

Eine gespeicherte Akte hat diese Registerkarten: **Parteien**, **Dokumente** (in Ordnern, die des Schiffs und die Dokumente von Bord), **Feldarbeit** (Feststellungen, Checkliste, Schaden, gemeinsame Besichtigung, Unterschriften und Codes), **Berechnungen** (Draft Survey, Eichaufnahme, Bunker, Zeitablauf und Laytime: nur was die Besichtigungsart vorsieht), **Nachrichten**, **Zeit und Kosten**, **Bericht** und das **Journal** (Notizen, Aufgaben, Anhänge und Verlauf). Eine Gruppe zeigt ihre Teile als kleine Registerkarten darunter. Welche Registerkarten eine Akte zeigt, wählt das Büro je Besichtigungsart. → [Besichtigungsarten](soorten-survey.md#besichtigungsart)

**Parteien**: die Beziehungen mit ihrer Rolle (Reeder, P&I-Club, Gegengutachter …) und ihrer Referenz. **Partei hinzufügen** fügt eine hinzu; mit **⋯** am Ende einer Zeile bearbeiten Sie Rolle und Referenz oder löschen die Partei. Je Partei wählen Sie auch einen **Ansprechpartner** aus den Ansprechpartnern dieser Beziehung (nicht verpflichtend). Die Registerkarte zeigt Namen, E-Mail und Telefon; im Bericht steht nur der Name, in Klammern hinter der Partei. Verschwindet der Ansprechpartner später bei der Beziehung, bleibt sein Name bei der Partei stehen, mit *(gelöscht)*.

### Abgeschlossen oder storniert

Setzen Sie eine Akte auf **Abgeschlossen**, zeigt Quaymark zuerst, was noch offen ist: kein ausgestellter Bericht, noch nicht abgerechnete Arbeit (mit dem geschätzten Betrag, wie unter [Abzurechnen](facturen.md); gibt es heute keinen Kurs für die Währung der Akte, sagt Quaymark, dass der Betrag unbekannt ist; ohne das Recht, Rechnungen einzusehen, sehen Sie nur, dass noch Arbeit abzurechnen ist, ohne Betrag), offene Aufgaben im Journal, eine noch laufende Unterzeichnung. Sie wählen **Trotzdem abschließen** oder **Abbrechen**, um sie zuerst fertigzustellen; der Status bleibt dann unverändert. Ist nichts offen, wird die Akte sofort abgeschlossen.

Eine **abgeschlossene** oder **stornierte** Akte ist festgelegt. Ein Kasten oben sagt es, mit dem **Status**. Die Blöcke der Registerkarte **Allgemein** und die **Parteien** sind nur noch lesbar, und **Bestätigung senden** und **Löschen** erscheinen nicht mehr. Muss dennoch etwas geändert werden, setzen Sie den Status zurück (zum Beispiel auf Berichterstellung) und klicken Sie auf **Speichern**: Die Akte ist dann wieder offen. Erneutes Abschließen setzt ein neues Abschlussdatum, und jeder Schritt steht im Verlauf.

**Journal**, **Zeit und Kosten**, die **Ansprüche** auf der Registerkarte Schaden und die Registerkarte **Bericht** bleiben nutzbar (die Schadenschätzung nicht): Einen Bericht herausgeben ist auch bei einer abgeschlossenen Akte möglich, und die Sprachtaste auf der Registerkarte Bericht ändert die Sprache des Berichts.

### Arbeitsanweisung und Betriebsstatus

- Hat die Besichtigungsart eine **Arbeitsanweisung**, steht sie oben in der Akte, mit den Daten der Akte ausgefüllt (Schiff, Hafen, Terminal …). Was die Akte nicht weiß, steht in eckigen Klammern. → [Besichtigungsarten](soorten-survey.md#besichtigungsart)
- **Betriebsstatus**: wo der Auftrag gerade steht, neben dem Arbeitsschritt: zum Beispiel wartet auf das Schiff, Laden, Löschen oder angehalten. Er steht als Badge oben, hinter dem Status in der Liste („Bericht · Laden“) und in der Planung. Die Liste verwalten Sie unter [Auswahllisten](categorieen-en-plaatsen.md).

### Frist bis zum Bericht

Steht in der [Rahmenvereinbarung](relaties.md#rahmenvereinbarungen) mit dem Auftraggeber eine Frist, dann steht oben in der Akte **Bericht bis** mit dem Datum und dem Stand:

- **Noch 2 Arbeitstage**, **Heute** oder **1 Arbeitstag zu spät**, solange es keinen Bericht gibt. Orange ab dem letzten Arbeitstag davor, rot, wenn die Frist abgelaufen ist.
- **Fristgerecht** oder **… zu spät**, sobald der erste Bericht ausgestellt ist.

Die Frist läuft ab dem Ende der geplanten Besichtigung, in Arbeitstagen ohne Wochenende und Feiertage des Landes der Niederlassung. Planen Sie die Akte anders ein, verschiebt sich das Datum mit. Eine abgeschlossene oder stornierte Akte ohne Bericht hat keine Frist mehr.

Der **Sachverständige** der Akte erhält am letzten Arbeitstag davor und nach Ablauf der Frist eine Meldung auf der Glocke. Kann Quaymark die Feiertage nicht abrufen, zählt es ohne sie und sagt es: Das Datum fällt dann früher, nie später.

### Feststellungen

Eine **Feststellung** wird hinzugefügt, nie geändert oder gelöscht. Einen Fehler berichtigen Sie mit **Berichtigen** unter **⋯** am Ende der Zeile und einem Grund: die alte Fassung bleibt durchgestrichen sichtbar. Ihre Fotos gehen zur neuen Fassung mit, auf dem Bildschirm und im Bericht. Beim Zeigen auf ein Foto erscheinen Zeitpunkt, GPS-Position und Fingerabdruck (SHA-256), die das Gerät bei der Aufnahme festgehalten hat. Ging die Uhr des Geräts vor, zählt die Empfangszeit, und die Zeit des Geräts bleibt gespeichert: Das Label **Uhr des Geräts ging vor** sagt es, mit beiden Zeiten. Das gilt auch für Fotos und die anderen Stücke aus der Außendienst-App.

Hat die Außendienst-App begonnen, ein Foto hochzuladen, das noch nicht vollständig angekommen ist, steht oben **Noch unterwegs von der Außendienst-App**: die Datei, wie viel angekommen ist, der Sachverständige mit seinem Gerät und wann es begann. Die Außendienst-App schließt es ab, sobald das Gerät Verbindung hat; ein inzwischen herausgegebener Bericht enthält das Foto nicht.

Eine **abgeschlossene** oder **stornierte** Akte erhält keine Feldarbeit mehr: keine Feststellungen, Checklistenantworten, Fotos oder Unterschriften, auch nicht aus der Außendienst-App. Was schon da ist, bleibt sichtbar. Auch die Berechnungen (Draft Survey, Eichaufnahme, Bunker Survey, Zeitleiste und Laytime) können dann nur noch gelesen werden.

![Feststellungen je Ort mit Kategorie, Schweregrad, Beschreibung und Neue Feststellung](images/dossier-vaststellingen-de.png "Feststellungen mit Foto")

### Fotos im Bericht

**Aus dem Bericht nehmen** unter **⋯** neben einem Foto lässt es im Fotoanhang des Berichts weg, mit einer Begründung. Das Foto bleibt als Beweis gespeichert; **Wieder in den Bericht** setzt es zurück. Das geht auch noch bei einer abgeschlossenen Akte. Die Fotos erhalten im Bericht eine fortlaufende Nummer, und die Tabelle der Feststellungen nennt diese Nummern.

### Fotos aus dem Büro

Ohne Außendienst-App fügen Sie die Fotos im Büro einer Feststellung hinzu: **Fotos hinzufügen** unter **⋯** am Ende der Zeile oder direkt nach **Neue Feststellung**. JPEG oder PNG, bis zu 40 auf einmal.

- **Aufnahmezeit** und **GPS** stammen aus dem Foto selbst. Die Bildunterschrift im Bericht sagt dann „laut Kamera“.
- Ohne Aufnahmezeit nennt der Bericht **hochgeladen am** mit dem Zeitpunkt des Hochladens.
- Auch diese Fotos erhalten einen Fingerabdruck und werden nur hinzugefügt. Sie sind aber schwächerer Beweis als ein Foto aus der Außendienst-App: Die Zeit stammt von der Uhr der Kamera.

### Fotos annotieren

**Annotieren** unter **⋯** neben einem Foto öffnet es groß, mit Werkzeugen: **Pfeil**, **Oval**, **Rechteck**, **Freihand**, **Text** und **Maß** (eine Linie mit einer Beschriftung, zum Beispiel 1,2 m), in Rot, Gelb, Weiß oder Schwarz. Für Text und Maß geben Sie zuerst den Text bei **Text oder Maß** ein und klicken oder ziehen dann auf dem Foto. **Rückgängig machen** entfernt die letzte Form, **Alles löschen** alle Formen.

![Annotieren mit Pfeil, Oval, Maß und Text auf dem Foto, in Rot und Gelb](images/foto-annoteren-de.png "Annotieren")

**Speichern** erstellt eine neue Version; das Foto erhält die Beschriftung **annotiert**. Das Original bleibt unverändert: Quaymark bewahrt die Formen und zeichnet daraus ein eigenes Bild, mit eigenem Fingerabdruck. Der Bericht zeigt die annotierte Version; die Bildunterschrift sagt, dass sie annotiert ist, und behält den Fingerabdruck des Originals. **Zurück zum Original** setzt das Originalfoto wieder in den Bericht; die Annotation bleibt als frühere Version erhalten. Das Beweispaket enthält das Original und jede Version der Annotation, als Bild und als Formen. Hat sich nichts geändert, erstellt Speichern keine Version. Verlassen Sie die Seite mit noch nicht gespeicherten Formen, fragt Quaymark zuerst. Danach kehren Sie zur Registerkarte zurück, von der Sie kamen (Feststellungen oder Checkliste).

### Checkliste

Die **Checkliste** zeigt pro Punkt die letzte Antwort, von wem und wann. Die Besichtigungsart bestimmt die Skala: **In Ordnung**, **Nicht in Ordnung** und **Entfällt** für eine Kontrolle, oder ein Zustand in vier Stufen (**Gut**, **Befriedigend**, **Mangelhaft**, **Schlecht**, und **Entfällt**) für eine Zustandsbesichtigung. Oben steht, wie viele Punkte einen Mangel haben, je Priorität. Die Antwort wählen Sie mit den Schaltflächen links vom Punkt. Ein Pflichtpunkt trägt die Kennzeichnung **Pflicht**; sind alle Punkte Pflicht, steht das einmal oben.

Eine gute Antwort speichern Sie mit einem Klick. Bei einem Mangel (**Nicht in Ordnung**, **Mangelhaft** oder **Schlecht**) füllen Sie die **Feststellung**, die **Empfehlung** und die **Priorität** aus: **Sofort, vor dem Auslaufen**, **Innerhalb von 3 Monaten**, **Bei der nächsten Wartung** oder **Zur Information**. **Standardbefund einfügen** füllt die drei Felder mit einem Standardtext der Besichtigungsart, in der Sprache der Akte; passen Sie sie danach an. **Neue Feststellung** macht daraus eine Feststellung.

Jede Antwort bleibt unter **Frühere Antworten** erhalten. Vor Ort antwortet der Sachverständige in der Außendienst-App, mit derselben Skala und denselben Standardbefunden, und nimmt Fotos zu einem beantworteten Punkt auf ([Die Checkliste](veldapp/checklist.md#ein-foto-bei-einem-punkt)). Die Mängel erscheinen im Bericht mit der Markierung `{{aanbevelingen}}` (siehe [Vorlagen](sjablonen.md)).

Ein zweiter Klick auf eine gute Antwort, die schon dasteht, speichert nichts; bei einem Mangel öffnet er den Befund zum Anpassen. Gibt es für den Punkt schon eine Feststellung, zeigt der Mangel diese statt **Neue Feststellung**. Die letzte Antwort ist die zuletzt gegebene, auch wenn eine Antwort aus der Außendienst-App erst später eintrifft.

Die Fotos eines Punktes stehen darunter, auch die einer früheren Antwort, und so kommen sie in den Bericht. Mit **⋯** neben einem Foto nehmen Sie es aus dem Bericht oder annotieren es, wie bei einer Feststellung. **Foto Pflicht** wird rot, solange das Foto fehlt. Im Büro fügen Sie Fotos mit **Fotos hinzufügen** unter **⋯** am Ende der Zeile hinzu.

![Checkliste mit Gut, Mangelhaft und Schlecht](images/dossier-checklist-de.png "Die Checkliste")

### Bericht

Die Registerkarte **Bericht** hat vier Unterregister: **Text** (die Abschnitte), **Ausgabe** (Prüfung, Vier-Augen, Versionen und Unterschrift), **Schreiben und Bescheinigungen** und **Beweispaket**. Im Unterregister **Text** schreiben Sie den Text des Berichts je Abschnitt, mit einfacher Formatierung, und fügen Standardtexte des Büros ein. **Abschnitte speichern** speichert sie. Daneben zeigt **Vorschau (PDF)** den Bericht in einem Fenster, und **Bericht (Word)** lädt ihn als Word-Datei herunter, jeweils mit dem gespeicherten Text. Über jeder Seite dieser Vorschau steht schräg **ENTWURF** (in der Sprache des Berichts): So geht sie nie als ausgestellter Bericht durch, auch nicht, wenn jemand eine einzelne Seite weiterleitet. Zeigt die Berichtsvorlage einen Abschnitt nicht, sagt die Registerkarte das.

![Bericht mit Schreiben und Bescheinigungen, Beweispaket, Einleitung und Vorgehensweise](images/dossier-rapport-de.png "Die Registerkarte Bericht")

### Standardsätze und offene Stellen

- Ein Standardtext mit **Automatisch einfügen** steht beim Öffnen der Registerkarte in einem leeren Abschnitt bereit, mit den Daten der Akte. Er ist noch nicht gespeichert: Füllen Sie die offenen Stellen aus und wählen Sie **Abschnitte speichern**. → [Standardtexte](standaardteksten.md)
- Text in eckigen Klammern, wie **[Ort]**, ist eine **offene Stelle**. Solange eine im Bericht steht, wird er nicht ausgegeben: Der Bildschirm nennt den Abschnitt. Ein Verweis wie [1] zählt nicht.

### Gemeinsame Besichtigung

In der Registerkarte **Gemeinsam** halten Sie eine gemeinsame Besichtigung fest: wer im Namen welcher Partei dabei war, und welche Feststellungen Sie teilen.

![Gemeinsam: eine gemeinsame Besichtigung von HQ-2026-0003 mit Teilnehmer und Festhalten](images/dossier-gezamenlijk-de.png "Die Registerkarte Gemeinsam")

1. Klicken Sie auf **Neue gemeinsame Besichtigung**. Geben Sie Datum und Uhrzeit (in der Zeit der Niederlassung), den Ort und eine Bemerkung ein.
2. Fügen Sie die Teilnehmer hinzu. **Einer pro Partei** bereitet eine Zeile für jede Partei der Akte vor; Sie ergänzen Name und Funktion. Wer niemanden vertrat (der Kapitän, das Büro), bleibt ohne Partei. War jemand doch nicht da, entfernen Sie das Häkchen bei **Anwesend**.
3. Wählen Sie die **geteilten Feststellungen**. Die Nummer ist die des Berichts. Speichern Sie.
4. Zurück in der Registerkarte: **Festhalten** erstellt das Dokument *Gemeinsame Feststellung*, mit seinem Fingerabdruck (SHA-256). Es steht bei den Dokumenten der Akte und kommt in das Beweispaket. **Vorschau (PDF)** zeigt es zuerst, ohne etwas zu speichern.

Ein Klick auf den Titel einer Besichtigung öffnet sie zum Bearbeiten. Danach äußert sich jede Partei eines anwesenden Teilnehmers: **einverstanden**, **einverstanden unter Vorbehalt** (mit einer Erläuterung) oder **nicht einverstanden**.

- **Link senden** (unter **⋯** neben der Partei) schickt der Partei einen Link (über ADM One). Sie liest die gemeinsame Feststellung, wählt ihren Standpunkt und bestätigt mit ihrem Namen und einem Häkchen. Die Antwort erscheint von selbst in der Registerkarte und im Journal. Geht die E-Mail nicht hinaus, sehen Sie den Grund, und hinter der Adresse dieser Partei steht **nicht versendet**.
- **Antwort erfassen** (ebenfalls unter **⋯**) hält eine Antwort fest, die das Büro auf anderem Weg erhielt, zum Beispiel auf der unterschriebenen Papierversion. Fügen Sie sie als Anhang hinzu.

Ändern Sie die Besichtigung nach dem Festhalten, halten Sie eine neue Version fest. Eine Antwort gehört zu der Version, die die Partei gesehen hat: Auf eine neue Version antwortet sie erneut. Der Reiter meldet es, solange die Besichtigung von der zuletzt festgehaltenen Version abweicht, und die Standpunkte folgen den Parteien dieser Version. Wurde eine geteilte Feststellung berichtigt, verweigert **Festhalten**, bis Sie unter **Bearbeiten** die neue Fassung speichern; sie ist dort schon angehakt. Eine abgeschlossene oder stornierte Akte erhält keine neue gemeinsame Besichtigung, und keine wird geändert; Festhalten, Links senden und Standpunkte erfassen bleibt möglich.

### Unterschriften

Vor Ort lässt der Sachverständige den Kapitän, den Ersten Offizier oder das Terminal eine Erklärung unterschreiben: in der Außendienst-App mit **Unterschreiben** auf der Karte **Unterschriften** ([Unterschreiben lassen](veldapp/laten-tekenen.md)), oder im Büro in der Registerkarte **Unterschriften** mit **Unterschreiben lassen** (zum Beispiel auf einem Tablet am Empfang).

1. Geben Sie den **Name des Unterzeichners** ein, wählen Sie die **Funktion** und gegebenenfalls die Partei, in deren Namen er unterschreibt.
2. Wählen Sie die **Klausel**: **Zum Empfang, ohne Anerkennung einer Haftung** (Standard), **Einverstanden** oder **Gesehen**. Die Erklärung steht in der Sprache der Akte dabei, mit den Feststellungen dieses Moments.
3. Lassen Sie unter **Unten unterschreiben** unterschreiben (**Neu unterschreiben** leert die Fläche) und klicken Sie auf **Unterschrift speichern**. Verweigert er, haken Sie **Verweigert die Unterschrift** an, geben den **Grund der Verweigerung** ein und klicken auf **Verweigerung speichern**.

Verlassen Sie die Seite, nachdem schon unterschrieben oder etwas eingegeben wurde, fragt Quaymark zuerst. Eine abgeschlossene Akte kann nicht mehr unterschrieben werden: die Seite sagt es oben.

![Unterschreiben lassen mit Erklärung und Feststellungen](images/dossier-tekenen-de.png "Unterschreiben lassen")

Eine Unterschrift wird nur hinzugefügt, nie geändert. Quaymark bewahrt, was unterschrieben wurde: die Erklärung und die Liste der Feststellungen dieses Moments (die **Momentaufnahme**, mit ihrem Fingerabdruck), das Bild der Unterschrift mit der Uhrzeit und, auf dem Gerät, die Position. Eine später hinzugefügte oder berichtigte Feststellung ändert eine gegebene Unterschrift nicht. In der Außendienst-App funktioniert es ohne Netz: die Unterschrift wird gesendet, sobald eine Verbindung besteht.

Die Registerkarte **Unterschriften** zeigt alle, mit dem Bild oder der Verweigerung. Unter **Feststellungen zum Zeitpunkt der Unterschrift** steht die Momentaufnahme, auch als Datei. Eine seither berichtigte Feststellung steht durchgestrichen, und **Seit der Unterzeichnung** zählt die berichtigten und die neuen: Dann bitten Sie vielleicht um eine neue Unterschrift. Quaymark rechnet den Fingerabdruck von Bild und Momentaufnahme nach; stimmt einer nicht mehr, erscheint eine rote Meldung. Zeigen Sie auf das Bild für Zeitpunkt, GPS-Position und Fingerabdruck. Im Bericht erscheinen sie mit der Markierung `{{handtekeningen}}` (siehe [Vorlagen](sjablonen.md)), und sie gehören zum Beweispaket.

![Unterschriften mit Kapitän und Terminal](images/dossier-handtekeningen-de.png "Die Registerkarte Unterschriften")

### Bordunterlagen

An Bord erfasst der Sachverständige den Stauplan, das Ladungsmanifest, das Logbuch, einen Lieferschein oder ein Zertifikat in der Außendienst-App, mit **Hinzufügen** auf der Karte **Bordunterlagen** ([An Bord erfassen](veldapp/aan-boord.md#bordunterlagen)). Er wählt die Art, fotografiert die Seiten, wählt ein PDF oder eine Datei vom Gerät oder nimmt ein kurzes Video auf (ein Foto oder PDF höchstens 50 MB, ein Video höchstens 200 MB). Jede Datei wird zum Beweis wie ein Foto: mit Zeit, Ort und Fingerabdruck (SHA-256) des Moments des Hinzufügens, und sie kommt auch ohne Netz in die Warteschlange.

Im Büro stehen sie auf der Registerkarte **Bordunterlagen**, mit der Art, wer und wann. Ein Foto zeigt eine Miniatur, ein PDF öffnet sich, ein Video spielt im Browser ab. Sie werden nie geändert oder gelöscht. Sie kommen nicht in den Fotoanhang des Berichts, wohl aber in das Beweispaket, mit ihrer Art im Manifest. Ein Dokument, das die Außendienst-App noch nicht vollständig geliefert hat, steht oben unter **Noch unterwegs von der Außendienst-App**.

Kam eine Unterlage per E-Mail, fügen Sie sie im Büro mit **Dokument hinzufügen** hinzu: Wählen Sie die Art, gegebenenfalls eine Beschreibung und die Dateien (Fotos der Seiten, ein PDF oder ein Video). Bis 50 MB pro Datei, ein Video bis 200 MB. Auch das ist ein Nachweis mit Fingerabdruck; Reiter, Beweispaket und Nachweisdaten vermerken **im Büro**. Zeigen Sie auf eine Datei für Zeitpunkt, GPS-Position und Fingerabdruck.

![Bordunterlagen von HQ-2026-0003: ein Stauplan und ein Ladungsmanifest](images/dossier-boorddocumenten-de.png "Bordunterlagen")

### Codes

Der Sachverständige scannt in der Außendienst-App Barcodes und QR-Codes: **Scannen** auf der Karte **Codes** ([An Bord erfassen](veldapp/aan-boord.md#codes)). Er wählt die Art (Container, Plombe, Probe oder anderer Code) und scannt mit der Kamera, lässt den Code aus einem Foto lesen oder tippt ihn ein. Er kann den Code mit einer Feststellung verknüpfen oder bei der Akte lassen. Ohne Netz wartet er auf dem Gerät.

- Eine **Containernummer** (ISO 6346) besteht aus 4 Buchstaben, der letzte U, J oder Z, und 7 Ziffern; die App schreibt sie in Großbuchstaben ohne Leerzeichen. Stimmt die Prüfziffer nicht, warnt die App, und der Sachverständige darf trotzdem speichern: Der Code erhält die Markierung **Stimmt nicht**.
- Wer einen gescannten Code korrigiert, macht daraus einen getippten Code: Die Spalte **Quelle** sagt ehrlich, wie er hereinkam.
- Im Büro geben Sie einen Code mit **Code hinzufügen** ein (zum Beispiel eine Containernummer aus einem Dokument): Art, Code und gegebenenfalls die Feststellung. Eine Containernummer wird sofort geprüft; eine falsche Prüfziffer warnt, Speichern ist möglich. Die Quelle lautet dann **Von Hand · im Büro**.
- Ein Code bei einer berichtigten Feststellung steht bei der neuen Fassung, im Reiter und im Bericht.

Im Büro zeigt die Registerkarte **Codes** jeden Code mit Art, Prüfziffer, Feststellung, Zeit, Quelle und wer ihn erfasst hat. Ein Code wird nie geändert oder gelöscht.

![Codes von HQ-2026-0003 mit Prüfziffer, Stimmt nicht und Quelle](images/dossier-codes-de.png "Codes")

Im Bericht stehen die Codes einer Feststellung in Klammern hinter ihrer Beschreibung; `{{codes}}` setzt die vollständige Tabelle in den Bericht (siehe [Vorlagen](sjablonen.md)). Im Beweispaket stehen sie in `codes/codes.csv` und `codes/codes.json`, jeder mit dem Fingerabdruck seiner Zeile.

### Bericht in einer anderen Sprache

Die Texte des Berichts gibt es **je Sprache**. Oben in der Registerkarte Bericht wählen Sie die Sprache des Berichts: Ein Klick auf eine Sprache ändert die Sprache der Akte und speichert sie. Ein Häkchen zeigt, welche Sprachen schon Text haben. Haben Sie noch ungespeicherten Text, speichern Sie zuerst die Abschnitte.

Gibt es in einer anderen Sprache schon Text, schlägt **Übersetzen aus …** je Abschnitt eine Übersetzung vor, neben dem Ausgangstext. Die Formatierung bleibt, und die Begriffe aus dem [Glossar](woordenlijst.md) des Büros gelten als feste Übersetzung. Wählen Sie je Abschnitt **Übernehmen**, **Am Ende hinzufügen** oder **Ignorieren**, dann **Abschnitte speichern**. Nichts kommt von selbst in den Bericht.

Das Übersetzen verwendet den KI-Schlüssel des Büros und fragt seine Zustimmung ab, wie der Berichtsentwurf. Nur die Abschnittstexte werden übersetzt: Feststellungen und Bemerkungen zur Checkliste bleiben in ihrer Ausgangssprache.

### Berichtsprüfung

Oben in der Registerkarte Bericht vergleicht der Block **Berichtsprüfung** den Bericht mit der Akte:

- **Zeiten**: Feststellungen oder Fotos außerhalb der Besichtigungstage (der Tag davor oder danach ist erlaubt), ein Schadensdatum nach der Besichtigung, und in der Zeitleiste ein Ende vor seinem Beginn oder ein Zeitpunkt in der Zukunft.
- **Schiff**: eine ungültige IMO-Nummer, oder ein anderer Schiffsname (m.v., MV, MT …) oder eine andere IMO-Nummer im Text eines Abschnitts.
- **Gewichte**: ein Gewicht in den Feldern oder im Text, das um mehr als 0,5 % von der Ladung aus dem Draft Survey abweicht.
- **Vollständigkeit**: Abschnitte, die die Vorlage zeigt, die aber leer sind (auch wenn sie in einer anderen Sprache Text haben), Pflichtfelder und Pflichtpunkte der Checkliste ohne Antwort, ein fehlendes Pflichtfoto, und bei einer verknüpften Akte Feststellungen ohne Beurteilung.

Die Prüfung verweigert nichts. Geben Sie mit Befunden heraus, zeigt das Fenster sie, und Sie kreuzen **Ich habe diese Befunde gesehen und gebe trotzdem heraus** an; die Befunde werden mit der Version festgehalten. **Erneut prüfen** führt die Prüfung erneut aus, zum Beispiel nach einer Korrektur.

### Bericht herausgeben und senden

**Bericht herausgeben** (Registerkarte Bericht, ab dem Status Berichterstellung) öffnet ein einziges Fenster mit allem, was das Herausgeben verlangt. Oben steht, was es verhindert (eine offene Stelle in einem Standardsatz, die Freigabe durch einen zweiten Sachverständigen, ein fehlendes Bild, nicht gespeicherte Abschnitte), alles auf einmal: Beheben Sie es und öffnen Sie das Fenster erneut. Sie wählen die **Berichtsart**: vorläufiger Bericht, Zwischenbericht oder Abschlussbericht; Quaymark schlägt die Art der vorigen Version vor, beim ersten Mal den Abschlussbericht. Bei einer Überarbeitung fragt das Fenster nach dem Grund, ohne angenommene Auftragsbestätigung nach einer Begründung und bei Befunden der Prüfung nach dem Häkchen, dass Sie sie gesehen haben. Hat die Außendienst-App noch ein Foto oder Dokument unterwegs, sagt das Fenster es ebenfalls. Das Herausgeben legt den Bericht als Version 1 fest, mit seinem Fingerabdruck (SHA-256): Er ändert sich danach nie mehr. Korrigieren = **Neue Version herausgeben**. Die Art steht in der Liste der Versionen, im Namen des PDF, im Betreff der E-Mail und im Auftraggeberportal; im Bericht selbst fügen Sie das Feld **RapportSoort** ein (siehe [Vorlagen](sjablonen.md)). **Senden** schickt eine herausgegebene Version als PDF an den Auftraggeber und, wenn Sie möchten, an andere Parteien; jede Mail wird im Journal gespeichert (siehe [Bericht senden](#bericht-senden)). Ist die Version unterschrieben, wird das unterschriebene PDF angehängt, wie im Auftraggeberportal; das Fenster sagt, welches PDF hinausgeht, und warnt, wenn Sie eine durch eine neuere ersetzte Version senden. Speichern Sie zuerst die Abschnitte: Eine Version übernimmt nur gespeicherten Text.

### Bericht senden

**Senden** steht bei jeder Version unter **Herausgegebene Versionen** (Registerkarte **Bericht**, Teil **Ausgabe**). Im Fenster steht der Auftraggeber schon unter **Empfänger**.

- **Aus der Akte …** fügt eine Partei der Akte hinzu: mit der Adresse ihres Ansprechpartners, sonst mit der der Beziehung.
- **Empfänger hinzufügen** fügt eine leere Zeile für eine andere Adresse hinzu.

Höchstens 10 Empfänger auf einmal. Steht eine Adresse zweimal darin, erhält sie eine Mail.

Jeder Empfänger erhält eine eigene Mail, mit demselben Betreff, demselben Text und demselben PDF: Niemand sieht die anderen Adressen. Klappt es bei einem Empfänger nicht, etwa wegen einer ungültigen Adresse, gehen die anderen Mails trotzdem hinaus. Das Fenster bleibt dann offen, nur mit denen, die nichts erhalten haben, und mit dem Grund darunter: Korrigieren Sie die Adresse und klicken Sie erneut auf **Senden**, ohne jemandem zweimal zu mailen.

Die Spalte **Versendet** zeigt pro Empfänger, wie es um seine Mail steht: **In der Warteschlange**, **Versendet**, **Verzögert**, **Zugestellt**, **Abgewiesen** (mit dem Grund darunter), **Fehlgeschlagen** oder **Zurückgehalten** (Ihr Büro darf noch nicht nach außen mailen). Quaymark fragt das bei ADM One jedes Mal ab, wenn Sie die Registerkarte öffnen; **Status aktualisieren** fragt erneut. Antwortet ADM One nicht, steht dort **Status unbekannt**.

### Bericht unterschreiben lassen

Hat Ihr Büro einen OKSign-Vertrag in ADM One, lassen Sie eine herausgegebene Version qualifiziert unterschreiben, mit eID oder itsme. Das geschieht im Teil **Unterzeichnung (OKSign)** der Registerkarte **Bericht**.

1. Klicken Sie bei der Version auf **Unterschreiben lassen**. Der Sachverständige der Akte unterschreibt; bei einer Besichtigungsart mit Vier-Augen-Prinzip unterschreibt auch, wer den Bericht freigegeben hat.
2. Geben Sie für jeden Unterzeichner die Handynummer ein (OKSign verlangt sie; Quaymark merkt sie sich für das nächste Mal) und klicken Sie auf **An OKSign senden**.
3. Jeder Unterzeichner sieht bei der Version seine eigene Schaltfläche **Jetzt unterschreiben**. Sie öffnet die Unterschriftsseite von OKSign.
4. Sobald alle unterschrieben haben, kommt die unterschriebene Version von selbst herein (jede Viertelstunde, oder sofort mit **Aktualisieren**). Die Version steht dann auf **Unterschrieben**, mit **Unterschriebenes PDF**.

![Unterzeichnung mit Unterschrieben und Unterschreiben lassen](images/rapport-ondertekening-de.png "Unterzeichnung")

Die herausgegebene Version selbst ändert sich nicht. Quaymark fügt am Ende ein Unterschriftsblatt mit der Aktennummer, der Version und dem Fingerabdruck (SHA-256) dieser Version hinzu und lässt das Ganze unterschreiben. Das unterschriebene PDF erhält seinen eigenen Fingerabdruck und gehört zum Beweispaket. Solange nicht alle unterschrieben haben, können Sie die Anfrage **Zurückziehen**; danach können Sie erneut unterschreiben lassen.

Was der Auftraggeber im Auftraggeberportal sieht, bestimmt die Einstellung **Bericht erst nach der Unterzeichnung über OKSign im Portal** in den [Firmendaten](bureaugegevens.md): aus, dann sieht er jede herausgegebene Version sofort, und die unterschriebene, sobald es sie gibt. An, erst wenn sie unterschrieben ist, und erst dann erhält er auch die Benachrichtigung.

### Vier-Augen-Prinzip

Bei einer Besichtigungsart mit angehaktem **Vier-Augen-Prinzip** (siehe [Besichtigungsarten](soorten-survey.md)) lässt sich ein Bericht erst herausgeben, nachdem ein zweiter Sachverständiger ihn freigegeben hat. Die Registerkarte Bericht zeigt dann den Block **Vier-Augen-Prinzip**.

![Vier-Augen-Prinzip im Bericht von ZB-2026-0002, mit Prüfung angefordert von Demo Surveyor](images/dossier-vier-ogen-de.png "Vier-Augen-Prinzip")

- **Prüfung anfordern** legt den Bericht einem Kollegen vor, auf Wunsch mit einem Hinweis. Auf dem Startbildschirm steht er dann unter **Wartet auf Prüfung**.
- Freigeben darf ein Kollege mit dem Recht, Berichte herauszugeben, aber nicht der Sachverständige der Akte und nicht, wer die Prüfung angefordert hat. Er sieht die **Vorschau (PDF)** an und wählt **Freigeben** oder **Zurückweisen** mit dem, was geändert werden muss.
- Eine Freigabe gilt für den Bericht, wie er in diesem Moment war. Ändert sich danach etwas, das in den Bericht kommt (ein Abschnittstext, ein Feld, ein ausgeblendetes Foto, die Vorlage), verfällt sie, und Sie fordern erneut eine Prüfung an. Der Block sagt es, und **Bericht herausgeben** erscheint erst nach einer neuen Freigabe wieder.
- Jeder Schritt bleibt erhalten, mit wer, wann und dem Fingerabdruck des freigegebenen oder zurückgewiesenen Inhalts.

### Entwurf vorschlagen

**Entwurf vorschlagen** (Registerkarte Bericht) lässt die KI je Abschnitt einen Vorschlag aus den Daten der Akte schreiben: Feststellungen, Checkliste, Felder, Umstände und Sprachnotizen. Jeder Vorschlag steht unter seinem Abschnitt; Sie wählen **Übernehmen**, **Am Ende hinzufügen** oder **Ignorieren** und speichern dann wie gewohnt. Es läuft über den KI-Schlüssel Ihres Büros und nur, wenn der Administrator es im ADM One-Portal erlaubt.

Zwei Dinge werden übermittelt, damit der Vorschlag genauer wird:

- **Die Fotos der Fotoanlage**, mit ihrer Nummer (höchstens 40). Die KI beschreibt nur, was deutlich zu sehen ist, und darf auf ein Foto verweisen, zum Beispiel „(Foto 3)“. Ausgeblendete Fotos und Bordunterlagen werden nicht übermittelt. Dafür muss der Administrator in ADM One auch **Scans, Fotos und PDFs** erlauben; sonst entsteht der Vorschlag ohne Fotos, und die Registerkarte Bericht sagt das.
- **Ihre früheren Berichte** derselben Besichtigungsart und für denselben Auftraggeber (ohne Auftraggeber: keine): die Abschnitte der letzten drei ausgestellten Berichte, nur als Beispiel für Stil und Aufbau. Die KI übernimmt daraus keine Fakten.

Unter der Schaltfläche steht, worauf sich der Vorschlag stützte. Ihr eigener Text in den Abschnitten wird nicht übermittelt.

### Sprachnotizen

An Bord sprechen Sie eine Notiz ein, statt sie zu tippen. Tippen Sie in der Außendienst-App auf **Diktieren** auf der Karte **Notizen** ([An Bord erfassen](veldapp/aan-boord.md#sprachnotizen)): Das Gerät schreibt die Sprache sofort um. Wählen Sie die Sprache, in der Sie sprechen, und auf Wunsch den Abschnitt des Berichts. Korrigieren Sie danach den Text und speichern Sie. Ohne Verbindung wartet die Notiz auf dem Gerät, wie eine Feststellung. Nur der Text geht an Quaymark, mit Uhrzeit und Ort der Aufnahme; der Ton wird nicht gespeichert. Die Karte **Notizen** in der Außendienst-App zeigt auch, was schon gesendet ist.

Im Büro stehen die Notizen in der Registerkarte **Bericht**, über den Abschnitten.

![Sprachnotizen von HQ-2026-0003 mit einer Notiz auf Englisch und einer auf Niederländisch](images/dossier-spraaknotities-de.png "Sprachnotizen")

- **Abschnitt**: die Wahl des Sachverständigen, ein Vorschlag der KI oder Ihre eigene Wahl. Sie können ihn jederzeit ändern.
- **Zum Abschnitt hinzufügen** setzt den Text ans Ende dieses Abschnitts. Erst nach **Abschnitte speichern** steht er im Bericht, und die Notiz erhält den Vermerk *Hinzugefügt*.
- **Notizen vorbereiten (KI)** schlägt für Notizen ohne Abschnitt einen vor und übersetzt in die Berichtssprache, was in einer anderen Sprache ist. Die Übersetzung steht unter dem Original; **Zum Abschnitt hinzufügen** nimmt dann die Übersetzung. Ohne KI können Sie **Original hinzufügen**.

Die Notizen fließen auch in **Entwurf vorschlagen** ein und kommen ins Beweispaket, mit dem Fingerabdruck des Textes.

### Vergleich mit einer vorigen Akte

Ist die Akte mit einer vorigen Akte **verknüpft** (z. B. die On-Hire zu einer Off-Hire), zeigt die Registerkarte Feststellungen je Ort, was jene Akte dort festgestellt hat. Geben Sie je Feststellung Ihre Beurteilung: **Bestand bereits** oder **Neu**. Der Bericht zeigt den Vergleich je Ort an Bord, mit den Fotonummern und Ihrer Beurteilung; ohne Beurteilung steht nichts dabei.

![Feststellungen von ZB-2026-0002 gegenüber ZB-2026-0001 mit Bestand bereits und Neu](images/dossier-vergelijking-de.png "Der Vergleich mit einer vorigen Akte")

### Schreiben und Bescheinigungen

**Neues Schreiben** und **Neue Bescheinigung** (Registerkarte Bericht) erstellen ein Standardschreiben oder eine Bescheinigung in der Sprache der Akte. **Vorschau (PDF)** zeigt es zuerst; **Herausgeben** legt es mit seinem Fingerabdruck fest. Eine Bescheinigung erhält dann eine Nummer aus der Reihe der Niederlassung (C-HQ-2026-0001). Ersetzen Sie in einem Schreiben jedes Feld in [eckigen Klammern]: sonst ist Herausgeben nicht möglich.

Wählen Sie oben eine andere Art, füllt Quaymark Betreff, Text und Ladung neu aus; Datum und Empfänger bleiben. Haben Sie selbst etwas geschrieben oder geändert, fragt Quaymark zuerst, ob es verloren gehen darf. Ein Zertifikat ist erst ab dem Status In Bearbeitung möglich: steht die Akte noch auf Neu oder Geplant, sagt der Bildschirm das oben, und die Vorschau ist schon möglich. Eine eingetippte Menge erhält die Schreibweise der Akte (12,500 auf Englisch, 12.500 auf Deutsch).

Es gibt drei Schreiben und fünf Bescheinigungen. Jede Bescheinigung hat ihre eigenen Zeilen:

- **Mengenbescheinigung**, **Gewichtsbescheinigung** und **On-Hire-/Off-Hire-Bescheinigung**: eine Beschreibung, eine Menge und eine Einheit. Ein ausgefülltes Zahlenfeld der Akte übernehmen Sie mit **Aus einem Feld der Akte übernehmen**. Bei einer Bunkerbesichtigung übernimmt **Aus der Bunkerbesichtigung** die gelieferte Menge je Produkt.
- **Bescheinigung über die Laderaumbesichtigung**: je Laderaum eine **Feststellung** und das **Urteil**: geeignet oder nicht geeignet für die Übernahme der angegebenen Ladung. Das Urteil ist nie vorausgefüllt. Auf dieser Bescheinigung wird die Notice of Readiness (NOR) des Kapitäns angenommen oder abgelehnt.
- **Qualitätsbescheinigung**: die Ergebnisse einer Analyse, mit je Zeile **Parameter**, **Methode**, **Ergebnis**, **Einheit** und **Spezifikation** (der Grenzwert). Darüber tragen Sie die **Probenahme** (wo und wann), das **Labor** und den **Laborbericht** ein.

![Protestschreiben zu HQ-2026-0003 mit Vorschau (PDF) und Herausgeben](images/dossier-brief-de.png "Ein neues Schreiben")

Steht eine Menge in einer anderen Einheit, als der Kunde verlangt, zum Beispiel in metrischen Tonnen, während die Charterpartie Long Tons verwendet, rechnet **Umrechnen** (unter **⋯** neben der Zeile) sie um (Tonne, Kilogramm, Long Ton, Short Ton, Kubikmeter, Liter, Barrel). Von Volumen in Gewicht fragt Quaymark nach der Dichte. Die umgerechnete Menge kommt als neue Zeile unter die ursprüngliche.

### Schaden

Die Registerkarte **Schaden** begleitet eine Schadensakte: die **Ansprüche** und die **Schadenschätzung**.

![Schaden von HQ-2026-0003 mit Ansprüche, Schadenschätzung, Empfohlene Reserve und Einigung festhalten](images/dossier-schade-de.png "Schaden")

- Eine Akte kann **mehrere Ansprüche** haben, zum Beispiel einen beim Kaskoversicherer und einen beim P&I-Club. **Anspruch hinzufügen** öffnet eine eigene Seite mit dem Versicherer oder P&I-Club, der Policen- und Anspruchsnummer, dem Meldedatum und dem geforderten, anerkannten und ausgezahlten Betrag. Anerkannt darf nicht höher sein als gefordert, ausgezahlt nicht höher als anerkannt. Bei einem neuen Anspruch sind Versicherer und P&I-Club schon ausgefüllt, wenn die Akte eine Partei mit dieser Rolle hat, oder einen Auftraggeber mit dieser Rolle.
- **Status ändern** (rechts oben beim Verlauf) fügt dem **Verlauf** einen Schritt hinzu: gemeldet, in Bearbeitung, anerkannt, bestritten, erledigt oder abgelehnt, mit Datum und Bemerkung. Ein Schritt bleibt erhalten; erledigt oder abgelehnt setzt auch das Erledigungsdatum. Der aktuelle Status steht nicht in der Auswahl. Ein Anspruch mit Verlauf lässt sich nicht mehr löschen: die Schaltfläche **Löschen** verschwindet dann (setzen Sie den Anspruch auf abgelehnt).
- Die **Schadenschätzung** besteht aus Posten: Beschreibung, Kategorie (Reparatur, Ersatz, Arbeit, Dritte, Andere), Reparaturbetrieb, Angebotsnummer und das Angebot als Anhang der Akte (fügen Sie es zuerst den Dokumenten hinzu; **Ansehen** öffnet es). Pro Posten der **geschätzte** und der **akzeptierte** Betrag und der **Abzug neu für alt** in Prozent. Netto = der akzeptierte Betrag (sonst der geschätzte) abzüglich des Abzugs. Beträge ohne MwSt., in der Währung der Akte. Unter der Schätzung stehen die Summen: geschätzt, akzeptiert oder geschätzt, Abzug neu für alt und netto.
- **Empfohlene Reserve**: Lassen Sie sie leer, gilt die Nettosumme.
- **Einigung festhalten** legt die Schätzung so fest, wie sie ist, mit wem die Einigung erzielt wurde (zum Beispiel Versicherer und Gegengutachter). Danach lässt sich kein Posten mehr hinzufügen oder ändern. **Einigung zurückziehen** erlaubt das wieder und fragt nach einem Grund; Einigung und Rücknahme bleiben beide erhalten.
- Im Bericht steht die Schätzung mit der Markierung `{{schadebegroting}}` (siehe [Vorlagen](sjablonen.md)).
- Bei einer **abgeschlossenen** oder **stornierten** Akte ist die Schadenschätzung festgelegt: keine Posten, Reserve oder Einigung mehr, bis Sie den Status der Akte zurücksetzen. Die **Ansprüche** bleiben änderbar, auch nach dem Abschluss: Die Verfolgung eines Anspruchs dauert oft Monate.

### Draft Survey

Bei einer Besichtigungsart mit angehaktem **Draft Survey** (siehe [Besichtigungsarten](soorten-survey.md)) erhält die Akte die Registerkarte **Draft Survey**: die Anfangsmessung (vor dem Laden oder Löschen) und die Endmessung (danach), nebeneinander, und das Gewicht der Ladung.

![Draft Survey von HQ-2026-0004 mit Anfangsmessung, Endmessung und Geladen](images/dossier-draft-de.png "Draft Survey")

Ein Klick auf **Anfangsmessung** oder **Endmessung** im Tabellenkopf öffnet die Seite dieser Messung. Geben Sie ein:

- das **Datum der Messung** (leer = der geplante Tag): Das Messgerät dieser Messung, zum Beispiel das Hydrometer, wird an diesem Tag geprüft;
- die sechs **Tiefgänge**: vorn, Mitte und achtern, an Backbord und Steuerbord;
- das **Schiff**: die LBP und die Abstände der Tiefgangsmarken zu den Loten (vorn und Mitte positiv, wenn die Marke hinter dem Lot oder Mittschiffs liegt, achtern positiv, wenn die Marke vor dem hinteren Lot liegt), und die **Kielplatte (mm)**, wenn sich die Tabellen des Schiffs auf den Konstruktionstiefgang (moulded draft) beziehen;
- das **Wasser**: die Dichte des Hafenwassers (Aräometer) und die Dichte, für die die Tabellen gelten (meist 1,025);
- die **hydrostatischen Werte**: Sobald die Tiefgänge eingegeben sind, zeigt Quaymark den mittleren Tiefgang (Quarter Mean; mit einer Kielplatte den Tiefgang nach Kielkorrektur), bei dem Sie aus den Tabellen des Schiffs die Verdrängung, TPC, LCF und den MTC einen halben Meter darüber und darunter ablesen. Übernehmen Sie den LCF so, wie die Tabelle ihn angibt, und wählen Sie bei **Gemessen von** mittschiffs oder das hintere Lot (AP) und, ab mittschiffs, bei **Positiv bedeutet** nach achtern oder nach vorn. Quaymark rechnet um und zeigt darunter, womit es rechnet; der Bericht zeigt den verwendeten LCF und, wenn er anders eingegeben wurde, auch den Wert aus der Tabelle;
- die **Abzüge**: Ballast, Frischwasser, Bunker, Schmieröl und Andere, in Tonnen; optional das Leerschiff, für die Konstante.

![Die Anfangsmessung von HQ-2026-0004 mit der Berechnung daneben](images/dossier-draft-meting-de.png "Eine Messung")

Die **Berechnung** daneben folgt jeder Änderung: die Tiefgänge an den Loten, der Trimm, die Durchbiegung, der Quarter Mean, die erste und zweite Trimmkorrektur, die Dichtekorrektur, die Abzüge und die Nettoverdrängung. Eine Endmessung übernimmt Schiff und Wasser von der Anfangsmessung. Der Unterschied der Nettoverdrängung zwischen Anfang und Ende ist das Gewicht der Ladung: geladen, wenn sie gestiegen, gelöscht, wenn sie gesunken ist.

**Draft Survey Report (PDF)** zeigt das Dokument; **Draft Survey Report herausgeben** (sobald beide Messungen vollständig sind) hält es mit seinem Fingerabdruck fest, bei den Schreiben und Bescheinigungen der Akte, und im Beweispaket. Das Dokument hat Platz für die Unterschrift des Kapitäns. Öffnen Sie danach eine Messung, meldet sie oben, dass der Bericht schon ausgegeben ist: geben Sie nach einer Änderung eine neue Version aus. Im Bericht steht der Draft Survey mit der Markierung `{{draftsurvey}}` (siehe [Vorlagen](sjablonen.md)).

Unter der Messung steht der Block **Messgeräte**: Wählen Sie das Aräometer, mit dem Sie die Dichte gemessen haben, und klicken Sie auf **Gerät wählen**. Quaymark speichert das Gerät mit der Kalibrierung, die am Tag der Messung galt (dem **Datum der Messung**, sonst dem geplanten Tag). War sie abgelaufen oder hatte das Gerät keine, erscheint eine Warnung; Quaymark lehnt nichts ab. Das Gerät steht im Bericht unter dem Draft Survey. → [Messgeräte](meetapparatuur.md#bei-einer-messung)

Jeder Zwischenschritt ist auf drei Dezimalen gerundet, und der nächste Schritt rechnet mit diesem gerundeten Wert, wie auf Papier: So ergibt sich jede Zeile aus der vorigen, und die Ladung ist genau die Differenz der beiden Nettoverdrängungen. Die Bemerkungen der Messungen stehen unter der Tabelle. Nach der Ausgabe zeigt der Reiter **Ausgegeben am** mit Datum, wer, PDF und Fingerabdruck; ändern Sie danach eine Messung, warnt er, dass der ausgegebene Bericht andere Zahlen hat.

### Eichaufnahme

Bei einer Besichtigungsart mit dem Haken **Eichaufnahme** (siehe [Besichtigungsarten](soorten-survey.md)) erhält die Akte die Registerkarte **Eichaufnahme**: die Ladung eines Binnenschiffs mit den Eichskalen und dem Eichschein des Schiffs bestimmen.

![Eichaufnahme von HQ-2026-0008 mit Vorher, Nachher und Geladen](images/dossier-ijkmeting-de.png "Eichaufnahme")

- Tragen Sie vor und nach dem Laden oder Löschen die **Eichskalen** in cm ein: vorne und achtern, an Backbord und Steuerbord. Mit der Mitte sind es sechs; die Mitte wird als Paar eingetragen oder gar nicht.
- Tragen Sie die **Dichte** des Wassers ein (der Eichschein gilt für Süßwasser, 1,000) und die **Abzüge**: Ballast, Frischwasser und Bunker, in Tonnen.
- **Speichern** speichert diese Messung. Die Tabelle darunter zeigt die mittlere Eintauchung, die Verdrängung laut Eichtabelle (zwischen zwei Zeilen anteilig berechnet), nach der Dichte, die Abzüge und das Nettogewicht, jedes Gewicht in Tonnen; die Bemerkungen der Messungen stehen darunter. Jede Messung hat ihre eigene Schaltfläche. Weicht Ihre Eingabe vom Gespeicherten ab, steht **Nicht gespeichert** bei der Messung; daneben steht, wann und von wem sie gespeichert wurde. Die mittlere Eintauchung wird auf einen Millimeter und jede Tonnage auf ein Kilogramm gerundet, und der nächste Schritt rechnet mit diesem gerundeten Wert, wie auf Papier.
- Der Unterschied zwischen vorher und nachher ist das Gewicht der Ladung: geladen, wenn es mehr wurde, gelöscht, wenn es weniger wurde.

Oben steht der Eichschein des Schiffs, mit einem Link zum Schiff. Hat das Schiff noch keinen Eichschein oder liegt die mittlere Eintauchung außerhalb der Eichtabelle, rechnet Quaymark nicht und sagt warum. Beim Speichern übernimmt eine Eichaufnahme den Eichschein des Schiffs und rechnet fortan damit. Erhält das Schiff später einen anderen Eichschein, bleibt die Eichaufnahme gleich und sagt das; in einer offenen Akte rechnet sie mit dem neuen, sobald Sie sie erneut speichern. Eine Eichaufnahme ohne Eichschein (gespeichert, als das Schiff noch keinen hatte) hat kein Gewicht, bis Sie sie erneut speichern. War der Eichschein am Tag der Eichaufnahme bereits abgelaufen, steht das bei der Eichaufnahme. Im Bericht erscheint die Eichaufnahme mit dem Platzhalter `{{ijkmeting}}` (siehe [Vorlagen](sjablonen.md)).

### Bunkerbesichtigung

Bei einer Besichtigungsart mit dem Haken **Bunkerbesichtigung** (siehe [Besichtigungsarten](soorten-survey.md)) erhält die Akte die Registerkarte **Bunker**. Sie peilen jeden Brennstofftank des Schiffes vor und nach dem Bunkern; Quaymark berechnet das Gewicht und vergleicht die Lieferung mit dem Lieferschein (BDN).

![Bunker von HQ-2026-0007 mit Produkt, Lieferschein (BDN) und Peilungen vorher und nachher](images/dossier-bunker-de.png "Bunker")

- **Peilungen vorher** und **Peilungen nachher** (bei einer offenen Akte, wenn Sie sie bearbeiten dürfen) öffnen eine Seite mit einer Zeile je Brennstofftank: Produkt, Methode (Peilung oder Leerraum), der gemessene Wert, die Trimm- und Krängungskorrektur aus der Tabelle, das **Volumen**, das Sie bei der korrigierten Peilung in der Peiltabelle ablesen, und die Temperatur. Die Tanks kommen vom Schiff (Registerkarte Laderäume und Tanks); einen fehlenden Tank fügen Sie dort hinzu.
- Die **Dichte bei 15 °C** kommt vom Lieferschein dieses Produkts. War der bereits an Bord befindliche Kraftstoff (das ROB) ein anderer, geben Sie auf dem Lieferschein auch die **Dichte ROB** ein: Sie gilt für die Peilungen vor der Lieferung. Die Registerkarte markiert die Dichte des ROB mit ᴿ und die des Lieferscheins mit ᴮ, und der Bericht nennt die verwendete ROB-Dichte. Weicht ein Tank ab (zum Beispiel ein eigener Laborwert), geben Sie sie bei diesem Tank ein: Sie geht immer vor.
- Quaymark berechnet je Tank den **VCF** nach ASTM D1250 Tabelle 54B, das Volumen bei 15 °C und das Gewicht in Luft (Volumen bei 15 °C × (Dichte − 0,0011)). Nutzen Sie einen VCF aus einer eigenen Tabelle, geben Sie ihn mit Grund ein; im Bericht erhält er ein Sternchen.
- **Speichern** fügt je geändertem Tank eine neue Peilung hinzu. Die vorige bleibt erhalten, mit wer und wann. Weist Quaymark einen Tank ab, bleiben die schon gespeicherten Tanks gespeichert; ein zweites **Speichern** fügt nur noch den abgewiesenen hinzu.
- Je Produkt zeigt die Registerkarte vorher, nachher und die **gelieferte** Menge, und gegenüber dem Lieferschein die Differenz in Tonnen und Prozent. Ist ein Tank nur zu einem Zeitpunkt gepeilt, sagt die Registerkarte es: Die gelieferte Menge stimmt dann für dieses Produkt nicht. Ist nichts hinzugekommen und gibt es keinen Lieferschein für das Produkt, steht dort **Keine Lieferung**, mit der kleinen Differenz daneben: Sie kommt von der Temperatur oder dem Verbrauch. Unter dem Lieferschein stehen die gültigen Peilungen in einer Tabelle, je Tank erst vorher und dann nachher.

![Bunkerbesichtigung · Nachher von HQ-2026-0007 mit Tank, Volumen (m³) und Temp. (°C)](images/dossier-bunker-peilingen-de.png "Peilungen")

Vor Ort peilt der Sachverständige in der Außendienst-App: Die Karte **Bunkerbesichtigung** der Akte zeigt die Tanks je Zeitpunkt ([An Bord erfassen](veldapp/aan-boord.md#bunkerbesichtigung)), mit einer Schätzung in Tonnen. Einen Tank, den das Schiff noch nicht hatte, fügt er dort hinzu. Ohne Verbindung warten die Peilungen auf dem Gerät.

Unter den Peilungen steht der Block **Messgeräte**, für **Peilungen vorher** und **Peilungen nachher**: Wählen Sie das Thermometer und das Peilband, mit denen Sie gepeilt haben. Quaymark speichert sie mit ihrer Kalibrierung am Tag dieser Peilungen; eine abgelaufene Kalibrierung gibt eine Warnung. Sie stehen im Bericht unter der Bunkerbesichtigung, und ihre Zertifikate kommen ins Beweispaket. → [Messgeräte](meetapparatuur.md#bei-einer-messung)

Im Bericht setzt `{{bunker}}` das Ergebnis und die Tabelle je Tank (siehe [Vorlagen](sjablonen.md)). Auf der **Mengenbescheinigung** übernimmt **Aus der Bunkerbesichtigung** die gelieferte Menge je Produkt.

### Zeitablauf

Die Registerkarte **Zeitablauf** ist das Statement of Facts der Akte: die Ereignisse des Hafenaufenthalts, in der Zeit der Niederlassung. Mit **Ereignis hinzufügen** wählen Sie den Zeitpunkt, das Ereignis (Ankunft auf Reede, NOR übergeben, NOR angenommen, NOR abgelehnt, festgemacht, Luken geöffnet, Beginn und Ende der Beladung oder Löschung, Unterbrechung, Wiederaufnahme, Luken geschlossen, Dokumente an Bord, Abfahrt oder andere) und eine Bemerkung. Ein Ereignis lässt sich nachträglich mit **Bearbeiten** oder **Löschen** unter **⋯** neben der Zeile ändern oder löschen; der Verlauf hält fest, wer was geändert hat.

![Zeitablauf von ZB-2026-0003 mit Ereignis hinzufügen, Von NOR bis Beginn und Statement of Facts ausstellen](images/dossier-tijdlijn-de.png "Der Zeitablauf")

Oben berechnen die Kacheln der Zusammenfassung: die Zeit von der NOR bis zum Beginn, die Dauer der Beladung oder Löschung, die Unterbrechungen (von einer Unterbrechung bis zu ihrer Wiederaufnahme), die Nettoarbeitszeit und die Liegezeit im Hafen. Fehlt ein Ereignis für eine Dauer, steht dort ein Strich, nicht null.

**Statement of Facts (PDF)** zeigt das Dokument in einem Fenster; **Statement of Facts ausstellen** legt es mit seinem Fingerabdruck fest, bei den Schreiben und Bescheinigungen der Akte, und im Beweispaket. Das Dokument hat Platz für die Unterschrift des Kapitäns. Nach der Ausgabe zeigt die Registerkarte **Ausgegeben am** mit Datum, Person, PDF und Fingerabdruck; ändern Sie danach ein Ereignis, warnt sie, dass das ausgegebene Statement of Facts andere Zeiten hat. Im Bericht steht der Zeitablauf mit der Markierung `{{tijdlijn}}` (siehe [Vorlagen](sjablonen.md)).

### Liegezeit

Die Registerkarte **Laytime** berechnet Liegezeit und Liegegeld aus dem Zeitablauf, nach den Bedingungen der Charterpartie:

- **Erlaubte Zeit**: eine feste Stundenzahl oder eine Menge geteilt durch eine Rate pro Tag. Hat die Akte einen Draft Survey, schlägt Quaymark die Menge vor.
- **Zählweise**: SHINC (jeder Tag zählt), SHEX (ohne Sonn- und Feiertage) oder SSHEX (auch ohne Samstage). Die Feiertage sind die des Landes des Hafens. Ein ausgenommener Tag zählt nicht, auch wenn gearbeitet wurde (even if used), es sei denn, Sie kreuzen **Sofern nicht benutzt** an. Die Tage zählen in der Zeitzone des Hafens (siehe [Häfen](havens.md)), sonst in der der Niederlassung. Ab der ersten Ausgabe des Berichts stehen die Feiertage fest: Eine Revision des Berichts und diese Registerkarte rechnen danach mit denselben Feiertagen, auch wenn sich die Liste später ändert. Die Registerkarte weist dann darauf hin.
- **Wochenende ab** (bei SHEX und SSHEX): ein eigenes Wochenende statt ganzer Kalendertage, zum Beispiel von Samstag 12:00 bis Montag 08:00 (Saturday afternoon excepted) oder ab Freitag 17:00. Wählen Sie den Tag und die Uhrzeit des Beginns und bei **Bis Montag um** die Uhrzeit des Endes (leer = 00:00). Es ersetzt den Samstag und den Sonntag; Feiertage bleiben ganze Tage. Das Kreuz kehrt zu ganzen Kalendertagen zurück.
- **Sofern nicht benutzt** (unless used, bei SHEX und SSHEX): ausgenommene Zeit, in der gearbeitet wurde, zählt trotzdem. Gearbeitet ist die Zeit zwischen dem ersten Beginn und dem letzten Ende des Ladens oder Löschens, außerhalb der Unterbrechungen der Zeitleiste, auch derer, die Sie mitzählen lassen. Die tatsächlich benutzte Zeit zählt; die Tabelle je Zeitraum zeigt sie als **Ausgenommen, gearbeitet**.
- **Beginn**: die NOR (übergeben oder angenommen) plus die Wartezeit in Stunden, oder ein Zeitpunkt, den Sie selbst eingeben. Steht im Zeitablauf eine **NOR abgelehnt**, zählt nur eine NOR danach; folgt keine, rechnet Quaymark nicht und verlangt eine neue NOR oder einen festen Beginn. Mit **Unless sooner commenced** beginnt die Laytime mit dem Beginn des Ladens oder Löschens, wenn dieser vor der NOR und der Wartezeit lag (auch ohne gültige NOR); das Ergebnis sagt es dann. Das Ende ist das letzte Ende des Ladens oder Löschens im Zeitablauf.
- **Unterbrechungen** aus dem Zeitablauf zählen nicht; markieren Sie, was trotzdem zählt.
- **Einmal Liegegeld, immer Liegegeld**: Nach der Liegezeit zählt jeder ausgenommene Tag als Liegegeld. Sie können es abwählen.
- **Liegegeld pro Tag** und **Despatch pro Tag** (leer = die Hälfte des Liegegelds), in der Währung Ihrer Wahl. **Despatch auf**: die eingesparte Arbeitszeit (working time saved, wie bisher) oder die gesamte eingesparte Zeit (all time saved: bis die Laytime abgelaufen wäre, ausgenommene Tage inbegriffen).

Das Ergebnis rechnet beim Tippen mit: erlaubt, verbraucht, Liegegeld oder Despatch mit dem Betrag, und eine Tabelle je Zeitraum mit dem Grund, warum er zählt oder nicht. **Speichern** legt die Bedingungen fest. Der Bericht rechnet mit den gespeicherten Bedingungen: Weicht Ihre Eingabe davon ab, steht **Nicht gespeichert** neben der Schaltfläche, und rechts, wann und von wem sie gespeichert wurden. Fehlt die NOR oder das Ende im Zeitablauf, sagt Quaymark es und rechnet nicht. Im Bericht erscheint die Liegezeit mit der Markierung `{{laytime}}` (siehe [Vorlagen](sjablonen.md)).

### Zeit und Kosten

In der Registerkarte **Zeit und Kosten** erfassen Sie die **Leistungen** (wer, von wann bis wann, in der Zeit der Niederlassung) und die **Kosten** (Reise, Unterkunft, Labor, Dritte) der Akte, mit dem Beleg aus den Anhängen. Kosten auf **Weiterberechnen** kommen auf die Rechnung. **Bearbeiten** und **Löschen** stehen unter **⋯** neben einer Zeile, die noch auf keiner Rechnung oder Abrechnung steht. **Rechnung vorschlagen** macht daraus einen Rechnungsentwurf; siehe [Rechnungen](facturen.md). Was auf einer Rechnung steht, steht fest. Die Spalte **Geschätzt (EUR)** ist eine Schätzung: Stunden × Stundensatz × Zuschlag (Wochenende, Nacht oder ein Feiertag des Landes der Niederlassung), wie die Rechnung rechnet; der Nachtzuschlag gilt nur für die Stunden in der Nacht, und die Spalte **Zuschlag** sagt dann, für wie viele Stunden; die Tarife stehen in EUR, und die Rechnung rechnet in die Währung der Akte um. Unten stehen die Summen; jede Rechnung zeigt ihre eigene Währung. Das Raster **Rechnungen**, **Rechnung vorschlagen** und die Spalte **Geschätzt (EUR)** sieht nur, wer Rechnungen ansehen darf; ohne dieses Recht zeigt die Registerkarte die Leistungen und die Kosten.

In der Außendienst-App erfasst der Sachverständige seine Zeit auf der Karte **Zeit** der Akte ([Zeit erfassen](veldapp/tijd.md)): **Uhr starten** mit einer Art der Arbeit (**An Bord**, **Reisezeit**, **Wartezeit**, **Berichterstellung**), und **Uhr stoppen** öffnet das Fenster, um Beginn und Ende zu prüfen, mit einer Bemerkung. **Zeit erfassen** tut dasselbe von Hand. Es läuft immer nur eine Uhr; sie läuft weiter, wenn die App geschlossen wird. Nach dem Speichern erscheint die Leistung hier, mit der Art in der Sprache der Akte als Beschreibung. Lief die Uhr mehr als 12 Stunden, fragt die App zuerst nach einer Prüfung.

![Zeit und Kosten von ZB-2026-0003 mit Rechnung vorschlagen, Leistungen und Kosten](images/dossier-tijd-kosten-de.png "Zeit und Kosten")

### Journal und Verlauf

Das **Journal** einer Akte hat die Registerkarten **Notizen**, **Aufgaben**, **Anhänge** und **Verlauf**. Der Verlauf zeigt, wer was wann geändert hat, mit dem alten und dem neuen Wert. Auch die Bestandteile der Akte stehen darin: Parteien, Zeitablauf, Eichaufnahme, Draft Survey, Laytime, Lieferscheine, Leistungen und Kosten. Bei einer solchen Änderung sagt die erste Zeile, **Bestandteil**, worum es geht, zum Beispiel *Eichaufnahme · Nachher*. Kam die Änderung aus der Außendienst-App, steht eine Zeile **Quelle**: *Außendienst-App* dabei. Das gilt für einen anderen Status, die Umstände und Anwesenden, eine Leistung, ein Ereignis im Zeitablauf und ein gewähltes Messgerät. Was im Büro geändert wird, erhält diese Zeile nicht. Von einer Aufnahme oder den Bedingungen einer Laytime sehen Sie nur, was sich geändert hat. Ein gelöschter Bestandteil bleibt sichtbar, mit *(gelöscht)*. Datum und Uhrzeit stehen in Ihrer eigenen Zeit.

### Beweispaket

**Beweispaket (ZIP)** liefert ein ZIP zur Prüfung ohne Quaymark: die Originalfotos des Geräts (auch ausgeblendete, mit Grund), ein Manifest, die herausgegebenen Berichte und ein LIESMICH mit den Befehlen (`shasum`, `certutil`). Jede Datei wird beim Packen nachgeprüft; stimmt eine nicht mehr, entsteht kein Paket. Der Fingerabdruck des Pakets steht danach in der Registerkarte und im Journal.

### Berichtsvorschau

**Bericht (PDF)** und **Bericht (Word)** erstellen den Bericht aus den gespeicherten Daten, mit der Berichtsvorlage dieser Besichtigungsart (sonst der allgemeinen) und in der Berichtssprache. Es ist eine Vorschau: Nichts wird gespeichert oder versendet. Speichern Sie zuerst, sonst fehlen Ihre letzten Änderungen.

### Kopieren

**Kopieren** legt eine neue Akte mit demselben Auftrag an (Schiff, Auftraggeber, Art, Hafen), ohne Feststellungen, Antworten und Besichtigungsdaten, und verknüpft sie mit dieser Akte. Die **Referenz des Auftraggebers** wird nicht übernommen: Jeder Auftrag erhält seine eigene Nummer vom Auftraggeber.

### Rechtlich sperren

**Rechtlich sperren** (nur der Administrator) hält eine Akte für einen Streitfall oder eine Forderung fest. Geben Sie eine Begründung an. Solange die Akte gesperrt ist, kann sie nicht in den Papierkorb, und ihre Dokumente, Anhänge, Notizen, Aufgaben und Parteien werden nicht gelöscht, ebenso wenig etwas aus ihren Berechnungen (Ereignisse des Zeitablaufs, Lieferscheine, Messungen, Laytime, verknüpfte Messgeräte), ihre Ansprüche und die Posten ihrer Schadenschätzung. Bearbeiten bleibt möglich. **Sperre aufheben** verlangt ebenfalls eine Begründung; das Fenster zeigt, wer wann gesperrt oder aufgehoben hat. Eine gesperrte Akte wird auch nach ihrer [Aufbewahrungsfrist](bewaartermijnen.md) nicht gelöscht.

### Löschen

**Löschen** verschiebt die Akte in den Papierkorb.

## Aus einem Dokument

Kommt der Auftrag per E-Mail oder als PDF, füllt Quaymark eine neue Akte vor. Das geht, wenn das Büro die Dokumentanalyse im ADM One-Portal aktiviert hat (KI, Dokumentanalyse); es läuft über den KI-Schlüssel des Büros.

1. Klicken Sie auf **Neue Akte**. Oben steht der Rahmen **Aus einem Dokument ausfüllen**.
2. Klicken Sie auf **Dokument lesen**. Wählen Sie eine Datei (PDF, JPEG, PNG oder WebP, höchstens 20 MB) oder fügen Sie den Text der E-Mail ein.
3. Klicken Sie auf **Dokument lesen**. Nach einigen Sekunden steht der Vorschlag im Formular: Besichtigungsart, Auftraggeber, Referenz, Schiff, Hafen, Terminal, geplanter Zeitpunkt (nur wenn der Auftrag einen Tag und eine Uhrzeit nennt), Beschreibung und Berichtssprache. Jedes ausgefüllte Feld erhält ein ✦ vor seinem Namen.
4. Prüfen Sie alles und klicken Sie auf **Speichern**. Erst dann entsteht die Akte. Das Dokument wird der Akte angehängt.

Was Quaymark nicht zuordnen konnte, steht im Rahmen:

- ein Auftraggeber, der nicht unter Ihren Beziehungen ist: Quaymark legt ihn nicht selbst an. Wählen Sie den Auftraggeber oder legen Sie die Beziehung zuerst an. → [Beziehungen](relaties.md)
- ein Schiff, das es noch nicht gibt: Es wird beim Speichern angelegt, mit dem gelesenen Namen und der IMO- oder ENI-Nummer. Hat Quaymark keine Nummer gelesen, geben Sie darunter die **Art** und die **IMO-Nummer** oder **ENI-Nummer** ein. **Nicht anlegen** lässt es weg; wählen Sie selbst ein Schiff, gilt dieses;
- ein Hafen, der nicht unter Ihren Häfen ist, oder ein gewünschter Tag ohne Uhrzeit.

Sobald Auftraggeber und Schiff gewählt sind, zeigt das Formular schon vor dem Speichern die möglichen Interessenkonflikte und welcher Tarif gilt (die Rahmenvereinbarung mit dem Auftraggeber, sonst die Tarife des Büros). Ist die Währung der Akte nicht der Euro, steht der Tarif in Euro mit dem Betrag in dieser Währung als Richtwert, wie in der [Auftragsbestätigung](opdrachtbevestiging.md). Das gilt für jede neue Akte. Den Tarif sieht nur, wer Rechnungen ansehen darf.

## Interessenkonflikte

Ein Sachverständiger darf nicht für beide Parteien tätig sein. Quaymark warnt oben in der Akte, wenn das Büro in einer anderen Akte mit **demselben Schiff** oder **derselben Anspruchs- oder Policennummer** für einen anderen Auftraggeber arbeitet und dieser Auftraggeber Partei in dieser Akte ist (oder Ihr Auftraggeber Partei in der anderen). Offene Akten zählen, ebenso in den letzten zwölf Monaten abgeschlossene; stornierte nicht.

- Die Kopfzeile zeigt dann **Interessenkonflikt?**, und oben in der Akte stehen die anderen Akten mit ihrem Auftraggeber.
- Liegt kein Konflikt vor, klicken Sie auf **Kein Konflikt** und erklären Sie warum (zum Beispiel: anderer Schaden, beide Parteien informiert). Das wird mit Ihrem Namen und der Uhrzeit gespeichert und kann nicht geändert werden. Es ist der Nachweis der Unabhängigkeit, den ein Auftraggeber oder eine Akkreditierung verlangen kann.
- Die Arbeit wird nicht blockiert: Die Warnung bleibt, bis sie begründet ist.
- Auch bei einer Anfrage aus dem Auftraggeberportal warnt Quaymark schon vor dem Annehmen. → [Anfragen](aanvragen.md#anfrage)

## Ansprüche

Der Bildschirm **Ansprüche** im Menü zeigt die Ansprüche aller Akten, mit Akte, Schiff, Versicherer, Beträgen und Status.

![Liste der Ansprüche mit Auch abgeschlossene](images/claims-de.png "Die Liste Ansprüche")

- Standardmäßig sehen Sie nur die **offenen** Ansprüche. Haken Sie **Auch abgeschlossene** an für erledigte und abgelehnte Ansprüche.
- Doppelklicken Sie auf eine Zeile, um den Anspruch zu öffnen. Der Link oben und **Abbrechen** bringen Sie zu dieser Liste zurück. Einen neuen Anspruch legen Sie in der Akte an, auf der Registerkarte **Schaden**.

## Siehe auch

- [Schiffe](schepen.md)
- [Beziehungen](relaties.md)
- [Vorlagen](sjablonen.md)
