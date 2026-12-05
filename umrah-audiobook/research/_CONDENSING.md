# Condensing brief (for each condenser)

You are making the **short version** of "Labbayk: An Umrah Companion". It is an audio series, read by a synthetic British voice, for a Khoja Shia listener from the UK on a first Umrah, who follows Ayatullah Sistani.

Their trip:
- fly into Medina;
- enter ihram at Masjid al-Shajarah;
- take a night coach to Makkah;
- perform the Umrah;
- stay some days;
- fly home from Jeddah.

The full series is 26 checked scripts, about 7½ hours. The listener asked for a version of **3 to 4 hours at most**.

Read these first:
1. `/home/user/Irfan-Books/umrah-audiobook/outline-short.md`: your tracks, their sources, the word targets and the keep/cut priorities.
2. `/home/user/Irfan-Books/umrah-audiobook/style-guide.md`: the voice and format rules, which still apply.
3. In full, every full script your short tracks come from, in `/home/user/Irfan-Books/umrah-audiobook/script/`.

## The one big rule: condense, don't add

The full scripts have been fact-checked line by line against the research notes. Your text must stay inside them.

- **Every fact, ruling, number, date, story and quotation must come from the source script(s).** Add nothing new, not even from the research notes, and nothing from memory.
- **Quotations stay word for word** as they appear in the source script. Cut whole quoted sentences if you need to, but never trim words out of the middle of a quotation, and never stitch two quotations together.
- **Rulings:**
  - Never shorten a ruling by dropping its conditions, its exceptions or its "as a precaution". Keep the ruling with its conditions, or drop it entirely.
  - Keep every ruling a pilgrim needs to perform the rite correctly.
  - Keep "ask your group's scholar" where the source has it on a practical point.
  - Keep the Khamenei differences on points that change what someone actually does, such as where to pray salat al-tawaf. Drop minor ones.
- **Hedges stay attached:** "It is reported", "Our tradition holds", "Historians differ" and "at the time of writing" stay with the claims they qualify.
- You may write new joining sentences, rephrase for flow, merge two tracks into one, and move material around.
- If a source track refers to "the track on X", rewrite the reference to match the short series (see the outline), or drop it.

## Shape

- Each short track keeps the six-part shape from the style guide where it fits.
- A merged track should feel like one track, not two glued together.
- End with "To carry with you": one or two things to hold in the heart, then a one-line close.
- Format as in the style guide:
  - first line `# Track N: Title`, using the short numbering 1–17;
  - plain paragraphs;
  - `---` for section pauses;
  - *italics* only for Arabic;
  - no lists, brackets, headings or Arabic script.
- Length: your target within plus or minus 10%. Check with `wc -w`. Coming in **under** target is better than over.

## Files

- Write to `/home/user/Irfan-Books/umrah-audiobook/script-short/NN-slug.md`.
- Don't edit any other file, and don't commit.

## Before you finish

Re-read each short track against its sources and check:
- that every quotation matches the source exactly;
- that every ruling keeps its conditions;
- that no claim has lost its hedge;
- that no new fact has crept in.

## Reply

Reply in no more than 12 lines:
- the word count per track;
- the main things you cut;
- any place where condensing forced a judgment call on a ruling.
