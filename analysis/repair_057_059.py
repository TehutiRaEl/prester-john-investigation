#!/usr/bin/env python3
"""Repair + header corrections for #057-#059 partials built from the
2026-11-29 03:44-03:53 PST browser task (measured).

HEADER FIXES (all three): the builder writes stale boilerplate
(caption_source window '2026-11-27 00:31-00:54 PST', fetched_date
'2026-11-27', '~770 segments' summary note). Corrected to this run.
CC LINE STANDS on all three: this run's report establishes the reading
('In every video the player CC button reads "Subtitles/closed captions
unavailable"') — per the #044/#045/#048 precedent the line stands when
the report establishes it.

#057 (1349 -> 1350 segs, one split + two token-only strips):
- 7:42/7:50 merged line split. Raw: segment 7:42, then 'Skip', then
  ' 7:50navigation', then the 7:50 segment text. Split into '7:42 start
  connecting more and more and again this one right here oh boy oh boy no
  ice' + '7:50 at all right 1575 1575 reminds me of the'. Same class as
  the #52 11:27/11:37 split.
- 44:05 token-only: raw '44:05 ... reflect' / 'nownavigation' / 'Skip' —
  strip 'navigation Skip' from the end ('...reflect now'). Same class as
  the #45 25:45 token-only strip.
- 2:20:47 token-only: raw '2:20:47 ... investigation' / 'Skip navigation
  trying to figure out this' — the link was interleaved mid-segment;
  strip 'Skip navigation' ('...investigation trying to figure out this').
- Chapter 13 heading: trailing padding + 'Sign in' stripped (report's
  chapter list gives 'The Magi and Prester John'). Same class as the #53
  ch31/ch37 heading fixes.
#058 (1408 -> 1409 segs, one split + one token-only strip):
- 3:07:16/3:07:24 merged line split. Raw: segment 3:07:16, then 'Skip
  we beginning to see clearly so you know let's let's read this all now',
  then 'navigation', then a bare '3:07:24' line. Split into '3:07:16
  this is what we're talking about are we beginning to see clearly' +
  '3:07:24 we beginning to see clearly so you know let's let's read this
  all now'. Same class as the #55 1:16:09 split.
- 52:26 token-only: raw '52:26 ... they searching' / 'Skip' / 'for
  navigation' — the continuation 'for' + link 'navigation' (same pattern
  as #59 34:31: continuation word + 'navigation' on one line); strip
  'Skip'/'navigation' ('...they searching for').
#059 (1374 -> 1380 segs, six splits + three token-only strips):
- Splits (all the 'Skip navigation' link interleaved between a segment
  and its successor): 6:22/6:29, 10:03/10:12 (the 10:12 text continues
  'you see these stars' after the 'navigation' token), 13:51/13:58,
  21:41/21:50, 1:15:20/1:15:36, 1:39:17/1:39:24.
- Token-only: 34:31 ('...we just you' / 'Skip' / 'know navigation' ->
  '...we just you know'); 1:05:34 ('...is it possible' / 'thatnavigation'
  / 'Skip' -> '...is it possible that'); 2:53:16 ('...we got' / 'Skip' /
  'thisnavigation' -> '...we got this'; the continuation 'this' + link
  'navigation' on one line, same pattern as 52:26/34:31).

NOT splits (spoken content, checked individually): #057 1:34:29 '28:16'
(Bible verse), 1:36:12 'Genesis 1:26', 2:11:11 '15:30' (date), 2:51:08
'12:32'; #057 18:47 'advanced navigation' (spoken, no second timestamp);
#058's other 'Skip' lines are spoken ('Skip for' handled above; no other
merges). #059's 1:15:20 gap closes after the split (25s -> 16s + 9s).

Run ONCE. Asserts counts, first/last segments, chapter titles/times
against the browser report. Idempotent: already-repaired files verify.
NOTE: #059 Chapter 27 time is 2:00:49 in the PDF (raw line 1875: the
first segment under the heading) — the report says 2:02:49, which is a
2:00 discrepancy with all 37 other times exact; the PDF governs and the
report's time is recorded as uncorroborated, not used.
"""
import re

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-29 03:44-03:53 PST"
CC_LINE = ('- The player CC button read "Subtitles/closed captions unavailable" on this video '
           'while the "Show transcript" panel was present and full — the CC button is NOT a '
           'reliable caption check; the panel is the source of truth.')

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

def check_nondecreasing(segs, label):
    ts = [parse_ts(t) for t, _ in segs]
    bad = [(a, b) for a, b in zip(ts, ts[1:]) if b < a]
    assert not bad, f"{label}: decreasing timestamps {bad[:5]}"

