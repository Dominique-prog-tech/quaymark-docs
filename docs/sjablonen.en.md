---
description: "The Word documents Quaymark uses to lay out the firm's reports, with one document per language (Dutch, French, English, German)."
---

# Templates

The Word documents Quaymark uses to lay out the firm's reports, with one document per language (Dutch, French, English, German).

## Opening the screen

At the bottom of the menu, click **Administration**, then the **Templates** tile.

## The list

- Each firm starts with a **general** template in the four languages. It applies to every survey type. Add your house style to it; your logo is inserted as a field.
- Should the report of one survey type look different? Create a template with **New document template** and choose the survey type. That template takes precedence over the general one, per language: without a French document, a French report uses the general French one.
- The **Documents** column shows the current version per language, so a missing language stands out.
- The three **standard letters** (protest, reservation, invitation to a joint survey) and the five **certificates** (quantity, weight, on-hire/off-hire, hold inspection, quality) each have one template, regardless of the survey type. The surveyor writes the text of each letter; the statement of a certificate is in the template. A survey type can only be chosen for the report: for a letter, certificate, invoice or quotation Quaymark refuses it, because they always use their general template.

![The Templates list with the For survey type column](images/sjablonen-en.png "The templates")

## Report template

One report template: the versions per language and the Word document itself.

- One tab per language with the versions. **Edit document** opens the document in the editor; **Restore this version** creates a new version with the content of an old one, nothing is deleted. **Delete** only appears for a template for one survey type: the general one then takes over. A general template stays, because without it Quaymark can no longer create that document.
- In the editor you place the fixed data (vessel, file number, principal …) with the **Fields** panel next to the document: search for a field and click to insert it. The **Mail Merge** tab shows the same fields by their code. A table with rows (attendance, findings, checklist) is inserted with the **Insert table …** button.
- For the vessel you can also insert the **class, year built, GT and DWT**, in reports, letters and certificates. The general report template of a new firm already shows them; in a template you already had, you place them yourself. The flag appears as the name of the country, in the language of the document.
- **Your logo** is uploaded once, in [Company details](bureaugegevens.md#logo). In a template it is the field **Company logo**, also in the header of a page. The report template of a new firm and every other template you never changed show it automatically; in a report template you already had and in every template you have customised, you insert the field yourself.
- **A picture must be in the document itself**: simply insert it in the editor or in Word. When you save, Quaymark refuses a picture that only refers to a web address or to a file on your computer (in Word: *Link to File*), and says why.
- The field **RapportSoort** gives the type of an issued version (preliminary report, interim report or final report), in the language of the report; in a preview it stays empty. The general template of a new firm already has it; in an existing template you add it yourself. The field **RapportVersie** gives the number of the version and, for a revision, which version it replaces and why.
- The **table of contents**: the marker `{{inhoudstafel}}` places it in the report. To format it yourself, remove that marker and choose **References** in the editor, then **Table of Contents**. When a report is created, Quaymark updates the headings and the page numbers.
- What differs per survey type goes in as a **marker**: text between double braces, typed literally, such as `{{velden}}` or `{{rubriek:conclusie}}`. The **Markers** panel (at the bottom, click to expand it) shows which ones this template may use. It only appears for the report: letters, certificates, the invoice and the quotation do not fill in markers. A custom field (`{{veld:…}}`) only works in a template for one survey type.
- A number field can appear in another unit in the report: `{{veld:hoeveelheid:LT}}` shows the field hoeveelheid in long tons. The units are `t`, `kg`, `LT`, `ST`, `m3`, `L` and `bbl`. Between weight and volume this is not possible without a density: Quaymark refuses such a marker when you save.
- `{{tijdlijn}}` puts the statement of facts in the report: the summary and the events. Without events, nothing remains.
- `{{schadebegroting}}` puts the damage estimate in the report: the items with their estimated and accepted amount, the deduction and the net amount, the totals, the recommended reserve and the agreement if there is one. Without items, nothing remains.
- `{{draftsurvey}}` puts the draft survey in the report: the result and the table with initial and final survey. Without a measurement, nothing remains.
- `{{ijkmeting}}` puts the barge gauging in the report: the result and the table with the gauging certificate and the readings before and after. Without a gauging, nothing remains.
- `{{laytime}}` puts the laytime in the report: the terms, the result and the table per period. Without terms nothing remains; if the marker is not yet in your report template, add it.
- `{{fotobijlage}}` puts the photos of the file in the report, four per page; `{{fotobijlage:2}}` puts two per page, larger.
- `{{vergelijking}}` puts the comparison with the linked file in the report, for example an off-hire next to its on-hire, per location on board. Without a linked file, nothing remains. See [Files](dossiers.md).
- `{{codes}}` puts the scanned codes in the report: type, code, the number of the finding, time, source and check digit. Without codes, nothing remains.
- `{{bunker}}` puts the bunker survey in the report: per product before, after, delivered and the difference with the delivery note, and the table per tank. Without a sounding nothing remains.
- `{{aanbevelingen}}` puts the checklist items with a deficiency in the report, by priority: item, result, finding and recommendation. Without a deficiency nothing remains. The checklist table itself also has a column with the recommendation.
- `{{handtekeningen}}` puts the signatures taken on site in the report: per signature the clause, the statement, the image (or the refusal with the reason), who and when, and the fingerprint of the snapshot. Without a signature nothing remains.
- `{{gezamenlijk}}` puts the joint surveys in the report: for each recorded survey the date, the place and the version, the position of each party (who, when and the comments), and the participants. Without a recorded joint survey, nothing remains. A firm that already had a template adds the marker itself.
- The **Statement of facts** template determines the look of that document, in the four languages.
- The **Draft survey report** template determines the look of that document, in the four languages.
- The **Invoice** template determines the look of invoices and credit notes, in the four languages. The payment QR code takes the place of the BetaalQr field. The fields **Schip** and **Haven** show what the invoice is about; in your own template from before 0.66.0 you add them yourself. See [Invoices](facturen.md).
- The template of an invoice, a letter, a certificate, the statement of facts, the draft survey report or the joint survey statement that you **never changed** follows Quaymark: when an improved template is supplied, it is added by itself as a new version, and the old one stays in the list. What you saved yourself stays in place. The report and the quotation never change by themselves.
- **Save as new version** checks the document and the markers. An unknown marker is refused, with the reason. **Check** only looks at the fields, not at the markers.
- At the bottom, the **Markers** panel says how many sections the saved version does not use yet, with their marker: for example a section Quaymark added later (a new section only arrives by itself in the template of a new firm). A marker without data leaves nothing in the report: adding it is safe.

## See also

- [Standard texts](standaardteksten.md)
- [Survey types](soorten-survey.md)
