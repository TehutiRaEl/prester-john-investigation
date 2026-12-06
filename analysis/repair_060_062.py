#!/usr/bin/env python3
"""Repair + header corrections for #060-#062 PARTIALs built from the
2026-11-29 04:07-04:16 PST browser task (measured).

TAIL READS REJECTED — this is the decisive fact of this run. The task's
tail reads for all three videos are contradicted by the saved panel PDFs
(overlap check, analysis/overlap_060_062.py):
- #060 head (77 segs, 1:40:02-1:50:36): 0 exact / 0 trunc / 13 subst /
  64 MISSING. The refrain text ('the lion shall rise up to the prey',
  'the lion of judah is the king of the hindus') appears NOWHERE in the
  #060 PDF (grep 0 hits for 'lion shall rise' and 'lion of judah' in both
  the built file and the raw scratch). Same class as the REJECTED
  2026-11-28 tail report (258/261 diffs) — rejected, not used.
- #062 tail (31 overlap segs, 1:40:02-1:44:02): 0 exact / 0 trunc / 5
  subst / 26 MISSING. The refrain ('and the shaper of worlds is the one
  who shapes the world') appears NOWHERE in the #062 PDF (0 hits; the
  phrase 'shaper of worlds' occurs only 6x, all at 1:14:17-1:31:32).
- #061 finals (9 segs, 3:12:31-3:13:28): no overlap to check (PDF ends
  3:07:28), BUT the same looping signature as the two proven-false reads
  from the same task, and the phrase 'see you on the next one' appears
  0 times in the #061 PDF. Uncorroborated; rejected with the other two.
The tail JSONs (analysis/tails/060_tail.json, 061_tail.json, 062_tail.json)
are marked REJECTED (key renamed to 'rejected_tail' + rejection evidence)
so no later script can mistake them for usable text. The files stay
PARTIAL at their PDF counts (+ repair splits). Clean tail re-reads for all
three are delegated to the next browser task (read from just before the
PDF cutoff to the end, with the last 1-2 PDF segments as overlap anchors
so the new read can be verified against the PDF before any append).

HEADER FIXES (all three): builder boilerplate (window '2026-11-27
00:31-00:54 PST', fetched_date '2026-11-27', '~770 segments' summary
note). Corrected to this run. CC LINE STANDS on all three: this run's
report establishes the reading ('the CC button reads "Subtitles/closed
captions unavailable" on every video') — per the #044/#045/#048 precedent.

#060 (1503 -> 1510 segs, seven splits):
- 3:01/3:09, 15:10/15:19, 1:12:43/1:12:57, 1:55:50/1:56:04, 2:23:53/2:24:01,
  2:43:10/2:43:19, 2:48:06/2:48:16. Same class as the #57-#59 splits.
  Raw verified for 3:01/3:09 and 1:55:50/1:56:04; the other five follow
  the identical built-line structure (tsA + text + Skip + text +
  [navigation] tsB + [continuation]).
- Chapter 14 heading: trailing padding + 'Sign in' stripped (report's
  chapter list gives 'Uriah and David', 1:31:06). Same class as #57 ch13.
#061 (1334 -> 1347 segs, thirteen splits + two token-only strips):
- Splits: 11:12/11:20, 24:10/24:20, 31:38/31:46, 1:07:46/1:07:53,
  1:16:21/1:16:30, 1:20:38/1:20:46, 1:38:23/1:38:30, 1:42:21/1:42:28,
  2:23:59/2:24:12, 2:33:16/2:33:25, 2:37:48/2:37:58, 2:41:59/2:42:07,
  2:59:54/3:00:01. Raw verified for 11:12/11:20.
- Token-only: 54:33 ('...we're talking' / 'Skip' / 'about navigation'
  -> '...we're talking about'; same as #59 34:31) and 1:29:38
  ('...christians' / 'andnavigation' / 'Skip he came from christianity'
  -> '...christians and he came from christianity'; same as #59 1:05:34).
#062 (760 -> 764 segs, four splits + chapter 5 restore):
- Splits: 2:29/2:37, 9:46/9:53, 1:26:37/1:26:46, 1:38:56/1:39:04.
  Raw verified for 2:29/2:37.
- Chapter 5 restore: raw lines 138-142 show the heading split across
  lines ('Chapter' / 'Skip 5: Historical analysis' / 'navigation') and
  the builder mangled it into the 6:10 segment line. Strip the heading
  chrome from 6:10 and insert '## Chapter 5: Historical analysis (6:18)'
  before the 6:18 segment (first-segment-derived time, matches the
  report exactly). Same class as the #54 ch12 restore.
- Chapter 16 heading: trailing padding + 'Sign in' stripped (report's
  chapter list gives 'Law and land', 40:24). Same class as #57 ch13.

No mid-line timestamps (spoken dates/verses) in any of the three files
(grep excluding Skip/navigation lines: 0 hits each).

Run ONCE. Asserts counts, first/last segments, chapter titles/times
against the browser report. Idempotent: already-repaired files verify.
"""
import re

