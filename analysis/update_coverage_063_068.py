#!/usr/bin/env python3
"""Update transcripts/COVERAGE.md for the 2026-11-29 ~05:47 run:
#63-#65 PARTIAL -> FULL (clean re-read tails appended, overlap-verified);
add #66-#68 FULL entries; update the summary table (63 full, 101 stubs).
Replaces whole entry blocks by start-marker, so no stale text survives.
"""
import re

P = "/home/hatch/workspace/prester-john/transcripts/COVERAGE.md"
with open(P) as f:
    text = f.read()

def replace_entry(text, start_marker, end_marker, new_block):
    i = text.index(start_marker)
    j = text.index(end_marker, i)
    return text[:i] + new_block + text[j:]

NEW63 = (
"- #63 oIPiupaTLAk: captions YES — **FULL TRANSCRIPT ON FILE** (transcripts/063_oIPiupaTLAk.txt, 1346 segments, 0:00–2:53:36, 26 chapters; 1323 PDF-verified (1321 built + 2 splits) + 23 clean re-read tail, overlap anchor 2:50:41 EXACT (4/4 exact incl. 2:50:05, 2:50:26, 2:50:34); live browser, 2026-11-29 04:31–04:42 PST (PDF) + 05:11–05:34 PST (clean tail re-read)). The clean re-read REPLACES the REJECTED tail read (its refrain 'the place where the copper was mined' appears NOWHERE in the PDF and does not appear in this re-read). The 2:50:12 segment the re-read did not quote is in the PDF region of this file. NOTE: no browser report file was saved for the 04:31–04:42 task (analysis/browser_report_063_064_065.txt does not exist) — the rejection evidence survives in the repair script's tail notes and the grep checks, not in a report file. Repair: 2 merged lines split (2:36:13/2:36:21, 2:48:24/2:48:31 — 'Skip navigation' interleaved; tokens stripped); CC line STANDS (report establishes the reading). 'Sign in' bleed: 39 occurrences in segments remain (pj-signin-bleed). 0 timestamp decreases; PARTIAL footer replaced by the END footer. Caption gaps (file-derived, >20s): 25:15–25:46, 50:58–51:20, 1:13:39–1:14:03, 1:14:17–1:14:38, 1:49:32–1:50:36 (not invented). Chapter titles AND times 26/26. Published 2020-12-21, 6,875 views, 374 likes at capture. Last segment 2:53:36 vs 2:53:39 duration — 3 seconds of outro with no captions is normal. Last segment NOT independently corroborated by a second browser run.\n"
)

NEW64 = (
"- #64 0gXtnwc3iug: captions YES — **FULL TRANSCRIPT ON FILE** (transcripts/064_0gXtnwc3iug.txt, 1337 segments, 0:01–2:57:32, 101 chapters; 1316 PDF-verified (98 built + 3 chapter restores, no splits) + 21 clean re-read tail, overlap anchor 2:54:34 EXACT (2 exact + 1 truncation; the PDF is fuller); live browser, 2026-11-29 04:31–04:42 PST (PDF) + 05:11–05:34 PST (clean tail re-read)). The clean re-read REPLACES the REJECTED tail read (its litany 'the ogom script is in [country]' appears NOWHERE in the PDF and does not appear in this re-read; the panel instead says 'ogam is pronounced' at 2:54:55). CHAPTERS: this file keeps the PDF's 101. The live panel shows 103 chapters with topical titles — ch97 'Queen Sheba Theories' and ch98 'Ethiopian Theory' match this file exactly, which corroborates the topical list and does NOT revive the REJECTED mechanical list; ch102 'Job's Piety' and ch103 'Mount Warram and Rivers' are named but their start times were NOT reported — a follow-up read is needed before they can be added. Repair: 3 missing chapters restored (ch54 'Guy wood and syphilis' 1:27:58, ch81 'Tauranian Race' 2:16:38, ch99 'Shibola and Shambala' 2:49:07); heading 'Sign in' bleed stripped from ch78 'King of the Earth', ch87 'Seven Cities Legend', ch96 'Shambala'; CC line STANDS. 'Sign in' bleed: 39 occurrences in segments remain (pj-signin-bleed). 0 timestamp decreases; PARTIAL footer replaced by the END footer. Caption gaps (file-derived, >20s): 20:53–21:15, 42:20–42:42, 1:05:25–1:05:52, 1:55:45–1:56:08 (not invented). Chapter titles AND times 101/101 (PDF list). Published 2020-12-23, 9,076 views, 438 likes at capture. Last segment 2:57:32 vs 2:57:36 duration — 4 seconds of outro with no captions is normal. Last segment NOT independently corroborated by a second browser run.\n"
)

