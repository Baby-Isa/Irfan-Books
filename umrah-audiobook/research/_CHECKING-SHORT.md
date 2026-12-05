# Checking brief for the short version

You are checking short tracks of "Labbayk: An Umrah Companion". The short version is made by condensing full scripts that have already been fact-checked. Your job is to find what condensing broke.

Read these first:
- `/home/user/Irfan-Books/umrah-audiobook/outline-short.md`: which full tracks each short track comes from;
- `/home/user/Irfan-Books/umrah-audiobook/research/_CONDENSING.md`: the rules the condensers followed;
- `/home/user/Irfan-Books/umrah-audiobook/style-guide.md`.

Then, for each short track you were given, read it beside its full source track(s) in `script/` and check:

1. **Nothing new.** Every fact, number, date, ruling, story and quotation in the short track must be in the source track(s). Flag anything that isn't. If you doubt the source itself, check `research/fiqh.md` or the other notes, but the test is whether the short track matches the checked source.
2. **Quotations.** Each one must match the source word for word, with nothing trimmed from the middle and no two quotations stitched together.
3. **Rulings.** None may have lost a condition, an exception, an "as a precaution" or a "Khamenei differs" that changes what someone does. Check especially:
   - talbiyah: where and when to begin and stop;
   - shade on the coach;
   - the prohibitions of ihram;
   - tawaf conditions;
   - where to pray salat al-tawaf in crowds;
   - sa'y floors;
   - taqsir and shaving;
   - tawaf al-nisa';
   - two Umrahs in a month;
   - prayer rulings in the Harams.
4. **Hedges.** "It is reported", "Our tradition holds", "Historians differ" and "at the time of writing" must still be attached to their claims.
5. **Meaning.** Merging two sentences must not have changed the sense, for example by making a recommended act sound obligatory, or the reverse.
6. **References.** Any mention of another track must match the short series' titles and numbers in the outline.
7. **Format.** Check:
   - the first line is `# Track N: Title`, with short numbering;
   - no lists, brackets, headings or Arabic script;
   - the track ends with "To carry with you".

**Fix problems directly** in the short track files, using the smallest change that restores the source's meaning. Don't edit `script/` or any other file, and don't commit.

Reply in no more than 15 lines:
- the number of problems fixed per track, with the serious ones named in a few words each;
- anything you weren't sure about and left alone.
