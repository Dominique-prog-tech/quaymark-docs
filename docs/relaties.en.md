---
description: "All parties the firm works with, in one list: principals, shipowners, charterers, insurers, P&I clubs, terminals, agents, opposing surveyors, brokers and correspondents."
---

# Contacts

All parties the firm works with, in one list: principals, shipowners, charterers, insurers, P&I clubs, terminals, agents, opposing surveyors, brokers and correspondents.

## Opening the screen

In the menu on the left, click **Contacts**.

## The list

- The **Roles** column shows in which capacity a contact appears in your files; one contact can have several roles.
- The **Active** column shows whether a contact still appears in the choice lists; a dash means inactive.
- The **search box** searches name, role, city, country, company number, email and phone.
- Double-click a row to open the **record**; the arrow at the start of the row opens it in a new tab. **New contact** creates one.
- The **Journal** bar to the right of the list opens the journal of the row you are on: **Notes**, **Tasks**, **Attachments**, **Emails** and **History**, as on the record. Click another row once and the journal follows: no need to open the contact to see what has been noted on it. The arrow at the top closes it again.

![The Contacts list with their Roles and the New contact button](images/relaties-lijst-en.png "The Contacts list")

## Contact

The details of one contact.

![The contact Kaaimeeuw Rederij NV: Identity, Address and contact, and the Contact persons tab](images/relatie-en.png "A contact")

- **Identity**: kind (company or person), name, company or VAT number, roles, language, active and the **Payment term (days)** of this principal: every new invoice to the contact gets this term; empty = the firm's payment term. A company number occurs only once per country.
- **Look up in the CBE** fills in the name and address from the Belgian Crossroads Bank for Enterprises. This only works for Belgian companies.
- **Address and contact**: street, postcode, city, country, email, phone and a note. Quaymark does not save an email address that is not valid (for example a comma instead of a dot).
- **Email for invoices**: invoices and reminders go to this address. Empty = the ordinary email address.
- Set a contact you no longer use to **inactive**: it then disappears from the choice lists of new files, while older files keep showing it.

A saved contact has the **Contact persons** tab (name, position, email, phone, language; with **⋯** at the end of the row you edit or delete one, and deleting is permanent) and the journal with notes, tasks, attachments, emails and history. The **Emails** tab shows the quotations and payment reminders that were sent, with the address and the status at the recipient; it requires the right **View invoices**.

**Delete** moves the contact to the recycle bin. You restore it under **Administration**, **Recycle bin**, with **Restore**; by default only the administrator can do that. If you open a contact that is in the recycle bin (for example from an old file), the record says so at the top and it can only be viewed.

The **Survey files** tab shows the files in which the contact appears: as principal or as a party, with its **role** (principal, owner, P&I club …), newest first. A click on a row opens the file. The tab appears for those who may see files; a file in the recycle bin is not listed.

## Principal portal

A principal can follow their own files in the principal portal. To allow this, you give a contact person of the contact access. You only see the **Principal portal** tab on the record with the right **Grant and revoke access to the principal portal**. By default only the administrator has that right; they grant it under **Administration**, **Roles**.