BASE = "/home/hatch/workspace/prester-john"
WINDOW = "2026-11-29 04:07-04:16 PST"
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

def repair_one(fname, n, old_segs, exp_segs, first, last, exp_chaps, chap_titles_times, fixes, summary_note, heading_regex_fixes=None):
    path = f"{BASE}/transcripts/{fname}"
    text = open(path).read()
    if "caption_source: YouTube \"Show transcript\" panel, English (auto-generated), live browser, " + WINDOW in text:
        segs = seg_lines(text)
        assert len(segs) == exp_segs, f"{fname}: already-repaired count {len(segs)} != {exp_segs}"
        assert segs[0] == first and segs[-1][0] == last
        assert CC_LINE in text, f"{fname}: CC line should be present (report establishes the reading)"
        assert "transcript_status: PARTIAL" in text, f"{fname}: must stay PARTIAL (tail rejected)"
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
    old_count_line = f"segments: {old_segs} (verified by count from the saved panel PDF; panel text only, {first[0]}–{last})"
    assert old_count_line in text, f"{fname}: segments count line not found"
    text = text.replace(old_count_line, f"segments: {exp_segs} (verified by count from the saved panel PDF; panel text only, {first[0]}–{last})", 1)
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
    assert "transcript_status: PARTIAL" in final, f"{fname}: must stay PARTIAL"
    assert "2026-11-27 00:31-00:54" not in final and "fetched_date: 2026-11-27" not in final
    assert "~770" not in final, f"{fname}: stale ~770 boilerplate remains"
    assert "Skip" not in final and "navigation" not in final, f"{fname}: Skip/navigation residue remains"
    chaps = [ln for ln in final.splitlines() if ln.startswith('## Chapter')]
    assert len(chaps) == exp_chaps, f"{fname}: chapters {len(chaps)} != {exp_chaps}"
    for (num, title, t), ln in zip(chap_titles_times, chaps):
        assert ln == f"## Chapter {num}: {title} ({t})", f"{fname}: chapter mismatch: {ln} != {num} {title} {t}"
    print(f"{fname}: repaired, {exp_segs} segs, {exp_chaps} chapters, still PARTIAL OK")

REJ_060 = ("- TAIL READ REJECTED: the browser task returned a tail read (1:40:02-1:50:36 head + 3:39:09-3:39:56 finals), "
           "but overlap-check against this PDF found 0 exact / 0 truncation / 13 substitution / 64 missing of 77 head segments, "
           "and the refrain text ('the lion shall rise up to the prey') appears NOWHERE in the PDF. The tail is NOT used here "
           "(see analysis/tails/060_tail.json, marked REJECTED). A clean tail re-read is delegated to the next browser task. "
           "Counts above are from the PDF itself.")
