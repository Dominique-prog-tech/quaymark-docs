---
description: "Messages per file between principal and firm: in the principal portal and on the file, with attachments, read receipt and the bell."
---

# Messages

A principal asks their question about a file in the principal portal, and the firm replies on the file itself. The whole conversation stays with the file, with the attachments, and not in a mailbox.

![The Messages tab of a file: a question from the principal and the reply from the firm](images/berichten-en.png "Messages")

## The Messages tab

Every file with a principal has the **Messages** tab. Whoever may view files can read; writing requires the right **Edit files** (**Administration**, **Roles**).

- Write your message and click **Send**. Add attachments if that helps: at most 5, each at most 10 MB (PDF, photo, Word, Excel, text or email). You can choose more than once; the cross removes a file. If a file is not accepted, only that file is left out and the screen says why.
- The principal's messages are on the left, the firm's on the right. Under your own messages is **Read on** with the date, or **Not read yet**.
- A message you had not read yet carries the label **New**. Opening the tab reads the conversation.
- A message is never changed or deleted. Correct a mistake with a new message.

If the file has no principal, there is nobody to talk to. First choose a principal on the **General** tab.

If the principal has no access to the principal portal, or has not chosen a password after the invitation, the tab says so at the top: nobody sees your message and no email is sent. If their portal notifications are off, the tab says they get no email. The link takes you to the principal's record, where you arrange access (**Principal portal** tab).

## The Messages screen

Click **Messages** in the menu for every conversation with a principal, the most recent first, with the latest message and how many are still **Unread** for you. The **Status** column says **Awaiting reply** as long as the latest message comes from the principal, even if someone has already read it; after your reply it says **Replied**. A click on a row opens the Messages tab of the file.

![The Messages screen with every conversation, the latest message and the number unread](images/berichten-overzicht-en.png "Messages")

## The bell

The bell at the top right shows a new message from a principal to the surveyor of the file and to whoever on the firm's side already wrote in that conversation. If the file has no surveyor and nobody has written yet, everyone who may edit files sees it. This also applies if none of them can read the bell, for example a freelancer or someone whose account is disabled. A click on the notification opens the conversation.

## What the principal sees

In the principal portal the conversation is at the bottom of the file page, under **Messages**. The firm appears with the name of the staff member and the name of the firm.

- For each message from the firm, the principal receives an email with a link to the portal. The text itself is not in the email: it stays behind the sign-in with two-step verification.
- If the principal has not read your previous message yet and an email about it went out in the last 24 hours, they receive no second one for a new message. After that they do again.
- The email follows the principal's notification preference. → [Contacts](relaties.md#principal-portal)

## In the evidence package

The conversation is part of the evidence package of the file, in the folder `messages/`: `conversation.json` and `conversation.csv` (the names are in the language of the file) with sender, time, text and when the other side read it, and the attachments. Each attachment is verified against its fingerprint (SHA-256); if one does not match, Quaymark does not create a package. → [Files](dossiers.md)
