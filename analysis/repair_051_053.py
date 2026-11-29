#!/usr/bin/env python3
"""Repair + header corrections for #051-#053 partials built from the
2026-11-29 03:19-03:25 PST browser task (measured).

HEADER FIXES (all three): the builder writes stale boilerplate
(caption_source window '2026-11-27 00:31-00:54 PST', fetched_date
'2026-11-27', '~770 segments' summary note). Corrected to this run.
CC LINE REMOVED on all three: this run's report does not establish the
CC-button reading (per the #041-#043 precedent the line stands only when
the report establishes it).

#051 (840 segs, count unchanged):
- 15:30 line: mid-line '15:30' removed. The raw print shows
  '15:30 the British Museum people 15:30 they say right...' directly
  under the 'Chapter 5: Geographic and historical mapping' heading whose
  time IS 15:30 — the second '15:30' is the chapter-time chrome the
  layout interleaved into the segment line, not caption text. Judgment
  call, same class as the #47 Chapter 16 heading restore.
- 1:58:08 line: trailing ' Sign in' stripped. The tail report's live
  read gives the clean text ('...did a black man discover the'), proving
  the print added the button text. Same class as the #47 2:20:19 strip.
  The other 25 'Sign in' occurrences in this file are NOT stripped here
  (see pj-signin-bleed; they need the PDF-verified cleanup pass).
#052 (747 -> 748 segs, one split):
- 11:27/11:37 merged line split. The raw print shows segment 11:27,
  then a bare '11:37' line, then 'Skip ... navigation' (the floating
  'Skip navigation' link split across two layout lines), then the 11:37
  segment text. Split into '11:27 Killian is known as tyloo yeah all
  right' + '11:37 that's gonna come in very uh very hot very very handy
  also remember that when', stripping the 'Skip'/'navigation' tokens.
  Same class as the earlier skip-navigation splits.
#053 (878 segs, count unchanged):
- Chapter 31 + 37 headings: trailing padding + 'Sign in' stripped.
  The report's chapter list gives 'Solomon and Ethiopia' and 'Josephus
  and moussaka' — the 'Sign in' is the per-page button bleed. The other
  26 'Sign in' occurrences in segments are NOT stripped here
  (pj-signin-bleed).

Run ONCE. Asserts counts, first/last segments, chapter titles/times
against the browser report. Idempotent: already-repaired files verify.
"""
import re

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-29 03:19-03:25 PST"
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

def repair_one(fname, n, exp_segs, first, last, exp_chaps, chap_titles_times, fixes, summary_note):
    path = f"{BASE}/transcripts/{fname}"
    text = open(path).read()
    if "caption_source: YouTube \"Show transcript\" panel, English (auto-generated), live browser, " + WINDOW in text:
        segs = seg_lines(text)
        assert len(segs) == exp_segs, f"{fname}: already-repaired count {len(segs)} != {exp_segs}"
        assert segs[0][0] == first and segs[-1][0] == last
        assert CC_LINE not in text, f"{fname}: CC line should have been removed"
        check_nondecreasing(segs, fname)
        print(f"{fname}: already repaired, verified {exp_segs} segs OK")
        return
    # header fixes
    assert 'caption_source: YouTube "Show transcript" panel, English (auto-generated), live browser, 2026-11-27 00:31-00:54 PST' in text
    text = text.replace('live browser, 2026-11-27 00:31-00:54 PST', f'live browser, {WINDOW}', 1)
    assert 'fetched_date: 2026-11-27' in text
    text = text.replace('fetched_date: 2026-11-27', 'fetched_date: 2026-11-29', 1)
    assert CC_LINE in text, f"{fname}: CC line missing before removal"
    text = text.replace(CC_LINE + "\n", "", 1)
    old_summary = ("- The browser task's summary quoted a higher segment count and a later last segment than this PDF shows; "
                   "those figures are NOT used here. The panel print renders only the first ~770 segments, so the tail is "
                   "captured separately. Counts above are from the PDF itself.")
    assert old_summary in text, f"{fname}: summary boilerplate not found"
    text = text.replace(old_summary, summary_note, 1)
    # line fixes
    for old, new in fixes:
        assert text.count(old) == 1, f"{fname}: fix line not found uniquely: {old[:70]}"
        text = text.replace(old, new, 1)
    open(path, "w").write(text)
    final = open(path).read()
    segs = seg_lines(final)
    assert len(segs) == exp_segs, f"{fname}: repaired count {len(segs)} != {exp_segs}"
    assert segs[0] == first, f"{fname}: first {segs[0]} != {first}"
    assert segs[-1][0] == last, f"{fname}: last {segs[-1][0]} != {last}"
    check_nondecreasing(segs, fname)
    assert CC_LINE not in final, f"{fname}: CC line still present"
    assert "2026-11-27 00:31-00:54" not in final and "fetched_date: 2026-11-27" not in final
    assert "~770" not in final, f"{fname}: stale ~770 boilerplate remains"
    chaps = [ln for ln in final.splitlines() if ln.startswith('## Chapter')]
    assert len(chaps) == exp_chaps, f"{fname}: chapters {len(chaps)} != {exp_chaps}"
    for (num, title, t), ln in zip(chap_titles_times, chaps):
        assert ln == f"## Chapter {num}: {title} ({t})", f"{fname}: chapter mismatch: {ln} != {num} {title} {t}"
    print(f"{fname}: repaired, {exp_segs} segs, {exp_chaps} chapters OK")

