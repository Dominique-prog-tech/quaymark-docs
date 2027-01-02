---
description: "Invoices and credit notes: propose an invoice from a file, adjust the draft, issue it with a number and payment QR code, and correct it with a credit note."
---

# Invoices

All invoices and credit notes of the firm. An invoice is usually made from the file, from the time and expenses recorded on it.

## Opening the screen

Click **Invoices** in the menu on the left. The list shows the newest first. The status appears as a coloured label:

- **Draft**: no number yet, free to change;
- **Open**: issued and not yet fully paid;
- **Overdue**: the due date has passed and something is still outstanding;
- **Paid**: fully paid (see [Payments](betalingen.md));
- **Credited**: corrected with a credit note.

A credit note itself is **Issued**, with a minus sign before the amount: that way an export adds up to what was actually invoiced. The **Outstanding** column shows what is still to be paid on an invoice. Choose **Unpaid** under **Status** to see only the open and overdue invoices. Choose a year under **Year** to see only the invoices of that year: the revenue of that year, excluding VAT, then appears above the list. It is the same amount as on the revenue card of the dashboard, and a click on that card opens the list with that year. The same status appears on the invoice itself and on the **Time and expenses** tab of the file.

Viewing invoices requires the right **View invoices**; the role **Office staff** grants it. Drafting, issuing and sending them requires the right **Draft and issue invoices and credit notes**. The administrator sets these rights under **Administration**, **Roles**.

![Invoices with New invoice and a Draft for HQ-2026-0007](images/facturen-en.png "The invoices")

## Proposing an invoice from a file

1. Open the file and choose the **Time and expenses** tab.
2. Click **Propose invoice**.

Quaymark creates a draft for the principal of the file:

- if the survey type has a **fixed fee**, one line with that amount;
- otherwise one line per surveyor with their hours times their hourly rate, and a separate line for the surcharge (weekend, public holiday or night) where it applies, the night surcharge only for the hours at night;
- then the expenses marked **Recharge**.

The first line names the vessel and the port. They are also at the top of the invoice, under **Our file**, so your client sees at once what it is about.

Anything already on another invoice is left out. The rates come from [Rates](tarieven.md). If an hourly rate is missing, the line is at 0.00 and Quaymark says so.

If Quaymark says **There is nothing to invoice**, the survey type has no fixed fee, the file has no open time entries and no expense is set to **Recharge**. Fill in the fixed fee under [Rates](tarieven.md), enter the time, or set an expense to **Recharge**, and propose the invoice again.

## Adjusting the draft

A draft has no number yet and can be changed freely: customer, office, date, date of supply, language, reference and lines. **Add line** adds a line. You choose the **currency** from the same list as on the file. A draft you do not need is discarded with **Delete**, on the right in red.

After a change, click **Save** first: **Preview (PDF)**, **Issue** and **Delete** then appear again. A line you are still working on is saved too.

If you remove a line that came from the file, Quaymark asks what to do with it when you save, in the window **No longer on this invoice**:

