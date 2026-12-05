#!/usr/bin/env python3
"""
Build the podcast site for the rendered tracks, and optionally publish it.

    python publish.py AUDIO_DIR SITE_DIR [--push]

AUDIO_DIR holds the NN-*.mp3 files made by build_audio.py. SITE_DIR gets:

    audio/NN-*.mp3                      one episode per track
    audio/labbayk-part-N.mp3            each Part in one file, to download
    feed.xml                            podcast RSS feed (serial, in order)
    index.html                          a plain page with download links
    labbayk-an-umrah-companion.epub     the scripts as an ebook
    labbayk-full-text.epub              the full 7½-hour version's text (short edition only)

With --push, SITE_DIR replaces the umrah/ folder of the gh-pages branch,
in a normal commit on top of what is there, so the prayer series at the
root of the site is left as it is.
GitHub Pages must be set to serve the gh-pages branch (repository
Settings, Pages, "Deploy from a branch", gh-pages, root).

The feed is marked serial and each episode gets an episode number and a
publication time one minute after the previous track's, so podcast apps
list and play the tracks in order rather than newest first.
"""

import datetime
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))

TITLE = "Labbayk: An Umrah Companion"
DESCRIPTION = (
    "A companion for Umrah, with a shorter guide to Hajj: a spoken map of Makkah, "
    "Medina and the land between them, each rite in order with its rulings "
    "(following Ayatullah Sistani), its history and its inner meaning. Drawn from "
    "the Qur'an, the Lantern of the Path, Sayyid Haydar Amuli's Inner Secrets of "
    "the Path, Nahj al-Balagha, al-Sahifa al-Sajjadiyya and others."
)
AUTHOR = "Irfan Books"
LANGUAGE = "en-gb"
SUBDIR = "umrah"  # published under gh-pages/umrah/, beside the prayer series at the root
PAGES_ROOT = os.environ.get("PAGES_BASE_URL", "https://baby-isa.github.io/Irfan-Books").rstrip("/")
BASE_URL = f"{PAGES_ROOT}/{SUBDIR}"
# Two editions. The short one (about 3½ hours) is what is published at
# umrah/. The full one (about 7½ hours) is kept in script/ and its text is
# offered on the same page as an ebook.
# GitHub refuses files over 100 MB, so the one-file downloads are one per
# Part rather than one for everything.
EDITIONS = {
    "short": {
        "script_dir": os.path.join(HERE, "script-short"),
        "guid": "labbayk-short-{n:02d}",
        # Fixed so re-publishing does not reshuffle episodes in podcast apps.
        "first_published": datetime.datetime(2026, 12, 5, 12, 0, tzinfo=datetime.timezone.utc),
        "parts": [
            ("Part One: Before you go", 1, 3),
            ("Part Two: Medina", 4, 6),
            ("Part Three: The Umrah", 7, 14),
            ("Part Four: Days in Makkah", 15, 15),
            ("Part Five: Hajj and home", 16, 17),
        ],
    },
    "full": {
        "script_dir": os.path.join(HERE, "script"),
        "guid": "labbayk-umrah-{n:02d}",
        "first_published": datetime.datetime(2026, 11, 28, 12, 0, tzinfo=datetime.timezone.utc),
        "parts": [
            ("Part One: Before you go", 1, 5),
            ("Part Two: Medina", 6, 11),
            ("Part Three: The Umrah", 12, 21),
            ("Part Four: Days in Makkah", 22, 23),
            ("Part Five: Hajj and home", 24, 26),
        ],
    },
}
EDITION = EDITIONS[os.environ.get("EDITION", "short")]
SCRIPT_DIR = EDITION["script_dir"]
PARTS = EDITION["parts"]
FIRST_PUBLISHED = EDITION["first_published"]
PART_FILE = "labbayk-part-{n}.mp3"
EPUB_NAME = "labbayk-an-umrah-companion.epub"
FULL_EPUB_NAME = "labbayk-full-text.epub"
ITUNES = "http://www.itunes.com/dtds/podcast-1.0.dtd"


def duration_seconds(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        check=True, capture_output=True, text=True,
    )
    return float(out.stdout.strip())


def hms(seconds):
    seconds = int(round(seconds))
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def track_info(mp3_name):
    """Title and a short description for a track, from its script."""
    slug = os.path.splitext(mp3_name)[0]
    number = int(slug.split("-")[0])
    with open(os.path.join(SCRIPT_DIR, f"{slug}.md"), encoding="utf-8") as f:
        blocks = [b.strip() for b in re.split(r"\n\s*\n", f.read()) if b.strip()]
    title = blocks[0].lstrip("#").strip().split(": ", 1)[-1]
    body = " ".join(b for b in blocks[1:] if b != "---").replace("*", "")
    body = " ".join(body.split())
    summary = body[:300].rsplit(" ", 1)[0] + "…"
    return number, title, summary


