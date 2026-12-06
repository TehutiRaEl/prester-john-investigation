#!/usr/bin/env python3
"""Repair the #066, #067, #068 PARTIAL transcript files built from the
saved panel PDFs (browser task ran 2026-11-29 05:11-05:34 PST, measured).

Fixes, in the same classes as repair_063_065.py:
- Header: caption_source window 2026-11-27 00:31-00:54 PST -> 2026-11-29
  05:11-05:34 PST; fetched_date 2026-11-27 -> 2026-11-29; the stale
  summary note replaced per file with a note recording the tail scope
  (verified blocks + seam). CC line STANDS on all three (asserted present).
- #66: Chapter 7 heading restored ('Mercy and accountability' 27:34 —
  heading mangled into the 27:27 segment line, same class as the #64 ch54
  restore); 2 merged lines split (1:19:44/1:19:52, 1:54:16/1:54:24);
  1 token-only strip (1:06:20 'Skip ... navigation' with no second
  timestamp, same class as #65 1:29:11); Chapter 6 heading cleaned of
  trailing 'Sign in' bleed (report-corroborated title 'The ten
  commandments').
- #67: 7 merged lines split (2:42/2:49, 18:44/18:51, 31:02/31:10,
  34:45/34:52, 38:30/38:38, 2:11:57/2:12:04, 2:37:48/2:37:56); 3
  token-only strips (26:49, 46:57, 1:26:28 'Skip intonavigation' — the
  continuation 'into' kept); Chapter 18 time: PDF 1:00:14 governs over
  the report's 1:01:14 (raw scratch line 1043). No chapter restores.
- #68: Chapter 6 heading restored ('Defining India Superior' 15:16 —
  heading mangled into the 15:08 segment line); 9 merged lines split
  (19:22/19:32, 49:15/49:23, 56:48/56:56, 1:00:58/1:01:06, 1:09:31/1:09:38,
  1:18:18/1:18:26, 1:23:09/1:23:17, 1:31:11/1:31:18, 2:13:13/2:13:23).

Post-repair counts: #66 1028+2=1030, #67 1288+7=1295, #68 1099+9=1108.
Chapters: #66 15+1=16, #67 36, #68 34+1=35. First/last segments
unchanged; timestamps non-decreasing; chapter titles/times asserted
verbatim against the PDF.
"""
import re

BASE = "/home/hatch/workspace/prester-john"
CC_LINE = ('- The player CC button read "Subtitles/closed captions unavailable" on this video '
           'while the "Show transcript" panel was present and full — the CC button is NOT a '
           'reliable caption check; the panel is the source of truth.')
WINDOW = "2026-11-29 05:11-05:34 PST"

def parse_ts(s):
    p = [int(x) for x in s.split(':')]
    return p[0]*3600 + p[1]*60 + p[2] if len(p) == 3 else p[0]*60 + p[1]

def seg_lines(text):
    out = []
    for line in text.splitlines():
        m = re.match(r'^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.*\S)\s*$', line)
        if m:
            out.append((m.group(1), m.group(2)))
    return out

def chapters(text):
    out = []
    for line in text.splitlines():
        m = re.match(r'^## Chapter (\d+): (.*) \((\d{1,2}:\d{2}(?::\d{2})?)\)\s*$', line)
        if m:
            out.append((int(m.group(1)), m.group(2), m.group(3)))
    return out

def check_nondecreasing(segs, label):
    ts = [parse_ts(t) for t, _ in segs]
    bad = [(a, b) for a, b in zip(ts, ts[1:]) if b < a]
    assert not bad, f"{label}: decreasing timestamps {bad[:5]}"

# Expected chapter lists, verbatim from the saved panel PDFs (built files +
# the restores below). #67: 36 chapters — Chapters 37/38 are beyond the PDF
# cutoff (2:58:44) and are NOT in the PDF; ch18 time is 1:00:14 (PDF governs
# over the report's 1:01:14 — raw scratch line 1043).
CH66 = [(1, "Welcome to the tribe", "0:01"),
        (2, "Defining the continent", "5:46"),
        (3, "The code and the flow", "8:27"),
        (4, "Hosea 3 and captivity", "14:32"),
        (5, "Seeking the true king", "18:26"),
        (6, "The ten commandments", "21:59"),
        (7, "Mercy and accountability", "27:34"),
        (8, "The name of the Creator", "34:28"),
        (9, "The primitive root verb", "44:46"),
        (10, "Breath and security", "50:41"),
        (11, "Establishing the fence", "58:02"),
        (12, "Applying the code", "1:10:15"),
        (13, "The dragon imagery", "1:23:56"),
        (14, "Return to the fountain", "1:36:24"),
        (15, "Sovereign saving power", "1:46:46"),
        (16, "Dragon clouds and genealogy", "1:59:07")]