- **Invoice later**: the work returns to [To invoice](#to-invoice) and to the next proposal for this file;
- **Do not recharge**: the work no longer appears under To invoice. An expense is set to Do not recharge; time entries stay with this invoice.

The **date of supply** is the day the work was delivered. An invoice from **Propose invoice** gets the last day of the time entries on it; without time entries the field stays empty. The date appears on the invoice and is sent along via Peppol. If the field is empty, Quaymark warns you on the draft, and before issuing and sending. Fill in the date before you issue the invoice; afterwards it is no longer possible. Leave the field empty for an advance payment.

![A Draft with Customer, Office, Lines and Add line](images/factuur-en.png "A draft invoice")

**VAT** is proposed according to the customer:

- the same country as the firm: the normal rate;
- another EU country, with a VAT number: **reverse charge** (the customer pays the VAT);
- another EU country, without a VAT number: the normal rate;
- a country outside the EU: **outside scope**.

If needed, adjust it per line. The legal statement for reverse charge or outside scope appears on the invoice.

**Preview (PDF)** shows the invoice as it will be sent, marked PREVIEW. Nothing is saved.

## Issuing

This requires the [company details](bureaugegevens.md) (name, address, VAT number and IBAN) and the customer's country on their [contact record](relaties.md). With reverse charge, their VAT number must be on that record too.

Click **Issue** and confirm. The invoice then gets:

- its **number**, per office and per year (F-HQ-2026-0001);
- its **due date** according to the principal's payment term (on the contact record), otherwise the firm's;
- a **structured payment reference** and a **payment QR code** a banking app can scan.

The PDF is recorded with its fingerprint (SHA-256). After that the invoice can no longer be changed or deleted. An invoice cannot be dated in the future, nor earlier than the last issued invoice of the same office. If a colleague changed the draft in the meantime, Quaymark issues nothing and shows the new state: check it and click again.

## Sending by email

An issued invoice or credit note is emailed with **Send by email** in the **By email** block. There is already an address under **To**; you can change it. Quaymark takes the address this invoice last went to, otherwise **Email for invoices** on the customer's contact record, otherwise their ordinary address. If the last email to an address bounced, Quaymark suggests another known address.

The PDF goes along as an attachment, with a short text in the language of the invoice: the number and the date, and for an invoice what is **still due**, the due date and the payment reference. If it has been paid or credited, the email says nothing remains to be paid. The window shows that sentence before you send.

Every email stays in the block, with the address and its status at the recipient: for example **Sent**, **Delivered** or **Bounced**. If it bounced, the email did not arrive: check the address and send it again.

If it is **not certain** whether an email was sent, because ADM One did not answer or Quaymark restarted while sending, the block warns you. Send it again to the same address: if the email had already been sent, the customer does not get a second one. To another address it is a new email. If you do not need to know, for example because the address was wrong, click **Dismiss the warning**. The email stays in the list as **Not certain if sent**.

A trial version does not email outside the firm; the window then says so.

## Sending via Peppol

An issued invoice or credit note can be sent electronically to the customer's accounting with **Send via Peppol**. Quaymark first checks that the customer is on the Peppol network. Their VAT number is needed for that: fill it in on their [contact record](relaties.md).

Every attempt is listed in the **Peppol** block of the invoice:

- **Accepted**: the invoice has been sent. **Check status** shows whether it was delivered.
- **Refused**: the reason is shown. Correct it and send again.
- **Unknown**: no clear answer came back. The invoice may have been sent. Check the status, or simply send again: the same invoice is never sent twice.
- **Not certain whether it was sent**: ADM One did not answer, or Quaymark restarted while sending. Click **Send via Peppol** again and choose **Submit again**. If the invoice had already been sent, it is not sent a second time and you see that in the block.

If the customer is not on Peppol, send the invoice [by email](#sending-by-email).

## Foreign currencies

An invoice takes the currency of the [file](dossiers.md). If that is not the euro:

- the **proposal** converts the [rates](tarieven.md), which are in euros, into the currency of the file, at the reference rate of the European Central Bank (ECB). Quaymark tells you which rate it used. Expenses are entered in the currency of the file: they are not converted;
- on **issuing**, Quaymark fixes the rate of the invoice date: the last one the ECB published on or before that day. The invoice states the **equivalent in euros**: excluding VAT, the VAT and including VAT, with the rate and its date. The rate and the equivalent also appear on the invoice in Quaymark;
- the **revenue** on the home page counts in euros, at the rate of each invoice;
- the invoice can also go through **Peppol**: the VAT is then also sent in euros, at the rate shown on the invoice. That is the same amount as the equivalent on the invoice.

Without a rate (the ECB rate is temporarily unavailable), Quaymark does not issue the invoice and says so. Try again later: Quaymark never calculates with an estimated or old rate. An invoice in euros is not affected.

## Correcting with a credit note

An error on an issued invoice is corrected with **Create credit note**. A draft credit note is created for the full amount. Only once it is issued is the invoice credited, and are its time entries and expenses released for a new invoice.

The credit note is dated today. You can change the date, but not to a day before the date of the invoice. The same day is allowed.

## A separate invoice

**New invoice** in the list creates an invoice without time or expenses, for example for an advance.

## To invoice

The work of each file that is not yet on any invoice: the open time entries, the rechargeable expenses and the fixed fee of completed files, as an estimate excluding VAT, in the currency of the file. The estimate calculates like the invoice proposal, with the surcharges for weekend, night and the public holidays of the office's country. For a file in a currency other than the euro, the estimate converts the rates at today's exchange rate, like the proposal. If there is no rate today, the estimate stays empty and the list says so; the dashboard then shows **no rate** next to that currency. Open the list with **To invoice** on this page, or with the **To invoice** card on the dashboard.

- The largest estimate is at the top.
- A click on a row opens the file's **Time and expenses** tab: that is where you propose the invoice. → [Proposing an invoice from a file](#proposing-an-invoice-from-a-file)

## See also

- [Company details](bureaugegevens.md)
- [Rates](tarieven.md)
- [Templates](sjablonen.md)
