# Drafting brief (for each script writer)

You are writing narration scripts for "Labbayk: An Umrah Companion". It is an audio series, read by a synthetic British voice, for a Khoja Shia listener from the UK who follows Ayatullah Sistani. They are going on their first Umrah, with an experienced group.

Their trip: they **fly into Medina**, stay some days, enter ihram at **Masjid al-Shajarah**, take a night coach to **Makkah**, perform the Umrah, stay some days, then **fly home from Jeddah**.

Read these in full before writing:
1. `/home/user/Irfan-Books/umrah-audiobook/style-guide.md`. Follow it exactly.
2. `/home/user/Irfan-Books/umrah-audiobook/outline.md`. Read the whole series plan, especially "Boundaries between tracks": tell each story only in its own track, and elsewhere refer back in a sentence.
3. The voice to match. Read the earlier series in this project:
   - `/tmp/claude-0/-home-user-Irfan-Books/0a4d5f36-4987-5237-abdc-2933ba780d71/scratchpad/prayer/prayer-audiobook/script/01-introduction.md`
   - `…/script/10-sujud.md`
4. The research sections named for your tracks in `research/`:
   - Use `grep -n '^#' research/X.md` to find the headings.
   - Read whole sections, not just the parts you've grepped.
   - Also read each research file's "READ FIRST" section and its "Gaps and doubts".

Hard rules:
- **Quotations:** every quotation, hadith, du'a, verse, story, number and date comes from the research notes, word for word for quotations, with the source named lightly in the sentence. Nothing comes from memory. If the notes mark something as tradition, contested, weak or *mursal*, say so in plain words ("It is reported…", "Our tradition holds…", "Historians differ…").
- **Your own translations:** FIQH passages marked [tr.] are the researcher's own translations. Paraphrase them ("Sayyid Sistani's ruling is that…"); don't present them as his exact words.
- **Rulings:**
  - Get them exactly right. Where FIQH marks a point as an obligatory precaution, say "as a precaution, you should…".
  - Where Khamenei commonly differs, add one sentence.
  - On anything fiddly, the listener can "ask your group's scholar".
- **Arabic:** no Arabic script. Use transliteration in *italics*, with the meaning straight after. Keep a fixed spelling: check `pronunciations.tsv` and use its spellings where a word is listed.
- **Length:** hit the word target for each track, within plus or minus 10%. Check with `wc -w`.
- **Format:**
  - First line is `# Track N: Title`.
  - Plain paragraphs.
  - `---` alone on a line for a section pause.
  - No lists, headings, brackets or abbreviations inside the text.
  - Numbers in words where a reader would say them; "four hundred and fifty kilometres" is fine.
- **Ending:** end each track with "To carry with you": one or two things to hold in the heart, then a one-line close. Don't use a stock sign-off.
- **New spellings:** if you introduce an Arabic word the voice may mispronounce, add a line `written<TAB>respelling` to `research/pron-<your group letter>.tsv`. Don't edit `pronunciations.tsv` itself.

Write your files to `/home/user/Irfan-Books/umrah-audiobook/script/NN-slug.md`, one per track.

Don't commit, and don't edit any other file.

Before you finish:
1. Re-read each track aloud in your head.
2. Cut throat-clearing.
3. Check every quotation against its note.

Reply in no more than 15 lines:
- word count per track;
- anything you wanted to say but couldn't source;
- any place where the notes conflict.