CH67 = [(1, "The KTC introduction", "0:00"),
        (2, "Ancient history perspectives", "1:06"),
        (3, "The Queen of Sheba legend", "3:53"),
        (4, "Analyzing historical titles", "6:07"),
        (5, "Seven kingdoms of Shambhala", "8:24"),
        (6, "Decoding Hebrew terminology", "11:53"),
        (7, "Forbidden histories of America", "14:06"),
        (8, "Solomon and his lineage", "16:16"),
        (9, "Interpreting historical figures", "20:04"),
        (10, "The morality of King David", "22:40"),
        (11, "Typology and phantoms", "29:08"),
        (12, "Deification of past rulers", "31:45"),
        (13, "Theories of Solomon's identity", "35:46"),
        (14, "The fountain of youth quest", "38:46"),
        (15, "Connecting Queen Tamar", "41:56"),
        (16, "Chronological reconstruction", "45:34"),
        (17, "Analyzing royal successions", "50:52"),
        (18, "Global historical events", "1:00:14"),
        (19, "Decoding royal nomenclature", "1:05:34"),
        (20, "Genealogical detective work", "1:10:16"),
        (21, "The Georgian-David connection", "1:14:12"),
        (22, "Timeline mapping", "1:17:10"),
        (23, "Succession and marriage", "1:20:16"),
        (24, "Unraveling titles", "1:24:08"),
        (25, "Prester John identified", "1:26:03"),
        (26, "Tracing the Davidic lineage", "1:30:12"),
        (27, "Historical analysis and titles", "1:35:16"),
        (28, "The battle of Sham-Kor", "1:39:20"),
        (29, "Interpreting historical figures", "1:44:16"),
        (30, "Final chronological review", "1:50:18"),
        (31, "Reflections on historical research", "2:04:15"),
        (32, "Returning to core prophecies", "2:10:19"),
        (33, "Summary of research and intent", "2:16:49"),
        (34, "Tepui and ancient geography", "2:25:58"),
        (35, "The tree stump theory", "2:47:26"),
        (36, "Dinosaur and dragon terminology", "2:51:53")]
CH68 = [(1, "The quest for Prester John", "0:01"),
        (2, "Grail mystery and romances", "3:30"),
        (3, "Magic stones and invisibility", "6:41"),
        (4, "Dragon skin and immortality", "9:01"),
        (5, "Maps and geography", "11:11"),
        (6, "Defining India Superior", "15:16"),
        (7, "Initiatory powers and symbols", "17:40"),
        (8, "David and his exile", "20:28"),
        (9, "Rebellion and false miracles", "23:27"),
        (10, "Resurrection and liberation", "25:35"),
        (11, "Invisible powers and wisdom", "28:45"),
        (12, "Crossing the river", "32:49"),
        (13, "Georgia and the Bagrationi", "37:10"),
        (14, "The Georgian kings", "40:10"),
        (15, "The Voynich manuscript", "42:32"),
        (16, "Queen Tamar and her legacy", "45:16"),
        (17, "Monarch and title connections", "51:23"),
        (18, "Sheba, Tamar, and Uriah", "52:32"),
        (19, "Tracing historical lineages", "55:28"),
        (20, "The war of the queens", "59:14"),
        (21, "The Chola dynasty", "1:02:59"),
        (22, "Hyborian history", "1:05:52"),
        (23, "The founder of Mazaka", "1:12:06"),
        (24, "Josephus and lost memories", "1:19:28"),
        (25, "The identity of Moses", "1:24:59"),
        (26, "Hanan and Kanan", "1:30:16"),
        (27, "Joshua and Quetzalcoatl", "1:41:04"),
        (28, "Septimus Severus", "1:46:49"),
        (29, "The American empire", "1:52:17"),
        (30, "David and Uriah revisited", "1:58:41"),
        (31, "The battle of the walls", "2:05:16"),
        (32, "Genghis Khan and Prester John", "2:11:07"),
        (33, "The three Indias", "2:15:21"),
        (34, "The three Indias civil war", "2:20:20"),
        (35, "Final reflections on the quest", "2:27:12")]