NEW65 = (
"- #65 xrHSgSncWV8: captions YES — **FULL TRANSCRIPT ON FILE** (transcripts/065_xrHSgSncWV8.txt, 1255 segments, 0:01–2:56:28, 35 chapters; 1230 PDF-verified (1227 built + 3 splits) + 25 clean re-read tail, overlap anchor 2:53:21 EXACT (4/4 exact incl. 2:53:02, 2:53:11, 2:53:12); live browser, 2026-11-29 04:31–04:42 PST (PDF) + 05:11–05:34 PST (clean tail re-read)). The clean re-read REPLACES the REJECTED tail read (its refrain 'the place where the copper was mined' appears NOWHERE in the PDF and does not appear in this re-read; the panel instead talks about steel capper, the word copper, copper color naga, and cities of gold at 2:53:02). CHAPTERS: the live panel shows 35 chapters with topical titles, matching this file's 35. Repair: 1 missing chapter restored (ch3 'Roots of power and faith' 3:28); 3 merged lines split (1:25:33/1:25:41, 1:33:02/1:33:22, 1:52:13/1:52:22) + 1 token-only strip (1:29:11); heading 'Sign in' bleed stripped from ch2 'Queen mother archetypes' and ch33 'Prophecy and humility'; CC line STANDS. 'Sign in' bleed: 37 occurrences in segments remain (pj-signin-bleed). 0 timestamp decreases; PARTIAL footer replaced by the END footer. Caption gaps (file-derived, >20s): 1:42:24–1:42:48, 1:51:01–1:51:30, 2:00:32–2:01:00, 2:02:09–2:02:30, 2:27:39–2:28:01, 2:33:58–2:34:20 (not invented). Chapter titles AND times 35/35 (PDF list). Published 2020-12-27, 6,029 views, 295 likes at capture. Last segment 2:56:28 vs 2:56:32 duration — 4 seconds of outro with no captions is normal. Last segment NOT independently corroborated by a second browser run.\n"
)

NEW66 = (
"- #66 IOwHe0RDkmI: captions YES — **FULL TRANSCRIPT ON FILE** (transcripts/066_IOwHe0RDkmI.txt, 1047 segments, 0:01–2:16:42, 16 chapters; 1030 PDF-verified (1028 built + 2 splits) + 17 tail, overlap 36 exact + 2 truncations (start block 1:40:05–1:45:17 + closing-block overlap 2:13:49–2:14:37; the PDF is fuller); live browser, 2026-11-29 05:11–05:34 PST; single-run tail). SEAM 2:14:37–2:14:46 (9s): one segment may exist in the gap; not invented — a follow-up panel re-read is delegated. NOTE: no browser report file was saved for this task (analysis/browser_report_066_067_068.txt does not exist) and no handoff landed in the banking run's context — the bank rests on the saved PDFs + tail JSONs + scratch extractions, verified by analysis/overlap_063_068.py; the CC-line claim rests on the intermediate run's banking, not on a report on disk. Repair: Chapter 7 heading restored ('Mercy and accountability' 27:34 — heading mangled into the 27:27 segment line, same class as the #64 ch54 restore); 2 merged lines split (1:19:44/1:19:52) + 1 token-only strip (1:06:20 'Skip ... navigation', the continuation 'on that get that press to hour' kept); Chapter 6 heading cleaned of trailing 'Sign in' bleed (report-corroborated title 'The ten commandments'); CC line STANDS. 'Sign in' bleed: 31 occurrences in segments remain (pj-signin-bleed). 0 timestamp decreases; PARTIAL footer replaced by the END footer. Caption gaps (file-derived, >20s): 40:04–40:27, 53:31–53:56 (not invented). Chapter titles AND times 16/16. Published 2021-05-28, 3,102 views, 217 likes at capture. Last segment 2:16:42 vs 2:16:47 duration — 5 seconds of outro with no captions is normal. Last segment NOT independently corroborated by a second browser run.\n"
)

NEW67 = (
"- #67 aR3WmXwLKb8: captions YES — **FULL TRANSCRIPT ON FILE** (transcripts/067_aR3WmXwLKb8.txt, 1308 segments, 0:00–3:02:22, 37 chapters; 1295 PDF-verified (1288 built + 7 splits) + 13 tail, overlap 19 exact + 2 truncations (start block 1:39:54–1:42:58; the PDF is fuller); live browser, 2026-11-29 05:11–05:34 PST; single-run tail). SEAM HOLE 2:58:44–3:00:38 (114s): segments likely exist in this stretch that neither source captured — recorded, NOT filled; a follow-up panel re-read is delegated. The closing block (3:00:38–3:02:22) has NO overlap with the PDF, so it rests on the browser's element-read verification alone (same class as the #58/#59 finals before their seam fills). CHAPTERS: 36 -> 37 — Chapter 37 'Modern environmental concerns' added at 3:00:38 (first-segment-derived time; the closing block's first segment is the first segment under it). Chapter 38 'Final closing thoughts' has no transcript segment after it in the live panel and its start time was NOT reported — a follow-up read is needed before it can be added. Repair: 7 merged lines split (2:42/2:49, 18:44/18:51, 31:02/31:10, 34:45/34:52, 38:30/38:38, 2:11:57/2:12:04, 2:37:48/2:37:56) + 3 token-only strips (26:49 'Skip so navigation', 46:57 'Skip the navigation', 1:26:28 'Skip intonavigation' — the continuation words 'so' / 'the' / 'into' kept); Chapter 18 is 1:00:14 in the PDF vs 1:01:14 in the report — the PDF governs, the report's time is uncorroborated; CC line STANDS. 'Sign in' bleed: 41 occurrences in segments remain (pj-signin-bleed). 0 timestamp decreases; PARTIAL footer replaced by the END footer. Caption gaps (file-derived, >20s): 1:50:32–1:50:58, 2:05:27–2:05:48, 2:58:44–3:00:38 (the 114s seam hole; not invented). Chapter titles AND times 37/37 (36 PDF + ch37 from the tail). Published 2021-06-01, 4,811 views, 305 likes at capture. Last segment 3:02:22 vs 3:02:29 duration — 7 seconds of outro with no captions is normal. Last segment NOT independently corroborated by a second browser run.\n"
)