- **Who**: a contact person with one email address. If the person is not listed yet, first add them on the **Contact persons** tab.
- **Invite**: choose the contact person and click **Invite**. The contact person receives an email, in their own language or otherwise that of the contact, with a link to choose a password. The link is valid for 7 days. At the first sign-in the contact person sets up two-step verification: without it, nobody gets into the portal.
- **Status**: *Invited* (no password yet), *Active* or *Disabled*, and whether two-step verification is on. **Invite again** sends a new link; the previous one expires.
- **Revoke access** is always possible. If the contact person is signed in at that moment, that session ends within five minutes. Both actions are under **⋯** at the end of the row. If the contact is in the recycle bin, you can no longer invite anyone; revoking access is still possible.
- **Email notifications to the portal users** is on by default: an email on a decision about a request, when a file is scheduled, moved or cancelled, when a quotation or a message from the firm is sent, and when a report, letter, certificate, invoice or credit note is issued. Turn it off here for this contact; each user can also turn it off. → [Requests](aanvragen.md#notifications-to-the-principal)

What the contact person sees in the portal:

- **My survey files**: the files in which this contact is the principal, with survey type, vessel, port (by name, as in the list of ports), their own reference, the status and when the work is scheduled. If the principal requested a date the firm has not confirmed yet, the file shows **Requested for** that date, **not confirmed yet**. Not a file in the recycle bin. At the top the principal searches by number, vessel, IMO or ENI number, port, their own reference or certificate number, and by the policy or claim number of a claim to which they are a party themselves. If Quaymark found the file by such a number, the number is shown. With **All** and **In progress** they choose whether closed and cancelled files are in the list; a search always covers all files. A label **New report** or **2 new messages** stays on the file until they open it; after 30 days **New report** disappears by itself.
- For each file, the **issued** report versions with their type (preliminary, interim or final) and the issued letters and certificates with their kind (for example Certificate of quantity), as PDF. Never a preview or a draft. Every file is first checked against its fingerprint. For a new version the portal shows which version it replaces and why. **Download** saves the PDF under a recognisable name, for example `HQ-2026-0003 v2 NOORDSTER.pdf`.
- **New instruction**: submit an instruction, with attachments. It reaches the firm as a request and appears under **My requests** until the firm decides. → [Requests](aanvragen.md)
- **My invoices**: the issued invoices and credit notes with this contact as customer, with their PDF; a credit note as negative, with the invoice it corrects. Not a draft. The portal does not show whether an invoice has been paid.
- **Analyses**: the findings from the reports on their files, counted by terminal, vessel, cargo, survey type, port, category or location. A file only counts with a report the principal can already see, and as that report stood. → [Analyses](analyses.md#in-the-principal-portal)
- Per file the **agreed date** for the report, if the framework agreement has a deadline; under **Analyses** also how many reports came on time.
- **Messages** at the bottom of a file: the conversation with the firm, with attachments. For a message from the firm, the contact person receives an email with a link. → [Messages](berichten.md#what-the-principal-sees)
- No surveyor, hours, expenses, findings or photos: those are in the report.

## Framework agreements

With a regular principal, a firm often agrees its own rates. You record them on the **Framework agreements** tab (visible with the right **View invoices**).

- **New framework agreement**: choose **Valid from** and optionally **Valid until**, and fill in a **fixed fee** or an **hourly rate** per survey type. Next to each field is what the firm charges without an agreement. An empty line follows the firm's rate card.
- Anything not in the agreement follows the [firm's rate card](tarieven.md), as do the weekend, public holiday and night surcharges.
- The **agreement's hourly rate takes precedence** over a surveyor's own hourly rate: the principal pays what was agreed, whichever surveyor goes.
- A file follows the agreement that applied on the **date of instruction**. So the rate of an ongoing file does not change when a new agreement starts.
- Two agreements of the same principal may not overlap.
- A **deadline** is the number of working days within which the first report must be issued, counted from the end of the planned inspection (if not scheduled: the date of instruction). Saturday, Sunday and the public holidays of the office's country do not count. The first line, **All survey types**, applies to the whole agreement; a deadline for a type takes precedence. An agreement may also have only a deadline, without its own rates.
- With a deadline, Quaymark shows when the report is due: [in the file list and on the file](dossiers.md#report-deadline), on the surveyor's bell, on the [dashboard](aan-de-slag.md) and in the [analyses](analyses.md#deadlines).
- The invoice proposal, the estimate on the **Time and expenses** tab and the dashboard calculate with the agreement. The invoice proposal also says so.
- Whoever manages the rates can change or delete an agreement, with **⋯** at the end of the row. For a contact in the recycle bin, the agreements can only be viewed.

## See also

- [Files](dossiers.md)