def repair_one(fname, n, exp_segs, first, last, exp_chaps, chap_titles_times, fixes, summary_note, heading_regex_fixes=None):
    path = f"{BASE}/transcripts/{fname}"
    text = open(path).read()
    if "caption_source: YouTube \"Show transcript\" panel, English (auto-generated), live browser, " + WINDOW in text:
        segs = seg_lines(text)
        assert len(segs) == exp_segs, f"{fname}: already-repaired count {len(segs)} != {exp_segs}"
        assert segs[0][0] == first and segs[-1][0] == last
        assert CC_LINE in text, f"{fname}: CC line should be present (report establishes the reading)"
        check_nondecreasing(segs, fname)
        print(f"{fname}: already repaired, verified {exp_segs} segs OK")
        return
    assert 'caption_source: YouTube "Show transcript" panel, English (auto-generated), live browser, 2026-11-27 00:31-00:54 PST' in text
    text = text.replace('live browser, 2026-11-27 00:31-00:54 PST', f'live browser, {WINDOW}', 1)
    assert 'fetched_date: 2026-11-27' in text
    text = text.replace('fetched_date: 2026-11-27', 'fetched_date: 2026-11-29', 1)
    assert CC_LINE in text, f"{fname}: CC line missing — it must STAND (report establishes the reading)"
    old_summary = ("- The browser task's summary quoted a higher segment count and a later last segment than this PDF shows; "
                   "those figures are NOT used here. The panel print renders only the first ~770 segments, so the tail is "
                   "captured separately. Counts above are from the PDF itself.")
    assert old_summary in text, f"{fname}: summary boilerplate not found"
    text = text.replace(old_summary, summary_note, 1)
    for old, new in fixes:
        assert text.count(old) == 1, f"{fname}: fix line not found uniquely: {old[:70]}"
        text = text.replace(old, new, 1)
    for pat, rep in (heading_regex_fixes or []):
        text, cnt = re.subn(pat, rep, text, count=1, flags=re.MULTILINE)
        assert cnt == 1, f"{fname}: heading fix pattern not found: {pat[:60]}"
    open(path, "w").write(text)
    final = open(path).read()
    segs = seg_lines(final)
    assert len(segs) == exp_segs, f"{fname}: repaired count {len(segs)} != {exp_segs}"
    assert segs[0] == first, f"{fname}: first {segs[0]} != {first}"
    assert segs[-1][0] == last, f"{fname}: last {segs[-1][0]} != {last}"
    check_nondecreasing(segs, fname)
    assert CC_LINE in final, f"{fname}: CC line missing after repair"
    assert "2026-11-27 00:31-00:54" not in final and "fetched_date: 2026-11-27" not in final
    assert "~770" not in final, f"{fname}: stale ~770 boilerplate remains"
    chaps = [ln for ln in final.splitlines() if ln.startswith('## Chapter')]
    assert len(chaps) == exp_chaps, f"{fname}: chapters {len(chaps)} != {exp_chaps}"
    for (num, title, t), ln in zip(chap_titles_times, chaps):
        assert ln == f"## Chapter {num}: {title} ({t})", f"{fname}: chapter mismatch: {ln} != {num} {title} {t}"
    print(f"{fname}: repaired, {exp_segs} segs, {exp_chaps} chapters OK")