REJ_061 = ("- TAIL READ REJECTED: the browser task returned 9 final segments (3:12:31-3:13:28), but the same task's tail reads for "
           "#060 and #062 were proven false against their PDFs (0 exact of 77 and 0 exact of 31 overlap segments), this read shows "
           "the same looping signature, and its phrase 'see you on the next one' appears 0 times in this PDF. Uncorroborated; "
           "NOT used here (see analysis/tails/061_tail.json, marked REJECTED). A clean tail re-read is delegated to the next "
           "browser task. Counts above are from the PDF itself.")
REJ_062 = ("- TAIL READ REJECTED: the browser task returned a full tail (1:40:02-1:46:12), but overlap-check against this PDF found "
           "0 exact / 0 truncation / 5 substitution / 26 missing of 31 overlap segments, and the refrain ('and the shaper of worlds "
           "is the one who shapes the world') appears NOWHERE in the PDF (the phrase 'shaper of worlds' occurs only 6x, all at "
           "1:14:17-1:31:32). The tail is NOT used here (see analysis/tails/062_tail.json, marked REJECTED). A clean tail re-read "
           "is delegated to the next browser task. Counts above are from the PDF itself.")

repair_one("060_vthTNWjK6sA.txt", 60, 1503, 1510, ("0:03", "welcome to presta john installment number 59 allowed"), "3:36:32", 24,
    [(1, "Chronology investigation", "0:03"), (2, "Genealogies and Kush", "4:51"),
     (3, "Phantom histories", "10:38"), (4, "Tariq's role in history", "17:17"),
     (5, "Reconstructing the past", "25:03"), (6, "Amazon queens", "34:21"),
     (7, "Vortex guardians", "40:08"), (8, "Cholas and Panties", "46:09"),
     (9, "Antarctica connection", "52:01"), (10, "Prester John's ancestry", "58:46"),
     (11, "The Ruse and the Alania", "1:07:10"), (12, "Scythian and Amazon ties", "1:15:48"),
     (13, "Biblical correlations", "1:23:40"), (14, "Uriah and David", "1:31:06"),
     (15, "Seeking David", "1:40:29"), (16, "The Karaite movement", "1:50:25"),
     (17, "Prester John's identity", "1:58:39"), (18, "The battle of Katjuan", "2:05:11"),
     (19, "Voynich manuscript", "2:10:08"), (20, "Kush and Nimrod", "2:15:24"),
     (21, "Asher and Nineveh", "2:22:11"), (22, "Christian ally", "2:50:51"),
     (23, "Joktan and Avilia", "2:58:24"), (24, "Final connections", "3:02:16")],
    [("3:01 solomon the builder ma you got the uh you know what i'm saying hey shout out to dizzy 50 man Skip we go we're going to get to it dizzy man we got to start digging on deborah deborah man dizzles on it man you know what i'm 3:09navigation saying so hey\n",
      "3:01 solomon the builder ma you got the uh you know what i'm saying hey shout out to dizzy 50 man\n3:09 we go we're going to get to it dizzy man we got to start digging on deborah deborah man dizzles on it man you know what i'm saying so hey\n"),
     ("15:10 you know kidnapped daniel or killian didn't kill him though made him his number one guy Skip out of his respect for president john king david but let's go man let's go so they all navigation 15:19\n",
      "15:10 you know kidnapped daniel or killian didn't kill him though made him his number one guy\n15:19 out of his respect for president john king david but let's go man let's go so they all\n"),
     ("1:12:43 who he's married to Skip if i go back to jataron same thing they don't want you to know navigation 1:12:57\n",
      "1:12:43 who he's married to\n1:12:57 if i go back to jataron same thing they don't want you to know\n"),
     ("1:55:50 since this president now we're going crazy we're going crate crate around here man Skip yeah they got those little heritage sites man because maybe uh not all of them was as thorough as as jeannie a lot of navigation 1:56:04 them are just\n",
      "1:55:50 since this president now we're going crazy we're going crate crate around here man\n1:56:04 yeah they got those little heritage sites man because maybe uh not all of them was as thorough as as jeannie a lot of them are just\n"),
     ("2:23:53 bridge make it a bridge to life connecting life connect the roosters with the oceanians Skip with the bragging tonys with the islands connect that with the chaturang flow connect the chaturang flow manager back navigation 2:24:01\n",
      "2:23:53 bridge make it a bridge to life connecting life connect the roosters with the oceanians\n2:24:01 with the bragging tonys with the islands connect that with the chaturang flow connect the chaturang flow manager back\n"),
     ("2:43:10 nothing to this that's where they went off and this is these jews today they go oh all time moved all or oh nick cannon you Skip must respect the talmud and the oral law what about what's written in our torah navigation 2:43:19\n",
      "2:43:10 nothing to this that's where they went off and this is these jews today they go oh all time moved all or oh nick cannon you\n2:43:19 must respect the talmud and the oral law what about what's written in our torah\n"),
     ("2:48:06 sinking in man it should feel good sinking in Skip so again cafe former name of china former name of china so when we see kate navigation 2:48:16\n",
      "2:48:06 sinking in man it should feel good sinking in\n2:48:16 so again cafe former name of china former name of china so when we see kate\n")],
    REJ_060,
    heading_regex_fixes=[
        (r"^(## Chapter 14: Uriah and David)\s+Sign in \(1:31:06\)$", r"\1 (1:31:06)"),
    ])

