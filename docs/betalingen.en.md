---
description: "Receipts from the bank feed matched to the invoices, automatically where the reference and the amount match, and reminders in three steps."
---

# Payments

This screen shows which invoices are paid and what is still outstanding. The transactions on the firm's bank account come from the ADM One bank feed.

## Opening the screen

In the menu, click **Payments**. Viewing requires the right **View invoices**; fetching from the bank, matching, recording and reminding require the right **Draft and issue invoices and credit notes**. The administrator sets these rights under **Administration**, **Roles**.

![Payments with what is still outstanding and the Reminder per invoice](images/betalingen-en.png "The payments")

## Linking the bank

The administrator links the firm's bank account in the ADM One portal (Bank). Quaymark has nothing to do for this. The linked account is shown at the top of the screen, for those who may fetch from the bank. If the bank asks to link again (after about 180 days), that is shown too; until then nothing new comes in.

Quaymark fetches the transactions when the screen opens, at most every five minutes. **Fetch now** does it immediately. If ADM One could not be reached, the screen says so and Quaymark tries again as soon as you reopen the screen.

## Automatic matching

If the structured reference of an invoice is in the transaction and the amount is exactly what is outstanding on that invoice, the invoice is paid immediately. The invoice then shows **Fully paid**, with the payment underneath. If you already recorded the same amount by hand on that invoice, Quaymark does not match by itself: the transaction is then under **To process**.

## To process

The receipts that are not fully matched yet. If you match only part of one, the receipt stays here with the rest as its **Amount**. Where possible, Quaymark makes a **Suggestion**:

- the reference matches, but the amount does not (a partial payment, or paid too much);
- the invoice number is in the text of the transfer;
- the amount is exactly the balance of one invoice of a customer with that name;
- the same amount has already been recorded by hand on that invoice. If it is the same payment, choose **Set aside**. If it is a second payment, choose **Match**; the window reminds you once more;
- the reference points to an invoice in another currency. Matching is then not possible: record the payment on that invoice with **Record payment**, in the invoice currency, and then set the transaction aside.

**Match** allocates the transaction to the chosen invoice. You can also allocate part of the amount and the rest to another invoice. Matching only works with an invoice in the same currency as the transaction; the **Currency** column shows it. **Set aside** removes a transaction that is not a customer payment, for example a refund or a transfer between your own accounts. Quaymark asks first. With **Also show items set aside** you see it again, and **Restore** puts it back under To process.

## Outstanding

The issued invoices with a balance, oldest due date first, with the status (**Open** or **Overdue**, as in the [Invoices](facturen.md) list) and the days overdue for an overdue invoice. A credit note on an invoice counts in the balance.

**Record payment** is for a payment not in the bank feed: cash, another account or set off. Say under **Note** how it was paid.

If a colleague recorded something on the same invoice in the meantime, Quaymark saves nothing and the window shows the new balance. What you typed stays. Check whether it is the same payment: if so, choose **Cancel**; if not, save again. **Match** works the same way.

## Reminders

After the number of days in [Company details](bureaugegevens.md) (by default 7, 21 and 35 after the due date), the invoice shows **Send Reminder**, then **Send Second reminder** and **Send Final notice**. Between two steps there is at least the difference between their periods (14 days by default), even if you start reminding late. A reminder is never sent by itself: only with a click and then **Send** in the window. If your firm may not email externally yet, Quaymark says the reminder was held back.

The window shows the address under **To**; you can change it. Quaymark takes the address the invoice or its reminder last went to, otherwise **Email for invoices** on the [contact record](relaties.md), otherwise the ordinary address. If the last email to an address bounced, Quaymark suggests another known address.

The email goes through ADM One, in the language of the invoice, with the invoice as a PDF, the amount outstanding, the account and the structured reference. Each step can be done once per invoice.

The **Reminder** column shows the last step, with the date, the address and the status at the recipient, for example **Delivered** or **Bounced**. The email is also on the contact, under **Journal**, **Emails** tab.

If ADM One does not answer, it is not certain whether the reminder was sent and the button stays. Open the window again later: it mentions the previous attempt and suggests the same address. Click **Send**: Quaymark first checks with ADM One whether the reminder was already sent. If so, it only saves the step and the customer does not get a second email. If ADM One cannot say, nothing is sent and you try again later. If the window says the reminder was already sent, **Send** only saves the step.

## Processed

The matched payments, with the customer, the currency, the note and who matched them. A double-click opens the invoice. With more than 200, the list shows the latest 200 and the title says so. **Undo** reverses a wrong match: the payment no longer counts and the transaction returns under To process. The payment stays on record, with who undid it.

Is the same payment on an invoice twice? Search for the invoice number under **Processed** and choose **Undo** for the payment entered by hand. Leave the one that came from the bank.

## See also

- [Invoices](facturen.md)
- [Company details](bureaugegevens.md)
- [Contacts](relaties.md)