repair_one("057_Ld6Yck9wLaw.txt", 57, 1350, ("0:01", "laughs whoa it's your power to do this again and"), "3:06:14", 20,
    [(1, "Antarctica and ancient maps", "0:01"), (2, "Shambhala and the icy world", "4:40"),
     (3, "Piri Reis and Hapgood theories", "7:22"), (4, "Pyramids and hidden civilizations", "11:51"),
     (5, "Theories of shifting continents", "17:13"), (6, "German maps and underground worlds", "21:34"),
     (7, "Shambhala, Cibola, and the Seven Cities", "27:09"), (8, "Linguistic connections and philology", "35:31"),
     (9, "Orkhon inscriptions and Prester John", "44:58"), (10, "Queen of Sheba and Solomon", "52:25"),
     (11, "Sunken lands and migration history", "1:01:18"), (12, "Catalan maps and the Golden World", "1:09:16"),
     (13, "The Magi and Prester John", "1:18:57"), (14, "Antichrist iconography", "1:27:17"),
     (15, "The quest for King David", "1:35:08"), (16, "Tartars, Mongols, and the lineage of David", "1:46:14"),
     (17, "The Chola and Pandyas dynasties", "1:58:37"), (18, "Amazon Queens and Lady Hannah", "2:10:36"),
     (19, "Unraveling the lineage of the Three Indias", "2:23:56"), (20, "Closing thoughts on historical truth", "2:57:56")],
    [("7:42 start connecting more and more and again this one right here oh boy oh boy no ice Skip 7:50navigation at all right 1575 1575 reminds me of the\n",
      "7:42 start connecting more and more and again this one right here oh boy oh boy no ice\n7:50 at all right 1575 1575 reminds me of the\n"),
     ("44:05 ahead and you know filter that into this new test situation they needed some more dry so they can do some more reflect nownavigation Skip\n",
      "44:05 ahead and you know filter that into this new test situation they needed some more dry so they can do some more reflect now\n"),
     ("2:20:47 we've been surfing the wave on Jeannie for years so it has always been one of the you know most exciting parts of the investigation Skip navigation trying to figure out this\n",
      "2:20:47 we've been surfing the wave on Jeannie for years so it has always been one of the you know most exciting parts of the investigation trying to figure out this\n")],
    "- The browser task quoted no total segment count (the panel displays none); its last segment (3:09:30 'soul we almost there you're shallow wha keep surfing the wave') is later than this PDF's last segment (3:06:14) because the tail was read separately. The panel print renders only part of the transcript, so the tail is captured separately as verbatim text. Counts above are from the PDF itself.",
    heading_regex_fixes=[
        (r"^(## Chapter 13: The Magi and Prester John)\s+Sign in \(1:18:57\)$", r"\1 (1:18:57)"),
    ])

repair_one("058_oUJt2Dgy-Ps.txt", 58, 1409, ("0:07", "wow this is the prester john investigation"), "3:24:04", 17,
    [(1, "The holy land investigation", "0:07"), (2, "Seeking truth and origins", "3:05"),
     (3, "Israel as an adulterous wife", "7:25"), (4, "Tribal survey and outreach", "12:27"),
     (5, "Infrastructure and outreach", "14:28"), (6, "Ether packs explained", "20:47"),
     (7, "The legend of the green king", "30:47"), (8, "Kush, Ethiopia, and history", "37:23"),
     (9, "Central Asia and America", "44:05"), (10, "The crusades and Prester John", "51:19"),
     (11, "Tangut and historical maps", "57:24"), (12, "The mythical Sabbath river", "1:04:18"),
     (13, "Messianic prophecies and tribes", "1:13:26"), (14, "The Sabbath river legend", "1:23:45"),
     (15, "Prester John's letter and roots", "1:47:21"), (16, "Moses as king of Kush", "1:59:39"),
     (17, "Genealogies and the dismount", "2:15:34")],
    [("3:07:16 this is what we're talking about are we beginning to see clearly Skip we beginning to see clearly so you know let's let's read this all now navigation 3:07:24\n",
      "3:07:16 this is what we're talking about are we beginning to see clearly\n3:07:24 we beginning to see clearly so you know let's let's read this all now\n"),
     ("52:26 christians because he's hijacked free without him the second crusade ended miserably this is why we saying they searching Skip for navigation\n",
      "52:26 christians because he's hijacked free without him the second crusade ended miserably this is why we saying they searching for\n")],
    "- The browser task quoted no total segment count (the panel displays none); its last segment (3:26:55 'surfing away with you pure water flowing keep the fire burning all praise our creator') is later than this PDF's last segment (3:24:04) because the tail was read separately. The panel print renders only part of the transcript, so the tail is captured separately as verbatim text. Counts above are from the PDF itself.")

