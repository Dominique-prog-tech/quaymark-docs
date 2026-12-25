---
description: "Die Planung pro Sachverständigen: Akten durch Ziehen einplanen, Abwesenheiten, Feiertage, Warnungen und Ihr eigener Kalender."
---

# Planung

Wer welche Akte bearbeitet, und wann: eine Spalte pro Sachverständigen, mit den Akten als Blöcke in der Zeit.

## Bildschirm öffnen

Klicken Sie im Menü links auf **Planung**. Sie sehen den heutigen Tag; oben rechts wählen Sie einen Tag, eine Arbeitswoche oder eine Woche, und mit den Pfeilen blättern Sie.

Planen und Abwesenheiten erfassen erfordert das Recht **Planen und Abwesenheiten erfassen**; wer nur **Planung ansehen** hat, kann nichts ändern. Diese Rechte regelt der Administrator unter **Verwaltung**, **Rollen**.

Die Planung aktualisiert sich jede Minute. Verschieben Sie eine Akte, die eine Kollegin oder ein Kollege inzwischen schon verschoben hat, geschieht nichts: Quaymark zeigt die neue Planung und bittet Sie, erneut zu ziehen, wenn Sie das noch möchten.

![Planung mit Zu planen, Abwesenheit hinzufügen und Demo Surveyor](images/planning-de.png "Die Planung")

## Zu planen

Links stehen die offenen Akten ohne Sachverständigen oder ohne Zeitpunkt, mit Nummer, Status, Besichtigungsart, Schiff, Hafen und Sachverständigem (wenn bereits gewählt) sowie dem Zeitpunkt, wenn er schon bekannt ist. Doppelklicken Sie auf eine Karte, um die Akte zu öffnen. Ab sechs Karten steht darüber ein Suchfeld: nach Nummer, Schiff, Besichtigungsart, Hafen oder Sachverständigem.

## Eine Akte einplanen

Ziehen Sie eine Karte aus **Zu planen** auf die Spalte eines Sachverständigen und die Uhrzeit, zu der die Arbeit beginnt. Die Akte erhält diesen Sachverständigen und diesen Zeitpunkt, und eine Akte mit Status **Neu** wird **Geplant**. Ein anderer Status bleibt, wie er ist.

Sie können den Zeitpunkt auch in der Akte selbst eintragen: **Geplant am** und **Geplant bis**.

## Verschieben und das Ende

- Verschieben Sie einen Block auf eine andere Uhrzeit, einen anderen Tag oder einen anderen Sachverständigen.
- Ziehen Sie einen Block länger, um das Ende zu ändern. Ohne Ende steht eine Akte zwei Stunden in der Planung.
- Klicken Sie auf einen Block für **Akte öffnen** oder **Zurück zu Zu planen**: Der Zeitpunkt entfällt, der Sachverständige bleibt, und eine Akte mit Status **Geplant** wird wieder **Neu**.

Jede Akte steht in der Zeit ihrer Niederlassung, wie in der Akte selbst.