STALE_SUMMARY = ("- The browser task's summary quoted a higher segment count and a later last segment "
                 "than this PDF shows; those figures are NOT used here. The panel print renders only "
                 "the first ~770 segments, so the tail is captured separately. Counts above are from "
                 "the PDF itself.")

TAIL_NOTES = {
    "066": ("- TAIL: verified verbatim blocks in analysis/tails/066_tail.json (start block 1:40:05-1:45:17 + "
            "closing block 2:13:49-2:16:42; the middle 1:45:17-2:13:49 was scanned but not transcribed "
            "segment-by-segment — it lies inside this PDF, so the PDF covers it). The closing block overlaps "
            "this PDF at 2:13:49-2:14:37; only segments after the PDF cutoff are appended. Seam 2:14:37-2:14:46 "
            "(9s): one segment may exist in the gap; not invented. Counts above are from the PDF itself."),
    "067": ("- TAIL: verified verbatim blocks in analysis/tails/067_tail.json (start block 1:39:54-1:42:58 + "
            "closing block 3:00:38-3:02:22; the middle 1:42:58-3:00:38 was scanned but not transcribed "
            "segment-by-segment — the part up to the PDF cutoff is covered by this PDF). SEAM HOLE 2:58:44-3:00:38 "
            "(114s): segments likely exist in this stretch that neither source captured — recorded, NOT filled; "
            "a follow-up panel re-read is delegated. The closing block's first segment (3:00:38) is the first "
            "segment under Chapter 37 'Modern environmental concerns'. Chapter 38 'Final closing thoughts' has "
            "no transcript segment after it in the live panel. Counts above are from the PDF itself."),
    "068": ("- TAIL: verified verbatim blocks in analysis/tails/068_tail.json (start block 1:39:51-1:41:14 + "
            "closing block 2:32:44-2:34:03; the middle 1:41:14-2:32:44 was scanned but not transcribed "
            "segment-by-segment — the part up to the PDF cutoff is covered by this PDF). SEAM HOLE 2:30:52-2:32:44 "
            "(112s): segments likely exist in this stretch that neither source captured — recorded, NOT filled; "
            "a follow-up panel re-read is delegated. Counts above are from the PDF itself."),
}

def split_merged(lines, ts_a, text_a, ts_b, text_b_core, text_b_tail=""):
    """Replace the single merged line for ts_a with two segment lines.
    The merged line is `ts_a text_a Skip text_b_core navigation ts_b
    text_b_tail` (or with the ts_b token before 'Skip', as in #67 38:30
    and #68 1:31:11); the tail is the continuation after the ts_b token,
    which belongs to segment B. The full B text is text_b_core + ' ' +
    text_b_tail."""
    text_b = (text_b_core + " " + text_b_tail).strip() if text_b_tail else text_b_core
    found = False
    out = []
    for line in lines:
        if line.startswith(ts_a + " ") and "Skip" in line and "navigation" in line and not found:
            assert text_a in line, f"split {ts_a}: expected A text not in line: {line[:120]!r}"
            assert text_b_core in line, f"split {ts_a}: expected B text not in line: {line[:120]!r}"
            if text_b_tail:
                assert line.rstrip().endswith(text_b_tail), \
                    f"split {ts_a}: expected tail {text_b_tail!r} at end of line: {line[:120]!r}"
            out.append(f"{ts_a} {text_a}")
            out.append(f"{ts_b} {text_b}")
            found = True
        else:
            out.append(line)
    assert found, f"split {ts_a}: merged line not found"
    return out

def strip_token_only(lines, ts, needle, replacement, check_text):
    """Strip the 'Skip ... navigation' chrome from a segment line that has
    no second timestamp; the continuation text (replacement) stays."""
    found = False
    out = []
    for line in lines:
        if line.startswith(ts + " ") and needle in line and not found:
            assert check_text in line, f"token-only {ts}: expected text not in line: {line[:120]!r}"
            out.append(line.replace(needle, replacement))
            found = True
        else:
            out.append(line)
    assert found, f"token-only {ts}: line not found"
    return out

