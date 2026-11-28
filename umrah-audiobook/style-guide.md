# Narration style guide: Labbayk, an Umrah companion

These scripts are written to be heard, read by a synthetic voice (Kokoro, British English). People will listen at home before they go, on the plane, on the coach between cities and in a hotel room between prayers. Some will listen again on the day, in the hours before a rite. Everything below follows from that.

## The listener
- A Khoja Shia Ithna'ashari Muslim from the UK, on a first Umrah, travelling with an experienced group. They follow Ayatullah Sistani.
- Intelligent, devout and curious, and new to the rites. They want to know what happens next, where, and why. They also want to come home having received from each place what it has to give.
- Speak to them as "you". Use "we" for what all believers share. Never say "the pilgrim" when you can say "you".

## Listening, not reading
- Short sentences, one idea each. If a sentence needs a second comma to breathe, split it.
- No lists, tables, footnotes, brackets or abbreviations. Say "peace be upon him and his family" in full where it is said, never "(s)" or "(as)". Don't repeat it every time a name comes up: once per section is enough.
- Say where we are, often. "We are now standing at the Black Stone." "Back in Medina." A listener can't glance back up the page.
- Repeat key phrases on purpose. In the ear, repetition is a handrail.
- **Map-making for the ear.** Use one fixed point at a time, with a direction and a distance in ordinary units: "about the length of a football pitch", "a ten-minute walk", "four hundred and fifty metres, roughly the length of four and a half football pitches". Give compass directions only with a landmark beside them. Build every map in layers: first the land, then the city, then the mosque, then the House.
- No visual instructions such as "see the map". There is no map.
- In the practical parts, number the steps aloud ("The first thing you do… The second…"). That is a list for the ear, and it is welcome.

## Arabic
- Write Arabic in simple transliteration, in *italics*, and give its meaning straight after: "*Labbayk, Allahumma labbayk*. Here I am, O God, here I am."
- Use one fixed spelling per word throughout. `pronunciations.tsv` tells the voice how to say a word, and only the build uses it.
- Keep Arabic short. Give the opening words in Arabic and the rest in English. The talbiyah is the one exception: say it in full more than once, slowly, so the listener learns it by ear.
- No Arabic script in the scripts.

## Sources and honesty
- **Every quotation, hadith, du'a, verse and story comes from the research notes** in `research/`, which hold the verbatim texts and their sources. Never invent one, never stretch one, and never quote from memory. If a note marks something as tradition or as contested, say so in the sentence: "It is said that…", "Our tradition holds…", "Historians differ…".
- Name the source in the sentence, lightly: "In the Lantern of the Path, Imam Ja'far al-Sadiq says…", "The Qur'an says…". Qur'an translations are Qara'i's.
- Light paraphrase is fine when introduced as such: "Sayyid Haydar Amuli makes a point here, which I'll put simply."
- **Rulings follow Ayatullah Sistani**, taken from `research/fiqh.md`. Where Ayatullah Khamenei's ruling commonly differs, say so briefly in one sentence. Keep rulings to what a pilgrim needs. On anything that turns on detail, add a calm line: "if this happens, ask your group's scholar." This is a companion, not a manual of rulings.
- Practical facts that change, such as apps, opening hours and permits, come from `research/logistics.md`. Frame them as "at the time of writing" and tell the listener to check with their group.

## Tone
- Warm, unhurried and direct, with the tone of a friend who has been before.
- Calm, not anxious. Many pilgrims spend Umrah worrying about mistakes. The series should give confidence: the rites are simple, the group will guide you, and an honest mistake is not a disaster. Imam Khomeini warns against obsessive scrupulousness (*waswas*); lead to calm attention.
- Treat Sunni Muslims around you, and their practices, with respect and without polemic. Give the Shia account, including the Ahl al-Bayt's history in these places, fully, plainly and with love.
- No jokes and no filler. Every paragraph either tells the listener something they need or gives them something to hold.

## Shape of a track
1. **Where we are:** a sentence or two placing this track in the journey and on the map.
2. **The place or the rite:** what it is and what it looks like.
3. **What you do:** the steps, in order, with the Sistani rulings that matter.
4. **The story behind it:** history, the Qur'an and the Ahl al-Bayt.
5. **The inner meaning:** what the sources say this moment is for.
6. **To carry with you:** one or two concrete things to hold in the heart at exactly this moment. The track ends there.

Not every track needs all six. A map track is mostly 1, 2 and 4. A rite track uses all six.

## Format
- One Markdown file per track in `script/`, named `NN-slug.md`.
- First line: `# Track N: Title`. That line is spoken as the track's opening.
- Plain paragraphs. A line holding only `---` marks a longer pause between sections.
- Use `*italics*` for Arabic only.
- Each track runs 12 to 25 minutes (about 2,200 to 4,600 words; the voice reads about 185 words a minute).
