# Research brief: Umrah audiobook

## The project
We are writing a spoken-word audio companion to Umrah, with a shorter section on Hajj. It works like a podcast series: 15 to 25 tracks, probably 6 to 8 hours in all. A synthetic British voice will read the scripts.

The listener is a Khoja Shia Ithna'ashari Muslim from the UK. They are going on Umrah with an experienced group, and they will fly into **Jeddah**. We don't yet know whether Medina comes before or after Makkah, so cover both orders. They follow **Ayatullah Sistani**. Where Ayatullah Khamenei's rulings commonly differ, note the difference.

The listener wants two things:
1. **Practical knowledge.** A map of the land: the places, how they connect and their history. Then what to do, in order, in each place, and why.
2. **Spiritual depth.** The backstory and deeper meaning of each rite and place, what to be thinking about, and how to get the most out of each place.

## Your job
You are one of five researchers, each with one topic. Write your notes to the file named in your task. The writers draft every script from these notes, and a checker verifies the scripts against them. **The notes are the only bridge between the sources and the scripts.** Anything you don't record can't be used, and anything you record wrongly will reach the listener's ears.

## Rules
1. **Every fact carries its source.** For a held book, give the file and page (the extracts have `[p. N]` markers). For a web page, give the exact URL. Write "unsourced" if you have no source; never fill a gap from memory.
2. **Quotations are verbatim.** Copy them exactly, inside quotation marks, with the source. This covers Qur'an, hadith, du'a and scholars' words. Never write a hadith, du'a or verse from memory. If you can't find a reliable text, say so.
3. **Qur'an in English** comes only from `SRC/sources/quran/en.qarai.txt` (format `sura|aya|text`). Cite it as "Q 2:125 (Qara'i)".
4. **Separate what is certain from what is disputed or reported.** Mark contested historical claims, and any difference between Shia and Sunni accounts, as such. Give the Shia account fully and respectfully. Avoid polemic.
5. **Arabic for the ear.** Wherever a short phrase will be spoken (a talbiyah, a short dhikr, a name), give a simple transliteration with its English meaning. The voice can't read Arabic script.
6. **Be generous with detail.** Stories, numbers, distances, names and the reasons behind things are what make the audio vivid. Long notes are fine. Organise them under clear headings, in the order a pilgrim meets things.
7. End your file with a short **"Gaps and doubts"** list: what you couldn't confirm, and what needs a human or a printed book.

## Where things are
- `SRC=/tmp/claude-0/-home-user-Irfan-Books/0a4d5f36-4987-5237-abdc-2933ba780d71/scratchpad/wt`. The held books, as text with page markers, are in `SRC/sources/extracts/`:
  - `lantern.md`: Lantern of the Path (Misbah al-Shari'a), attributed to Imam al-Sadiq.
  - `inner_secrets.md`: Sayyid Haydar Amuli, *Inner Secrets of the Path*. It has a long section on Hajj.
  - `forty_hadith.md`: Imam Khomeini, *Forty Hadith*.
  - `nahj.md`: Nahj al-Balagha, trans. Qutbuddin.
  - `sahifa.md`: al-Sahifa al-Sajjadiyya, trans. Chittick.
  - `kernel.md`, `journey.md`, `light.md`, `self_knowledge.md`.
  - `mafatih.md`: Mafatih al-Jinan. **Its English covers only the rubrics, and its Arabic is broken; see `SRC/sources/maps/mafatih.md`.**
  - `duas-*.md`: du'as from duas.org, including Du'a 'Arafah.

  `SRC/sources/maps/*.md` are guides to each book. The original PDFs are in `SRC/sources/books/`.
- The earlier prayer audiobook in the same series, for tone, is in `/tmp/claude-0/-home-user-Irfan-Books/0a4d5f36-4987-5237-abdc-2933ba780d71/scratchpad/prayer/prayer-audiobook/`.
- **Web.** Use a WebFetch tool if you have one. Otherwise use the Agent tool with `subagent_type: "web-fetch"`, giving it full URLs and the exact question. `curl -sL` in Bash also works for many sites: sistani.org, duas.org and wikipedia.org answered 200. al-islam.org refuses curl (403) but works through web-fetch. leader.ir did not answer. Prefer primary or scholarly pages: sistani.org, the marja's own sites, al-islam.org, duas.org, and encyclopaedias for physical facts.
- Write only inside `/home/user/Irfan-Books/umrah-audiobook/research/`. Don't commit, and don't touch other files.

## Reply
When you finish, reply with no more than 15 lines: what you covered, how long the file is, and the main gaps. The detail belongs in the file.
