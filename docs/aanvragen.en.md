---
description: "Instructions from the principal portal and the web form on your website: view, accept or decline."
---

# Requests

The instructions that principals submitted in the principal portal, or that someone sent through the request form on the firm's website. A request only becomes a file once the firm accepts it.

## Opening the screen

Click **Requests** in the menu on the left. If requests are waiting, the dashboard shows how many. A new request also appears on the bell at the top right.

![Requests with the column Source and one row per request awaiting a decision](images/aanvragen-en.png "The requests")

## The list

- By default you only see the requests awaiting a decision. Tick **Also accepted or declined** for the rest. This choice stays when you open a request and come back to the list.
- Double-click a row to open the request.
- The **Source** column shows where the request comes from: **Portal** or **Website**. A web request has no principal yet: the **Principal** column then shows who sent it.

## Request

On the left is what the principal filled in: who submitted the request, the survey type, the vessel, the port and terminal, the requested date, the reference, the description and the attachments (for example the letter of instruction or the stowage plan). A PDF opens in a window, another file is downloaded.

If the principal accepted the terms and conditions when submitting, the **Terms and conditions** line shows which version was accepted, by whom and when. → [Terms in the portal](opdrachtbevestiging.md#terms-in-the-portal)

- **Accept**: choose the office, the vessel, the surveyor, the time and the report language. For the vessel, Quaymark suggests an existing vessel if the IMO number, ENI number or name matches; otherwise a new vessel from the request's details. If the request had no IMO or ENI number (the principal does not have to fill it in), enter the **Kind** and the **IMO number** or **ENI number** for a new vessel; without a number Quaymark does not create a vessel. If the number already belongs to a vessel, the field says so and Quaymark uses that vessel. The requested time is already filled in. With a surveyor and a time the file becomes **Scheduled**, otherwise **New**. Quaymark then creates the file, copies the attachments to the **Documents** tab and sends the principal an email. The report language is filled in from the principal; if they have none, from the web form or the survey type. If something is still missing (the office, or for a web request the principal or the survey type), a message at the top of the form says what; Quaymark then creates nothing yet.
- If you choose a surveyor and a time, Quaymark warns you straight away, as on the schedule: absent, a public holiday, overlap with another file or a missing qualification. It remains a warning. → [Warnings](planning.md#warnings)
- If the principal of the request is in the recycle bin, **Accept** does not create a file. Restore the contact first under **Administration**, **Recycle bin**, or choose **Decline**.
- If the firm works with this vessel for another principal, and this principal is a party there, a warning appears above **Accept**. → [Conflicts of interest](dossiers.md#conflicts-of-interest)
- **Decline** asks for a reason. The principal sees it in the portal and in the email. **Insert a standard reason** puts a fixed sentence in the box (no surveyor available, outside our area of operation, survey type not offered, conflict of interest, insufficient information), in the principal's language; the window says which. You can pick more than one and adjust the text afterwards.
- Deciding requires the right **Edit files** (**Administration**, **Roles**). A request is decided only once: if two colleagues click at the same time, the second is told it has already been decided.

## Attachments in the portal

Under **New instruction** the principal adds at most 5 files of at most 20 MB each: PDF, photo, Word, Excel, text or email. They can choose more than once: files already there stay, and the cross removes one. If a file is not accepted, only that file is left out and the portal says why.

## Web form

The firm can put a request form on its own website. Whoever fills it in needs no account. The form sends the details to Quaymark, and half a minute later the request appears on this screen, with the **Website** badge and a notification on the bell at the top right. Because the form is anonymous, such a request does not count as a confirmation: the file starts as not confirmed, and you send the person who submitted it an [confirmation of instruction](opdrachtbevestiging.md).

- **Setting up**: ask ADM Concept for a website key for your firm, and give it to your web developer with the technical explanation at <https://platform.digitalcloud.be/docs/leads-contactformulier>. → [How do I put a request form on our website?](hoe/aanvraagformulier.md)
- **The fields**: name, email, phone, company, subject and message always come through. If you want Quaymark to fill in the vessel, port or survey type as well, give the fields one of the names below (capitals, accents and spaces do not matter). Everything else, and a value that is not right (a wrong IMO number, a port that is not a UN/LOCODE), goes into the description. If the description is longer than 4000 characters, Quaymark shortens it and states at the end how many characters were left out.

| Field | Field name (one of) | Value |
|---|---|---|
| Vessel | ship, vessel, schip, navire, Schiff | the name |
| IMO | imo, IMO number | 7 digits, checked |
| ENI | eni, ENI number | 8 digits |
| Port | port, haven, Hafen, locode | UN/LOCODE, e.g. BEANR |
| Terminal | terminal, quay, berth, kaai, quai | free text |
| Survey type | survey type, soort survey, type d'expertise, Besichtigungsart | the code or name of a survey type |
| Preferred date | preferred date, gewenste datum, date souhaitée, Wunschtermin | 20/11/2026 or 2026-11-20 14:30, in the firm's time |
| Reference | reference, referentie, référence, Referenz | the requester's reference |

- **The principal**: when you click **Accept**, you choose the principal. If a contact or contact person has the same email address as the requester, that contact is suggested. You can choose another, or **New contact** creates one from the requester's details (a company with the requester as contact person, or a person). If the survey type was not recognised, you choose it here as well.
- **The requester** receives an email when the request is accepted or declined, in the language of the form. That email has no link: they have no access to the portal.

## Notifications to the principal

The principal's portal users receive an email when their request is accepted or declined, when a file is scheduled, moved or cancelled, when the firm sends a quotation or a message, and when a report, letter, certificate, invoice or credit note is issued. Each email gives the vessel, the principal's reference and your file number in the subject, and the vessel and the port in the text; the name of your firm is at the bottom. The email has no attachment, only a link to the portal. You turn it off per contact on the Principal portal tab; each user can also turn it off (if it is off for the contact, the Notifications page in the portal says so).

The email about the schedule goes out ten minutes after your last change. If you move a file again within that time, the principal receives one email, with the latest time. → [Moving and the end time](planning.md#moving-and-the-end-time)

Every notification sent is on the file, under **Journal**, **Emails** tab, with the address and the status at the recipient. Anything about an invoice or quotation is only visible there to those who may view invoices.

## See also

- [Contacts](relaties.md#principal-portal)
- [Files](dossiers.md)