def build_site(audio_dir, site_dir):
    audio_out = os.path.join(site_dir, "audio")
    os.makedirs(audio_out, exist_ok=True)
    tracks = sorted(f for f in os.listdir(audio_dir) if re.match(r"\d\d-.*\.mp3$", f))
    if not tracks:
        sys.exit(f"No NN-*.mp3 files in {audio_dir}")

    episodes = []
    for name in tracks:
        src = os.path.join(audio_dir, name)
        shutil.copy2(src, os.path.join(audio_out, name))
        number, title, summary = track_info(name)
        episodes.append({
            "number": number, "title": title, "summary": summary, "file": name,
            "bytes": os.path.getsize(src), "seconds": duration_seconds(src),
        })

    # One file per Part. Same encoder settings throughout, so the concat
    # demuxer can join tracks without re-encoding.
    parts = []
    for n, (part_title, first, last) in enumerate(PARTS, 1):
        names = [ep["file"] for ep in episodes if first <= ep["number"] <= last]
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as lst:
            for name in names:
                lst.write(f"file '{os.path.abspath(os.path.join(audio_dir, name))}'\n")
        out_name = PART_FILE.format(n=n)
        out = os.path.join(audio_out, out_name)
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst.name,
             "-c", "copy", "-metadata", f"title={TITLE}, {part_title}", "-metadata", f"artist={AUTHOR}",
             "-metadata", f"album={TITLE}", out],
            check=True,
        )
        os.remove(lst.name)
        size = os.path.getsize(out)
        if size >= 95_000_000:
            sys.exit(f"{out_name} is {size / 1e6:.0f} MB, too close to GitHub's 100 MB limit")
        parts.append({"title": part_title, "file": out_name, "first": first, "last": last,
                      "bytes": size, "seconds": duration_seconds(out)})
    complete_seconds = sum(ep["seconds"] for ep in episodes)

    epub = os.path.join(HERE, "build_epub.sh")
    subprocess.run([epub, os.path.join(site_dir, EPUB_NAME)], check=True,
                   env={**os.environ, "SCRIPT_DIR": SCRIPT_DIR})
    if SCRIPT_DIR != EDITIONS["full"]["script_dir"]:
        subprocess.run([epub, os.path.join(site_dir, FULL_EPUB_NAME)], check=True,
                       env={**os.environ, "SCRIPT_DIR": EDITIONS["full"]["script_dir"],
                            "EPUB_TITLE": f"{TITLE}: the full text"})
    write_feed(episodes, os.path.join(site_dir, "feed.xml"))
    write_index(episodes, parts, complete_seconds, os.path.join(site_dir, "index.html"))
    print(f"Site built in {site_dir}: {len(episodes)} tracks, {hms(complete_seconds)} in total")


def write_feed(episodes, path):
    ET.register_namespace("itunes", ITUNES)
    ET.register_namespace("atom", "http://www.w3.org/2005/Atom")
    it = "{%s}" % ITUNES
    rss = ET.Element("rss", {"version": "2.0"})
    ch = ET.SubElement(rss, "channel")
    ET.SubElement(ch, "title").text = TITLE
    ET.SubElement(ch, "link").text = BASE_URL + "/"
    ET.SubElement(ch, "description").text = DESCRIPTION
    ET.SubElement(ch, "language").text = LANGUAGE
    ET.SubElement(ch, it + "author").text = AUTHOR
    ET.SubElement(ch, it + "explicit").text = "false"
    ET.SubElement(ch, it + "type").text = "serial"
    ET.SubElement(ch, it + "category", {"text": "Religion & Spirituality"})
    ET.SubElement(ch, "{http://www.w3.org/2005/Atom}link", {
        "href": BASE_URL + "/feed.xml", "rel": "self", "type": "application/rss+xml"})

    for ep in episodes:
        published = FIRST_PUBLISHED + datetime.timedelta(minutes=ep["number"])
        item = ET.SubElement(ch, "item")
        ET.SubElement(item, "title").text = f"{ep['number']}. {ep['title']}"
        ET.SubElement(item, "description").text = ep["summary"]
        ET.SubElement(item, "pubDate").text = published.strftime("%a, %d %b %Y %H:%M:%S +0000")
        ET.SubElement(item, "guid", {"isPermaLink": "false"}).text = EDITION["guid"].format(n=ep["number"])
        ET.SubElement(item, "enclosure", {
            "url": f"{BASE_URL}/audio/{ep['file']}", "length": str(ep["bytes"]), "type": "audio/mpeg"})
        ET.SubElement(item, it + "episode").text = str(ep["number"])
        ET.SubElement(item, it + "episodeType").text = "full"
        ET.SubElement(item, it + "duration").text = hms(ep["seconds"])

    ET.ElementTree(rss).write(path, encoding="utf-8", xml_declaration=True)