repair_one("051_sYwkR9rvJyg.txt", 51, 840, ("0:00", "who is Dan you I'll cool mici quoi me"), "1:58:31", 16,
    [(1, "Introduction to the investigation", "0:00"), (2, "Challenging mainstream narratives", "3:06"),
     (3, "Unraveling the timelines", "5:38"), (4, "Connecting Daniel and the kingdom", "10:42"),
     (5, "Geographic and historical mapping", "15:30"), (6, "The quest for Prester John", "21:04"),
     (7, "Origins of the black Cathay", "26:51"), (8, "The legal code debate", "34:10"),
     (9, "Moses Maimonides and Anan Ben David", "43:02"), (10, "Daniel's role in the legal code", "50:22"),
     (11, "Historical analysis of sects", "56:31"), (12, "Religious identity and critiques", "1:07:21"),
     (13, "Prophecy and immortality", "1:14:49"), (14, "Power, politics, and the Vatican", "1:23:32"),
     (15, "The story of Daniel and his brothers", "1:33:25"), (16, "Dismount and conclusion", "1:49:11")],
    [("15:30 the British Museum people 15:30 they say right Marco Polo's kingdoms you see Prestage ah right this\n",
      "15:30 the British Museum people they say right Marco Polo's kingdoms you see Prestage ah right this\n"),
     ("1:58:08 son of David car the car I the black ones did a black man discover the Sign in\n",
      "1:58:08 son of David car the car I the black ones did a black man discover the\n")],
    "- The browser task quoted no total segment count (the panel displays none); its last segment (2:00:29 'hijack and bodybagging the illusion all praise are correct Allah Allah') is later than this PDF's last segment (1:58:31) because the tail was read separately. The panel print renders only part of the transcript, so the tail is captured separately. Counts above are from the PDF itself.")

repair_one("052_Nh7ZM_8siPU.txt", 52, 748, ("0:02", "what does it mean the qua what does it mean the but doesn't mean the claw"), "1:45:35", 38,
    [(1, "Meaning of the term Kun", "0:02"), (2, "Prestjohn investigation", "1:24"),
     (3, "Derivatives and origins", "4:42"), (4, "The story of Daniel", "7:12"),
     (5, "Timeline connections", "10:29"), (6, "Sinless men tradition", "13:46"),
     (7, "Daniel son of Moses", "17:32"), (8, "Legal codes and rulers", "22:29"),
     (9, "Moses Maimonides", "25:08"), (10, "Analyzing legal texts", "28:45"),
     (11, "Anan and David", "31:25"), (12, "The Karaite sect", "33:46"),
     (13, "Mongol Khanates", "37:03"), (14, "Daniel and Babylonian rule", "40:13"),
     (15, "Anan as founder", "41:49"), (16, "Lineage discrepancies", "43:57"),
     (17, "Prester John legend", "45:29"), (18, "Origins of Prester John", "47:04"),
     (19, "Abduction and rule", "50:20"), (20, "Identifying Prester John", "52:27"),
     (21, "Karaite scholarship", "55:33"), (22, "Circumcision and law", "58:54"),
     (23, "Kingdom of Tangu", "1:01:18"), (24, "War with Genghis Khan", "1:03:36"),
     (25, "Persian origins", "1:06:00"), (26, "Historical analysis", "1:08:44"),
     (27, "Persian demographics", "1:10:57"), (28, "Karaite vs Rabbinic", "1:14:54"),
     (29, "Role of Anan", "1:17:04"), (30, "Controversy causes", "1:19:27"),
     (31, "Halacha and Talmud", "1:22:09"), (32, "Rabbanite disputes", "1:25:16"),
     (33, "Biblical patriarchs", "1:27:47"), (34, "Final analysis of leadership", "1:29:20"),
     (35, "Meaning of Karaite", "1:31:57"), (36, "Development of Charism", "1:34:15"),
     (37, "Sabbath observance", "1:37:03"), (38, "Commandments and conclusion", "1:40:58")],
    [("11:27 Killian is known as tyloo yeah all right 11:37 Skip that's gonna come in very uh very hot very very handy also remember that when navigation\n",
      "11:27 Killian is known as tyloo yeah all right\n11:37 that's gonna come in very uh very hot very very handy also remember that when\n")],
    "- The browser task quoted no total segment count (the panel displays none); its last segment (1:47:14 'see y'all impressive John part 52 in our investigation for the priest King allow') is later than this PDF's last segment (1:45:35) because the tail was read separately. The panel print renders only part of the transcript, so the tail is captured separately. Counts above are from the PDF itself.")