Verfolgt der Auftraggeber seine Akten im Portal, erhält er zehn Minuten nach Ihrer letzten Änderung eine E-Mail zum geplanten Zeitpunkt. So können Sie noch verschieben: Er erhält höchstens eine E-Mail, mit dem Unterschied zum letzten Zeitpunkt, der ihm genannt wurde. Verschieben Sie eine Akte, nehmen Sie sie aus der Planung oder stornieren Sie sie, sagt die E-Mail auch das. → [Benachrichtigungen an den Auftraggeber](aanvragen.md#benachrichtigungen-an-den-auftraggeber)

Die Planung zeigt die Stunden von 06:00 bis 20:00. Enthalten die gezeigten Tage etwas Früheres oder Späteres, etwa ein Schiff, das nachts einläuft, oder einen Bereitschaftsdienst, zeigt sie diese Stunden dazu, in Grau; läuft es über Mitternacht, den ganzen Tag.

## Spalten

Jeder Benutzer des Büros hat eine Spalte. Mit **Spalten wählen** nehmen Sie Personen, die nie vor Ort sind, zum Beispiel die Verwaltung, aus der Planung. Das gilt für das ganze Büro. Steht doch ein Auftrag oder eine Bereitschaft auf ihrem Namen, erscheint die Spalte von selbst wieder.

Eine Akte einer Person, deren Konto deaktiviert ist, steht in der Spalte **Nicht zugewiesen**. Ziehen Sie sie in die Spalte einer Kollegin oder eines Kollegen.

## Abwesenheiten

**Abwesenheit hinzufügen** erfasst Urlaub, Krankheit, Schulung oder eine andere Abwesenheit, für einen Benutzer, von einem Tag bis einschließlich einem Tag. Sie steht oben in der Spalte dieses Benutzers. Klicken Sie darauf und wählen Sie **Abwesenheit bearbeiten**, um sie zu ändern oder zu löschen; eine gelöschte Abwesenheit steht im Papierkorb (**Verwaltung**, **Papierkorb**), mit dem Namen, der Art und den Tagen. Krankheit ist ein Gesundheitsdatum: Kollegen, die nicht planen, sehen nur **Abwesend**, ohne Bemerkung. Der Benutzer selbst und wer plant, sehen die Art und die Bemerkung.

Fallen auf diese Tage schon Aufträge, nennt eine Meldung oben sie nach dem Speichern. Ein Klick auf einen Auftrag zeigt seinen Tag.

## Feiertage

Die gesetzlichen Feiertage des Landes Ihrer Niederlassungen erscheinen von selbst, oben in jeder Spalte. Kennt Quaymark die Feiertage eines Landes nicht, sagt die Planung das über dem Kalender. Kommen sie später an, steht auch das dort, und die Planung ergänzt sich von selbst.

## Warnungen

Fällt eine Akte auf eine Abwesenheit des Sachverständigen, einen Feiertag oder eine andere Akte desselben Sachverständigen, ist das erlaubt: Ein Schiff wartet nicht auf das Ende eines Feiertags, und zwei kurze Aufträge im selben Hafen passen zusammen. Der Block wird dann rot, und die Planung sagt warum.

Verlangt die Besichtigungsart eine Qualifikation, die der Sachverständige an diesem Tag nicht gültig hat, warnt die Planung auf dieselbe Weise. Siehe [Qualifikationen](bevoegdheden.md).

Dieselben Warnungen erhalten Sie in der Akte selbst und beim Annehmen einer Anfrage, sobald Sie einen Sachverständigen und einen Termin wählen.

## Mein Kalender

Oben in der Planung steht der Block **Mein Kalender**. Damit übernehmen Sie Ihre eigenen geplanten Akten und Bereitschaften in Ihren Kalender bei Google oder Microsoft (Outlook).

1. Klicken Sie auf **Mit Google verbinden** oder **Mit Microsoft verbinden**.
2. Melden Sie sich an und erteilen Sie die Berechtigung. Danach kehren Sie automatisch zur Planung zurück.
3. In Ihrem Konto steht jetzt ein separater Kalender **Quaymark**.

Was er enthält:

- **Jede Akte, deren Sachverständiger Sie sind**, sobald sie einen Zeitpunkt hat, von **Geplant am** bis **Geplant bis** (ohne Endzeit zwei Stunden). Der Titel ist die Nummer und die Besichtigungsart; die Beschreibung nennt das Schiff, den Hafen und einen Link zur Akte. Auftraggeber und Beträge stehen nicht darin.
- **Ihre Bereitschaften**, mit der Niederlassung.
- Von einem Monat zurück bis zwölf Monate voraus. Eine abgeschlossene Akte bleibt; eine stornierte oder gelöschte Akte verschwindet.

Quaymark aktualisiert Ihren Kalender nach jeder Änderung in der Planung, an einer Akte oder bei den Bereitschaften. **Jetzt aktualisieren** tut es sofort. Es funktioniert nur in eine Richtung: Was Sie in Google oder Outlook an einem Termin von Quaymark ändern, kommt nicht zurück, und die nächste Aktualisierung stellt es wieder richtig.

Die Zeiten stehen in belgischer Zeit. Liegt eine Niederlassung in einer anderen Zeitzone, steht ihre Ortszeit in der Beschreibung.

Der Block warnt, wenn nur Sie etwas lösen können:

- **Berechtigung abgelaufen**: Verbinden Sie sich erneut mit der Schaltfläche in der Meldung. Bis dahin wird Ihr Kalender nicht aktualisiert.
- **Ihr Kalender würde leer**: Hatten Sie mindestens zehn Termine und plötzlich keinen mehr, überträgt Quaymark das erst nach Ihrer Bestätigung.

**Trennen** leert zuerst den Kalender Quaymark und trennt dann die Verbindung. Den leeren Kalender löschen Sie selbst in Google oder Outlook.

## In der Außendienst-App

Der Sachverständige sieht seine Planung in der Außendienst-App, auch ohne Netz: die ihm zugewiesenen offenen Akten, pro Tag (**Früher (noch offen)**, **Heute**, **Morgen**, **Diese Woche**, **Später**, **Nicht geplant**). Bei jeder Akte stehen das Zeitfenster in der Zeit der Niederlassung, das Schiff, der Hafen und das Terminal. **Navigieren** öffnet die Karten-App des Geräts auf Terminal und Hafen. → [Meine Akten in der Außendienst-App](veldapp/mijn-dossiers.md)

## Siehe auch

- [Akten](dossiers.md)
- [Wie plane ich eine Akte ein?](hoe/dossier-plannen.md)