def track_range(part):
    if part["first"] == part["last"]:
        return f"track {part['first']}"
    return f"tracks {part['first']}–{part['last']}"


def write_index(episodes, parts, complete_seconds, path):
    full_text_line = "" if SCRIPT_DIR == EDITIONS["full"]["script_dir"] else (
        f'<p>A longer version of about seven and a half hours, with more of the history, '
        f'du\'as and stories, as an ebook to read: <a href="{FULL_EPUB_NAME}" download>{FULL_EPUB_NAME}</a></p>')
    part_links = "\n".join(
        f'<li><a href="audio/{pt["file"]}" download>{html.escape(pt["title"])}</a> '
        f'<span>{track_range(pt)} · {hms(pt["seconds"])} · {pt["bytes"] / 1_000_000:.0f} MB</span></li>'
        for pt in parts
    )
    rows = "\n".join(
        f'<li><a href="audio/{html.escape(ep["file"])}" download>{ep["number"]}. '
        f'{html.escape(ep["title"])}</a> <span>{hms(ep["seconds"])}</span></li>'
        for ep in episodes
    )
    page = f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<style>
:root {{ --bg:#faf8f3; --fg:#222; --muted:#6b6457; --accent:#1f5f4a; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#16181a; --fg:#e8e6e1; --muted:#a39d91; --accent:#7cc4a8; }} }}
body {{ background:var(--bg); color:var(--fg); font:17px/1.55 Georgia, serif; max-width:40rem; margin:0 auto; padding:2rem 16px; }}
h1, h2 {{ font-weight:normal; margin-bottom:.2rem; }}
h2 {{ font-size:1.15rem; margin-top:2rem; }}
p {{ color:var(--muted); }}
a {{ color:var(--accent); }}
ol {{ list-style:none; padding:0; }}
li {{ display:flex; justify-content:space-between; gap:1rem; padding:.45rem 0; border-bottom:1px solid color-mix(in srgb, var(--muted) 30%, transparent); }}
li span {{ color:var(--muted); font-variant-numeric:tabular-nums; }}
.big {{ display:inline-block; margin:1rem 0; padding:.7rem 1.1rem; border:1px solid var(--accent); border-radius:6px; text-decoration:none; }}
</style></head><body>
<h1>{TITLE}</h1>
<p>{html.escape(DESCRIPTION)}</p>
<h2>Download a whole Part as one MP3</h2>
<p>{len(episodes)} tracks, {hms(complete_seconds)} in all.</p>
<ol>
{part_links}
</ol>
<p>The text of these tracks as an ebook: <a href="{EPUB_NAME}" download>{EPUB_NAME}</a></p>
{full_text_line}
<p>Or add this feed to a podcast app: <a href="feed.xml">{BASE_URL}/feed.xml</a></p>
<h2>Or one track at a time</h2>
<ol>
{rows}
</ol>
</body></html>
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(page)


def push(site_dir):
    """Replace gh-pages/umrah/ with site_dir, keeping everything else on gh-pages."""
    repo = subprocess.run(["git", "-C", HERE, "rev-parse", "--show-toplevel"],
                          check=True, capture_output=True, text=True).stdout.strip()
    remote = subprocess.run(["git", "-C", repo, "remote", "get-url", "origin"],
                            check=True, capture_output=True, text=True).stdout.strip()
    with tempfile.TemporaryDirectory() as tmp:
        def git(*args):
            subprocess.run(["git", "-C", tmp, *args], check=True)
        subprocess.run(["git", "clone", "-q", "--depth", "1", "--branch", "gh-pages", remote, tmp], check=True)
        target = os.path.join(tmp, SUBDIR)
        shutil.rmtree(target, ignore_errors=True)
        shutil.copytree(site_dir, target)
        open(os.path.join(tmp, ".nojekyll"), "w").close()
        git("add", "-A")
        git("-c", "user.name=podcast-bot", "-c", "user.email=podcast-bot@users.noreply.github.com",
            "commit", "-q", "-m", f"Publish {TITLE} {datetime.date.today().isoformat()}")
        git("push", "-q", "origin", "gh-pages")
    print(f"Pushed to gh-pages/{SUBDIR}. Feed: {BASE_URL}/feed.xml")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    audio_dir, site_dir = sys.argv[1], sys.argv[2]
    build_site(audio_dir, site_dir)
    if "--push" in sys.argv[3:]:
        push(site_dir)


if __name__ == "__main__":
    main()
