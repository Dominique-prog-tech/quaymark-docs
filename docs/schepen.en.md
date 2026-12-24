---
description: "The vessels the firm surveys, seagoing and inland."
---

# Vessels

The vessels the firm surveys, seagoing and inland.

## Opening the screen

In the menu on the left, click **Vessels**.

## The list

- **Number** is the IMO number of a seagoing vessel or the ENI number of an inland vessel.
- The **search box** searches name, number, kind, vessel type, flag and year built.
- Double-click a row to open the **record**; the arrow at the start of the row opens it in a new tab. **New vessel** creates one.
- The **Journal** bar to the right of the list opens the journal of the row you are on: **Notes**, **Tasks**, **Attachments** and **History**, as on the record. Click another row once and the journal follows: no need to open the vessel to see what has been noted on it. The arrow at the top closes it again.

![The Vessels list with the New vessel button](images/schepen-lijst-en.png "The Vessels list")

## Vessel

The details of one vessel.

![The vessel KAAIMEEUW with its Particulars](images/schip-en.png "A vessel")

- **Vessel**: kind (seagoing or inland), name, IMO number, ENI number and flag. A seagoing vessel has an **IMO number** (7 digits, the last one is a check digit), an inland vessel an **ENI number** (8 digits). Each number occurs only once, the recycle bin included.
- **Particulars**: vessel type, classification society, year built, gross tonnage, deadweight, number of holds and number of tanks. The number of holds or tanks determines how many empty rows a table per hold or tank gets in a file, unless the vessel keeps its holds and tanks (see below).
- Set a vessel you no longer use to **inactive**: it disappears from the choice list of new files and of a request (unless the number in the request matches). The **Active** column in the list shows it.
- If you open a vessel that is in the recycle bin (for example from an old file), the record says so at the top and it can only be viewed.

A saved vessel has the **Documents** tab (plans, certificates, tables, in folders) and the journal. These documents also appear on every file of the vessel, under **From the vessel**. **Delete** moves the vessel to the recycle bin. The administrator puts it back under **Administration**, **Recycle bin**, with **Restore**. A new vessel gets your [standard folders](standaardmappen.md) at once, also when it is created from a file, a request or a quotation.

The **Survey history** tab shows all files of the vessel, newest first: date, survey type, principal, port and status. An on-hire and its off-hire refer to each other under **Linked file** (see the Conditions and attendance block of a [file](dossiers.md#file)). A click on a row opens the file.

## Holds and tanks

The **Holds and tanks** tab keeps the holds and tanks per vessel, so that a next visit reuses them:

![Holds and tanks of the KAAIMEEUW with Prefill from the counts, Capacity and Sounding table](images/schip-ruimen-en.png "Holds and tanks")

- a **Name** (Hold 1, Tank 3P) and a **Type**: hold, cargo tank, ballast tank, fuel tank or other;
- the **Capacity** with its unit (m³, L, bbl, t, kg, LT or ST);
- the **Sounding table**: an attachment of the vessel (Documents tab), for example the sounding table of a tank. A click on the name opens it: a PDF in a window, any other file as a download. If the document is in the recycle bin, the list shows **Document no longer available**: restore it or choose another sounding table. If the sounding table is not among the documents yet, upload it directly in the window;
- a **Note**.

**Prefill from the counts** creates Hold 1 up to the number of holds, and Tank 1 up to the number of tanks, as filled in on the General tab. A name that already exists is skipped. Under **⋯** on a row you find **Edit**, **Move up** and **Move down** (one place up or down in the list) and **Delete**; a double-click on a row opens it too.

A hold inspection certificate on a file of this vessel immediately gets one line per hold. So does a table per hold or per tank (see [Survey types](soorten-survey.md)): a row per hold or tank of this list, in this order, with the name in the first column if that is text. If you choose another vessel on the file before filling anything in, the rows follow the new vessel; what you already filled in stays.

## Gauging certificate

An inland vessel has the **Gauging certificate** tab: the **number**, **Valid until** and the **gauging table**, with for each draught (cm) the displacement (tonnes). The gauging in a file calculates with it (see [Files](dossiers.md#barge-gauging)).

![Gauging certificate of the JOHANNA-W with Certificate number, Valid until and the Gauging table](images/schip-ijkbrief-en.png "Gauging certificate")

Paste the gauging table as two columns from a spreadsheet, one line per draught; a header line is allowed. Quaymark reads it at once and shows the number of lines and the range, or the line it cannot read. Next to it you see the table as Quaymark reads it. Draught and displacement must increase, otherwise **Save** is not possible. An expired certificate gives a warning here. At the top you see when and by whom the certificate was saved; a change that is not saved yet says **Not saved**. A gauging that is already saved keeps calculating with the certificate of that time: if you change the certificate, no saved gauging changes (see [Files](dossiers.md#barge-gauging)). A number with a single point or comma followed by exactly three digits (1.052) can be a thousands separator or three decimals: Quaymark then refuses the line, unless the table shows elsewhere which sign is the decimal separator. Write such a number without a thousands separator (1052).

## See also

- [Files](dossiers.md)
