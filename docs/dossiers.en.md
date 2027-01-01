---
description: "The firm's work list: one row per instruction."
---

# Survey files

The firm's work list: one row per instruction.

## Opening the screen

In the menu on the left, click **Survey files**.

## The list

- The **Status** filter in the toolbar shows the **open** files by default; a status tile on the dashboard opens the list with that status. Choose **All** to include closed and cancelled files as well, or pick one status. **Report late or at risk** shows the files without a report whose deadline is about to pass or has passed; the **Deadlines** card on the dashboard opens the same list.
- The **Office** filter (only for a firm with more than one office) and the **Surveyor** filter narrow the list further. **Everyone** shows the files of all surveyors, **My survey files** the files on which you are the surveyor; you can also pick a colleague. When you open a file, the **Survey files** button at the top of the record brings you back to the same list, with the same choices (so does your browser's back button). The choices are part of the page address: a bookmark remembers them.
- The **Principal's reference** column shows the number the principal gave the instruction; the search box also finds a file by it.
- The **search box** searches all columns: number, survey type, vessel, principal, port, surveyor, schedule and status. It also searches the scanned codes, which are not shown as a column. A container number is also found with spaces.
- Double-click a row to open the **file**; the arrow at the start of the row opens it in a new tab. **New survey file** creates one.
- The **Journal** bar to the right of the list opens the journal of the row you are on: **Notes**, **Tasks**, **Attachments**, **Emails** and **History**, as in the file itself. Click another row once and the journal follows: no need to open the file to see what has been noted on it. The arrow at the top closes it again.
- The export button downloads the list as a file.
- The **Report due** column shows the date by which the report is due under the framework agreement, with its status. → [Report deadline](#report-deadline)

![The Survey files list with the Status choice and the New survey file button](images/dossiers-lijst-en.png "The Survey files list")

## File

One instruction: what was asked, where and when, and what the surveyor finds on site.

![File HQ-2026-0003 on the General tab, with Instruction, Place and schedule, Conditions and attendance](images/dossier-en.png "A file")

- **Instruction**: office, survey type, principal, surveyor, reference, date, **Report language** and, after the first save, the status. A new file starts at New; with a surveyor and a scheduled moment it becomes Scheduled by itself, and without them New again, as on the schedule. The **file number** (office code, year, sequence number) is assigned the first time you save; after that the office is fixed. The language follows the survey type, or the principal if the survey type is set that way.
- **Place and schedule**: vessel, port, terminal or berth, **Scheduled for** and **Scheduled until**, currency and description. The times are those of the office; if your firm has offices in more than one time zone, the zone appears after the label. If the surveyor is away at that time, if it is a public holiday or if it overlaps with another file, Quaymark warns; you can still save. If the file comes from a request in the principal portal, what the principal asked for appears under **Scheduled for** (**Requested by the principal**). If the file comes from an accepted quotation, the currency is fixed: the quotation amounts are in its currency.
- **Conditions and attendance**: **On board from** and **On board until**, weather, sea, visibility, berth and who attended the survey. **Add attendee** adds a person, with name, position and party. The days and times on board appear in the report as the date of the survey. If you leave them empty, the report takes the days of the findings, and without findings the schedule. **Linked file** refers to an earlier file of the same vessel, for example the on-hire for an off-hire. If you then choose another vessel, Quaymark removes that link and says so. This block appears after the first save.
- **Survey particulars**: the fields that belong to the chosen survey type; the block only appears if that type has its own fields. A required field must be filled in when you set the file to Reporting or close it. If the surveyor reports in the field app that the work on site is done and one is still empty, the top of this block shows which field you still have to fill in. Below a number you see how it appears **in the report**. A number with a single point or comma followed by exactly three digits (28.452) is ambiguous and is refused: write thousands without a sign (28452) and a decimal number with one more digit (28.4520). If you choose another survey type, the values of fields the new type does not know are lost when you save.

A saved file has these tabs: **Parties**, **Documents** (in folders, those of the vessel and the ship's documents), **Fieldwork** (findings, checklist, damage, joint survey, signatures and codes), **Calculations** (draft survey, gauging, bunkers, timeline and laytime: only what the survey type has), **Messages**, **Time and expenses**, **Report** and the **Journal** (notes, tasks, attachments, emails and history). A group shows its parts as small tabs below it. The firm chooses per survey type which tabs a file shows. → [Survey types](soorten-survey.md#survey-type)

**Parties**: the contacts with their role (owner, P&I club, opposing expert …) and their reference. **Add party** adds one; with **⋯** at the end of a row you edit the role and reference, or delete the party. For each party you can also choose a **contact person** from the contact persons of that contact (optional). The tab shows their name, email and phone; the report only shows their name, in brackets after the party. If the contact person is later removed from the contact, their name stays on the party, with *(deleted)*. If you then edit the party, the window says that they are no longer listed: choose another one or leave the field empty. On saving, they are removed from the party.

### Closed or cancelled

When you set a file to **Closed**, Quaymark first shows what is still open: no issued report, a report not sent to anyone yet, work not yet invoiced (with the estimated amount, as under [To invoice](facturen.md); if there is no rate today for the file's currency, Quaymark says the amount is unknown; without the right to view invoices you only see that there is work left to invoice, without an amount), open tasks in the journal, a signature still pending. You choose **Close anyway**, or **Cancel** to finish it first; the status then stays as it was. If you also changed something else on the record, save that first: closing only saves the status. If nothing is open, the file closes straight away.

A **closed** or **cancelled** file is locked. A box at the top says so, with the **Status**. The blocks of the **General** tab and the **Parties** can only be read, and **Request confirmation** and **Delete** are no longer there. If something still has to change, set the status back (for example to Reporting) and click **Save**: the file is then open again. Closing it again sets a new closing date, and every step is in the history.

The **Journal**, **Time and expenses**, the **claims** on the Damage tab and the **Report** tab remain available (the damage estimate does not): issuing a report is still possible for a closed file, and the language button on the Report tab changes the language of the report.

### Unsaved work

- If you leave a file with changes that are not saved yet, Quaymark asks first.
- If a colleague works on the same file at the same time, Quaymark only saves what you changed. What the other person changed is kept, and the message names it. If you both changed the same field, nothing is saved: note your change, reload the page and make it again.
- Quaymark keeps a draft every half minute of the report text, of a survey in the draft survey and of the soundings of the bunker survey. If your browser or connection dropped, the screen says when you come back that there is work you did not save. **Restore** puts it back, **Discard** removes it. A draft is not saved yet: click **Save** afterwards. Only you see your draft.
- **If the internet falters** while you type, Quaymark still passes on your text and figures as soon as the connection is back. If it is not certain that everything arrived, a bar at the top asks you to check what you typed in the last half minute. If you clicked a button in that time, the bar names it: check whether it happened, and if not, click again.

### Work instructions and operational status

- If the survey type has **work instructions**, they appear at the top of the file, with the file's data filled in (vessel, port, terminal …). What the file does not know appears between square brackets. → [Survey types](soorten-survey.md#survey-type)
- **Operational status**: where the instruction stands now, next to the work step: for example awaiting vessel, loading, discharging or on hold. It appears as a badge at the top, after the status in the list ("Reporting · Loading") and in the schedule. You manage the list under [Choice lists](categorieen-en-plaatsen.md).

### Report deadline

If the [framework agreement](relaties.md#framework-agreements) with the principal has a deadline, the top of the file shows **Report due** with the date and the status:

- **2 working days left**, **Today** or **1 working day late**, as long as there is no report. Orange from the last working day before, red when the deadline has passed.
- **On time** or **… late** as soon as the first report is issued.

The deadline runs from the end of the scheduled inspection, in working days without weekends and public holidays of the office's country. If you reschedule the file, the date moves with it. A closed or cancelled file without a report no longer has a deadline.

The file's **surveyor** gets a notification on the bell on the last working day before and when the deadline has passed. If Quaymark cannot fetch the public holidays, it counts without them and says so: the date then falls earlier, never later.

### Findings

A **finding** is added, never changed or deleted. You correct a mistake with **Correct** under **⋯** at the end of the row, with a reason: the old version stays visible, struck through. The new version keeps the number, the location and the time of the original. Its photos move with it, on screen and in the report. Pointing at a photo shows the time, GPS position and fingerprint (SHA-256) the device recorded when the photo was taken. If the device clock was ahead, the time of receipt counts and the device time is kept: the label **device clock was ahead** says so, with both times. This also applies to photos and the other items from the field app.

At **Recorded on**, fill in the day and time of the finding itself, not of typing it in. The field is required and cannot be in the future. If you enter it later, the moment of entry is shown below it. If the finding belongs to an item of the checklist, choose it at **Checklist item**.

If the field app started uploading a photo that has not fully arrived, **Still on its way from the field app** appears at the top: the file, how much has arrived, the surveyor with the device and when it started. The field app finishes it as soon as the device has a connection; a report issued in the meantime does not contain the photo.

If an upload at the office was interrupted, **Upload interrupted at the office. Add the file again.** appears. **Discard** removes that message.

A **closed** or **cancelled** file receives no more fieldwork: no findings, checklist answers, photos or signatures, not even from the field app. What is already there stays visible. The calculations (draft survey, barge gauging, bunker survey, timeline and laytime) can then only be viewed.

![The Findings tab per location on board, with Category, Severity, Description, photo and the New finding button](images/dossier-vaststellingen-en.png "Findings with their photo")

### Photos in the report

**Leave out of report** under **⋯** next to a photo removes it from the report's photo appendix, with a reason. The photo stays stored as evidence and gets the label **Not in report**; **Show in report again** puts it back. This is still possible in a closed file. Photos get a running number in the report, and the findings table lists those numbers. If a photo carries the label **Cannot go in the report**, it is in a format the report cannot show (HEIC, from an iPhone). Leave it out of the report and add it again as a JPEG.

### Photos added at the office

Working without the field app, you add the photos at the office to a finding: **Add photos** under **⋯** at the end of the row, or straight after **New finding**. JPEG and PNG only, up to 40 at a time. Quaymark looks at the content of the file: convert a HEIC or WebP photo first, changing its name is not enough. The window shows the progress. You can carry on working; just do not close the browser yet. A photo that is already with the finding is skipped.

- The **time taken** and the **GPS** come from the photo itself. The caption in the report then says "according to the camera".
- Without a time taken, the report says **uploaded on** with the moment of upload.
- These photos also get a fingerprint and are only ever added. They are weaker evidence than a photo from the field app, though: the time comes from the camera's clock.

### Annotating photos

**Annotate** under **⋯** next to a photo opens it large, with tools: **Arrow**, **Oval**, **Rectangle**, **Freehand**, **Text** and **Dimension** (a line with a label, for example 1.2 m), in red, yellow, white or black. For text and dimensions, first type the text in **Text or dimension**, then click or drag on the photo. **Undo** removes the last shape, **Clear all** all shapes.

![The Annotate page: the Arrow, Oval and Dimension buttons, and on the photo an arrow, an oval, a dimension and a text](images/foto-annoteren-en.png "Annotate")

**Save** creates a new version; the photo gets the label **annotated**. The original stays untouched: Quaymark keeps the shapes and draws its own image from them, with its own fingerprint. The report shows the annotated version; the caption says it is annotated and keeps the fingerprint of the original. **Back to original** puts the original photo back in the report; the annotation is kept as an earlier version. The evidence package contains the original and every version of the annotation, as an image and as shapes. If nothing changed, Save creates no version. If you leave with shapes that are not saved yet, Quaymark asks first. You then return to the tab you came from (Findings or Checklist).

### Checklist

The **checklist** shows the latest answer per item, by whom and when. The survey type sets the scale: **OK**, **Not OK** and **N/a** for an inspection, or a condition in four steps (**Good**, **Fair**, **Poor**, **Bad**, and **N/a**) for a condition survey. At the top you see how many items have a deficiency, per priority. You choose the answer with the buttons to the left of the item. A required item carries the label **Required**; if all items are required, this is shown once at the top.

A good answer is saved with one click. For a deficiency (**Not OK**, **Fair** or **Poor**) you fill in the **Finding**, the **Recommendation** and the **Priority**: **Immediate, before departure**, **Within 3 months**, **At the next maintenance** or **For information**. **Insert a standard finding** fills the three fields with a standard text of the survey type, in the language of the file; adjust them afterwards. **New finding** turns it into a finding. If you click an answer for another item while a finding is still open, that finding is saved as well.

Every answer is kept under **Previous answers**. On site, the surveyor answers in the field app, with the same scale and the same standard findings, and takes photos with an answered item ([The checklist](veldapp/checklist.md#a-photo-with-an-item)). The deficiencies appear in the report with the marker `{{aanbevelingen}}` (see [Templates](sjablonen.md)).

A second click on a good answer that is already there saves nothing; on a deficiency, it opens the finding so you can adjust it. If a finding already exists for the item, the deficiency shows it instead of **New finding**. The latest answer is the one given last, even if an answer from the field app arrives later.

The photos of an item appear below it, including those of a previous answer, and that is how they go into the report. With **⋯** next to a photo you leave it out of the report or annotate it, as for a finding. **Photo required** turns red while the photo is missing; an item set to **N/a** does not need a photo. At the office you add photos with **Add photos** under **⋯** at the end of the row.

![The Checklist tab with a condition per item and three deficiencies with their priority](images/dossier-checklist-en.png "The checklist")

### Report

The **Report** tab has four sub-tabs: **Text** (the sections), **Issue** (check, four-eyes review, versions and signing), **Letters and certificates** and **Evidence package**. On the **Text** sub-tab you write the text of the report per section, with simple formatting, and insert the firm's standard texts. **Save sections** saves them. If a colleague saved the same section in the meantime, their text appears below the editor and yours stays in the editor until you save again. A table pasted from Excel or Word stays a table. Quaymark removes a pasted image, with a message: add a photo to a finding instead. Next to it, **Preview (PDF)** shows the report in a window and **Report (Word)** downloads it as a Word file, each time with the saved text. Every page of that preview carries **DRAFT** diagonally (in the language of the report): it can never pass for an issued report, not even when someone forwards a single page. If the report template does not show a section, the tab says so.

![The Report tab with Letters and certificates, Evidence package and the sections Introduction and Method](images/dossier-rapport-en.png "The Report tab")

### Standard sentences and blanks

- A standard text with **Fill in automatically** is ready in an empty section when you open the tab, with the file's data filled in. It is not saved yet: fill in the blanks and choose **Save sections**. → [Standard texts](standaardteksten.md)
- Text between square brackets, like **[location]**, is a **blank**. While one remains in the report, it is not issued: the screen says in which section. A reference such as [1] does not count.

### Joint survey

On the **Joint survey** tab you record a joint survey: who attended on behalf of which party, and which findings you share.

![The Joint survey tab of HQ-2026-0003 with a joint survey, its attendees and the Record button](images/dossier-gezamenlijk-en.png "The Joint survey tab")

1. Click **New joint survey**. Fill in the date and time, in the office's time, as well as the place and a note.
2. Add the participants. **One per party** prepares a row for each party of the file; you fill in the name and position. Leave those who represented no one (the master, the firm) without a party. If someone did not attend after all, untick **Present**.
3. Choose the **shared findings**. The number is the one in the report. Save.
4. Back on the tab: **Record** creates the document *Joint survey statement*, with its fingerprint (SHA-256). It is listed with the documents of the file and goes into the evidence package. **Preview (PDF)** shows it first, without saving anything.

Clicking the title of a survey opens it for editing. Then each party of a participant who attended gives its position: **agreed**, **agreed with reservation** (with comments) or **not agreed**.

- **Send link** (under **⋯** next to the party) sends the party a link (via ADM One). It reads the joint survey statement, chooses its position and confirms with its name and a tick box. The answer appears on the tab and in the journal by itself. If the email does not go out, you see the reason, and **not sent** is shown after the address of that party. **New link** sends a new link. If it shows **Not certain if sent**, click **New link** and keep the same address: the same link is sent again, and if the email had already been sent, the party does not get a second one. If a party answers **not agreed** without an explanation, the tab tells you to ask them why.
- **Record answer** (also under **⋯**) records an answer the firm received otherwise, for example on the signed paper version. Fill in who answered and choose the position; with a reservation, the comments are required. At **Signed version (pdf or photo)** you add the signed document, up to 15 MB.

If you change the survey after recording it, click **Record a new version**. Until then, **Send link** and **Record answer** refuse, and once the new version is recorded, a link to the previous version no longer works. An answer belongs to the version the party saw: for a new version it answers again. The tab says so while the survey differs from the last recorded version, and the positions follow the parties of that version. If a shared finding was corrected, **Record** refuses until you save the new version under **Edit**; it is already ticked there. A closed or cancelled file gets no new joint survey and none is changed; recording, sending links and registering positions remain possible.

### Signatures

On site, the surveyor has the master, the chief officer or the terminal sign a statement: in the field app with **Sign** on the **Signatures** card ([Getting a signature](veldapp/laten-tekenen.md)), or at the office on the **Signatures** tab with **Get signature** (for example on a tablet at the counter).

1. Fill in the **Name of the signatory**, choose the **Position** and, if needed, the party on whose behalf they sign.
2. Choose the **Clause**: **For receipt only, without admission of liability** (default), **Agreed** or **Sighted**. The statement is shown in the language of the file, with the findings at that moment.
3. Have them sign under **Sign below** (**Clear** wipes the area) and click **Save signature**. If they refuse, tick **Refuses to sign**, fill in the **Reason for refusal** and click **Save refusal**.

If you leave after something has been signed or filled in, Quaymark asks first. A closed file can no longer be signed: the page says so at the top.

![The Get signature page with Statement, Findings at the time of signing and Sign below](images/dossier-tekenen-en.png "Get signature")

A signature is only added, never changed. Quaymark keeps what was signed: the statement and the list of findings at that moment (the **snapshot**, with its fingerprint), the image of the signature with the time and, on the device, the position. A finding added or corrected later does not change a signature already given. In the field app it works without a connection: the signature is sent once there is one.

The **Signatures** tab shows them all, with the image or the refusal. Under **Findings at the time of signing** you find the snapshot, also as a file. A finding corrected since then is struck through, and **Since signing** counts the corrected and the new ones: you may then ask for a new signature. Quaymark recalculates the fingerprint of the image and of the snapshot; if one no longer matches, a red message says so. Point at the image for the time, GPS position and fingerprint. In the report they appear with the marker `{{handtekeningen}}` (see [Templates](sjablonen.md)), and they are part of the evidence package.

![The Signatures tab of HQ-2026-0003 with a signature and a refusal](images/dossier-handtekeningen-en.png "The Signatures tab")

### Ship's documents

On board, the surveyor records the stowage plan, the cargo manifest, the logbook, a delivery note or a certificate in the field app, with **Add** on the **Board documents** card ([Recording on board](veldapp/aan-boord.md#board-documents)). They choose the type, photograph the pages, pick a pdf or file from the device, or record a short video (a photo or pdf at most 50 MB, a video at most 200 MB). Each file becomes evidence like a photo: with the time, place and fingerprint (SHA-256) of the moment it was added, and it joins the queue even without network.

At the office they are on the **Ship's documents** tab, with the type, who and when. A photo shows a thumbnail, a pdf opens, a video plays in the browser. They are never changed or deleted. They do not go into the photo appendix of the report, but they are part of the evidence package, with their type in the manifest. A document that the field app has not fully delivered appears at the top under **Still on its way from the field app**.

If a document came by email, add it at the office with **Add document**: choose the type, optionally a description, and the files (photos of the pages, a pdf or a video). Up to 50 MB per file, a video up to 200 MB. This is evidence with a fingerprint too; the tab, the evidence package and the evidence data say **at the office**. Point at a file for the time, GPS position and fingerprint.

![Ship's documents of HQ-2026-0003: a stowage plan and a cargo manifest](images/dossier-boorddocumenten-en.png "Ship's documents")

### Codes

The surveyor scans barcodes and QR codes in the field app: **Scan** on the **Codes** card ([Recording on board](veldapp/aan-boord.md#codes)). They choose the type (container, seal, sample or other code) and scan with the camera, have the code read from a photo or type it. They can link the code to a finding or leave it on the file. Without network it waits on the device.

- A **container number** (ISO 6346) is 4 letters, the last U, J or Z, and 7 digits; the app writes it in capitals without spaces. If the check digit is wrong, the app warns and the surveyor may save anyway: the code gets the mark **Incorrect**.
- Correcting a scanned code makes it a typed code: the **Source** column says honestly how it came in.
- At the office you type a code with **Add code** (for example a container number from a document): type, code and optionally the finding. A container number is checked at once; a wrong check digit warns, saving is allowed. The source then reads **Typed · at the office**.
- A code at a corrected finding appears under the new version, on the tab and in the report.

At the office, the **Codes** tab shows each code with its type, check digit, finding, time, source and who recorded it. A code is never changed or deleted.

![Codes of HQ-2026-0003 with Check digit, Incorrect and Source](images/dossier-codes-en.png "Codes")

In the report the codes of a finding appear in brackets after its description; `{{codes}}` puts the full table in the report (see [Templates](sjablonen.md)). In the evidence package they are in `codes/codes.csv` and `codes/codes.json`, each with the fingerprint of its line.

### Report in another language

The texts of the report exist **per language**. At the top of the Report tab you choose the language of the report under **Report in:** clicking a language changes the language of the file and saves it. A tick shows which languages already have text. If you have unsaved text, save the sections first.

If another language already has text, **Translate from …** suggests a translation per section, next to the source text. The formatting is kept, and the terms in the firm's [glossary](woordenlijst.md) are used as fixed translations. Choose **Use this text**, **Add at the end** or **Ignore** per section, then **Save sections**. Nothing goes into the report by itself.

Translating uses the firm's AI key and asks for its permission, like the draft report. Only the section texts are translated: findings and checklist remarks stay in their original language.

### Report check

On the **Report** tab, **Issue** part, the **Report check** block compares the report with the file:

- **Times**: findings or photos outside the survey days (the day before or after is allowed), a date of damage after the survey, and in the timeline an end before its start or a moment in the future.
- **Vessel**: an invalid IMO number, or another vessel name (m.v., MV, MT …) or another IMO number in the text of a section.
- **Weights**: a weight in the fields or in the text that differs by more than 0.5 % from the cargo in the draft survey, and unusual figures in the draft survey itself (see [Draft survey](#draft-survey)).
- **Completeness**: sections the template shows that are empty (also when they have text in another language), required fields and checklist items without an answer, a missing required photo, a measurement that is missing or incomplete (draft survey, barge gauging or the soundings of a bunker survey), and for a linked file findings without an assessment.

The check refuses nothing. If you issue with points to review, the window shows them and you tick **I have seen these points and am issuing the report anyway**; the points are recorded with the version. **Check again** runs the check again, for example after a correction.

### Issuing and sending the report

**Issue report** (**Report** tab, **Issue** part, from the status Reporting onwards) opens one window with everything issuing needs. At the top is what prevents it (a blank in a standard sentence, a missing image, unsaved sections), all at once: fix it and open the window again. If the survey type requires the approval of a second surveyor, the button only appears after that approval (see [Four-eyes review](#four-eyes-review)). You choose the **Report type**: preliminary report, interim report or final report; Quaymark suggests the type of the previous version, the first time the final report. For a revision the window asks for the reason, without an accepted confirmation of instruction a justification, and with points from the check the tick that you saw them. If the field app still has a photo or document on its way, the window says so too. Issuing fixes the report as version 1, with its fingerprint (SHA-256): it never changes again. Quaymark then asks whether you want to send the report straight away: **Send** or **Not now**. Once the principal has received the first version, from you or through the portal, Quaymark suggests closing the file. Correcting = **Issue new version**. The type appears in the list of versions, in the PDF file name, in the email subject and in the principal portal; in the report itself, add the field **RapportSoort** (see [Templates](sjablonen.md)). **Send** sends an issued version as a PDF to the principal and, if you wish, to other parties; each email is kept in the journal, on the **Emails** tab (see [Sending the report](#sending-the-report)). If the version is signed, the signed PDF is attached, as in the principal portal; the window says which PDF goes, and warns if you send a version that a newer one superseded. Save the sections first: a version only takes saved text. Issuing and sending requires the right **Issue and send reports, letters and certificates**; the roles **Surveyor** and **Office staff** grant it. Without that right you prepare the report and a colleague issues it.

**A new version** needs a reason. Write it for your client: they read it in the report, in the email and in the principal portal, with the version being replaced. If your own report template does not show the field **RapportVersie**, the reason is not in the report; the window says so. Reasons of versions from before 0.66.0 stay in the office.

### Sending the report

**Send** is next to each version in **Issued versions** (**Report** tab, **Issue** part). In the window, the principal is already among the **Recipients**.

- **From the file…** adds a party of the file: with the address of its contact person, otherwise with that of the contact.
- **Add recipient** adds an empty line for another address.

The **Subject** and the **Message** are already filled in: the report type, the vessel, the reference and your file number in the subject, the vessel and the port in the text, the name of your firm at the bottom, and for a revision what it replaces and why. You can change them freely.

At most 10 recipients at a time. If an address appears twice, it receives one email.

Each recipient receives their own email, with the same subject, the same text and the same PDF: nobody sees the other addresses. If sending fails for one recipient, for instance because of an invalid address, the other emails still go. The window then stays open with only those who received nothing, with the reason below: correct the address and click **Send** again, without emailing anyone twice.

The window shows how large the PDF is. An attachment may be at most 10 MB; Quaymark does not send a larger version. In that case, issue a new version: the photos are made smaller in it, the originals are kept. If it is still too large, leave photos out of the report, or share the report through the principal portal.

The **Sent** column shows for each recipient how their email is doing: **Queued**, **Sent**, **Delayed**, **Delivered**, **Bounced** (with the reason below), **Failed** or **Held back** (your firm may not send emails outside yet). Quaymark asks ADM One each time you open the tab; **Refresh status** asks again. If ADM One does not answer, the column shows **Status unknown**. If the principal only received an email from the portal, it shows **Notified through the portal on**, with the date and time. For the newest version Quaymark warns with **Not sent to anyone yet**, or with **Portal email failed**. **Not certain if sent** and **Portal email uncertain** mean that ADM One did not answer, or that Quaymark restarted while sending. The **Send** window names those addresses. Send again to the same address: anyone who already got the email does not get a second one, unless the report has been signed since.

### Signing the report

If your firm has an OKSign contract in ADM One, you have an issued version signed with a qualified signature, by eID or itsme. This happens in the **Signing (OKSign)** part of the **Report** tab, **Issue** part. If your firm has no contract, that part says so: ask ADM Concept for one.

1. Click **Send for signature** next to the version. The surveyor of the file signs; for a survey type with four-eyes review, whoever approved the report signs too.
2. Fill in the mobile number of each signatory (OKSign requires it; Quaymark remembers it for next time) and click **Send to OKSign**.
3. Each signatory sees their own **Sign now** button next to the version. It opens the OKSign signing page. They also get a notification on the bell. A freelancer signs through **My work**.
4. Once everyone has signed, the signed version comes in by itself (every quarter of an hour, or right away with **Refresh**). The version then shows **Signed**, with **Signed PDF**.

![The Signing (OKSign) part with a signed version and a version still to be signed](images/rapport-ondertekening-en.png "Signing")

The issued version itself does not change. Quaymark adds a signature page at the end with the file number, the version and the fingerprint (SHA-256) of that version, and has the whole signed. The signed PDF gets its own fingerprint and is part of the evidence package. As long as not everyone has signed, you can **Withdraw** the request; you can then have it signed again.

What the principal sees in the principal portal depends on the setting **Report in the portal only after signing via OKSign** in the [company details](bureaugegevens.md): off, they see every issued version right away, and the signed one once it exists. On, only once signed, and only then do they get the notification.

### Four-eyes review

For a survey type with **Four-eyes review** ticked (see [Survey types](soorten-survey.md)), a report can only be issued after a second surveyor has approved it. The Report tab then shows the **Four-eyes review** block.

![The Four-eyes review block on the Report tab of ZB-2026-0002, with Review requested by Demo Surveyor](images/dossier-vier-ogen-en.png "Four-eyes review")

- **Request review** puts the report forward to a colleague, with a note if you like. On the home screen it then appears under **Awaiting review**, for those who may do the review.
- A colleague with the right to issue reports may approve, but not the surveyor of the file and not the one who requested the review. They look at the **Preview (PDF)** and choose **Approve**, or **Send back** with what needs to change. The person who requested the review gets the answer on the bell.
- An approval applies to the report as it was at that moment. If anything that goes into the report changes afterwards (a section text, a field, a hidden photo, the template), it lapses and you request a new review. The block says so, and **Issue report** only reappears after a new approval.
- Every step is kept, with who, when and the fingerprint of the content that was approved or sent back.

### Propose a draft

**Propose a draft** (Report tab) has the AI write a proposal per section from the file data: findings, checklist, fields, conditions and voice notes. Each proposal appears under its section; you choose **Use this text**, **Add at the end** or **Ignore**, then save as usual. It runs on your firm's AI key and only if the administrator allows it in the ADM One portal.

Two things are sent to make the proposal more accurate:

- **The photos of the photo appendix**, with their number (40 at most). The AI only describes what is clearly visible and may refer to a photo, for example "(photo 3)". Hidden photos and ship's documents are not sent. For this, the administrator must also allow **Scans, photos and PDFs** in ADM One; otherwise the proposal is made without photos and the Report tab says so.
- **Your earlier reports** of the same survey type and for the same principal (no principal: none): the sections of the last three issued reports, only as an example of style and structure. The AI takes no facts from them.

Below the button you see what the proposal was based on. Your own text in the sections is not sent.

### Voice notes

On board, you dictate a note instead of typing it. In the field app, tap **Dictate** on the **Notes** card ([Recording on board](veldapp/aan-boord.md#voice-notes)): the device transcribes the speech straight away. Choose the language you speak in and, if you want, the report section. Then correct the text and save. Without a connection, the note waits on the device, like a finding. Only the text goes to Quaymark, with the time and place of the recording; the sound is not kept. The **Notes** card in the field app also shows what has already been sent.

At the office, the notes are on the **Report** tab, above the sections.

![The Voice notes card of HQ-2026-0003 with a note in English and one in Dutch](images/dossier-spraaknotities-en.png "Voice notes")

- **Section**: the surveyor's choice, a suggestion from the AI or your own choice. You can always change it.
- **Add to section** puts the text at the end of that section. It is only in the report after **Save sections**, and the note is then marked *Added*.
- **Prepare notes (AI)** suggests a section for notes without one, and translates into the report language what is in another language. The translation is shown under the original; **Add to section** then takes the translation. Without AI, you can **Add the original**.

The notes are also used by **Propose a draft** and go into the evidence package, with the fingerprint of the text.

### Comparison with a previous file

If the file is **linked** to a previous file (e.g. the on-hire of an off-hire), the Findings tab shows per location what that file found there. Give your assessment per finding: **Pre-existing** or **New**. The report shows the comparison per location on board, with the photo numbers and your assessment; without an assessment, nothing is added. If the survey type has its own template, the comparison only appears in the report if that template contains the marker `{{vergelijking}}` (see [Templates](sjablonen.md)).

![The findings of off-hire ZB-2026-0002 against ZB-2026-0001, with Pre-existing and New](images/dossier-vergelijking-en.png "The comparison with a previous file")

### Letters and certificates

**New letter** and **New certificate** (**Report** tab, **Letters and certificates** part) create a standard letter or certificate in the language of the file. **Preview (PDF)** shows it first; **Issue** fixes it with its fingerprint. A certificate then gets a number from the office's series (C-HQ-2026-0001). In a letter, replace every field in [square brackets]: otherwise issuing is not possible. A letter has a box at the bottom where the recipient signs for receipt, without admitting liability. If your firm's address is missing, the screen warns, with a link to the [company details](bureaugegevens.md).

If you choose another type at the top, Quaymark fills in the subject, text and cargo again; the date and the addressee stay. If you wrote or changed something yourself, Quaymark first asks whether it may be lost. A certificate is only possible from the status In progress: if the file is still New or Scheduled, the screen says so at the top, and the preview is already possible. A typed quantity takes the notation of the file (12,500 in English, 12.500 in Dutch).

There are three letters and five certificates. A certificate (except the one of quality) states the day and time at which the surveyor determined it: that field is required and cannot be in the future. Each certificate has its own fields:

- **Certificate of quantity** and **Certificate of weight**: **Determined on (local time)**, the **Method** (required), and per line a description, a quantity and a unit.
- **On-hire/off-hire certificate**: **Delivery or redelivery on (local time)**, **On-hire or off-hire** (follows from the survey type), the **Condition on board** (required) and the quantities of fuel on board.
- **Hold inspection certificate**: **Inspected on (local time)**, the **Previous cargoes** (the last three, most recent first), the **Hold cleaning**, a **Finding** and a **Conclusion** per hold, and the overall conclusion: fit or not fit to load the cargo stated. A conclusion is never filled in beforehand. This is the certificate on which the master's notice of readiness (NOR) is accepted or rejected.
- **Certificate of quality**: the results of an analysis, with per line the **Parameter**, the **Method**, the **Result**, the **Unit** and the **Specification** (the limit). Above them you fill in the **Sampling** (where and when), the **Laboratory** and the **Laboratory report**.

You do not have to retype a quantity: **Take from a field of the file** takes over a filled-in number field, **From the draft survey** the weight of the cargo (certificate of quantity or weight) and **From the bunker survey** the quantity per product (certificate of quantity or on-hire/off-hire).

If your firm uses its own template for a certificate and it lacks one of these fields, the screen says which. Add them under [Templates](sjablonen.md). A template your firm never changed is updated by Quaymark.

![A new letter of protest for HQ-2026-0003 with Preview (PDF) and Issue](images/dossier-brief-en.png "A new letter")

If a quantity is in another unit than the customer asks for, for example metric tonnes while the charter party uses long tons, **Convert** (under **⋯** next to the row) converts it (tonne, kilogram, long ton, short ton, cubic metre, litre, barrel). From volume to weight, Quaymark asks for the density. The converted quantity is added as a new line below the original.

### Damage

The **Damage** tab follows up a damage file: the **claims** and the **damage estimate**.

![Damage of HQ-2026-0003 with Claims, Damage estimate, Recommended reserve and Record agreement](images/dossier-schade-en.png "Damage")

- A file can have **several claims**, for example one with the hull insurer and one with the P&I club. **Add claim** opens a page of its own with the insurer or P&I club, the policy and claim number, the notification date and the claimed, agreed and paid amount. Agreed may not exceed claimed, paid may not exceed agreed. For a new claim, the insurer and the P&I club are already filled in if the file has a party with that role, or a principal with that role.
- **Change status** (top right of the history) adds a step to the **history**: notified, in progress, agreed, disputed, settled or rejected, with a date and a comment. A step is kept; settled or rejected also sets the settlement date. The current status is not in the choice. A claim with a history can no longer be deleted: the **Delete** button then disappears (set the claim to rejected).
- The **damage estimate** consists of items: description, category (repair, replacement, labour, third parties, proceeds, other), repairer, quotation number and the quotation. You choose the quotation from the documents of the file: add it there first. **View** opens a pdf, **Download** fetches another file. Per item the **estimated** and **accepted** amount and the **new for old** deduction in percent. Net = the accepted amount (otherwise the estimated) minus the deduction. What a sale brings in, for example of scrap or damaged cargo, goes in the category **Proceeds (deducted)**: enter a positive amount, Quaymark deducts it from the total. Amounts excluding VAT, in the currency of the file. Below the estimate are the totals: estimated, accepted or estimated, new for old and net.
- **Recommended reserve**: if you leave it empty, the net total applies.
- **Record agreement** locks the estimate as it is, with whom the agreement was made (for example the insurer and the opposing expert). The window first shows the reserve that will be fixed. After that, no item can be added or changed. **Withdraw agreement** allows it again and asks for a reason; both the agreement and the withdrawal are kept.
- In the report the estimate comes with the marker `{{schadebegroting}}` (see [Templates](sjablonen.md)).
- For a **closed** or **cancelled** file the damage estimate is locked: no more items, reserve or agreement, until you set the status of the file back. The **claims** can still be updated, also after closing: following up a claim often takes months.

### Draft survey

For a survey type with **Draft survey** ticked (see [Survey types](soorten-survey.md)), the file gets the **Draft survey** tab: the initial survey (before loading or discharging) and the final survey (after), side by side, and the weight of the cargo.

![Draft survey of HQ-2026-0004 with Initial survey, Final survey and the result Loaded](images/dossier-draft-en.png "Draft survey")

Clicking **Initial survey** or **Final survey** in the table header opens the page of that survey. Enter:

- the **Date of the reading** (empty = the planned day): the measuring instrument of that reading, for example the hydrometer, is checked on that day;
- the six **drafts**: forward, midships and aft, port and starboard;
- the **vessel**: the LBP and the distances of the draft marks from the perpendiculars (forward and midships positive when the mark is aft of the perpendicular or midships, aft positive when the mark is forward of the aft perpendicular), and the **Keel plate (mm)** if the vessel's tables are on moulded draft;
- the **water**: the density of the dock water (hydrometer) and the density the tables are made for (usually 1.025);
- the **hydrostatic values**: once the drafts are entered, Quaymark shows the mean draft (quarter mean; with a keel plate, the draft after keel correction) at which you read from the vessel's tables the displacement, TPC, LCF and the MTC half a metre above and below. Take the LCF as the tables give it, and choose at **Measured from** midships or the aft perpendicular (AP) and, from midships, at **Positive means** aft or forward of midships. Quaymark converts it and shows below what it calculates with; the report shows the LCF used and, if it was entered differently, also the value from the tables. If the LCF is unusually far from midships, the field asks whether the table perhaps measures from the aft perpendicular;
- the **deductibles**: ballast, fresh water, bunkers, lube oil and other, in tonnes; optionally the lightship, for the constant.

![The initial survey of HQ-2026-0004 with the calculation beside it](images/dossier-draft-meting-en.png "A survey")

The **calculation** beside it follows every change: the drafts at the perpendiculars, the trim, the deflection, the quarter mean, the first and second trim correction, the density correction, the deductibles and the net displacement. A final survey takes over the vessel and the water from the initial survey. Once both surveys are complete, the difference in net displacement is the weight of the cargo: loaded if it increased, discharged if it decreased.

If a figure is unusual, a warning appears next to the calculation, on the tab and in the check of the report: port and starboard that differ by more than 0.50 m, a large deflection (more than the LBP divided by 600), an LCF far from midships, MTC values that seem to be swapped, or a negative constant. Check the reading in that case. Quaymark refuses nothing: a vessel can have a list.

Quaymark keeps a draft every half minute of what you type and have not saved yet. → [Unsaved work](#unsaved-work)

**Draft survey report (PDF)** shows the document; **Issue draft survey report** (once both surveys are complete) records it with its fingerprint, with the letters and certificates of the file, and in the evidence package. The document has room for the master's signature. If you then open a survey, it says at the top that the report has already been issued: after a change, issue a new version. In the report the draft survey comes with the marker `{{draftsurvey}}` (see [Templates](sjablonen.md)).

Below the measurement is the **Measuring instruments** block: choose the hydrometer you measured the density with and click **Choose instrument**. Quaymark saves the instrument with the calibration that applied on the day of measurement (the **Date of the reading**, otherwise the planned day). If it had expired, or the instrument had none, a warning appears; Quaymark refuses nothing. The instrument appears in the report under the draft survey. → [Measuring instruments](meetapparatuur.md#during-a-measurement)

Each intermediate step is rounded to three decimals, and the next step calculates with that rounded value, as on paper: each line follows from the previous one, and the cargo is exactly the difference of the two net displacements. The notes of the surveys appear below the table. After issuing, the tab shows **Issued on** with the date, who, the PDF and the fingerprint; if you change a survey afterwards, it warns that the issued report has different figures.

### Barge gauging

For a survey type with the **Barge gauging** box ticked (see [Survey types](soorten-survey.md)), the file gets the **Gauging** tab: determining the cargo of an inland vessel with the gauge scales and the vessel's gauging certificate.

![Gauging of HQ-2026-0008 with Before, After and the result Loaded](images/dossier-ijkmeting-en.png "Gauging")

- Before and after loading or discharging, enter the **gauge scales** in cm: fore and aft, port and starboard. With midships there are six; midships is entered as a pair, or not at all.
- Enter the **density** of the water (the gauging certificate applies to fresh water, 1.000) and the **deductibles**: ballast, fresh water and bunkers, in tonnes.
- **Save** saves that gauging. The table below shows the mean draught, the displacement per gauging table (calculated proportionally between two lines), after density, the deductibles and the net weight, each weight in tonnes; the remarks of the gaugings are below it. Each gauging has its own button. If what you typed differs from what is saved, the gauging shows **Not saved**; next to it you see when and by whom it was saved. The mean draught is rounded to the millimetre and each tonnage to the kilogram, and the next step calculates with that rounded value, as on paper.
- The difference between before and after is the weight of the cargo: loaded if it increased, discharged if it decreased.

At the top you see the vessel's gauging certificate, with a link to the vessel. If the vessel has no gauging certificate yet, or the mean draught falls outside the gauging table, Quaymark does not calculate and says why. In that case, check the draughts, or complete the vessel's gauging table. When saved, a gauging takes the vessel's certificate along and calculates with it. If the vessel later gets a different certificate, the gauging stays the same and says so; in an open file it calculates with the new one as soon as you save it again. A gauging without a certificate (saved when the vessel had none yet) has no weight until you save it again. If the certificate had already expired on the day of the gauging, the gauging says so. In the report the gauging comes with the marker `{{ijkmeting}}` (see [Templates](sjablonen.md)).

### Bunker survey

For a survey type with the **Bunker survey** box ticked (see [Survey types](soorten-survey.md)), the file gets the **Bunkers** tab. You sound every fuel tank of the vessel before and after bunkering; Quaymark calculates the weight and compares the delivery with the delivery note (BDN). For an on-hire or off-hire there is no delivery: you sound once, with **Soundings on board**, and the tab shows per product what is **On board**.

![Bunkers of HQ-2026-0007 with the result per product, the delivery note and the soundings](images/dossier-bunker-en.png "Bunkers")

- **Soundings before** and **Soundings after** (for an open file, if you may edit it) open a page with a row per fuel tank: product, method (sounding or ullage), the measured value, the trim and list correction from the table, the **volume** you read from the sounding table at the corrected sounding, and the temperature. At **Sounded on**, fill in the day and time of the soundings themselves, not of typing them in; the field is required. The tanks come from the vessel (Holds and tanks tab); add a missing tank there.
- The **density at 15 °C** comes from the delivery note of that product. If the fuel already on board (the ROB) was different, also fill in the **ROB density** on the delivery note: it applies to the soundings before delivery. After delivery, fuel that was already in a tank keeps its own density; if old and new fuel are in the same tank, Quaymark uses the weighted average. The tab marks the ROB density with ᴿ and the delivery note's with ᴮ, and the report states which ROB density was used. If a tank differs (for example your own lab value), fill it in on that tank: it always takes precedence.
- Quaymark calculates per tank the **VCF** per ASTM D1250 table 54B, the volume at 15 °C and the weight in air (volume at 15 °C × (density − 0.0011)). If you use a VCF from your own table, fill it in with a reason; it gets an asterisk in the report.
- **Save** adds a new sounding per changed tank. The previous one is kept, with who and when. Quaymark first checks all rows and then saves them together. If one is not right, nothing is saved and the screen says which. In an incomplete row, fill in the volume and temperature, or clear it. Quaymark keeps a draft of what you have not saved yet. → [Unsaved work](#unsaved-work)
- Per product the tab shows before, after and the **delivered** quantity, and against the delivery note the difference in tonnes and percent. If a tank was sounded at one stage only, the tab says so: delivered is then not correct for that product. If a sounding is incomplete, the tab shows **Cannot be calculated** instead of a number. If nothing was added and there is no delivery note for the product, the tab shows **No delivery**, with the small difference next to it: it comes from temperature or consumption. Below the delivery note, the soundings that count are in one table, per tank first before and then after.

![The soundings after bunkering of HQ-2026-0007, a row per tank](images/dossier-bunker-peilingen-en.png "Soundings")

On site, the surveyor sounds in the field app: the **Bunker survey** card of the file shows the tanks per stage ([Recording on board](veldapp/aan-boord.md#bunker-survey)), with an estimate in tonnes. A tank the vessel did not have yet can be added there. Without a connection, the soundings wait on the device.

Below the soundings is the **Measuring instruments** block, for **Soundings before** and **Soundings after**: choose the thermometer and the sounding tape you used. Quaymark saves them with their calibration on the day in **Sounded on**; an expired calibration gives a warning. They appear in the report under the bunker survey, and their certificates go into the evidence package. → [Measuring instruments](meetapparatuur.md#during-a-measurement)

In the report, `{{bunker}}` places the result and the table per tank (see [Templates](sjablonen.md)). On the **certificate of quantity**, **From the bunker survey** takes over the delivered quantity per product, and on the **on-hire/off-hire certificate** what is on board.

### Timeline

The **Timeline** tab is the statement of facts of the file: the events of the port call, in the local time of the port. If the port has no time zone (see [Ports](havens.md)), the office's time zone applies. With **Add event** you choose the time, the event (arrived at roads, NOR tendered, NOR accepted, NOR rejected, all fast, hatches opened, commenced and completed loading or discharging, stoppage, resumed, hatches closed, documents on board, sailed, delivery at the start of the hire, redelivery at the end of the hire, or other) and a note. An event can be changed or deleted afterwards with **Edit** or **Delete** under **⋯** next to the row; the history keeps who changed what.

![Timeline of ZB-2026-0003 with Add event, From NOR to commencement and Issue statement of facts](images/dossier-tijdlijn-en.png "The timeline")

At the top, the summary tiles calculate: the time from NOR to commencement, the duration of loading or discharging, the stoppages (from a stoppage to its resumption), the net working time and the time in port. If an event for a duration is missing, a dash is shown, not zero.

**Statement of facts (PDF)** shows the document in a window; **Issue statement of facts** records it with its fingerprint, with the letters and certificates of the file, and in the evidence package. Each line also gives the day of the week, and at the bottom are boxes where the master, the agent and the terminal sign for receipt. If the timeline is incomplete, Quaymark says so when you issue it; that message does not appear on the document. After issue, the tab shows **Issued on** with the date, who, the PDF and the fingerprint; if you then change an event, it warns that the issued statement of facts has different times. In the report the timeline comes with the marker `{{tijdlijn}}` (see [Templates](sjablonen.md)).

### Laytime

The **Laytime** tab calculates laytime and demurrage from the timeline, under the terms of the charter party. If you change the timeline, the tab recalculates at once.

- **Laytime allowed**: a fixed number of hours, or a quantity divided by a rate per day. If the file has a draft survey, Quaymark proposes the quantity.
- **Counting**: SHINC (every day counts), SHEX (Sundays and holidays excepted) or SSHEX (Saturdays excepted too). The holidays are those of the port's country. An excepted day does not count, even if work was done (even if used), unless you tick **Unless used**. The days count in the time zone of the port (see [Ports](havens.md)), otherwise in that of the office. From the first issue of the report, the holidays are fixed: a revision of the report and this tab then count with the same holidays, even if the list changes later. The tab says so.
- **Weekend from** (with SHEX and SSHEX): your own weekend instead of whole calendar days, for example from Saturday 12:00 to Monday 08:00 (Saturday afternoon excepted) or from Friday 17:00. Choose the day and the time it starts, and at **Until Monday at** the time it ends (empty = 00:00). It replaces Saturday and Sunday; holidays remain whole days. The cross goes back to whole calendar days.
- **Unless used** (with SHEX and SSHEX): excepted time during which work was done counts all the same. Work is the time between the first start and the last end of loading or discharging, outside the stoppages of the timeline, including those you let count. The time actually used counts; the table per period shows it as **Excepted, used**.
- **Commencement**: the NOR (tendered or accepted) plus the notice time in hours, or a time you enter yourself. If the timeline has a **NOR rejected**, only a NOR after it counts; if none follows, Quaymark does not calculate and asks for a new NOR or a fixed start. With **Unless sooner commenced**, laytime starts when loading or discharging commenced if that came before the NOR and the notice time (even without a valid NOR); the result then says so. The end is the last end of loading or discharging in the timeline.
- **Stoppages** from the timeline do not count; tick those that count after all.
- **Once on demurrage, always on demurrage**: after laytime, every excepted day counts as demurrage. You can untick it.
- **Demurrage per day** and **despatch per day** (empty = half the demurrage), in the currency you choose. **Despatch on**: working time saved or all time saved (until laytime would have expired, excepted days included).

The result recalculates as you type: allowed, used, demurrage or despatch with the amount, and a table per period with the reason it counts or not. **Save** records the terms. The report calculates with the saved terms: if what you typed differs, **Not saved** appears next to the button, and on the right when and by whom they were saved. If the NOR or the end is missing from the timeline, Quaymark says so and does not calculate. In the report, laytime appears with the marker `{{laytime}}` (see [Templates](sjablonen.md)).

### Time and expenses

On the **Time and expenses** tab you record the **time entries** (who, from when to when, in the office's time) and the **expenses** (travel, accommodation, laboratory, third parties) of the file. You choose the receipt of an expense from the documents of the file, or upload it straight away in the window (up to 15 MB); it is then also listed with the documents. An expense marked **Recharge** goes on the invoice. **Edit** and **Delete** are under **⋯** next to a row that is not yet on an invoice or statement. **Propose invoice** turns them into a draft invoice; see [Invoices](facturen.md). Anything on an invoice is locked. The **Estimated (EUR)** column is an estimate: hours × hourly rate × surcharge (weekend, night or a public holiday of the office's country), as the invoice calculates it; the night surcharge only applies to the hours at night, and the **Surcharge** column then says for how many hours; the rates are in EUR and the invoice converts to the currency of the file. The totals are at the bottom; each invoice shows its own currency. The **Invoices** grid, **Propose invoice** and the **Estimated (EUR)** column are only shown to those who may view invoices; without that right, the tab shows the time entries and the expenses.

In the field app, the surveyor records their time on the **Time** card of the file ([Recording time](veldapp/tijd.md)): **Start timer** with a type of work (**On board**, **Travel time**, **Waiting time**, **Reporting**), and **Stop timer** opens the window to check start and end, with a remark. **Record time** does the same by hand. One timer runs at a time; it keeps running if the app closes. After saving, the entry appears here, with the type in the language of the file as description. If the timer ran for more than 12 hours, the app first asks to check.

![Time and expenses of ZB-2026-0003 with Propose invoice, Time entries and Expenses](images/dossier-tijd-kosten-en.png "Time and expenses")

### Journal and history

The **Journal** of a file has the tabs **Notes**, **Tasks**, **Attachments**, **Emails** and **History**. The **Emails** tab shows what was sent by email about this file: the time, to whom, the subject and the status at the recipient. An email that did not go out is listed too. Clicking a subject shows the text, and **Show older emails** loads more. An invoice you emailed is found on the invoice itself.

The history shows who changed what and when, with the old and the new value. The parts of the file are in it too: parties, timeline, barge gauging, draft survey, laytime, delivery notes, time entries and expenses. For such a change, the first line, **Part**, says what it is about, for example *Barge gauging · After*. If the change came from the field app, a line **Source**: *Field app* is added. This applies to another status, the conditions and attendance, a time entry, an event on the timeline and a chosen measuring instrument. Changes made at the office do not get this line. Of a gauging or of the terms of a laytime, you only see what changed. A deleted part stays visible, with *(deleted)*. Dates and times are in your own time.

### My tasks

The **My tasks** screen in the menu shows all open tasks in your name, across files, vessels and contacts. Double-click a row to go to the record; with **Mark as completed** under **⋯** the task leaves the list.

You create a task on the record itself: tab **Journal**, **Tasks**. If you choose a colleague under **Assigned to**, it appears in their list. A reminder appears at the chosen time at the bell in the top right.

### Evidence package

**Evidence package (ZIP)** (**Report** tab, **Evidence package** part) gives one ZIP to verify without Quaymark: the original photos from the device (hidden photos too, with the reason), a manifest, the issued reports and a `README.txt` with the commands (`shasum`, `certutil`). The folders and files are named in the language of the file, for example `evidence/` or `preuves/`. Every file is re-checked while packing; if one no longer matches, no package is made. With many photos it takes a few minutes; you can carry on working, and the package downloads by itself. The list on the tab shows each package, with when and by whom it was created, the contents, the size and the fingerprint (SHA-256). The fingerprint is also in the journal.

### Report preview

**Report (PDF)** and **Report (Word)** (**General** tab, under **More…**) create the report from the saved data, with the report template of this survey type (otherwise the general one) and in the report language. It is a preview: nothing is saved or sent. Save first, otherwise your latest changes are not in it.

### Copy

**Copy** (**General** tab, under **More…**) creates a new file with the same principal, survey type, surveyor and port. It gets its own number straight away. In the window you choose what else is copied:

- **Vessel**: the same vessel, or another one, for example a sister vessel. With the same vessel, Quaymark links the two files; with another vessel it does not.
- **Copy the parties and their contacts (without their reference)** is ticked.
- **Copy the report text** is not ticked, and only appears if you may edit report texts. Check a copied text before you issue the report.

The schedule, the findings, the answers and the data of the visit are not copied. Nor is the **principal's reference**: every instruction gets its own number from the principal.

If you create an off-hire from an on-hire this way, first change the **survey type** and click **Save**, before you fill in anything. Another survey type has other fields and another checklist.

### Legal hold

**Place on legal hold** (**General** tab, under **More…**, administrator only) keeps a file for a dispute or a claim. Give a reason. While the file is on hold, it cannot go to the recycle bin, and its documents, attachments, notes, tasks and parties are not deleted, nor is anything from its calculations (timeline events, delivery notes, measurements, laytime, linked measuring instruments), its claims or the items of its damage estimate. Editing remains possible. **Lift legal hold** also asks for a reason; the window shows who placed or lifted the hold, and when. A file on hold is not deleted after its [retention period](bewaartermijnen.md) either.

If a linked file is on legal hold, for example the on-hire for this off-hire, this file is also kept after its retention period for as long as that hold lasts.

### Delete

**Delete** moves the file to the recycle bin. A closed or cancelled file, or a file on legal hold, cannot go there. You put it back with **Restore** in the **Recycle bin**, under **Administration**; by default only the administrator may do so. If you open a file that is in the recycle bin, you can only view it. The **To the recycle bin** button takes you to the place where you restore it.

## From a document

If the instruction arrives by email or as a pdf, Quaymark pre-fills a new file. This works if the firm has enabled document analysis in the ADM One portal (AI, Document analysis); it runs on the firm's AI key.

1. Click **New survey file**. At the top is the **Fill in from a document** box.
2. Click **Read document**. Choose a file (pdf, JPEG, PNG or WebP, at most 20 MB), or paste the text of the email.
3. Click **Read document**. After a few seconds the proposal is in the form: survey type, principal, reference, vessel, port, terminal, scheduled moment (only if the instruction gives a day and a time), description and report language. Every filled-in field gets a ✦ before its name.
4. Check everything and click **Save**. Only then does the file exist. The document is attached to the file.

What Quaymark could not link is shown in the box:

- a principal who is not among your contacts: Quaymark does not create them. Choose the principal or create the contact first. → [Contacts](relaties.md)
- a vessel that does not exist yet: it is created when saving, with the name and the IMO or ENI number that were read. If Quaymark read no number, enter the **Kind** and the **IMO number** or **ENI number** below it. **Do not create** leaves it out; if you choose a vessel yourself, that one applies;
- a port that is not among your ports, or a requested day without a time. Quaymark recognises a port in every language: "Anvers" finds Antwerp.

As soon as principal and vessel are chosen, the form shows, before saving, the possible conflicts of interest and which rate applies (the framework agreement with the principal, otherwise the firm's rates). If the file's currency is not the euro, the rate is in euros with the amount in that currency as an indication, as in the [confirmation of instruction](opdrachtbevestiging.md). This applies to every new file. Only those who may view invoices see the rate.

## Conflicts of interest

A surveyor may not act for both parties. Quaymark warns at the top of the file if the firm works, in another file with **the same vessel** or **the same claim or policy number**, for another principal, and that principal is a party in this file (or your principal is a party in the other one). Open files count, and files closed in the last twelve months; cancelled files do not.

- The header then shows **Conflict of interest?**, and the top of the file lists the other files with their principal.
- If it is not a conflict, click **No conflict** and explain why (for example: different damage, both parties informed). This is kept with your name and the time, and cannot be changed. It is the proof of independence a principal or an accreditation may ask for.
- The work is not blocked: the warning stays until it is justified.
- On a request from the principal portal too, Quaymark warns before you accept it. → [Requests](aanvragen.md#request)

## Claims

The **Claims** screen in the menu shows the claims of all files, with their file, vessel, insurer, amounts and status.

![The Claims list with the Also closed choice](images/claims-en.png "The Claims list")

- By default you only see the **open** claims. Tick **Also closed** for settled and rejected claims.
- Double-click a row to open the claim. The link at the top and **Cancel** take you back to this list. A new claim is made in the file, on the **Damage** tab.

## See also

- [Vessels](schepen.md)
- [Contacts](relaties.md)
- [Templates](sjablonen.md)
