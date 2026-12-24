---
description: "The office's rates: fixed fee or hourly rate per survey type, hourly rate per surveyor, and surcharges for weekends, public holidays and nights."
---

# Rates

The rates Quaymark uses to propose an invoice. Amounts excluding VAT, in euros. For a file in another currency, the proposal converts them (see [Invoices](facturen.md#foreign-currencies)).

## Opening the screen

At the bottom of the menu, click **Administration**, then the **Rates** tile. Only the firm's administrator sees this screen.

![Rates with Rate list, Per survey type, Per surveyor and Surcharges](images/tarieven-en.png "The rates")

## Rate lists

At the top is the **Rate list** you are viewing. The first list applies **From the start**; the list that applies today is marked **(current)**, and below the choice you see from when to when it applies.

If your rates change on a given day, create a new list:

1. Click **New rates from…** and choose the day they take effect. Quaymark suggests the first day of next month.
2. Click **Create**. The new list starts as a copy of the rates in force on that day.
3. Adjust the amounts and click **Save**.

A file is calculated with the list of its **date of instruction**, and without a date with the list of the day it was created. A file that came in in December thus keeps the December rates, even if it is only invoiced in January. A quotation is calculated with the list of its date. The principal's framework agreement is chosen on the same day.

A list remains editable. A list that has not yet taken effect can be removed with **Delete**: files are then calculated with the previous list. The first list and a list already in force stay. If you choose a day that has already passed, the window warns you: a file with a date of instruction from that day gets the new rates in its next invoice proposal. An issued invoice never changes.

## Per survey type

Each survey type gets a **Fixed fee** (a fixed amount per file) or an **Hourly rate**, not both: once you fill in one, the other is switched off on that row. Leave both empty for a type you do not charge at a fixed rate.

## Per surveyor

A surveyor can have their own **Hourly rate**. It takes precedence over the hourly rate of the survey type. Empty means: the hourly rate of the type. A surveyor who is no longer active is only still listed if a rate is filled in for them.

## Surcharges

A surcharge as a percentage for **weekends**, **public holidays** and **nights**. The night runs from **Night from** to **Night until** (by default from 20:00 to 06:00). Weekend and public holiday apply to the whole time entry (the day it starts), the night surcharge only to the hours at night: a time entry from 18:00 to 21:00 gets one hour of night surcharge. If two apply, the highest counts; they are not added up.

## Framework agreements

A principal with its own agreements gets its rates on the contact record, Framework agreements tab. They take precedence over this rate card, including over a surveyor's rate. → [Framework agreements](relaties.md#framework-agreements)

## See also

- [Files](dossiers.md)