repair_one("061_r7PDZArmusM.txt", 61, 1334, 1347, ("0:01", "presta john who is preston john and we've been on a journey we looked at"), "3:07:28", 10,
    [(1, "The chronological investigation", "0:01"), (2, "Fountain of youth and lineage", "16:28"),
     (3, "Searching for king David", "24:53"), (4, "Identifying the priest king", "36:08"),
     (5, "Iconography and truth", "50:12"), (6, "Prophetic connections", "56:53"),
     (7, "The covenant and the redeemer", "1:10:12"), (8, "Geography and history myths", "1:24:27"),
     (9, "Miraculous biblical accounts", "1:46:47"), (10, "Concluding reflections", "1:59:07")],
    [("11:12 got it you don't even have to be able to stand this manager just keep the code and we're rocking side by side i don't have no gripe with nobody man Skip you keeping the cold only people i gotta gripe with are people that are purposely disrespecting the creator man you know navigation 11:20 what i'm saying that that just\n",
      "11:12 got it you don't even have to be able to stand this manager just keep the code and we're rocking side by side i don't have no gripe with nobody man\n11:20 you keeping the cold only people i gotta gripe with are people that are purposely disrespecting the creator man you know what i'm saying that that just\n"),
     ("24:10 shoulder and push all the weak with your horns and till you have scattered them abroad therefore will i save my flock more to the story is hawaii Skip is saving his flock her flock ama abba's flock to ignore who that is and what that is navigation 24:20\n",
      "24:10 shoulder and push all the weak with your horns and till you have scattered them abroad therefore will i save my flock more to the story is hawaii\n24:20 is saving his flock her flock ama abba's flock to ignore who that is and what that is\n"),
     ("31:38 you know we'll get a little clearer picture in this man you know so i want you to pay attention to the vibration you know i'm saying the Skip information will come just pay attention to the vibration and obviously dodge your own damn navigation 31:46\n",
      "31:38 you know we'll get a little clearer picture in this man you know so i want you to pay attention to the vibration you know i'm saying the\n31:46 information will come just pay attention to the vibration and obviously dodge your own damn\n"),
     ("54:33 i mean y'all smarter than me you know y'all put this together you know we're just talking about the rex naga in town we're talking Skip about navigation\n",
      "54:33 i mean y'all smarter than me you know y'all put this together you know we're just talking about the rex naga in town we're talking about\n"),
     ("1:07:46 give a little truth in their devil pie you know what i'm saying a little piece is that going to be a little true Skip because they're going to need you to connect to a jack that's just how how the alchemical serpent rocks man we're talking navigation 1:07:53 alchemy we're talking\n",
      "1:07:46 give a little truth in their devil pie you know what i'm saying a little piece is that going to be a little true\n1:07:53 because they're going to need you to connect to a jack that's just how how the alchemical serpent rocks man we're talking alchemy we're talking\n"),
     ("1:16:21 meteors but honestly jack because i'm asking you who are we we are the ones that have been found here jack Skip not brought here on boats we are the fierce ones that you fought jack the violent ones that you fought jack navigation 1:16:30\n",
      "1:16:21 meteors but honestly jack because i'm asking you who are we we are the ones that have been found here jack\n1:16:30 not brought here on boats we are the fierce ones that you fought jack the violent ones that you fought jack\n"),
     ("1:20:38 before the coming of the great and terrible day we're talking end of days again jack we're not talking about something that's happened already we're talking end of days Skip elijah is coming we're talking messengers man right i mean let's back it up to uh navigation 1:20:46\n",
      "1:20:38 before the coming of the great and terrible day we're talking end of days again jack we're not talking about something that's happened already we're talking end of days\n1:20:46 elijah is coming we're talking messengers man right i mean let's back it up to uh\n"),
     ("1:29:38 been this and you know he was really a christian he was really john the baptist the super you know christian of christians andnavigation Skip he came from christianity\n",
      "1:29:38 been this and you know he was really a christian he was really john the baptist the super you know christian of christians and he came from christianity\n"),
     ("1:38:23 were looking for the great khan even in the british museum is going to tell you that Skip they finding them india superior here oh columbus he's lost looking for india we're going to get on this cuba man navigation 1:38:30\n",
      "1:38:23 were looking for the great khan even in the british museum is going to tell you that\n1:38:30 they finding them india superior here oh columbus he's lost looking for india we're going to get on this cuba man\n"),
     ("1:42:21 it wasn't that off man wasn't that off oh jack in the box it wasn't that off i mean maybe there is a connection Skip man shout out to the originals shout out to the originals man let's go ahead and get some original vibration navigation 1:42:28\n",
      "1:42:21 it wasn't that off man wasn't that off oh jack in the box it wasn't that off i mean maybe there is a connection\n1:42:28 man shout out to the originals shout out to the originals man let's go ahead and get some original vibration\n"),
     ("2:23:59 get clear you know because he's the son of soul right but it says this is jeremiah the son of hill kai Skip hmm is it play play are we being play play which one is it navigation 2:24:12\n",
      "2:23:59 get clear you know because he's the son of soul right but it says this is jeremiah the son of hill kai\n2:24:12 hmm is it play play are we being play play which one is it\n"),
     ("2:33:16 oh yeah marion cyrus simoramusis Skip i mean you know they take an original and then they flip it right because they start navigation 2:33:25\n",
      "2:33:16 oh yeah marion cyrus simoramusis\n2:33:25 i mean you know they take an original and then they flip it right because they start\n"),
     ("2:37:48 superior because we're talking columbus who came looking for the great khan that is the 16th century man Skip 16th century it just hap all this is just happening navigation 2:37:58\n",
      "2:37:48 superior because we're talking columbus who came looking for the great khan that is the 16th century man\n2:37:58 16th century it just hap all this is just happening\n"),
     ("2:41:59 karakatai we're talking about the chickamauga the mexicans there are none in authentic history they Skip have been galloping on their spirited horses for several centuries now only on the pages of official hysteria navigation 2:42:07\n",
      "2:41:59 karakatai we're talking about the chickamauga the mexicans there are none in authentic history they\n2:42:07 have been galloping on their spirited horses for several centuries now only on the pages of official hysteria\n"),
     ("2:59:54 that you're solitary man you're in solitary confinement man i mean let's talk sam danielle right you Skip in solitary but now it's all becoming clear navigation 3:00:01\n",
      "2:59:54 that you're solitary man you're in solitary confinement man i mean let's talk sam danielle right you\n3:00:01 in solitary but now it's all becoming clear\n")],
    REJ_061)