repair_one("059_ZCKaPwnDxpc.txt", 59, 1380, ("0:02", "you believe in superheroes my nag"), "3:15:55", 38,
    [(1, "Introduction to series", "0:02"), (2, "Flat earth investigation", "1:40"),
     (3, "Uncomfortable truths", "2:30"), (4, "Exploring sacred maps", "5:35"),
     (5, "Tribal shoutouts", "8:08"), (6, "Prester John investigation", "11:53"),
     (7, "Kefir and infidels", "17:14"), (8, "Future research plans", "20:35"),
     (9, "Priest King David", "23:45"), (10, "Avalon and time", "27:40"),
     (11, "Chronological shifts", "30:23"), (12, "False messiah and idols", "33:38"),
     (13, "Locating Prester John", "39:22"), (14, "The Evil Eye device", "44:02"),
     (15, "Prester John aliases", "48:32"), (16, "Genghis Khan conflict", "52:43"),
     (17, "Mythical journey", "57:52"), (18, "Khazars and lost tribes", "1:02:04"),
     (19, "Slurs and infidels", "1:08:59"), (20, "Cain and protection", "1:14:08"),
     (21, "Sons of Cush", "1:21:32"), (22, "Cappadocia history", "1:25:54"),
     (23, "Meshech founder", "1:31:55"), (24, "Cain vs Abel sacrifice", "1:37:36"),
     (25, "Recobites oath", "1:44:13"), (26, "Chin dynasty connection", "1:50:32"),
     (27, "Moses in Kush", "2:00:49"), (28, "Hindu Kush and Slurs", "2:08:38"),
     (29, "Pangaea map evidence", "2:12:28"), (30, "Ethiopian ancestry", "2:18:42"),
     (31, "Cain and Copper", "2:23:01"), (32, "Canaanite relations", "2:30:14"),
     (33, "Moses and the staff", "2:36:34"), (34, "Canaanites and Moses", "2:41:05"),
     (35, "Sabbatical River", "2:46:46"), (36, "Fisher King title", "2:52:28"),
     (37, "Davidic descent", "2:59:14"), (38, "Final summary", "3:05:40")],
    [("6:22 but we're reading about the the the deja da jaw and islam the jaw got the kefir Skip 6:29navigation written on his head bone the kefir which they say just means um you know some type of infandel but\n",
      "6:22 but we're reading about the the the deja da jaw and islam the jaw got the kefir\n6:29 written on his head bone the kefir which they say just means um you know some type of infandel but\n"),
     ("10:03 cities and uh with that you know it's going to come stuff that you know might be a little bit mystical you know 10:12 Skip being out there with the mountains and trees you know i'm saying it might almost look like mythology might knock when navigation you see these stars\n",
      "10:03 cities and uh with that you know it's going to come stuff that you know might be a little bit mystical you know\n10:12 being out there with the mountains and trees you know i'm saying it might almost look like mythology might knock when you see these stars\n"),
     ("13:51 this is where you come from my doctor and president john's people is still right here and king david's people is still right here Skip in the neighborhood near you and it seems to be a lot of people duplicating navigation 13:58\n",
      "13:51 this is where you come from my doctor and president john's people is still right here and king david's people is still right here\n13:58 in the neighborhood near you and it seems to be a lot of people duplicating\n"),
     ("21:41 we got it all spread out it's a beautiful palette going on i got a nice canvas i'm painting over here fall back man get about my way 21:50 Skip get about your own way man surf the wave get you a a surfboard mini surfboard eat the pack what navigation\n",
      "21:41 we got it all spread out it's a beautiful palette going on i got a nice canvas i'm painting over here fall back man get about my way\n21:50 get about your own way man surf the wave get you a a surfboard mini surfboard eat the pack what\n"),
     ("34:31 to the islamic or to the [ __ ] it's all respect we're just digging on things don't mind us you know don't mind us we just you Skip know navigation\n",
      "34:31 to the islamic or to the [ __ ] it's all respect we're just digging on things don't mind us you know don't mind us we just you know\n"),
     ("1:05:34 the relationship they had with the lost tribe seems very familiar like the one president has with the lost tribe is it possible thatnavigation Skip\n",
      "1:05:34 the relationship they had with the lost tribe seems very familiar like the one president has with the lost tribe is it possible that\n"),
     ("1:15:20 just equivalent to negro cafe Skip hey man you talking about the same cafe navigation 1:15:36\n",
      "1:15:20 just equivalent to negro cafe\n1:15:36 hey man you talking about the same cafe\n"),
     ("1:39:17 these characters were changed man love to max spirits rest in power who literally you know was breaking this down you know that Skip these two brothers have been flipped you know in the christianized canonized version of the story navigation 1:39:24\n",
      "1:39:17 these characters were changed man love to max spirits rest in power who literally you know was breaking this down you know that\n1:39:24 these two brothers have been flipped you know in the christianized canonized version of the story\n"),
     ("2:53:16 for colors.com you already know when you deal with presta john you're dealing with author the authorian studies we got Skip thisnavigation\n",
      "2:53:16 for colors.com you already know when you deal with presta john you're dealing with author the authorian studies we got this\n")],
    "- The browser task quoted no total segment count (the panel displays none); its last segment (3:18:57 'john 59 man we did it again my nagas presta john 59 all day') is later than this PDF's last segment (3:15:55) because the tail was read separately. The panel print renders only part of the transcript, so the tail is captured separately as verbatim text. Counts above are from the PDF itself.")

print("REPAIR OK")
