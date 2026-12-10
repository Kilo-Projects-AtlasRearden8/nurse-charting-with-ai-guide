# De-Identification: Removing Patient Details Before You Use AI

## Why this matters

As a nurse, you spend your shift observing patients, giving medications, and recording what happens. At the end of the shift you write your notes. It is tempting to copy those details straight into an AI tool and ask it to polish your writing. Do not do that with real patient information.

Public AI tools are not private filing cabinets. Anything you paste into a public chatbot could be stored, reviewed by the tool's makers, or used to train future models. If that text contains a patient's name, room number, diagnosis, or date of birth, you may have just shared protected health information with a company that is not part of your care team.

This guide shows you how to de-identify your shift notes before they ever touch an AI tool. De-identification means removing or changing details that could identify a specific person. Once the details are gone, the remaining text is safe enough to draft with AI.

This is education only. It is not legal advice, and it does not replace your facility's HIPAA policies. Always follow your employer's rules first.

## What counts as patient-identifying information

Before you paste anything into AI, scan your notes for these details and remove or replace them:

1. **Names** — the patient's full name, first name, last name, nickname, or initials. Also remove names of family members, friends, or visitors mentioned in the note.
2. **Dates of birth** — full dates of birth, ages combined with other details, or admission dates that could narrow down a person.
3. **Room and bed numbers** — room 312, bed B, wing 2. A room number plus a shift time can identify a patient on a small unit.
4. **Phone numbers, addresses, and email addresses** — home addresses, work addresses, or contact numbers.
5. **Social Security numbers and medical record numbers** — MRNs, account numbers, or insurance IDs.
6. **Specific dates and times of events** — "fell at 2:15 p.m. on October 4" can identify a patient when combined with unit and shift. Use relative timing instead: "fell during the afternoon medication pass."
7. **Rare or unique conditions and injuries** — an unusual diagnosis, a specific surgery date, or a rare allergy can identify someone even without a name, especially on a small unit. Generalize where possible: "post-op abdominal surgery" instead of "laparoscopic cholecystectomy on October 3."
8. **Device and equipment details** — specific ventilator settings, pump IDs, or wound vac serial numbers tied to one patient.
9. **Photos and scans** — never upload photos of patients, wristbands, labels, or printed charts to an AI tool.

## Safe vs. unsafe examples

Here is the same shift event written two ways.

### Unsafe — do not paste into AI

> Mrs. Eleanor Whitaker, room 412, DOB 03/14/1952, fell in the bathroom at 8:40 p.m. on 10/04/2026. She weighs 152 lbs and is post-op day 2 from a total knee replacement. Dr. Patel ordered a stat CT scan. Her son Marcus Whitaker was at the bedside. MRI scheduled for tomorrow at 9 a.m. in radiology.

Why this is unsafe: full name, room number, date of birth, exact date and time of the fall, specific surgery, ordering physician's name, family member's name, and a future appointment. Any one of these details could identify the patient; together they make identification trivial.

### Safe — de-identified version

> Elderly patient, post-op day 2 from knee replacement, fell in the bathroom during the evening medication pass. Provider ordered a stat CT scan. Adult child was at the bedside. Follow-up imaging scheduled for the next morning.

Why this is safer: no name, room number, date of birth, exact date, physician name, or family member name. The clinical facts remain, but no single detail points to a specific person.

### Another unsafe example

> Mr. Darnell Lewis in room 208 refused his 6 a.m. lisinopril 10 mg today. He said it makes him dizzy. I notified Dr. Okafor and documented the refusal in the MAR.

### Safe de-identified version

> Patient refused the morning ACE inhibitor dose during the 6 a.m. medication pass, reporting dizziness. Provider notified and refusal documented in the medication record.

## How to de-identify your notes before using AI

Follow these steps every time:

**Step 1: Write your rough notes during or right after the shift.** Use whatever is convenient — paper, a phone note, or a scratch document. Do not worry about polished wording yet.

**Step 2: Copy your rough notes into a local document, not into AI.** Open a plain text file or word processor on your own computer or device.

**Step 3: Scan for identifiers.** Read through line by line and mark every name, date, room number, and unique detail.

**Step 4: Replace or remove each identifier.** Use the replacements in the table below.

| Instead of | Write |
|---|---|
| Patient's name | "the patient" or "Patient A" |
| Room and bed number | "the patient on the unit" or omit |
| Date of birth | "elderly patient," "adult patient," or "pediatric patient" |
| Exact date and time | "during the morning shift," "overnight," or "this shift" |
| Doctor's name | "the provider" or "the ordering provider" |
| Family member's name | "family member," "visitor," or omit |
| Specific rare diagnosis | General category, such as "post-op orthopedic patient" |
| Medical record number | Omit entirely |

**Step 5: Re-read the de-identified version.** Ask yourself: if someone who works on this unit read this, could they figure out which patient it is? If yes, remove more detail.

**Step 6: Only now paste the de-identified text into AI.** Use it for drafting, rewording, or organizing — never for clinical decisions.

## What to keep and what to lose

Keep: clinical observations, tasks completed, responses to care, general timeframes (morning shift, overnight), and your own actions as the nurse.

Lose: names, room numbers, dates of birth, exact dates, provider names, family names, and any detail rare enough to single out one patient on your unit.

## A quick sanity check

Before you hit send in an AI chat, read your de-identified note out loud and ask:

- Did I include any names — patient, family, or staff?
- Did I include a room number or bed number?
- Did I include a date of birth, admission date, or exact event date?
- Could someone on my unit tell who this is from the details left?

If the answer to any of these is yes, edit again before pasting.

## Remember

De-identification protects patients and protects you. It takes two extra minutes, and it is the difference between using AI safely and accidentally sharing private health information with a public tool. When in doubt, leave the detail out. You can always add the specifics back into your facility's official charting system yourself — never let AI handle the real patient record.

This guide is education only. It is not medical advice and not a substitute for your facility's privacy and documentation policies. When this guide and your facility policy disagree, follow your facility policy.