repair_one("062_PUZT8SqM-vE.txt", 62, 760, 764, ("0:01", "we did it again man we popped it off man you want to catch a nugget in the moment when the naga's gonna be a"), "1:44:04", 24,
    [(1, "Celebration and supports", "0:01"), (2, "Prometheus and love songs", "1:32"),
     (3, "Product highlights", "2:44"), (4, "Community acknowledgments", "4:51"),
     (5, "Historical analysis", "6:18"), (6, "Personal stories", "7:28"),
     (7, "Tribe engagement", "9:39"), (8, "Music and imagery", "11:40"),
     (9, "Marvel investigation", "16:08"), (10, "Name roll call", "17:26"),
     (11, "Victory lap", "22:45"), (12, "Marvel connections", "25:29"),
     (13, "Prester John investigation", "28:57"), (14, "Suspended animation", "32:55"),
     (15, "Victory toast", "35:41"), (16, "Law and land", "40:24"),
     (17, "The shaper analysis", "47:59"), (18, "Power stone", "59:02"),
     (19, "Framer and shaper", "1:06:01"), (20, "Framer and shaper II", "1:11:18"),
     (21, "Marvel lore IV", "1:17:48"), (22, "Shaper of worlds", "1:24:33"),
     (23, "Final reflections", "1:31:08"), (24, "Victory dismount", "1:34:27")],
    [("2:29 call it the ahlc yeah i mean s hit the s yeah you know what i mean it's late monogamously Skip 2:37navigation h l s you know i just got my ah ls shirt look out for the merch from alcohol msd\n",
      "2:29 call it the ahlc yeah i mean s hit the s yeah you know what i mean it's late monogamously\n2:37 h l s you know i just got my ah ls shirt look out for the merch from alcohol msd\n"),
     ("6:10 60 manager can y'all believe it we did 60 parts of the real world let go Chapter Skip 5: Historical analysis navigation\n6:18 india superior in the judean war itself there are\n",
      "6:10 60 manager can y'all believe it we did 60 parts of the real world let go\n## Chapter 5: Historical analysis (6:18)\n6:18 india superior in the judean war itself there are\n"),
     ("9:46 he said uh you know randomly today he said uh abba he said Skip 9:53navigation what's your favorite marvel character off the top of my mind bone you know\n",
      "9:46 he said uh you know randomly today he said uh abba he said\n9:53 what's your favorite marvel character off the top of my mind bone you know\n"),
     ("1:26:37 fight between preston john iron man and the thing president john they got saying neil slaves Skip so that this is how they depicted the priest king that he got them all in captivity because yeah david is the head and not navigation 1:26:46 the tail to\n",
      "1:26:37 fight between preston john iron man and the thing president john they got saying neil slaves\n1:26:46 so that this is how they depicted the priest king that he got them all in captivity because yeah david is the head and not the tail to\n"),
     ("1:38:56 formed the world using the imagination of a child we're just talking about Skip putting it together right putting the ingredients together right we're talking about mama again and the history john acted navigation 1:39:04 as one of his\n",
      "1:38:56 formed the world using the imagination of a child we're just talking about\n1:39:04 putting it together right putting the ingredients together right we're talking about mama again and the history john acted as one of his\n")],
    REJ_062,
    heading_regex_fixes=[
        (r"^(## Chapter 16: Law and land)\s+Sign in \(40:24\)$", r"\1 (40:24)"),
    ])

print("REPAIR OK")
