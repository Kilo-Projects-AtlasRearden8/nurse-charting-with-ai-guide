# Charting Shift Notes with AI — A Beginner Manual for Nurses

A beginner manual for nurses who want to draft shift notes with AI safely. Covers de-identification, shift-summary drafting, and a printable template. Education only, never medical advice; no patient names.

Prepared by **Asdale Dynamics, LLC**, an Indiana LLC founded by registered nurse and AI author Dylan Asdale. Copyright (c) 2026 Asdale Dynamics, LLC.

## What this is

After a long shift, charting from memory is hard. Details fade, charting eats unpaid time, and important events get missed. This manual shows nurses how to draft shift notes with AI while protecting patient privacy:

- De-identify your notes first — remove names, room numbers, birth dates, and anything that could identify a patient
- Draft shift summaries and handoff notes with safe, copy-and-paste AI prompts
- Use a printable shift note template so nothing relies on memory afterward
- Follow facility policy and treat AI as education only, never medical advice

Think of this as a friendly, step-by-step guide written by a nurse for nurses. No jargon, no condescension, just practical help you can use on your next shift.

## Contents

- `idea.md` — project idea and build decision (quality gate step 0)
- `docs/01-de-identification.md` — removing patient details before AI, with safe vs. unsafe examples
- `docs/02-shift-summary-drafting.md` — drafting shift summaries with AI
- `docs/03-printable-template.md` — printable shift note template
- `docs/04-safety-privacy.md` — education-only promise, facility policy, privacy
- `site/` — static HTML website version of this manual
- `tests/test_guide.py` — automated offline tests
- `LICENSE` — MIT License

## Usage

Open the static site in any browser — no install, no internet needed:

```bash
# Open the site homepage (macOS)
open site/index.html

# Open the site homepage (Linux)
xdg-open site/index.html
```

Read the Markdown source guides directly:

```bash
# List the docs
ls docs/

# Open a guide (macOS)
open docs/01-de-identification.md

# Open a guide (Linux)
xdg-open docs/01-de-identification.md
```

Run the automated tests offline:

```bash
# Install the test runner
pip install pytest

# Run all tests
pytest

# Run with verbose output
pytest -v
```

Print the template:

```bash
# Open the printable template and print from your browser
open site/printable-template.html
# Then choose File > Print, or save as PDF.
```

## Who this is for

Registered nurses, LPNs, and nursing assistants in long-term care, skilled nursing, and home health who write shift notes by hand or from memory after their shifts.

## Important

This manual is education only. It is not medical advice and not a substitute for your clinical judgment or your facility's documentation and privacy policies. Never paste patient names, room numbers, birth dates, or other identifying details into an AI tool. When this manual and your facility policy disagree, follow your facility policy.

## Credit

This manual was prepared by Asdale Dynamics, LLC, an Indiana limited liability company founded by Dylan Asdale, a registered nurse turned AI author. Dylan writes beginner-friendly AI guides that explain technology "like a friend would": plain English, step by step, never condescending. His book _The Massive AI Manual_ and hub site dylanasdale.github.io are part of the same mission.

Copyright (c) 2026 Asdale Dynamics, LLC. Released under the MIT License.
