# Is this document, diary or photograph what it says it is?

Use this when the question is about the thing itself: a letter found in an attic, a diary nobody knew, a collection in private
hands, a famous photograph. It comes before reading the source: a forged letter that two books quote is still forged.
Based on Williams, The Historian's Toolbox, 5th edition, ch. 9 and 13, and the cases named below (R-20270101-2).

## 1. Say what it claims

One line: who made it, when, where, and what this copy is (the original, a copy, a transcription, a printed text). Most things are
only a later copy taken for the original; that is no fraud. If nobody can show an original, say so first.

## 2. Follow it back

Write each point below with the address of the page you read it on, in brackets. A point without such a page gets the words "not looked up"
and the search you would run, and nothing else. What you remember of a famous piece counts as not looked up.

- **First seen**: when and where does it first turn up in a catalogue, a book or a newspaper? A gap between its date and that day is
  the thing to explain. An old chest, a fire that took the original and an owner who will not show it are gaps, not explanations.
- **Owners**: each hand from the maker to now. A chain with a hole is a lead, never a proof.
- **Who gains**: money, a family's rank, a cause.
- **Who examined it**: search the title with "forgery", "authenticity" and "provenance" (`hw.py oa search`). Somebody has often done the work.

## 3. Test the inside from here

- **Words younger than the date**: `hw.py verify words letter.txt --year 1765` for English. It lists words and pairs that print
  hardly knew around the date and used much later. How to read it: below.
- **Dates**: does the weekday fit the date in the calendar of that place (`hw.py cal date`)? Were the people alive, in that office and in that town?
- **Later knowledge**: a name, title or border that came afterwards; a remark that fits what we know now too well.
- **One printed book behind it**: every fact is in one published work, and its mistakes are there too.

## 4. Tests that cannot be done from here

Ink, paper, watermark, binding and handwriting need the object and a laboratory. Say who examined it, when and by what method, or that
nobody has. A handwriting match counts only against a sample that is certain itself: the forged Hitler diaries of 1983 were "confirmed"
by comparison with other forgeries of the same man.

## 5. Photographs

The caption is a claim of its own, often written later. Look for other frames of the same scene (has a body, a weapon or a flag moved?), for
objects that do not fit the caption, and for the first publication. Staged, mislabelled, retouched and composed are four different findings.

## 6. What to say

Genuine, a copy, altered, forged or not settled, with the strongest reason and who holds it. One odd word is a question, not a verdict.
A forgery stays a source, for the time and the aims of its maker. Until it is settled, cite nothing that rests on the document alone.

## Reading `verify words`

Give it about 240 words of the document alone: cut the editor's notes, headings and page numbers out first. English only, years 1720 to 1979.
In passages of that length, with texts the command was not tuned on:

| Passages | 3 or more flags | Flags each |
|---|---|---|
| genuine, 1750 to 1861 (24) | 3 | 0 to 5, none at all in 16 |
| written by two language models as if from 1776 to 1861 (12) | 9 | 1 to 9 |
| the Horn Papers, a frontier diary forged in the 20th century (11) | 11 | 6 to 13 |

- **Look at each flag before you count it.** Most flags in the three genuine passages had a plain reason: an editor's footnotes left in the
  text, spelling made modern ("headquarters" for "head-quarters", "today" for "to-day"), and words that became common about 50 years later.
  Ask for the older spelling in a second file; if that is not flagged, the word is a transcriber's.
- **Then weigh what is left.** A thing or a phrase that print has only a century later ("smelter", "liquidity") says more than three
  pairs of everyday words. Open the word in a historical dictionary before you call it impossible: speech is older than print.
- **No flags prove nothing.** A careful forger, a copied original and many texts dated after 1850 pass. Names and the first word of a
  sentence are never looked at. Books with a wrong date in the collection can hide a late word.
- Say how many words and pairs were asked (`asked`) and how many were left out (`not_asked`).