repair_one("053_6WpBjxgYius.txt", 53, 878, ("0:00", "oh wow said to me go yet love a woman"), "1:59:50", 39,
    [(1, "Introduction to the series", "0:00"), (2, "The solitarly days of Israel", "3:06"),
     (3, "Who is Prester John?", "4:23"), (4, "Connecting to the Olmecs", "5:50"),
     (5, "The first American civilization", "8:03"), (6, "Olmecs and the She dynasty", "10:58"),
     (7, "China in North America", "12:40"), (8, "The Great State of White", "16:23"),
     (9, "Location of the Tangu", "19:13"), (10, "Military of the She dynasty", "21:25"),
     (11, "Aztec origins", "23:36"), (12, "Mapping Prester John", "25:51"),
     (13, "The Mongol connection", "28:56"), (14, "Tangu and the She connection", "32:28"),
     (15, "Tangu social classes", "35:23"), (16, "Conflicts with Genghis Khan", "36:58"),
     (17, "Genghis Khan as King David", "41:28"), (18, "The fall of the Tangu", "44:51"),
     (19, "Nestorianism and old kings", "47:27"), (20, "Who was Wang Khan?", "51:01"),
     (21, "Origins of Genghis Khan", "54:57"), (22, "Defectors and alliances", "58:56"),
     (23, "Tangu as envoys", "1:01:05"), (24, "Harold Lamb's perspective", "1:04:02"),
     (25, "War between Khan and John", "1:06:52"), (26, "Lineage and abolition", "1:10:32"),
     (27, "Unknown history", "1:13:54"), (28, "The Tangu as Priest-Kings", "1:16:53"),
     (29, "Baruch's lineage", "1:19:32"), (30, "New Chronology connections", "1:21:52"),
     (31, "Solomon and Ethiopia", "1:24:37"), (32, "Prester John in Ethiopia", "1:27:46"),
     (33, "Meaning of the title", "1:32:01"), (34, "Thomas in India", "1:35:03"),
     (35, "Portuguese misinterpretations", "1:37:20"), (36, "Scaliger's deception", "1:40:25"),
     (37, "Josephus and moussaka", "1:45:23"), (38, "Origin of Cappadocia", "1:50:57"),
     (39, "Conclusion", "1:55:28")],
    [("## Chapter 31: Solomon and Ethiopia" + " " * 101 + "Sign in (1:24:37)\n",
      "## Chapter 31: Solomon and Ethiopia (1:24:37)\n"),
     ("## Chapter 37: Josephus and moussaka" + " " * 101 + "Sign in (1:45:23)\n",
      "## Chapter 37: Josephus and moussaka (1:45:23)\n")],
    "- The browser task quoted no total segment count (the panel displays none); its last segment (2:02:27 'shaker a see our impressive child number 53 allow shadow ba Baracus') is later than this PDF's last segment (1:59:50) because the tail was read separately. The panel print renders only part of the transcript, so the tail is captured separately. Counts above are from the PDF itself.")

print("REPAIR OK")
