---
description: "Die Besichtigungsarten, die das Büro anbietet. Ein neues Büro startet mit einem Katalog, den Sie anpassen oder ergänzen."
---

# Besichtigungsarten

Die Besichtigungsarten, die das Büro anbietet. Ein neues Büro startet mit einem Katalog, den Sie anpassen oder ergänzen.

## Bildschirm öffnen

Klicken Sie unten im Menü auf **Verwaltung** und dann auf die Kachel **Besichtigungsarten**.

## Die Liste

- Pro Art sehen Sie den Code, den Namen, die Anzahl **Felder** und **Checklistenpunkte**, die **Schifffahrt**, die Standard-Berichtssprache und ob die Art aktiv ist.
- Doppelklicken Sie auf eine Zeile, um die Art zu öffnen. **Neue Besichtigungsart** legt eine an.
- Eine Art kann nicht gelöscht werden, weil ältere Akten darauf verweisen. Setzen Sie eine Art, die Sie nicht mehr anbieten, auf **inaktiv**.
- **Besichtigungsarten für die Binnenschifffahrt hinzufügen** erscheint nur, wenn eine fehlt, mit der Anzahl in Klammern. Die Schaltfläche fügt die Arten für die Binnenschifffahrt hinzu, die es noch nicht gibt: Eichaufnahme, Wertgutachten, Schaden, On-Hire und Off-Hire. Was schon da ist, bleibt unverändert. Ein neues Büro hat sie von Anfang an. Damit die Eichaufnahme im Bericht erscheint, fügen Sie `{{ijkmeting}}` in Ihre Berichtsvorlage ein (siehe [Vorlagen](sjablonen.md)).

![Besichtigungsarten mit Neue Besichtigungsart](images/soorten-survey-de.png "Die Besichtigungsarten")

## Besichtigungsart

Eine Besichtigungsart: was in der Akte erfasst wird und was der Sachverständige vor Ort abarbeitet.

