# Code sample: checks on every AI-written email

A small, real piece of the [B2B outreach pipeline](../../projects/02-b2b-outreach-pipeline.md), made standalone so it can be read and run.

## What it does

Before a person sees an AI-written email, plain code checks it against the brand's banned words and punctuation rules. A draft with problems is marked "Needs Review" and the reasons are written next to it.

## Why it is built this way

- **Rules are code, not a request to the model.** The prompt also lists the banned words, but the model is never trusted to have followed it.
- **The list belongs to the people who own the voice.** It is one spreadsheet cell, written by hand. The parser accepts commas, semicolons and new lines, and skips full sentences.
- **Every problem is reported.** The reviewer sees all reasons at once, in plain words.
- **A failed check does not block the person.** The draft stays readable; it only cannot look ready.

## Run it

```bash
python guardrail.py
```

```bash
python -m pytest test_guardrail.py
```

It needs Python 3.10 or newer and, for the tests, pytest. There are no other dependencies and no data in this folder.

## What is different from the live version

The logic is the same. The live pipeline reads the list from Google Sheets, runs these checks on first emails, follow-ups, replies and translations, adds a separate AI language check for non-English drafts, and writes the result back to the sheet.