def restore_chapter(lines, seg_ts, chrome, ch_num, title, first_ts):
    """Strip the mangled heading chrome from the seg_ts segment line and
    insert the chapter heading before the first_ts segment."""
    found_chrome = found_first = False
    out = []
    for line in lines:
        if line.startswith(seg_ts + " ") and chrome in line and not found_chrome:
            out.append(line.replace(chrome, "").rstrip())
            found_chrome = True
        elif line.startswith(first_ts + " ") and not found_first:
            out.append(f"## Chapter {ch_num}: {title} ({first_ts})")
            out.append(line)
            found_first = True
        else:
            out.append(line)
    assert found_chrome, f"ch{ch_num}: chrome not found on {seg_ts} line"
    assert found_first, f"ch{ch_num}: first segment {first_ts} not found"
    return out

def strip_heading_bleed(lines, ch_num, title):
    found = False
    out = []
    for line in lines:
        m = re.match(rf'^## Chapter {ch_num}: {re.escape(title)}\s+Sign in \((\d{{1,2}}:\d{{2}}(?::\d{{2}})?)\)\s*$', line)
        if m and not found:
            out.append(f"## Chapter {ch_num}: {title} ({m.group(1)})")
            found = True
        else:
            out.append(line)
    assert found, f"ch{ch_num}: heading with 'Sign in' bleed not found"
    return out

