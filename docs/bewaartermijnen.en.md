---
description: "How long the firm keeps a closed file, deleting a file permanently after its period, and clearing declined requests."
---

# Retention periods

How long the firm keeps a closed file, and what happens once that period has passed. Only the firm's administrator sees this screen.

## Opening the screen

At the bottom of the menu, click **Administration**, then the **Retention periods** tile.

![Retention periods with the period per country, Period passed, Declined requests and the Deletion register](images/bewaartermijnen-en.png "Retention periods")

## Period per country

The period runs from the day the file was **closed**. The country of the file's office determines how long. The default is 7 years for Belgium and the Netherlands and 10 years for France and Germany; any other country gets 10 years. Enter an **Own period (years)** and choose **Save** to change it; clearing it restores the default.

A survey type can have its own period, which then takes precedence (see [Survey types](soorten-survey.md)). If a file is reopened, its closing date lapses; when it is closed again, the period starts again.

## Period passed

The list shows the closed files whose period has passed, oldest first. A file under **legal hold** never appears there, nor does a file whose **linked file** is under legal hold, for example the on-hire of an off-hire (see [Files](dossiers.md)).

Nothing disappears by itself. Tick the files that may go and choose **Delete permanently**. Quaymark asks for confirmation and checks again at that moment that the period has really passed.

Deleting permanently removes the file with everything that belongs to it: findings, evidence and photos, reports, letters and certificates, the journal with notes, tasks, emails and attachments, the timeline, claims and the damage estimate. Their history goes too, including that of anything already deleted from the file earlier. This cannot be undone.

What remains:

- **invoices** and credit notes, with the time entries and expenses: they follow their own legal retention obligation;
- an attachment that is the **receipt of an expense**.

## Declined requests

A request you declined (from the principal portal or from the website) that did not become a file enters this list 12 months after it was declined. A request you have not decided on yet, or that you accepted, is never in it.

Here too, nothing disappears by itself: tick the requests and choose **Delete permanently**. Quaymark asks for confirmation and checks again that the period has passed. The request disappears with the requester's details, its attachments, the emails to the requester, the acceptance of your terms and its history. The requester's email address does not stay in the audit log either. This cannot be undone.

## Deletion register

For each deleted file the register keeps: the number, the survey type, the closing date, the period, when and by whom it was deleted, and the **fingerprint (SHA-256)** of each issued report. This makes it possible to show later which report existed, even though the file is gone. The register itself is never deleted.

## See also

- [Files](dossiers.md)
- [Survey types](soorten-survey.md)
