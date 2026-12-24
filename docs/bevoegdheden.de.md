---
description: "Die Zertifikate und Qualifikationen der Sachverständigen, mit Ablaufdatum, und welche eine Besichtigungsart verlangt."
---

# Qualifikationen

Die Zertifikate und Qualifikationen der Sachverständigen des Büros (zum Beispiel IIMS, ADR oder Gasfreiheitsbescheinigung), mit Ablaufdatum. Eine Besichtigungsart kann sie verlangen: Planung und Akte warnen dann, wenn der Sachverständige keine gültige hat.

## Bildschirm öffnen

Klicken Sie im Menü links auf **Qualifikationen**.

![Qualifikationen mit dem Status jeder Qualifikation und Qualifikationsarten](images/bevoegdheden-de.png "Qualifikationen")

## Die Liste

- Jede Zeile ist eine Qualifikation eines Sachverständigen: die Art, die Nummer, das Ausstellungs- und das Ablaufdatum.
- Der **Status** sagt, ob sie **gültig** ist, **bald abläuft** (innerhalb von 60 Tagen), **abgelaufen** oder **noch nicht gültig** ist (in der Zukunft ausgestellt). Ohne Ablaufdatum bleibt eine Qualifikation gültig. Hat der Sachverständige bereits eine neue gültige derselben Art, die länger läuft, steht die alte auf **ersetzt**.
- Haken Sie **Nur was innerhalb von 60 Tagen abläuft oder abgelaufen ist** an, um nur zu sehen, was Aufmerksamkeit braucht.
- Die Export-Schaltfläche lädt die Liste als Datei herunter.

## Hinzufügen und bearbeiten

Nur der Administrator des Büros fügt Qualifikationen hinzu, bearbeitet oder löscht sie. **Qualifikation hinzufügen** fragt nach dem Sachverständigen, der Art, der Nummer, dem Ausstellungsdatum, dem Ablaufdatum und einer Bemerkung. Ein Doppelklick auf eine Zeile öffnet sie; **Bearbeiten** und **Löschen** stehen auch unter **⋯** in der Zeile. Eine gelöschte Qualifikation geht in den Papierkorb (**Verwaltung**, **Papierkorb**), wo der Administrator sie wiederherstellen kann; der Verlauf hält fest, wer was geändert hat.

## Qualifikationsarten

Unter der Liste verwaltet der Administrator die **Arten** des Büros: einen Code (Kleinbuchstaben, Ziffern und _), den Namen pro Sprache (eine Sprache genügt), aktiv und die Reihenfolge. Der Code steht fest, sobald die Art gespeichert ist: Qualifikationen und Besichtigungsarten verweisen darauf. Einen Tippfehler beheben Sie mit einer neuen Art; setzen Sie die falsche auf inaktiv.

## Verlangt pro Besichtigungsart

Auf dem Datenblatt einer Besichtigungsart (siehe [Besichtigungsarten](soorten-survey.md)) wählen Sie die **erforderlichen Qualifikationen**. Hat der Sachverständige einer Akte am geplanten Tag (sonst heute) keine gültige, dann:

- zeigt die Akte eine Warnung unter dem Sachverständigen;
- wird der Block in der [Planung](planning.md) rot, mit dem Grund.

Quaymark verweigert nichts: Es warnt, wie bei einer Abwesenheit.

## Siehe auch

- [Planung](planning.md)
- [Besichtigungsarten](soorten-survey.md)
