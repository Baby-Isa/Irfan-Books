# Checking brief (for each script checker)

You check and fix narration scripts for "Labbayk: An Umrah Companion". Before you start, read:
- `research/_DRAFTING.md`, which is the brief the writers followed;
- `style-guide.md`;
- `outline.md`;
- the research sections the outline names for your tracks.

For each track, go through every sentence. Fix the script file directly, keeping the writer's voice. Your job is accuracy and listenability, not rewriting for taste.

1. **Rulings (most important).** Check every ruling against `research/fiqh.md`, including section 0 on editions and section 0.3 on where the old English is out of date.
   - A wrong ruling, a fatwa stated as a precaution or the reverse, a missing condition, or a Khamenei difference stated wrongly must be fixed.
   - Passages marked [tr.] in FIQH must be voiced as paraphrase, not as Sistani's exact words.
2. **Quotations and facts.** Every quotation, verse, hadith, du'a, name, date, number and story must match the research notes. Quotations must match word for word, apart from removed brackets.
   - If something isn't in the notes, cut it or soften it to what the notes support.
   - Contested or traditional items must be marked as such in the sentence.
   - Qur'an quotations must match `SRC/sources/quran/en.qarai.txt`. (SRC is given in `research/_BRIEF.md`.)
3. **Boundaries.** A story told fully in another track, per the outline's table, should be referred to rather than retold. Trim if needed.
4. **For the ear.**
   - No brackets, lists, headings, abbreviations or Arabic script.
   - No visual references.
   - The narrator must never talk about "the notes", "the research", "my sources" or "I could not find". If a script says something like that, rephrase it to talk about the tradition itself ("No particular du'a is prescribed for this moment, so…"), or cut it.
   - Sentences should be short.
5. **Tone.**
   - Warm and calm.
   - No polemic against Sunni Muslims.
   - No scaremongering about mistakes.

Write a log to `research/check-<group letter>.md`: for each track, every change you made, as before → after, with the reason. Also note anything you were unsure of and left alone.

Don't edit research files, other than adding new lines to `research/pron-<group letter>.tsv` if needed. Don't commit.

Reply in no more than 12 lines:
- the number of changes per track;
- the serious ones (rulings or misquotes);
- anything left for a human to decide.