NEW68 = (
"- #68 suL2NTBRFTo: captions YES — **FULL TRANSCRIPT ON FILE** (transcripts/068_suL2NTBRFTo.txt, 1119 segments, 0:01–2:34:03, 35 chapters; 1108 PDF-verified (1099 built + 9 splits) + 11 tail, overlap 10/10 exact (start block 1:39:51–1:41:14); live browser, 2026-11-29 05:11–05:34 PST; single-run tail). SEAM HOLE 2:30:52–2:32:44 (112s): segments likely exist in this stretch that neither source captured — recorded, NOT filled; a follow-up panel re-read is delegated. The closing block (2:32:44–2:34:03) has NO overlap with the PDF, so it rests on the browser's element-read verification alone (same class as the #58/#59 finals before their seam fills). Repair: Chapter 6 heading restored ('Defining India Superior' 15:16 — heading mangled into the 15:08 segment line, same class as the #64 ch54 restore); 9 merged lines split (19:22/19:32, 49:15/49:23, 56:48/56:56, 1:00:58/1:01:06, 1:09:31/1:09:38, 1:18:18/1:18:26, 1:23:09/1:23:17, 1:31:11/1:31:18, 2:13:13/2:13:23); CC line STANDS. 'Sign in' bleed: 34 occurrences in segments remain (pj-signin-bleed). 0 timestamp decreases; PARTIAL footer replaced by the END footer. Caption gaps (file-derived, >20s): 2:30:52–2:32:44 (the 112s seam hole; not invented). Chapter titles AND times 35/35. Published 2021-06-03, 3,393 views, 204 likes at capture. Last segment 2:34:03 vs 2:34:11 duration — 8 seconds of outro with no captions is normal. Last segment NOT independently corroborated by a second browser run.\n"
)

text = replace_entry(text, "- #63 oIPiupaTLAk:", "\n- #64 0gXtnwc3iug:", NEW63)
text = replace_entry(text, "- #64 0gXtnwc3iug:", "\n- #65 xrHSgSncWV8:", NEW64)
text = replace_entry(text, "- #65 xrHSgSncWV8:", "\n- #48 lp3mkby5RL4:", NEW65 + NEW66 + NEW67 + NEW68)

# Summary table.
repls = [
    ("| Videos with captions confirmed (manual or auto) | 60 | 35.5% |",
     "| Videos with captions confirmed (manual or auto) | 63 | 37.3% |"),
    ("| Videos where caption status could NOT be determined | 104 | 61.5% |",
     "| Videos where caption status could NOT be determined | 101 | 59.8% |"),
    ("| Videos transcribed (real transcript text on file) | 57 full + 3 partial | 35.5% |",
     "| Videos transcribed (real transcript text on file) | 63 full | 37.3% |"),
    ("| Videos marked NOT TRANSCRIBED (stub placeholders) | 104 | 61.5% |",
     "| Videos marked NOT TRANSCRIBED (stub placeholders) | 101 | 59.8% |"),
]
for old, new in repls:
    assert text.count(old) == 1, old
    text = text.replace(old, new)

assert "PARTIAL TRANSCRIPT ON FILE** (transcripts/063_" not in text
assert "PARTIAL TRANSCRIPT ON FILE** (transcripts/064_" not in text
assert "PARTIAL TRANSCRIPT ON FILE** (transcripts/065_" not in text
for vid in ["063_oIPiupaTLAk", "064_0gXtnwc3iug", "065_xrHSgSncWV8",
            "066_IOwHe0RDkmI", "067_aR3WmXwLKb8", "068_suL2NTBRFTo"]:
    assert f"**FULL TRANSCRIPT ON FILE** (transcripts/{vid}.txt" in text, vid
with open(P, "w") as f:
    f.write(text)
print("COVERAGE.md updated: #63-68 FULL, 63 full / 101 stubs")