def repair_one(fname, n, pdf_segs, first_seg, last_seg, expected_chapters,
               expected_total, repair_note):
    path = f"{BASE}/transcripts/{fname}"
    text = open(path).read()
    assert CC_LINE in text, f"{fname}: CC line missing — it STANDS for this batch"
    assert "transcript_status: PARTIAL" in text, f"{fname}: not PARTIAL"
    assert "2026-11-27 00:31-00:54 PST" in text, f"{fname}: stale window not found"
    assert "fetched_date: 2026-11-27" in text, f"{fname}: stale fetched_date not found"
    assert STALE_SUMMARY in text, f"{fname}: stale summary note not found"
    segs = seg_lines(text)
    assert len(segs) == pdf_segs, f"{fname}: expected {pdf_segs} PDF segs, got {len(segs)}"
    assert segs[0][0] == first_seg and segs[-1][0] == last_seg, \
        f"{fname}: first/last {segs[0][0]}/{segs[-1][0]} != {first_seg}/{last_seg}"
    lines = text.splitlines()

    # Header fixes.
    lines = [l.replace("2026-11-27 00:31-00:54 PST", WINDOW) for l in lines]
    lines = [l.replace("fetched_date: 2026-11-27", "fetched_date: 2026-11-29") for l in lines]
    lines = [TAIL_NOTES[n] if l == STALE_SUMMARY else l for l in lines]
    # Repair note appended after the tail note.
    idx = next(i for i, l in enumerate(lines) if l.startswith("- TAIL:"))
    lines.insert(idx + 1, repair_note)

    # Body fixes per file.
    if n == "066":
        lines = restore_chapter(lines, "27:27",
            " Chapter Skip 7: Mercy and accountability navigation", 7, "Mercy and accountability", "27:34")
        lines = strip_token_only(lines, "1:06:20",
            " Skip on that get that press to hour navigation", " on that get that press to hour", "i'm glad you're digging")
        lines = split_merged(lines, "1:19:44",
            "has fallen out with you why because we out of code deuteronomy 28 we're about to get that let's go come on my naga we just popping",
            "1:19:52",
            "off man what you forgot hey a wave surfers know what time it is when they say lord")
        lines = split_merged(lines, "1:54:16",
            "yo sefka got everything he needed you know i'm saying that the the tribe got flowing water man because you made it happen",
            "1:54:24",
            "so many other tribe got to be baruch because of you so we hit our goal you know at this point we're going to turn it into a",
            "naga")
        lines = strip_heading_bleed(lines, 6, "The ten commandments")
    elif n == "067":
        lines = split_merged(lines, "2:42",
            "the children of israel to be remembered no more right so they want to dissolve uh",
            "2:49",
            "all of the hebrew ibaru culture all of the kaleilas flow into egypt or into atlantis or into")
        lines = split_merged(lines, "18:44",
            "queen of the land you know i'm saying daughter of the oath of the covenant which is why we're talking",
            "18:51",
            "shem bala daughter of the seven the oath right on the seventh day you rest the covenant")
        lines = split_merged(lines, "31:02",
            "to the nine spiral so this sinless frequency this",
            "31:10",
            "perfection you know is is is in the loins of david literally his father literally son and david comforted bathsheba his")
        lines = split_merged(lines, "34:45",
            "because they ain't got nothing real man they ain't got no real mam sauce",
            "34:52",
            "hijack ain't got no mem sauce my knives so they gotta get it from us so")
        lines = split_merged(lines, "38:30",
            "you know i mean just all that low vibration and just you know raise your frequency so so you could see clearly and think clearly you know what i mean and this",
            "38:38",
            "investigation is not just some um you know something we do in our spare time but we we're actually looking for that")
        lines = split_merged(lines, "2:11:57",
            "they're marrying high amazon queens right they're marrying the high the high royal queens you know what i'm saying so",
            "2:12:04",
            "this husband of tomorrow's david sauceland but this husband of tomorrow is what they're calling this man of chair")
        lines = split_merged(lines, "2:37:48",
            "i'm really getting sick and tired of immorality that has affected so many people today",
            "2:37:56",
            "it is horrendous the amount of atrocities that people have committed i really have to question")
        lines = strip_token_only(lines, "26:49",
            " Skip so navigation", " so", "he was shamed")
        lines = strip_token_only(lines, "46:57",
            " Skip the navigation", " the", "you know what i'm saying")
        lines = strip_token_only(lines, "1:26:28",
            "Skip intonavigation", "into", "remarried")
    elif n == "068":
        lines = restore_chapter(lines, "15:08",
            " Chapter Skip 6: Defining India Superior navigation", 6, "Defining India Superior", "15:16")
        lines = split_merged(lines, "19:22",
            "connected to the power of the phoenix or the dragon to remain unscathed and renew itself in fire invisibility is",
            "19:32",
            "a potent symbol of the power to contact the invisible and sensible dimension")
        lines = split_merged(lines, "49:15",
            "now does this have anything to do with the invasion of genghis khan in 1202 because then they pick it up after queen tamar's death",
            "49:23",
            "in 1213 and we dug a lot on his kumar tamar in connection with sheba and all that and keep that in mind")
        lines = split_merged(lines, "56:48",
            "and there's a whole other story about this yuri with tamar you know it's kind of gives you a lot of feelings you know it's not just",
            "56:56",
            "uh uriah you know being sent to the front line and dying you know this yuri was you know")
        lines = split_merged(lines, "1:00:58",
            "but why would david really put him on the front line you know i'm saying why why you know is he just a bad guy like you know what i'm saying like",
            "1:01:06",
            "or is this is it more to what yuri was doing")
        lines = split_merged(lines, "1:09:31",
            "away from our love for mama all across the earth playing we just don't like deception and sometimes we got to set the record",
            "1:09:38",
            "straight you know what i mean so that you know the world can come out of you know this uh this thick fog this thick spell",
            "but")
        lines = split_merged(lines, "1:18:18",
            "name did survive his reputation did survive i mean there's movies about it all day right and it's ignomatic connection with the",
            "1:18:26",
            "name of the city the myth of mosaic the founder was a lost memory moses israel became a lost memory")
        lines = split_merged(lines, "1:23:09",
            "right he's trying to fit in most shock moses the primal ancestor the intriguing",
            "1:23:17",
            "prime the intriguing pride joseph is trying to fit him in and look like it because he went from the doble")
        lines = split_merged(lines, "1:31:11",
            "just to let you know how deep this my care title goes and look at this canine look at this caning",
            "1:31:18",
            "kanan right but i'm trying to tell you look at the dates that this canaan this canaan")
        lines = split_merged(lines, "2:13:13",
            "now absalon david son had a beautiful sister whose name was tamar whoa so david's bar",
            "2:13:23",
            "his sister is also tamar so we got a tamar absalom who ends up")

    body = "\n".join(lines) + "\n"
    # Update the segments count line to the post-repair total.
    body, nsub = re.subn(r'(?m)^segments: \d+ \(verified by count from the saved panel PDF; panel text only, [^)]+\)$',
        f"segments: {expected_total} (verified by count from the saved panel PDF; panel text only, {first_seg}–{last_seg}; repaired {WINDOW})",
        body, count=1)
    assert nsub == 1, f"{fname}: segments line not replaced"
    final = seg_lines(body)
    assert len(final) == expected_total, f"{fname}: final count {len(final)} != {expected_total}"
    assert final[0][0] == first_seg and final[-1][0] == last_seg, \
        f"{fname}: first/last changed {final[0][0]}/{final[-1][0]}"
    check_nondecreasing(final, fname)
    ch = chapters(body)
    assert ch == expected_chapters, f"{fname}: chapters mismatch:\n got {ch}\n want {expected_chapters}"
    # Chrome check: segment lines only — the repair note legitimately NAMES
    # the 'Skip navigation' chrome, so a whole-body check would false-trip
    # on the note text itself (caught 2026-11-29 on repair_063_065.py).
    seg_body = [l for l in body.splitlines()
                if re.match(r'^\d{1,2}:\d{2}(?::\d{2})? ', l)]
    assert not any("Skip" in l or "navigation" in l for l in seg_body), \
        f"{fname}: Skip/navigation chrome remains in segments"
    assert "Sign in" not in "\n".join(l for l in body.splitlines() if l.startswith("## Chapter")), \
        f"{fname}: 'Sign in' bleed remains in a chapter heading"
    assert CC_LINE in body, f"{fname}: CC line missing after repair"
    assert "2026-11-27 00:31-00:54 PST" not in body and "fetched_date: 2026-11-27" not in body, \
        f"{fname}: stale boilerplate remains"
    open(path, "w").write(body)
    bleed = sum(1 for l in body.splitlines() if "Sign in" in l)
    print(f"{fname}: {pdf_segs} -> {expected_total} segs, {len(ch)} chapters, first {first_seg} last {last_seg} OK, 'Sign in' lines now {bleed}")