- **Allgemein**: Code, Reihenfolge in den Listen, aktiv, und der Name pro Sprache. Eine Sprache genügt: Ein leeres Feld zeigt in Grau den Text, der dann erscheint, und das ist die erste ausgefüllte Sprache. Der Code steht fest, sobald Akten diese Art verwenden, und solange es für diese Art eine eigene Berichtsvorlage gibt (wählen Sie bei dieser Vorlage zuerst **Löschen**).
- **Standard-Berichtssprache**: die Berichtssprache einer neuen Akte dieser Art. Mit **Sprache des Auftraggebers** folgt die Akte der Sprache ihres Auftraggebers, bis Sie in der Akte selbst eine Sprache wählen. Die Arten für die Binnenschifffahrt sind von Anfang an so eingestellt.
- **Vier-Augen-Prinzip**: Angehakt wird ein Bericht dieser Art erst nach der Freigabe durch einen zweiten Sachverständigen herausgegeben. Siehe [Akten](dossiers.md#vier-augen-prinzip).
- **Erforderliche Qualifikationen**: die Qualifikationen, die der Sachverständige gültig haben muss (zum Beispiel IIMS oder ADR). Planung und Akte warnen sonst. Siehe [Qualifikationen](bevoegdheden.md).
- **Aufbewahrungsfrist (Jahre)**: wie lange eine abgeschlossene Akte dieser Art aufbewahrt wird. Leer = die Frist des Landes der Niederlassung. Siehe [Aufbewahrungsfristen](bewaartermijnen.md).
- **Draft Survey**: Angehakt erhalten Akten dieser Art die Registerkarte Draft Survey mit Anfangs- und Endmessung. Siehe [Akten](dossiers.md#draft-survey).
- **Bunker Survey**: Angehakt erhalten Akten dieser Art die Registerkarte Bunker mit Peilungen vorher und nachher, dem Lieferschein und der Berechnung in Tonnen. Siehe [Akten](dossiers.md#bunker-survey).
- **Eichaufnahme**: Angehakt erhalten Akten dieser Art die Registerkarte Eichaufnahme mit den Eichskalen vorher und nachher und dem Eichschein des Binnenschiffs. Siehe [Akten](dossiers.md#eichaufnahme).
- **Schifffahrt**: See-, Binnenschifffahrt oder beide. In einer Akte stehen die zum Schiff passenden Arten oben, und die Akte warnt bei einer Art für die andere Schifffahrt. Sie lehnt nicht ab.
- **Skala der Checkliste**: **in Ordnung / nicht in Ordnung / entfällt** für eine Kontrolle, oder ein **Zustand** (gut / befriedigend / mangelhaft / schlecht / entfällt) für eine Zustandsbesichtigung. Bestehende Antworten bleiben, wie sie gegeben wurden.
- **Felder**: die Daten, die eine Akte dieser Art zusätzlich zu den festen Feldern erhält. Ein Feld hat einen **Schlüssel** (Kleinbuchstaben, Ziffern und _, nach dem Speichern fest, weil Akten ihre Werte darunter speichern), eine Art (Text, Zahl, Datum, Ja/Nein, Auswahl oder Tabelle), eine Bezeichnung pro Sprache, eine Einheit und ob es Pflicht ist. Bei einer **Auswahl** geben Sie eine Möglichkeit pro Zeile ein, mit den Sprachen hintereinander: `aanvaring; abordage; collision; Kollision`. Der Bildschirm, der Bericht und die Außendienst-App zeigen die Auswahl in ihrer Sprache. Das erste Wort wird in der Akte gespeichert: Ändern Sie es nicht, wenn es schon Akten damit gibt. Eine **Tabelle** hat Spalten und gegebenenfalls feste Zeilen, zum Beispiel eine Zeile pro Laderaum. Steht *ruim*, *hold*, *cale* oder *laderaum* im Schlüssel, erhält die Tabelle in einer Akte eine Zeile pro Laderaum des Schiffs; mit *tank* oder *soute* eine Zeile pro Tank (siehe [Schiffe](schepen.md)). Ein Feld, für das eine Akte bereits einen Wert hat, können Sie nicht löschen; machen Sie es optional, wenn Sie es nicht mehr brauchen.
- **Checkliste**: die Punkte, die der Sachverständige vor Ort beantwortet, jeweils mit Schlüssel, Bezeichnung und ob eine Antwort oder ein Foto Pflicht ist. Der Link **Standardbefunde** öffnet je gespeichertem Punkt die üblichen Mängel, jeweils mit Befund, Empfehlung und Priorität. Eine Sprache genügt. Fehlt eine Sprache, zeigt die Spalte **Sprachen**, welche: Eine Akte in dieser Sprache erhält den Text der ersten ausgefüllten Sprache, auch im Bericht. Der Sachverständige fügt einen mit einem Tippen in seine Antwort ein; eine gegebene Antwort ändert sich nicht, wenn Sie sie später bearbeiten. Neue Punkte erhalten den Link nach **Speichern**.
- **Abschnitte**: die Textblöcke des Berichts (Einleitung, Befunde, Schlussfolgerung …). Der Sachverständige schreibt sie in der Registerkarte Bericht der Akte; eine Berichtsvorlage zeigt sie mit der Markierung in der Spalte daneben. Eine neue Besichtigungsart startet mit den fünf Standardabschnitten. Einen Abschnitt, unter dem eine laufende Akte dieser Art Text hat, können Sie nicht löschen: Behalten Sie ihn, bis diese Akten abgeschlossen sind, oder leeren Sie zuerst den Text.
- **Arbeitsanweisung** (eigene Registerkarte): was der Sachverständige bei dieser Art von Auftrag tut, ein Schritt pro Zeile. Eine Sprache genügt. Jede Akte dieser Art zeigt sie oben, in der Sprache des Benutzers, mit denselben Markierungen wie die [Standardtexte](standaardteksten.md) ausgefüllt.
- **Registerkarten** (eigene Registerkarte): welche Registerkarten eine Akte dieser Art zeigt. Feststellungen, Checkliste, Schaden, gemeinsame Besichtigung, Unterschriften, Bordunterlagen, Codes, Zeitleiste und Liegezeit lassen sich ausschalten; die Liegezeit wird aus der Zeitleiste berechnet und verschwindet mit ihr. Was schon darin stand, bleibt gespeichert (auch im Bericht und im Beweispaket) und kehrt zurück, sobald Sie es wieder einschalten.
- Unter **⋯** neben einem Feld, Punkt, Abschnitt oder Standardbefund: **Bearbeiten**, **Nach oben**, **Nach unten** und **Löschen**; ein Doppelklick öffnet es auch. Die Reihenfolge der Liste ist die der Akte, der Außendienst-App und des Berichts. Änderungen an Feldern, Checkliste und Abschnitten gelten erst nach **Speichern**; **Abbrechen** macht sie rückgängig.

![Standardbefunde mit Feststellung, Empfehlung und Priorität](images/standaardbevindingen-de.png "Standardbefunde")

Die Registerkarte **Verlauf** zeigt, wer was geändert hat.

## Siehe auch

- [Vorlagen](sjablonen.md)
- [Auswahllisten](categorieen-en-plaatsen.md)
