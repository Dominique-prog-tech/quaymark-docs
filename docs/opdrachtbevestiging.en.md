---
description: "The principal confirms the instruction and the firm's general terms and conditions, through a link or in the principal portal; with proof of who, when and which version."
---

# Confirmation of instruction

With a confirmation of instruction you record that the principal accepts the instruction, the rate and the firm's general terms and conditions. The principal confirms through a link in an email, or in the principal portal.

## Setting up the terms and conditions

At the bottom of the menu, click **Administration**, then the **Terms and conditions** tile. This screen requires the right **Manage general terms and conditions** (by default only the administrator; you give it under **Administration**, **Roles**).

1. Click **New version**. The text of the current version is already filled in, in every language it has.
2. Adjust the text. One language is enough: a language left empty shows the text of the first language you filled in.
3. Click **Save version**.

If nothing has changed compared to the current version, Quaymark does not record a new one: a version that changes nothing gets no number. The new version applies to every confirmation you send afterwards. A version is never changed or deleted: the principal always accepts one specific version. Double-click a version to see its text and its fingerprint (SHA-256).

Without terms and conditions, no confirmation of instruction can be requested.

## Sending a confirmation

At the top of the file record is the **Confirmation of instruction** box, with the status of the file.

1. Save the file with a principal.
2. Click **Request confirmation**.
3. Choose the principal's **Contact person**, or choose **Other address** and fill in the **Email**.
4. Click **Send**.

The principal receives an email with a link, with your firm's name and reply address. You find the email in the file's journal, under **Emails**. The link is valid for 14 days. **Send again** creates a new link and withdraws the previous one; **Withdraw** invalidates the link without sending a new one.

The confirmation describes the instruction: the file number, the survey type, the vessel, the name of the port, the date, the principal's reference, the rate and the description. The rate comes from the accepted quotation, otherwise from the framework agreement with the principal, otherwise from the firm's rates. Rates and framework agreement are in euros, and that is how the rate appears in the confirmation. If the file's currency is not the euro, the amount in that currency is added as an indication, with the ECB rate of that day: the invoice later converts at the rate of its own day. A quotation is already in the currency of the file. → [Rates](tarieven.md)

## What the principal sees

The link opens a page with the instruction and the general terms and conditions, in four languages. The principal types their full name, ticks that they agree, and clicks **Confirm the instruction**. They can also choose **I do not confirm this instruction**. After that, the link no longer works.

If the principal has access to the principal portal, they see the same confirmation with the file and can also confirm or decline there. Afterwards the portal shows with the file who confirmed or did not confirm, and when. → [How do I give a principal access to the principal portal?](hoe/klantenportaal.md)

## Terms in the portal

If the firm has terms and conditions, the principal also accepts them when they submit a **New instruction** or **Accept** a quotation in the principal portal. The version in force is shown below the form, in the principal's language. They tick **I accept the general terms and conditions**; without the tick they cannot submit or accept. If you record a new version in the meantime, the portal says the terms have changed and shows the new text. They then accept that version.

Quaymark keeps the version they accepted, with its fingerprint, their account, their language and the time. You see it on the request and in the **Confirmation of instruction** box of the file, next to **Confirmed by quotation** or **Confirmed by request**. If the firm has no terms and conditions, nothing changes. A quotation you accept yourself, and a request or quotation from before 14 December 2026, carry no acceptance of the terms.

## The status of the file

- **Not sent**: no confirmation has been sent yet.
- **Sent**: the principal has not replied yet.
- **Email not sent**: the email with the link was refused or held back, or ADM One could not be reached. The message shown when sending gives the reason. The link itself does work: pass it on yourself, or click **Send again**.
- **Email uncertain**: ADM One did not answer, or Quaymark restarted while sending. Click **Send again** and choose the same address. The link then stays the same, and if the email had already been sent, the principal does not get a second one. If the instruction has changed since, a new email goes out with a new link. An amount in another currency keeps the rate of the first attempt.
- **Accepted**: with the name the principal typed, the time, the channel (via the link or in the principal portal) and the version of the terms.
- **Declined**: the principal does not confirm this instruction. Get in touch and, if needed, send a new confirmation.
- **Expired**: the link expired after 14 days without a reply.
- **Withdrawn**: the firm withdrew the link.
- **Confirmed by quotation** or **Confirmed by request**: the file was created from a quotation the principal accepted, or from a request in the principal portal. The explanation next to the status says which of the two. A separate confirmation is then not needed. A request through the [web form](aanvragen.md#web-form) does not count: that form is anonymous, anyone can fill it in. Such a file starts as not confirmed; send the person who submitted it a confirmation. → [Quotations](offertes.md), [Requests](aanvragen.md)

Every acceptance or refusal also appears as a note in the file's journal.

## What is kept

Quaymark keeps what the principal was shown (the instruction and the version of the terms, with a fingerprint), and for a reply through the link the name, the time, the IP address, the browser and the fingerprint of the page shown. In the principal portal, it is the principal's account. All of this is only added, never changed. If a file is deleted after its retention period, its confirmation goes with it. → [Retention periods](bewaartermijnen.md)

## Issuing a report without a confirmation

If the file has no accepted confirmation, the **Report** tab shows a warning. When issuing, Quaymark asks for a **Justification**: why are you issuing the report anyway? It is kept with your name and the time, and then appears in the **Confirmation of instruction** box. Click **Continue issuing** to go on. → [Files](dossiers.md)

## See also

- [Files](dossiers.md)
- [Quotations](offertes.md)
- [Rates](tarieven.md)