repair_one("066_IOwHe0RDkmI.txt", "066", 1028, "0:01", "2:14:37", CH66, 1030,
    "- Repair 2026-11-29: Chapter 7 heading restored ('Mercy and accountability' 27:34 — heading mangled into the 27:27 segment line with the 'Skip navigation' link interleaved, same class as the #64 ch54 restore); 2 merged lines split (1:19:44/1:19:52, 1:54:16/1:54:24 — the 'Skip navigation' link was interleaved between the timestamp and its segment text; tokens stripped) + 1 token-only strip (1:06:20 'Skip ... navigation' with no second timestamp, the continuation 'on that get that press to hour' kept on the 1:06:20 line, same class as #65 1:29:11); Chapter 6 heading cleaned of trailing 'Sign in' bleed (report-corroborated title 'The ten commandments'); CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 31 occurrences in segments remain (pj-signin-bleed).")
repair_one("067_aR3WmXwLKb8.txt", "067", 1288, "0:00", "2:58:44", CH67, 1295,
    "- Repair 2026-11-29: 7 merged lines split (2:42/2:49, 18:44/18:51, 31:02/31:10, 34:45/34:52, 38:30/38:38, 2:11:57/2:12:04, 2:37:48/2:37:56 — the 'Skip navigation' link was interleaved between the timestamp and its segment text; tokens stripped) + 3 token-only strips (26:49 'Skip so navigation', 46:57 'Skip the navigation', 1:26:28 'Skip intonavigation' — the continuation words 'so' / 'the' / 'into' kept on their lines, same class as #65 1:29:11); Chapter 18 is 1:00:14 in the PDF (raw scratch line 1043: the first segment under the heading) vs 1:01:14 in the report; the PDF governs and the report's time is recorded as uncorroborated, not used; CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 41 occurrences in segments remain (pj-signin-bleed).")
repair_one("068_suL2NTBRFTo.txt", "068", 1099, "0:01", "2:30:52", CH68, 1108,
    "- Repair 2026-11-29: Chapter 6 heading restored ('Defining India Superior' 15:16 — heading mangled into the 15:08 segment line with the 'Skip navigation' link interleaved, same class as the #64 ch54 restore); 9 merged lines split (19:22/19:32, 49:15/49:23, 56:48/56:56, 1:00:58/1:01:06, 1:09:31/1:09:38, 1:18:18/1:18:26, 1:23:09/1:23:17, 1:31:11/1:31:18, 2:13:13/2:13:23 — the 'Skip navigation' link was interleaved between the timestamp and its segment text; tokens stripped); CC line STANDS (this run's report establishes the 'unavailable' reading); builder header window/fetched_date corrected. 'Sign in' bleed: 34 occurrences in segments remain (pj-signin-bleed).")
print("REPAIR 066-068 OK")
