---
description: "The schedule per surveyor: scheduling files by dragging them, absences, public holidays, warnings and your own calendar."
---

# Schedule

Who does which file, and when: one column per surveyor, with the files as blocks in time.

## Opening the screen

Click **Schedule** in the menu on the left. You see today; at the top right you choose a day, a work week or a week, and the arrows let you browse.

Scheduling and recording absences requires the right **Schedule and record absences**; with only **View the schedule** you can look but not change. The administrator sets these rights under **Administration**, **Roles**.

The schedule refreshes every minute. If you move a file that a colleague has moved in the meantime, nothing happens: Quaymark shows the new schedule and asks you to drag again if you still want to.

![Schedule with To schedule, Add absence and the column of Demo Surveyor](images/planning-en.png "The schedule")

## To schedule

On the left are the open files without a surveyor or a time, with their number, status, survey type, vessel, port and surveyor (if already chosen), and the time if it is already known. Double-click a card to open the file. From six cards on, a search field appears above them: by number, vessel, survey type, port or surveyor.

## Scheduling a file

Drag a card from **To schedule** onto a surveyor's column and the hour at which the work starts. The file gets that surveyor and that time, and a file with status **New** becomes **Scheduled**. Another status stays as it is.

You can also fill in the time on the file itself: **Scheduled for** and **Scheduled until**.

## Moving and the end time

- Move a block to another hour, another day or another surveyor.
- Stretch a block to change the end time. Without an end time, a file takes two hours on the schedule.
- Click a block for **Open survey file** or **Back to To schedule**: the time is cleared, the surveyor stays, and a file with status **Scheduled** becomes **New** again.

Each file is shown in the time of its office, as on the file itself.

If the principal follows their files in the portal, they receive an email about the scheduled time ten minutes after your last change. So you can still move things: they receive one email at most, with the difference from the last time they were given. If you move a file, take it off the schedule or cancel it, the email says so too. → [Notifications to the principal](aanvragen.md#notifications-to-the-principal)

The schedule shows the hours from 06:00 to 20:00. If the days shown contain something earlier or later, such as a vessel arriving at night or an on-call duty, it adds those hours, in grey; if it runs past midnight, the whole day.

## Columns

Every user of the firm has a column. With **Choose columns** you take people who never go on site, such as the administration, off the schedule. This applies to the whole firm. If a survey or on-call duty is in their name after all, the column comes back by itself.

A file of someone whose account is disabled is in the **Unassigned** column. Drag it to a colleague's column.

## Absences

**Add absence** records leave, sick leave, training or another absence, for a user, from one day up to and including another. It appears at the top of that user's column. Click it and choose **Edit absence** to change or delete it; a deleted absence goes to the recycle bin (**Administration**, **Recycle bin**), with the name, the type and the days. Sick leave is health data: colleagues who do not schedule only see **Absent**, without the note. The user themselves and those who schedule see the type and the note.

If surveys are already scheduled on those days, a message at the top lists them after you save. A click on a survey shows its day.

## Public holidays

The public holidays of the country of your offices appear automatically, at the top of each column. If Quaymark does not know the holidays of a country, the schedule says so above the calendar. If they arrive later, it says that too, and fills itself in.

## Warnings

If a file falls on an absence of the surveyor, a public holiday or another file of the same surveyor, that is allowed: a vessel does not wait for a holiday to end, and two short jobs in the same port go together. The block then turns red, and the schedule says why.

If the survey type requires a qualification the surveyor does not hold validly on that day, the schedule warns in the same way. See [Qualifications](bevoegdheden.md).

You get the same warnings on a file's record and when accepting a request, as soon as you choose a surveyor and a time.

## My calendar

At the top of the schedule is the **My calendar** block. It puts your own scheduled files and on-call duty in your Google or Microsoft (Outlook) calendar.

1. Click **Connect with Google** or **Connect with Microsoft**.
2. Sign in and give permission. You then return to the schedule automatically.
3. Your account now has a separate **Quaymark** calendar.

What it contains:

- **Every file you are the surveyor of**, as soon as it has a time, from **Scheduled for** to **Scheduled until** (without an end time, two hours). The title is the number and the survey type; the description gives the vessel, the port and a link to the file. The principal and amounts are not included.
- **Your on-call duty**, with the office.
- From one month back to twelve months ahead. A closed file stays; a cancelled or deleted file disappears.

Quaymark updates your calendar after every change to the schedule, a file or the on-call duty. **Update now** does it straight away. It works one way only: what you change in Google or Outlook on a Quaymark appointment does not come back, and the next update puts it right again.

Times are in Belgian time. If an office is in another time zone, its local time is added to the description.

The block warns you when only you can solve something:

- **Permission expired**: connect again with the button in the message. Until then, your calendar is not updated.
- **Your calendar would become empty**: if you had at least ten appointments and suddenly have none, Quaymark only sends that after you confirm.

**Disconnect** first empties the Quaymark calendar, then breaks the connection. You delete the empty calendar yourself in Google or Outlook.

## In the field app

The surveyor sees their schedule in the field app, also without network: the open files assigned to them, per day (**Earlier (still open)**, **Today**, **Tomorrow**, **This week**, **Later**, **Not scheduled**). Each file shows the time slot in the office's time, the vessel, the port and the terminal. **Navigate** opens the device's maps app on the terminal and the port. → [My files in the field app](veldapp/mijn-dossiers.md)

## See also

- [Files](dossiers.md)
- [How do I schedule a file?](hoe/dossier-plannen.md)
