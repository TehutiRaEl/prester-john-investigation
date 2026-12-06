#!/usr/bin/env python3
"""Part 2 of the v4.0 build: apply all prose edits to the part-1 text
(tables already regenerated) and write analysis/COMPOUND_v4_DRAFT.md.
Run: python3 analysis/build_compound_v4_part2.py (from ~/workspace/prester-john)
"""
import re, os

BASE = os.path.expanduser('~/workspace/prester-john')
A = os.path.join(BASE, 'analysis')
text = open('/tmp/build_v4_part1.txt', encoding='utf-8').read()

def rep(old, new, count=1):
    global text
    assert old in text, f"ANCHOR NOT FOUND: {old[:100]!r}"
    text = text.replace(old, new, count)

# fix the G'birah double-backslash artifact from part 1
text = text.replace("G\\'birah", "G'birah")

# ---------------------------------------------------------------- header
rep("# Prester John — Compound Analysis (v3.0, transcript-based, 2026-11-30)",
    "# Prester John — Compound Analysis (v4.0 DRAFT, transcript-based, 2026-12-01)")
rep("Date: 2026-11-30. Status: v3.0 — REVIEWED and PROMOTED 2026-11-30 ~03:30 PST by the overnight cron (review below). Supersedes v2.0 (archived as analysis/COMPOUND_v2.0.md); the pre-review draft is preserved as analysis/COMPOUND_v3_DRAFT.md.",
    "Date: 2026-12-01. Status: v4.0 — DRAFT ONLY (not reviewed, not promoted, not pushed). Supersedes v3.0 (analysis/COMPOUND.md, reviewed and promoted 2026-11-30) when promoted; until then v3.0 governs. The pre-review draft is this file, analysis/COMPOUND_v4_DRAFT.md.")
rep("""The third TRANSCRIPT-BASED compound, built from the 75 full verbatim
transcripts on file (#1, #4, #6–#15, #17–#28, #30–#80; 2020–2022 arc
added). It supersedes v2.0's claims wherever transcript evidence
contradicts them — see "Corrections to v2.0" below. The v2.0 Verified /
Channel claim / Inference / Unverified sections are carried into this
version, updated where noted; no new live web checks were run for
v3.0. The v0.2 sections that rest only on descriptions are preserved
at the end, clearly marked DESCRIPTIONS-ONLY, and must not be read as
transcript-verified.""",
    """The fourth TRANSCRIPT-BASED compound, built from the 102 full verbatim
transcripts on file (#1, #4, #6–#15, #17–#28, #30–#107; the 2022 arc
added, Feb 2022 – Feb 2023). It supersedes v3.0's claims wherever
transcript evidence contradicts them — see "Corrections to v3.0"
below. The v3.0 Verified / Channel claim / Inference / Unverified
sections are carried into this version, updated where noted. One
external identification was made for v4.0 (Andrew Tomas, *Shambhala:
Oasis of Light*, 1977 — see Books); every other new claim in this
version is a channel claim, an inference from the files, or
unverified. The v0.2 sections that rest only on descriptions are
preserved at the end, clearly marked DESCRIPTIONS-ONLY, and must not
be read as transcript-verified.""")

# v4.0 draft note replaces the v3.0 draft note (the v3.0 REVIEW NOTE is kept)
rep("""REVIEW NOTE (v3.0 draft, 2026-11-30): counts were computed by script
from the 75 transcript files on disk (segment-line grep, same method
as v2.0; see Method). The 51-file range reproduces v2.0's published
review totals exactly (40,337 segments, 702,456 segment-words, 975
chapters, 92.7 hours), so every delta in this version is the pure
contribution of the 24 new files plus the six seam-affected terms
noted in Corrections item 20. Every new quote in this version was
extracted verbatim from the transcript files with its timestamp and
checked against the file it came from; no quote is taken from a
browser summary. "Segment-words" as counted here includes one
timestamp token per segment line (72,528 of the 1,234,791); true
caption text-words are 1,162,263.""",
    """DRAFT NOTE (v4.0, 2026-12-01): counts were computed by script from
the 102 transcript files on disk (analysis/count_terms_v4.py,
analysis/term_counts_v4.json — saved in analysis/, unlike v3.0's
/tmp-only work files). The 75-file subset reproduces v3.0's published
headline counts exactly (72,528 segments, 1,234,791 segment-words,
1,805 chapters, 166.2 hours); the 51-file subset reproduces v2.0's
exactly (40,337 / 702,456 / 975 / 92.7h). Every v3.0-column value in
the term tables was recomputed from the 75-file set, NOT copied from
v3.0's table — four v3.0 rows do not reproduce (Aleppo, Hawah, Lady
Hana, Meshach; see Corrections to v3.0). All 119 new quoted citations
were checked verbatim against the transcript file they cite
(analysis/verify_quotes_v4.py): 119 pass, 0 fail. Seven first-pass
failures were survey misattributions (wrong video or wrong
timestamp), all corrected and re-verified — see Corrections item 11.
No quote is taken from a browser summary. "Segment-words" as counted
here includes one timestamp token per segment line (110,283 of the
1,862,082); true caption text-words are 1,751,799.""")

# ---------------------------------------------------------------- coverage
rep("""Coverage: 75 of 169 videos compounded here (44.4%), 166.2 of 471.1
hours (35.3%). 5 videos confirmed without captions (#2, #3, #5, #16,
#29 — Whisper-from-audio only). 94 videos not yet transcribed.
Nothing after #80 is represented here: the #81–#169 material — the
Black Saracens / Cathayans arc, Tusayan and the Grand Canyon,
G'birah/Rusadan and the Amazons, the Qum/Patreon era, the books,
genealogy and maps workstreams — is outside this version's evidence
base. Titles of untranscribed videos are quoted in "What remains"
only as titles, never as transcript claims.""",
    """Coverage: 102 of 169 videos compounded here (60.4%), 254.5 of 471.1
hours (54.0%). 5 videos confirmed without captions (#2, #3, #5, #16,
#29 — Whisper-from-audio only). 67 videos not yet transcribed.
Nothing after #107 is represented here: the #108–#169 material —
the late Qum/Patreon era, the final Prester John videos — is outside
this version's evidence base. Titles of untranscribed videos are
quoted in "What remains" only as titles, never as transcript claims.""")

rep("""The #67/#68 seams were FILLED 2026-11-29 (14 / 13
segments). Every transcript header records its own caption gaps
(timestamp jumps over 20s, nothing invented); those small gaps are
normal caption behaviour, not holes to fill.""",
    """The #67/#68 seams were FILLED 2026-11-29 (14 / 13
segments). Every transcript header records its own caption gaps
(timestamp jumps over 20s, nothing invented); those small gaps are
normal caption behaviour, not holes to fill. No new holes were
recorded for #81–#107 in this version; the transcripts were banked
as received. The #103 "missing episode 27" account (C-117/U-41) is
a channel claim about a removed video, not a caption hole in the
files on disk.""")

# ---------------------------------------------------------------- 27 new table
NEW27 = """## The 27 new transcripts (#81–#107)

| # | Video ID | Published | Duration | Segments | Chapters | Title (short) |
|---|---|---|---|---|---|---|
| 81 | O4FOdzIHWm4 | 2022-02-18 | 2:55:33 | 1,247 | 34 | Pt 79 Noble Ethiopian, BLACK Saracens / Cathayans of India MAJOR |
| 82 | A5JUrQ8UiBc | 2022-02-21 | 3:12:50 | 1,358 | 55 | Pt 80 TUSAYAN (To Zion) Grand Canyon, Nehushta Queen Mother of Judah |
| 83 | WTz5KOjMJGU | 2022-02-23 | 4:22:39 | 1,850 | 26 | Pt 81 G'birah HaDoda Yudi RUSADAN [AMAZONS] |
| 84 | w-nXRY5_DU4 | 2022-03-09 | 2:47:28 | 1,212 | 68 | Pt 82 A Man Called "China", Kara Khatai Khan of KHIVA (Hiva = HaWa) |
| 85 | YqjEih2K52g | 2022-05-22 | 3:27:46 | 1,491 | 69 | #83 "The Races Darken As We Approach the Poles..." |
| 86 | DeQ1pJbJ8FE | 2022-05-27 | 3:20:55 | 1,461 | 83 | #84 Obi-Wang Khan-Obi, "Holy Mountain of HARMONICS" in America |
| 87 | 1UxAr75n4_8 | 2022-05-29 | 2:30:17 | 1,037 | 5 | #85 AMERICAN Green Dragon, Acadian Dragon Preserve, Akkadian Empire in India Superior |
| 88 | JJlkq1aX4bk | 2022-05-31 | 3:28:39 | 1,495 | 0 | #86 Moors of Mooresville, Moroccan CATHOLICS, Treaty of Fort Wayne's 30,000,000 ACRES |
| 89 | bO7YBiZ2eS0 | 2022-06-02 | 2:20:42 | 984 | 21 | #87 "Indian-Israelite", Battle of Thames, Tecumseh's Last STAND |
| 90 | 3RIrtnV51vY | 2022-06-03 | 3:19:52 | 1,435 | 10 | #88 Moor's Indian Charity School, Council of Three Fires, Ice Age Glaciers in America |
| 91 | wjEmdsCdJbU | 2022-06-05 | 3:32:44 | 1,525 | 97 | #89 Coming Together of Opposites, "Global WARMING" = END of the ICE AGE |
| 92 | r87F3nDMbeU | 2022-06-06 | 4:06:43 | 1,761 | 41 | #90 Terra FUEGO Never Had an ICE WALL Before the "Little" Ice Age |
| 93 | 75I7QntTzK8 | 2022-06-10 | 2:06:12 | 916 | 16 | #91 Arab "Proper" vs Arab "Pretenders", JOKTAN (Yucatan) is Khatan, Khatai is CATHAY |
| 94 | XR0f7aFLXBY | 2022-06-12 | 2:13:40 | 947 | 23 | #92 Mauresque Noire High Queen of Algiers, Islands of Northwest Amexem SHEM (America) |
| 95 | pg1cm2nO1VA | 2022-06-14 | 2:15:23 | 973 | 24 | #93 Freezing of ALL of Antarctica HOLY LAND, Burning of Sodom and Gomorrah-AMORAH |
| 96 | 2UK_RV2tVA8 | 2022-06-15 | 4:43:49 | 2,038 | 44 | #94 David's Covenant, Rainbow Dragon, Quetzalcoatl is Joshua, Moroni of Moor-Man |
| 97 | 3Nk4Q_kynH4 | 2022-06-16 | 2:31:29 | 1,111 | 60 | #95 "The Mad Arab" & Moorish Book of Dragon Spells, Simon NECRONICON, Arctic Treaty |
| 98 | bTn692Rq8J4 | 2022-06-19 | 4:15:48 | 1,805 | 37 | #96 A NOBLE Khan Goes Against an "Impersonal Nature", Zombies and Alchemical Serpents |
| 99 | PtUjGwP53sI | 2022-06-20 | 3:39:17 | 1,560 | 25 | #97 Lost Kingdom of Anian Regnum, Lord of the Rings, David, Dewi, Dodi, Raden King |
| 100 | zGLePZDc7Vk | 2022-06-21 | 3:51:05 | 1,613 | 0 | #98 ALGIERS in America, Greater New Orleans, Tunisia=Tenisa=Tennesse, KARANKA-HAWAH |
| 101 | waVpzLQ9QvQ | 2022-06-23 | 4:00:26 | 1,703 | 0 | #99 MAGICAL Book of the Hebrews, VOYNICH Manuscript, Encrypted Code of King David |
| 102 | qB07kWMGWOM | 2022-06-26 | 5:56:26 | 2,565 | 26 | #100 "Without King David's Dragons, They Do Not Consider The Banquet to be Complete!" |
| 103 | BA82VLKbliU | 2022-06-27 | 2:39:31 | 1,141 | 93 | #101 A Queen Called KING, Tamar The Great, Lady Hana (Chana=Khan), RUSADAN of Georgia |
| 104 | PdGnDqX2WSQ | 2022-07-07 | 2:52:13 | 1,273 | 29 | #102 King David is Returning Himself, Reincarnated or "Descendent", Righteous Branch? |
| 105 | g4hZzroqXRg | 2023-01-31 | 3:07:08 | 1,321 | 20 | #103 Golden "Apple" of Eden, Tupac Amaru "Held by a Chain of Gold Round his Neck" |
| 106 | KTiIklUJKNE | 2023-02-03 | 1:41:20 | 708 | 11 | #104 My First Born, Forever is Mercy Built, Covenant Sworn unto David |
| 107 | mS1CuFtp_Ik | 2023-02-03 | 2:57:52 | 1,225 | 68 | #105 David Reubeni and Hebrew Ha'Mashiach Antiquity in Habur, Heber, Khaibar, Quivira |

The 27 add 37,755 segments and 627,291 segment-words (589,536
caption text-words), 985 chapters, ~88.3 hours. The run is unbroken
from #81 to #107, Feb 2022 – Feb 2023, with two publication gaps:
#84 (2022-03-09) to #85 (2022-05-22, ~2.5 months), #104 (2022-07-07)
to #105 (2023-01-31, ~6 months — the longest gap in the compounded
set). #102 is the longest video in the whole playlist (5:56:26,
2,565 segments) and the series' 100th installment ("welcome to the
100th", 0:28). #106 is the shortest of the 27 (1:41:20, 708
segments). #91 has the most chapters of the 27 (97); #103 has 93;
#86 has 83. #88, #100 and #101 have no chapter headings at all
(chapterless). #104 has the densest "David" count of the new 27
(232 hits — the second-densest David video in the series after
#67's 258). #105 is transcript #100 — the 100-transcript milestone
video.

"""
rep("## Method and bias separation", NEW27 + "## Method and bias separation")

# ---------------------------------------------------------------- method
rep("""- **Counted by grep:** all 75 full transcript files (same script
  method as v2.0: analysis/count_terms_v2.py patterns, segment lines
  only; results recomputed from disk for this draft — the v3 JSON was
  built in /tmp and is NOT saved in analysis/, because this is a
  draft; the counting script itself is unchanged from v2.0). Counts
  cover SEGMENT lines only (lines beginning with a timestamp);
  headers and chapter headings are excluded. A "hit" is one segment
  line containing the term; "files" is how many of the 75 transcripts
  contain it at least once. Four terms v2.0 tabulated are NOT in the
  v2 count script and were counted by direct grep for this version:
  Tangu, Fountain of Youth, Mansa Musa, Koba. Deltas use the
  disk-51 baseline (the same 51 files re-counted from disk today),
  which reproduces v2.0's published totals exactly except for the six
  seam-affected terms — see Corrections item 20.""",
    """- **Counted by grep:** all 102 full transcript files (same script
  method as v2.0/v3.0: analysis/count_terms_v2.py patterns, segment
  lines only; the v4 counting script is analysis/count_terms_v4.py
  and the results are analysis/term_counts_v4.json, both saved in
  analysis/ — an improvement over v3.0, whose JSON lived in /tmp
  and was not preserved). Counts cover SEGMENT lines only (lines
  beginning with a timestamp); headers and chapter headings are
  excluded. A "hit" is one segment line containing the term; "files"
  is how many of the 102 transcripts contain it at least once. The
  v3.0 column in every table was recomputed from the 75-file set on
  disk (which reproduces v3.0's published headline totals exactly),
  NOT copied from v3.0's table — four rows do not reproduce (see
  Corrections to v3.0, items 1–4). The new-vocabulary terms for
  #81–#107 were counted by direct grep (patterns listed with the
  table). Four terms v2.0 tabulated are NOT in the v2 count script
  and were counted by direct grep: Tangu, Fountain of Youth, Mansa
  Musa, Koba.""")
rep("""- **Surveyed:** #57–#80 by chapter list + first/last segments and by
  targeted verbatim quote extraction per video (every new quote in
  this compound comes from a transcript file on disk, with its
  timestamp checked against that file). #1 ch. 9 and #4 remain the
  only full reads from v1.0; no video was read fully for v3.0.""",
    """- **Surveyed:** #81–#107 by chapter list + first/last segments and by
  targeted verbatim quote extraction per video
  (analysis/survey_v4_new.txt, 3,337 lines). Every new quote in this
  compound comes from a transcript file on disk, with its timestamp
  checked against that file (analysis/verify_quotes_v4.py: 119
  checked, 0 fail). #1 ch. 9 and #4 remain the only full reads from
  v1.0; no video was read fully for v4.0.""")
rep("""- **No new live web checks were run for v3.0.** The Verified section
  is carried from v2.0 unchanged; every new claim in this version is
  a channel claim, an inference from the files, or unverified.""",
    """- **One external identification was made for v4.0:** Andrew Tomas,
  *Shambhala: Oasis of Light* (Sphere, 1977), the book the channel
  names in #105 — identified against the published book (archive.org
  scan; ch. 9 is "Prester John's Kingdom"). Everything else new in
  this version is a channel claim, an inference from the files, or
  unverified; the Verified section is otherwise carried from v3.0
  unchanged except V-19–V-21 (script-verified scale items).""")
rep("""  "Piri Reis" is rendered "perry reis" (#57); "Calalus" is rendered
  "kalelus" (#63–#65, #74); "Anan" is rendered "anon" (v2.0) and
  "Killya" as "kelly/killy" and now also "achilleb" (#65 38:33).
  A zero count therefore means "the word as spelled never occurs in
  the captions", not "the topic is absent". Title and chapter-heading
  words are NOT counted in the transcript totals.""",
    """  "Piri Reis" is rendered "perry reis" (#57); "Calalus" is rendered
  "kalelus" (#63–#65, #74); "Anan" is rendered "anon" (v2.0) and
  "Killya" as "kelly/killy" and now also "achilleb" (#65 38:33).
  New renderings established in #81–#107: "Nehushta" is rendered
  "nahushta"/"nahushtan" (#66, #68, #82–#83); "Tusayan" is rendered
  "tusaya" (#82–#83, #86); "G'birah" is rendered "gabera"/"gabriela"
  (#83, 4:18:21); "Soslan" is rendered "salsland" (David Salsland,
  #103); "Reubeni" is rendered "rubini" (David Rubini, #99/#105/#107);
  "Tecumseh" is rendered "kumsay"/"takumsay" (#86–#90); "Karanka" is
  rendered "karakawa" (#100); "harmonics" is rendered "harmonix"
  (#87, 0:09); "Partner" is rendered "parder" (#91, 52:17); "Tomas"
  is rendered "toma"/"thomas" (#105, 2:29:24); "Phineas" is rendered
  "phoenix" (#87, 4:54); "Koba" is spelled out "c-h-o-b-a-h" (#99,
  40:01); "Moroni" is rendered "maroney" (Captain Maroney, #96/#97/
  #102); "Gomorrah" is rendered "amora" (#93/#95); "Quivira" is
  rendered "kivara"/"cavaria" (#107, 2:40:49–2:41:15); "Eschenbach"
  is rendered "etchingbot" (#105, 2:41:37); "Geoffrey of Monmouth"
  is rendered "joffrey monmouth" (#102, 1:10). "Ishmael was a
  McGrady" (#107, 2:13:39) is ASR garble inside a read-aloud
  passage, not a rendering of a name. "Sign in" (YouTube UI text)
  bleeds into the captions: 2,286 occurrences in segment lines
  across the 102 files (1,104 in the new 27). It is UI text, not
  spoken content; it is counted in the segment-words totals (as in
  v3.0) and recorded here, not subtracted.
  A zero count therefore means "the word as spelled never occurs in
  the captions", not "the topic is absent". Title and chapter-heading
  words are NOT counted in the transcript totals.""")

# ---------------------------------------------------------------- verified scale
rep("""## Verified scale (updated 2026-11-30)""", """## Verified scale (updated 2026-12-01)""")
rep("""- Transcripts on file: **75 FULL** compounded here (#1, #4, #6–#15,
  #17–#28, #30–#80), **72,528 segments, 1,234,791 segment-words
  (1,162,263 caption text-words), 1,805 chapter headings**,
  166.2 hours = 35.3% of the playlist. 94 stubs remain (5 confirmed
  no-caption, 89 unchecked).""",
    """- Transcripts on file: **102 FULL** compounded here (#1, #4, #6–#15,
  #17–#28, #30–#107), **110,283 segments, 1,862,082 segment-words
  (1,751,799 caption text-words), 2,790 chapter headings**,
  254.5 hours = 54.0% of the playlist. 67 stubs remain (5 confirmed
  no-caption, 62 unchecked).""")
rep("""- Caption coverage checked so far: 80 videos — 75 with captions, 5
  without (#2, #3, #5, #16, #29, all panel-verified). Captions are
  the rule in the videos checked so far (75 of 80).""",
    """- Caption coverage checked so far: 107 videos — 102 with captions, 5
  without (#2, #3, #5, #16, #29, all panel-verified). Captions are
  the rule in the videos checked so far (102 of 107).""")

# ---------------------------------------------------------------- term-counts intro
rep("""## Transcript term counts (75 transcripts; segment-line hits)
Method: see above. "Files" = of 75. Concentrations matter more than
totals: several big totals sit in a handful of videos. Deltas are vs
v2.0 (51 transcripts), baselined on the disk-51 re-count; the six
seam-affected terms are marked with an asterisk (see Corrections
item 20). Terms marked [grep] were counted by direct grep, not by
the v2 count script.""",
    """## Transcript term counts (102 transcripts; segment-line hits)
Method: see above. "Files" = of 102. Concentrations matter more than
totals: several big totals sit in a handful of videos. Deltas are vs
v3.0 (75 transcripts), baselined on the disk-75 re-count, which
reproduces v3.0's published headline totals exactly — so the
asterisk convention for seam-affected terms (v3.0, Corrections item
20) is retired in this version; no seam adjustments apply. The
'v3.0' column is the recomputed 75-file hits, NOT copied from
v3.0's table (four rows do not reproduce — see Corrections to v3.0,
items 1–4). Terms marked [grep] were counted by direct grep, not by
the v2 count script.""")

# Aleppo note update
rep("""Note on Aleppo Codex: v2.0 reported 10 hits in #49 for the phrase
"Aleppo Codex". The v3 direct grep for the word "aleppo" gives 19
hits in 8 files, 7 of them in the new 24 (#57: 1, #64: 2, #69: 1,
#73: 2, #74: 1). The two counts use different patterns, so the +9
delta is not clean; what is clean is that "Aleppo" is spoken in 5
new videos.""",
    """Note on Aleppo Codex (v4.0): v2.0 reported 10 hits in #49 for the
phrase "Aleppo Codex"; v3.0's table printed that 10 in the v2.0
column while Hits counted the word "aleppo" (19) — a pattern
mismatch between columns (see Corrections to v3.0, item 1). v4.0
uses the word pattern throughout: 20 hits in 9 files (19 in the
75-file set, 1 in #83). The phrase "Aleppo Codex" itself was not
re-counted in v4.0; the word count is the table's figure.""")

# ---------------------------------------------------------------- absent list
rep("""### Absent from the spoken transcripts (0 hits in all 75)
Patreon, Rafinesque, "American Nations", Phut, Mizraim, Rothschild,
Anunnaki, Quartz, Lapis, Myrrh, Solstice, Mosque, Kaiser, Armageddon,
Karaite (as spelled), Kumisi/al-Kumisi (as spelled), Etzanoa,
Rajadhiraja, Sambatyon (as spelled), Soslan, Georgiy, Gurkhan,
Kassite, Maakhah, Orkhon, Kinite, JoiWorld (one-word spelling —
"joy world", two words, has 22 hits in 9 files), "Scepter of Adam"
(exact phrase — the content is spoken in #71, the phrase is not).
(MHOE, Jadaron and Rapture leave this list in v3.0.) Note the
caption-spelling caveat: "Karaite", "Kumisi", "Etzanoa", "Georgiy",
"Gurkhan", "Rajadhiraja", "Soslan", "Kassite", "Maakhah", "Orkhon"
and "Kinite" are title/chapter words whose topics ARE discussed
under other caption renderings — see Method and Title-vs-spoken
gaps. "Tusayan", "Nehushta" and "G'birah" are 0 in the 75 because
they are #82–#83 titles, not yet transcribed.""",
    """### Absent from the spoken transcripts (0 hits in all 102)
Patreon, Rafinesque, "American Nations", Phut, Mizraim, Rothschild,
Quartz, Lapis, Myrrh, Kaiser, Karaite (as spelled), Etzanoa,
Rajadhiraja, Sambatyon (as spelled), Soslan (as spelled — "Salsland"
is the #103 rendering), Georgiy, Kassite, Maakhah, Orkhon, Kinite,
JoiWorld (one-word spelling — "joy world", two words, has 81 hits
in 30 files), "Scepter of Adam" (exact phrase — the content is
spoken in #71, the phrase is not). Note the caption-spelling
caveat: "Karaite", "Etzanoa", "Georgiy", "Rajadhiraja", "Soslan",
"Kassite", "Maakhah", "Orkhon" and "Kinite" are title/chapter words
whose topics ARE discussed under other caption renderings — see
Method and Title-vs-spoken gaps. "Tusayan", "Nehushta" and "G'birah"
are 0 as spelled in the 102 because they are #82–#83 titles whose
spoken renderings are "Tusaya", "Nahushta/Nahushtan" and
"gabera/gabriela" — see Title-vs-spoken gaps.
- **Leave the list in v4.0:** Anunnaki (2 hits: #91: 1, #99: 1 —
  "created by the anunnaki aka nephilim", #99, 2:38:26); Solstice
  (3 hits, all #82); Mosque (2 hits: #91: 1, #104: 1); Armageddon
  (1 hit, #92); Kumisi (4 hits: #83: 1, #96: 2, #102: 1 — as spelled
  "kumisi"); Gurkhan (9 hits: #84: 7, #93: 1, #94: 1 — "garkin
  gurkhan", #93, 51:47).""")

# ---------------------------------------------------------------- chapter inventory
rep("""### Chapter-title inventory (1,805 headings, 1,694 distinct)
Nearly every chapter title is unique to its video — no fixed chapter
template is reused. Most-repeated titles: "the fountain of youth" 7x,
"prester john investigation" 7x, "the quest for prester john" 6x,
"conclusion" 5x, "the voynich manuscript" 5x, then "introduction and
context", "introduction to prester john", "locating prester john",
"investigating prester john", "the legend of prester john",
"historical analysis" 4x each. Recurring chapter subjects across
videos: the Three Indias, the Fountain of Youth, the Voynich
manuscript, Genghis Khan, the Sambatyon/Sabbath river, the Lost
Tribes, Georgia, the Holy Grail, dragons, the Kenites/Rechabites, the
Daniel/code arc, the Three Moses, the Cathars, the Olmec, the Amazon
queens, the Swan Knights — and, new in #57–#80 — Sheba/Lilith and
the queens, the Afghan/Kabul genealogy, the Emerald Staff and the
foundation stone, the Church of the East and Cipangu, the Templars,
Zzyzx and the Fountain of Youth, and the "noble image of the Negro".""",
    """### Chapter-title inventory (2,790 headings, 2,625 distinct)
Nearly every chapter title is unique to its video — no fixed chapter
template is reused. Most-repeated titles: "prester john
investigation" 11x, "the quest for prester john" 9x, "the fountain
of youth" 8x, "conclusion" 6x, "introduction and context" 5x, "the
voynich manuscript" 5x, "historical analysis" 5x, then
"introduction to prester john", "locating prester john",
"investigating prester john", "introduction to the series", "the
legend of prester john", "final reflections", "geography and
history", "breaking the yoke" 4x each. Recurring chapter subjects
across videos: the Three Indias, the Fountain of Youth, the Voynich
manuscript, Genghis Khan, the Sambatyon/Sabbath river, the Lost
Tribes, Georgia, the Holy Grail, dragons, the Kenites/Rechabites, the
Daniel/code arc, the Three Moses, the Cathars, the Olmec, the Amazon
queens, the Swan Knights — and, new in #57–#80 — Sheba/Lilith and
the queens, the Afghan/Kabul genealogy, the Emerald Staff and the
foundation stone, the Church of the East and Cipangu, the Templars,
Zzyzx and the Fountain of Youth, and the "noble image of the Negro"
— and, new in #81–#107 — the Harrison/Tecumseh/Tippecanoe arc, the
Holy Mountain of Harmonics, the Ice Age and glaciation, Moroni and
the Book of Mormon, the Mad Arab and the Necronomicon, Algiers in
America, Tupac Amaru and David Reubeni, Davida and the queens, and
David's return.""")

# ---------------------------------------------------------------- thesis intro
rep("""#44–#56 keep asking it and keep adding names to the list — Daniel,
Anan, Killya, Jesse, Elijah, John the Baptist. #57–#80 keep asking
it and add Sheba, Lilith, Tamar, Afghan, the Green King, the Magi.""",
    """#44–#56 keep asking it and keep adding names to the list — Daniel,
Anan, Killya, Jesse, Elijah, John the Baptist. #57–#80 keep asking
it and add Sheba, Lilith, Tamar, Afghan, the Green King, the Magi.
#81–#107 keep asking it and add Harrison, Tecumseh, Moroni, Tupac
Amaru, David Reubeni — and the question itself changes in #104:
"will david come back reincarnated or did david ever leave"
(#104, 5:02).""")

# ---------------------------------------------------------------- section addenda
rep("### 8. Georgia, Chola, and the Eastern kings",
    """- **v4.0 — the dragon arc reignites again.** "Dragon" adds 969 hits
  in the new 27 (1,139→2,108), ~35.9 per video, and "Naga" adds 726
  (805→1,531). #98 alone has 116 dragon hits — the second-highest
  of any video in the series after #32's 146 — and #83 has 83. The
  dragon is now "impersonal nature" (#98's title) as well as a
  living animal: the arc is at full strength, not cooling. #102
  opens the 100th installment on it: "dragons dragons on the wall
  we did it again" (0:07).

### 8. Georgia, Chola, and the Eastern kings""")

rep("### 15. The Olmec and Tangu/Xia (#53–#56); the World War; Septimania",
    """- **v4.0 — the Voynich returns, and Antarctica freezes.** The
  Voynich manuscript returns in #101 (18 hits): "rare book dealer
  wilford voynich in 1912 although mentions of it date back to the
  1600s" (5:09); "it's called the void because wilford voynich"
  (5:18). "Voynich" goes 46→69. "Antarctica" adds 274 hits
  (196→470), led by #95 (79) — the ice-age arc makes Antarctica
  the frozen Holy Land (§27), not the dragon's lair of #33 or the
  map of #57. "Amazon" adds 131 (324→455); the queens arc
  continues alongside the ice.

### 15. The Olmec and Tangu/Xia (#53–#56); the World War; Septimania""")

rep("### 17. NEW — The Sheba/Lilith queens arc (#63–#69): Adam's first wife, the Queen of Heaven, Tamar",
    """- **v4.0 — what the new 27 do NOT do:** Zzyzx, Olmec, Church of the
  East, Dante, Maimonides, Green King, Hyborian, Meru, Septimus,
  Meshach, Piri Reis, Tanduk, Ananite, Scaliger, Petavius, Vibranium,
  Patreon, "Scepter of Adam" (exact phrase), Kassite, Maakhah,
  Orkhon, Kinite add ZERO hits in #81–#107. Kabul adds 1, Red Jew
  adds 1, Cain adds 1, Britannica adds 1 — the Afghan, Red Jew and
  Britannica arcs are nearly silent. The small "conspiracy"
  vocabulary grows instead: "DNA" +34 (14→48), "NASA" +11 (4→15),
  "Freemason" +26 (22→48), "CIA" +3, "Illuminati" +4, "Flat earth"
  +3, "Reptilian" +3, "Jesuit" +7 — all passing mentions, but all
  moving. "Sabbath" adds 5 (152→157) — nearly silent. And what
  RETURNS: Koba (+4, #99 — see Corrections to v3.0, item 7),
  Rockefeller (+16, #81/#82), Fomenko (+6, thinly), Phineas (+22),
  Anunnaki (+2), Solstice (+3), Mosque (+2), Armageddon (+1),
  Kumisi (+4), Gurkhan (+9). The v2.0 "never returns" hold on Koba
  is broken in #99.
- **v4.0 — what the new 27 DO do that v3.0 said they would not:**
  v3.0's "What remains" expected the #81–#107 material to be the
  Black Saracens / Cathayans arc, Tusayan, G'birah/Rusadan and the
  Qum/Patreon era. The Black Saracens and Tusayan and G'birah are
  there — but the arc that dominates is American history (Harrison,
  Tecumseh, the treaties) and climate (the Ice Age), which v3.0 did
  not predict. "Patreon" is still never spoken in any of the 102
  transcripts, and "Qum" adds only 8 hits (8→16) — the Qum/Patreon
  era is a description-era label, not a spoken arc.

### 17. NEW — The Sheba/Lilith queens arc (#63–#69): Adam's first wife, the Queen of Heaven, Tamar""")

rep("### 18. NEW — The Afghan/Kabul genealogy (#72, #75, #77): Jeremiah's son, the Chief, the Missouri town",
    """- **v4.0 — Sheba is Shambhala.** #96: "sheba is shambhala or the
  land of shabbat shambhala is literally the son of jocton" (25:09,
  https://www.youtube.com/watch?v=2UK_RV2tVA8); #102: "shambhala
  is sheba the daughter of sheba is the daughter of" (5:34:58,
  https://www.youtube.com/watch?v=qB07kWMGWOM). "Shambhala" adds
  93 hits (104→197), led by #98 (21); "Sheba" adds 124 (544→668),
  led by #94 (25). The queens arc's central name is now also a
  place — Shambhala — and the book that names it is identified in
  #105 (Andrew Tomas, *Shambhala: Oasis of Light*, 1977 — see
  Books). "Davida" is now the female title of David (§31).

### 18. NEW — The Afghan/Kabul genealogy (#72, #75, #77): Jeremiah's son, the Chief, the Missouri town""")

open('/tmp/build_v4_part2a.txt', 'w').write(text)
print("part 2a done; length:", len(text))

# ---------------------------------------------------------------- new sections 25-31 + §24 addendum
SECTIONS_25_31 = """
- **v4.0 — KTC and MHOE continue as sign-offs.** "KTC" adds 43 hits
  (141→184, 31 files), led by #91 (6); "MHOE" adds 22 (15→37, 23
  files), led by #91, #102 and #104 (3 each). "Joy world" adds 59
  (22→81, 30 files), led by #90 (6) — the community vocabulary is
  now a standing feature of the series, not a new-arc novelty. The
  code is still what the community keeps (I-13); the investigation
  has not returned to defining it.

### 25. NEW — The Harrison/Tecumseh/Tippecanoe arc (#85–#91): two William Harrisons, the treaties, the Garland family
This is the largest new development in v4.0 after the queens arc of
v3.0 — an American-history arc that runs #85–#91 (May–Jun 2022).
"Harrison" goes from 0 hits in the first 75 transcripts to 104 in
9 files, led by #86 (46) and #89 (28); "Tecumseh" goes 4→54 (50
new); "Pushmataha" 0→26; "Tippecanoe" 0→37; "Wabash" 0→44;
"Chickasaw" 0→44; "Shawnee" 0→36; "Delaware" 0→42; "Garland"
0→51, led by #86 (33); "Indianapolis" 0→28.
- There are TWO William Harrisons, and the channel says so: "louise
  is the mother of william / henry harrison principal chief of the
  choctaw nation" (#87, 1:44:08–1:44:18,
  https://www.youtube.com/watch?v=1UxAr75n4_8); "was this william
  henry harrison principal chief of the choctaw right" (#89,
  1:00:10, https://www.youtube.com/watch?v=bO7YBiZ2eS0) — against
  "president william henry harrison" (#87, 1:45:17). The Garland
  family is the link: Israel Garland, Louisa Harrison Garland
  (#86, ch. 68–71). The channel works the genealogy live and leaves
  it tangled, the same way it worked the Afghan genealogy in #72.
- Tecumseh is the Prophet's brother, rendered "kumsay"/"takumsay"
  (18 hits): "tecumseh's mother was born in the state of alabama
  and was a creek ending by birth" (#86, 1:00:05,
  https://www.youtube.com/watch?v=DeQ1pJbJ8FE). The Battle of
  Tippecanoe (1811) and the Treaty of Fort Wayne are the arc's
  events: the title gives the treaty's figure as 30,000,000 acres
  (#88), while the spoken figure in #100 is "700 530 acres in one
  treaty" (22:10) — the two figures were not reconciled on camera
  (U-34).
- Sources named on camera in this arc: an Indiana University Press
  article on Pushmataha (#86, 1:23:41); James Fenimore Cooper
  (#88, 1:06:57 — "james fenimore's cooper's 1872", garbled; the
  work is not identified); "George Jones" on Tecumseh (#91, 16:06);
  David R. M. Beck on self-determination (#90, 42:18). The shelf is
  now American history, read aloud the same way the Letter was read
  aloud (I-15).

### 26. NEW — The Holy Mountain of Harmonics (#85–#92)
"Harmonics" goes from 1 hit in the first 75 transcripts to 95 in 13
files (94 new), led by #86 (19), #91 (14) and #87 (13); "Glaciers"
1→53; "Mitochondria" 0→19 (#82: 8, #88: 8); "Hibernation" 0→10
(#91: 9).
- The mountain is in America: "holy mountain of harmonix" (#87,
  0:09, https://www.youtube.com/watch?v=1UxAr75n4_8); "harmonic
  mountains morocco" (#85, 21:40,
  https://www.youtube.com/watch?v=YqjEih2K52g); "mecca over here
  near indianapolis" (#85, 1:57:40); "harmonics cube this is the
  holy mountain of harmonics q of ishmael they keep throwing
  abraham" (#88, 46:06, https://www.youtube.com/watch?v=JJlkq1aX4bk).
  Mecca is in Indiana; Morocco is the mountain's name; the cube is
  the mountain's shape.
- Harmonics are a weapon and a spell: "these harmonics is 440 hertz
  the slave vibration that thoth put on them in the emerald tablets
  making him making them cower at his feet" (#91, 1:05:13–1:05:20,
  https://www.youtube.com/watch?v=wjEmdsCdJbU). Thoth and the
  Emerald Tablets are named in #91, #93 (1:48:47) and #98 (1:32:30).
  "Thoth" goes 13→42. Frequency is the channel's physics now: the
  same frequency logic returns in #104 as "Frequency over
  reincarnation" (ch. 8).

### 27. NEW — The Ice Age / glaciation arc (#88–#92, #95)
"Ice age" goes from 0 hits in the first 75 transcripts to 185 in 15
files, led by #91 (39), #88 (32) and #95 (32); "Little Ice Age"
0→78 in 11 files; "Glaciation" 0→72 (#88: 29); "Antarctica" adds
274 (196→470), led by #95 (79).
- The claim, stated in #91's opening line: "these treaties cause an
  ice age these treaties cause an ice age" (#91, 0:02,
  https://www.youtube.com/watch?v=wjEmdsCdJbU). The title says it
  again: "Global WARMING" = END of the ICE AGE. The treaties that
  took the land caused the cold; the warming is the ice age ending.
- Antarctica was not always frozen: "there wasn't no cap on
  antarctica's chest" (#92, 0:02,
  https://www.youtube.com/watch?v=r87F3nDMbeU); "i mean a little
  more this ice age a great catastrophe occurred in the southern
  hemisphere 1530 a.d which changed the hemisphere" (#98, 3:14:13,
  https://www.youtube.com/watch?v=bTn692Rq8J4). The 1530 date is
  tied to a map: "in the 1530 map in the british museum shows the
  strait of anya and in the east shows america" (#98, 1:23);
  "1530 a.d british museum preston john in america india" (#98,
  3:14:43). Neither the catastrophe nor the map was checked (U-46).
- The deep past is water and ice: "big flood going back 19 000
  years" (#90, 2:53:25, https://www.youtube.com/watch?v=3RIrtnV51vY);
  "Australia as Antarctica" (#95, ch. 3); "Freezing of ALL of
  Antarctica HOLY LAND" (#95 title). The frozen continent is the
  Holy Land, frozen — the same move as the Fountain's address
  (Zzyzx, #78) and the Emerald Staff's path: a place named, then
  placed in America.

### 28. NEW — The Mormon / Moroni arc (#95–#97, #99, #102–#104)
"Moroni" goes from 0 hits in the first 75 transcripts to 91 in 8
files, led by #97 (40), #96 (27) and #102 (17); "Mormon" 3→54 (51
new), led by #96 (27); "Nephite" 0→11; "Nephi" 5→18; "Maroney"
0→15; "Golden plates" 0→4; "Utah as Judah" is a chapter title
(#98, ch. 4).
- Moroni is Moor-Man: "moroni according to the book of mormon was
  the last nephite prophet" (#96, 15:23,
  https://www.youtube.com/watch?v=2UK_RV2tVA8); "moroni shares a
  name with captain maroney a much earlier book of mormon figure"
  (#96, 19:48); "who directed joseph smith to the location of the
  berry golden plates in 1820s" (#96, 1:19:11); "maroney was
  resurrected like jc" (#96, 1:32:25); "captain maroney is this
  important nephite military commander who lived during the 1st
  century bc" (#102, 4:11:06,
  https://www.youtube.com/watch?v=qB07kWMGWOM); "the nephites are
  one of four groups to have settled in the ancient americas" (#102,
  4:11:45); "later known as the angel moroni or the dragon who
  presented the golden plates to joseph smith" (#102, 4:15:20).
  The angel is a dragon; the captain is a Nephite; the prophet is
  Moor-Man. Three names, one figure — the channel's usual move.
- The Book of Mormon is now a source on the shelf, read the same way
  as the Letter: "the mormon settled in 1847 on their promised land
  or our promised land" (#95, 1:46:36,
  https://www.youtube.com/watch?v=pg1cm2nO1VA); "we're seeing these
  characters you know overlapping now man we overlapping the book
  of mormon with antarctica" (#97, 1:05:57,
  https://www.youtube.com/watch?v=3Nk4Q_kynH4); "the mormons are
  hijacking in today but they ain't telling nobody that their jesus
  christ" (#104, 1:36:40,
  https://www.youtube.com/watch?v=PdGnDqX2WSQ). The Book of Mormon
  account itself was not checked (U-35). Noble Drew Ali is named
  in #97 (ch. 24) and #107 (ch. 58, "Noble Drew Ali map").
- The Qumran thread runs alongside: "qumran was not christian"
  (#102, 5:10:00); "even in the qumran text some of this they don't
  even know if it came from david or moses it's called apocrypha"
  (#104, 1:58:45). "Qumran/Qum" goes 8→16.

### 29. NEW — The Mad Arab, the Necronomicon, and the pop-culture register (#96–#98, #103)
"Necronomicon" goes 2→16 (14 new); "Mad Arab" 1→23 (22 new);
"Harry Potter" 1→11 (10 new); "Slytherin" 0→13; "Dragon Ball"
2→13 (11 new, #103: 8); "Obi-Wan" 0→11, all in #86; "Baphomet"
0→7 (#91: 6).
- Salazar Slytherin existed: "recently i was researching the origin
  of salazar slytherin's background and name and where he might
  have come from and he existed as a real historical figure while
  re-reading the harry potter books i realized that salazar
  slytherin's name sounded somewhat arabic" (#96, 4:17:44–4:17:59,
  https://www.youtube.com/watch?v=2UK_RV2tVA8); "can't make this
  stuff up harry potter books man salazar slytherin" (#97,
  1:33:40, https://www.youtube.com/watch?v=3Nk4Q_kynH4). The
  channel is reading a Harry Potter source aloud — the same method
  as the Letter, applied to a novel. The Mad Arab and the Simon
  Necronomicon are #97's title subject (ch. 25 "Necronomicon and
  rituals", ch. 54 "Necronomicon rituals", ch. 45/56 "The Mad
  Arab"); #98 continues it (ch. 14 "The Mad Arab", ch. 15 "Masonic
  connections"). The book's authorship was not checked (U-39).
- Obi-Wan Kenobi is Obi-Wang Khan-Obi: "obi-wan kanobi ob" (#86,
  0:00, https://www.youtube.com/watch?v=DeQ1pJbJ8FE); "meaning a
  ruler heyo be a central building in an ebo" (#86, 0:08). "Obi"
  means a ruler; "ebo" is a homestead; "ebola like hebo like
  hebrew" (#86, 0:16). Star Wars is now a source the same way
  Marvel was in #62 (I-18).
- Phineas and Ferb are in Danville: "phoenix and ferb is taking
  place in danville" (#87, 4:54,
  https://www.youtube.com/watch?v=1UxAr75n4_8) — the caption
  renders Phineas as "phoenix"; the 5:11 line has "the phineas and
  ferb mystery". Dragon Ball Z is a chapter subject in #103 (ch.
  10/13/21). Wolfram von Eschenbach is named twice: "wolfram von
  etchenbach" (#96, 4:39:00) and "troubadour in the night templar
  wolf friend bun etchingbot wrote his tutorial" (#105, 2:41:37) —
  the same garbling, two videos apart. The Templars' founding date
  is given as "11 18 11 84" (#105, 2:41:31).

### 30. NEW — The Black Saracens, Algiers in America, and the Inca / Tupac Amaru arc (#81, #84, #93–#94, #100–#102, #105–#107)
"Black Saracen" goes 0→8; "Saracen" 71→117 (+46); "Cathayan" 0→5;
"Algiers" 6→58 (+52, #100: 42); "Tupac" 6→43 (+37, #105: 32);
"Amaru" 10→26; "Karakawa" 0→23 (all #100); "Kiva" 0→33 (#84: 30);
"Pizarro" 0→17 (#105: 15); "Ishmael" 21→211 (+190, #88: 46);
"Mecca" 19→63 (+44).
- The Black Saracens: "the black saracens who are also called
  ethiopians" (#81, 1:28:21,
  https://www.youtube.com/watch?v=O4FOdzIHWm4; repeated #84,
  2:18:14 and #101, 3:24:32); "black cathayans" (#81, 1:23:31).
  "A Man Called China": "where's china china is a person" (#84,
  0:00, https://www.youtube.com/watch?v=w-nXRY5_DU4); "the kum is
  the qum" (#84, 1:29:20). Arab "Proper" vs Arab "Pretenders" is
  #93's title; "ishmaelite arabs were originally of non-arab
  stock" (#99, 36:35,
  https://www.youtube.com/watch?v=PtUjGwP53sI); "garkin gurkhan"
  (#93, 51:47); "the khan who is joktan is katana" (#94, 14:53,
  https://www.youtube.com/watch?v=XR0f7aFLXBY). Joktan is Yucatan
  is Khatan, Khatai is Cathay (#93 title).
- Algiers is in America: "algiers is located near the mouth of the
  mississippi river oh you mean like the nile river" (#100, 14:13,
  https://www.youtube.com/watch?v=zGLePZDc7Vk); "i'm just talking
  algae things to do hop on a ferry and head to old algiers" (#100,
  27:25); "mud flood flow you know what i'm saying my father's
  daughter i'm actually from algiers louisiana" (#102, 21:22,
  https://www.youtube.com/watch?v=qB07kWMGWOM). The channel says
  he is from Algiers, Louisiana. "12 000 year old lost city off new
  orleans coast" (#101, 2:53:10). Kiva is Khyber: "the people of
  kiva eber" (#100, 3:12:13).
- Tupac Amaru: "1533 francisco pizarro" (#105, 1:15:08,
  https://www.youtube.com/watch?v=g4hZzroqXRg); "did pizarro find
  empty incan city instead of conquered" (#105, 1:16:04); "these
  are kapox like tupac attackra over here tupac attack this is
  where pockets flow from" (#105, 1:07:44); "tupac amaru a
  legitimate son" (#105, 1:41:46). The Pizarro account was not
  checked (U-42).
- David Reubeni: #107's title is "David Reubeni and Hebrew
  Ha'Mashiach Antiquity in Habur, Heber, Khaibar, Quivira"; spoken
  as "Rubini" — "david a rubini" (#105, 5:18); "David Rubini" is a
  chapter title in #99 (ch. 7/11) and #107 (ch. 41/46/47). "the
  kyber its region is wealthy the kivara" (#107, 2:40:49); "the
  kivara kingdom or they say cavaria" (#107, 2:41:15). The Reubeni
  mission account was not checked (U-43). "Nebuchadnezzar just
  means nebo" (#107, 1:29:50); "daniel was put into captivity
  through uh nebuchadnezzar or genghis khan" (#107, 1:57:56).
  "Where they just found the copper color and the copper is the
  cable and the kyber is the evil" (#107, 2:57:28–2:57:35) closes
  the arc — and the series so far.

### 31. NEW — The queens continue: Davida, Rusadan, Tamar the Great — and David's return (#82–#83, #94, #99, #103–#104)
"Davida" goes 1→22 (21 new); "Tamar" 223→264 (+41, #103: 29);
"Lady Hana" 27→42 (+15, restated on 'hana'); "Bath-Sheba" 72→84;
"Uriah" 69→85 (#103: 13).
- Davida is the female title of David: "whether it's david or
  davida it's still the title" (#82, 1:44:57,
  https://www.youtube.com/watch?v=A5JUrQ8UiBc); "so lady hannah is
  lady rusadan oh gee rusadan and these are davidas" (#83, 4:17:48,
  https://www.youtube.com/watch?v=WTz5KOjMJGU); "the queen was
  known as davida" (#88, 16:36,
  https://www.youtube.com/watch?v=JJlkq1aX4bk); "davidic amazon
  queen" (#88, 10:11); "queen of tahamah" (#82, 27:49). "Davida"
  is the third title in the series' title logic (after "David" and
  "Sheba", I-6/I-12) — and the first female one.
- #103's title states the queens arc in one line: "A Queen Called
  KING, Tamar The Great, Lady Hana (Chana=Khan), RUSADAN of
  Georgia". Spoken: "from kazaar to lazar to eleazar" (#103, 24:30,
  https://www.youtube.com/watch?v=BA82VLKbliU); "hannah right rajah
  raja jataram first presta talking to voynich manuscript" (#103,
  2:28:38). David Soslan is rendered "David Salsland" (ch. 66/68/
  72/76/81/92); Tamar's arc runs through "Sainthood of Tamar"
  (ch. 73), "Tamar and Yury divorce" (ch. 85) and "Yury rebellion
  and deportation" (ch. 93). "Genghis khan did with president
  john's daughters right intermarried them" (#94, 36:20,
  https://www.youtube.com/watch?v=XR0f7aFLXBY).
- David's return: "will david come back reincarnated or did david
  ever leave you know someone" (#104, 5:02,
  https://www.youtube.com/watch?v=PdGnDqX2WSQ); "is khan dai we
  gonna return is khan daiwei gonna rise again" (#104, 4:17);
  "johnny the baptist is a symbol of president john and the
  fountain of youth where his entire tribe has taken six baths and
  turned back to the age of 32" (#104, 1:37:42); "davida hey shout
  out to all my david shout out to all my davies or darwin" (#104,
  6:06); "the title of david was stolen on so many occasions" (#106,
  2:29, https://www.youtube.com/watch?v=KTiIklUJKNE); "a true david
  a true davida" (#106, 9:14). #104's chapters include "Frequency
  over reincarnation" (ch. 8), "Moses and suspended animation"
  (ch. 10), "Iconoclasm and historical erasure" (ch. 19) and
  "Psalms 110 debunked" (ch. 28). The reincarnation question is
  asked, not answered — the series' central question ("is he
  David?") has become "will David come back?".
- The 100th installment (#102) restates the whole series in one
  video: "dragons dragons on the wall we did it again" (0:07);
  "contributing with investigation with recon welcome to the 100th
  / installment of the presta john investigation" (0:28–0:36);
  "they made chris prester from a hebrew king david to a
  christian" (46:21); "emperor of ethiopia of the land of
  presterjam" (44:36); "all hope of a noble image of the negro to
  counter the one that was coming with growing force out of west"
  (2:32:46); "shambhala is sheba the daughter of sheba is the
  daughter of" (5:34:58); "for the fountain of youth 562 years old
  and going strong they said" (5:40:24); "qumran was not christian"
  (5:10:00); "and she gives birth to more lady dragons rusadan of
  georgia" (4:48:05); "rusadan bragatini the mor braggington"
  (4:49:15). "David" has 232 hits in #104, 158 in #99, 129 in #96
  (the new 27's top three); "Fountain of Youth" adds 33 (203→236).
"""
rep("## Claims ledger", SECTIONS_25_31 + "\n## Claims ledger")

open('/tmp/build_v4_part2b.txt', 'w').write(text)
print("part 2b done; length:", len(text))

# fix the one wrong per-file number in §31 (#96 David is 107, not 129)
rep("129 in #96\n  (the new 27's top three)", "107 in #96\n  (the new 27's top three)")

# ---------------------------------------------------------------- claims ledger
rep("""Counts: Verified 18, Channel claims 89, Inferences 13, Unverified
32 — 152 items total. Every item is numbered so the counts are
auditable. "Carried" items come from v2.0 unchanged unless a v3.0
note says otherwise; no new live web checks were run for v3.0.""",
    """Counts: Verified 21, Channel claims 120, Inferences 20, Unverified
48 — 209 items total. Every item is numbered so the counts are
auditable. "Carried" items come from v3.0 unchanged unless a v4.0
note says otherwise; V-19–V-21 are new script-verified scale items,
C-90–C-120, I-14–I-20 and U-33–U-48 are new in v4.0. One external
identification was made for v4.0 (Andrew Tomas — see Books).""")

# V-16/V-17/V-18 updates
rep("""- **V-16. [NEW, script-verified] The 75-transcript scale.** 75 full
  transcripts on file (#1, #4, #6–#15, #17–#28, #30–#80): 72,528
  segments, 1,234,791 segment-words (1,162,263 caption text-words),
  1,805 chapter headings, 166.2 hours — verified by counting the
  files on disk. The 51-file range reproduces v2.0's published
  totals exactly (40,337 / 702,456 / 975 / 92.7h).""",
    """- **V-16. [NEW, script-verified] The 75-transcript scale.** 75 full
  transcripts on file (#1, #4, #6–#15, #17–#28, #30–#80): 72,528
  segments, 1,234,791 segment-words (1,162,263 caption text-words),
  1,805 chapter headings, 166.2 hours — verified by counting the
  files on disk. The 51-file range reproduces v2.0's published
  totals exactly (40,337 / 702,456 / 975 / 92.7h). [v4.0 update: see
  V-19 for the 102-transcript scale.]""")
rep("""  471.1 hours total, verified by summing playlist_index.csv
  (1,696,033 seconds). The compounded 166.2 hours are 35.3% of the
  playlist; the 75 videos are 44.4% of the playlist.""",
    """  471.1 hours total, verified by summing playlist_index.csv
  (1,696,033 seconds). The compounded 166.2 hours are 35.3% of the
  playlist; the 75 videos are 44.4% of the playlist. [v4.0 update:
  the compounded 254.5 hours are 54.0% of the playlist; the 102
  videos are 60.4%.]""")
rep("""- **V-18. [NEW, script-verified] Caption coverage.** 80 videos
  checked: 75 with captions, 5 without (#2, #3, #5, #16, #29, all
  panel-verified). Captions are the rule in the videos checked so
  far (75 of 80).""",
    """- **V-18. [NEW, script-verified] Caption coverage.** 80 videos
  checked: 75 with captions, 5 without (#2, #3, #5, #16, #29, all
  panel-verified). Captions are the rule in the videos checked so
  far (75 of 80). [v4.0 update: 107 videos checked, 102 with
  captions, the same 5 without.]
- **V-19. [NEW, script-verified] The 102-transcript scale.** 102 full
  transcripts on file (#1, #4, #6–#15, #17–#28, #30–#107):
  110,283 segments, 1,862,082 segment-words (1,751,799 caption
  text-words), 2,790 chapter headings, 254.5 hours — verified by
  counting the files on disk (analysis/count_terms_v4.py,
  analysis/term_counts_v4.json). The 75-file range reproduces
  v3.0's published totals exactly (72,528 / 1,234,791 / 1,805 /
  166.2h); the 51-file range reproduces v2.0's exactly (40,337 /
  702,456 / 975 / 92.7h).
- **V-20. [NEW, script-verified] Caption coverage at 102.** 107
  videos checked: 102 with captions, 5 without (#2, #3, #5, #16,
  #29, all panel-verified). Captions are the rule (102 of 107). 67
  stubs remain (62 unchecked + 5 no-caption).
- **V-21. [NEW, script-verified] The 100-transcript milestone video
  is #105.** Transcript #100 is video #105 ("Golden 'Apple' of
  Eden, Tupac Amaru", published 2023-01-31, 1,321 segments). #102
  is the longest video in the playlist (5:56:26, 2,565 segments);
  #106 is the shortest of the new 27 (1:41:20, 708 segments). #91
  has the most chapters of the new 27 (97).""")

# U-15 update
rep("""- **U-15.** The Fountain of Youth ages, 30 vs 32. v2.0 left this
  open; v3.0 updates the count: "age of 32" now 25 hits in 18
  files, "age of thirty/30" 5 hits in 5 files, and the 30 reading
  stands alone in #50. Neither age has been checked against any
  source — the count now favors 32, but the count is not a source.""",
    """- **U-15.** The Fountain of Youth ages, 30 vs 32. v2.0 left this
  open; v3.0 updates the count: "age of 32" now 25 hits in 18
  files, "age of thirty/30" 5 hits in 5 files, and the 30 reading
  stands alone in #50. v4.0 updates it again: "age of 32" now 36
  hits in 23 files, "age of thirty/30" still 5 hits in 5 files
  ("age of thirty" 2, "age of 30" 3). Neither age has been checked
  against any source — the count now favors 32, but the count is
  not a source.""")

# C-90..C-120 appended after C-89
NEW_CLAIMS = """- **C-90. [NEW] Two William Harrisons: William Henry Harrison,
  principal chief of the Choctaw Nation, vs President William Henry
  Harrison.** #87: "louise is the mother of william / henry
  harrison principal chief of the choctaw nation" (1:44:08–1:44:18);
  #89: "was this william henry harrison principal chief of the
  choctaw right" (1:00:10). https://www.youtube.com/watch?v=1UxAr75n4_8
- **C-91. [NEW] Tecumseh's mother was born in Alabama and was Creek
  by birth; Tecumseh is the Prophet's brother.** #86: "tecumseh's
  mother was born in the state of alabama and was a creek ending by
  birth" (1:00:05). https://www.youtube.com/watch?v=DeQ1pJbJ8FE
- **C-92. [NEW] The treaties caused the Ice Age; "global warming" is
  the end of the Ice Age.** #91: "these treaties cause an ice age
  these treaties cause an ice age" (0:02).
  https://www.youtube.com/watch?v=wjEmdsCdJbU
- **C-93. [NEW] Antarctica was not always frozen; Terra del Fuego
  never had an ice wall before the Little Ice Age; a great
  catastrophe in 1530 AD changed the southern hemisphere.** #92:
  "there wasn't no cap on antarctica's chest" (0:02); #98: "a great
  catastrophe occurred in the southern hemisphere 1530 a.d which
  changed the hemisphere" (3:14:13).
  https://www.youtube.com/watch?v=r87F3nDMbeU
- **C-94. [NEW] Moroni is Moor-Man; the angel Moroni (the dragon)
  presented the golden plates to Joseph Smith; Captain Moroni/
  Maroney was a 1st-century-BC Nephite commander.** #96: "moroni
  according to the book of mormon was the last nephite prophet"
  (15:23); "moroni shares a name with captain maroney a much
  earlier book of mormon figure" (19:48); #102: "captain maroney is
  this important nephite military commander who lived during the 1st
  century bc" (4:11:06); "later known as the angel moroni or the
  dragon who presented the golden plates to joseph smith" (4:15:20).
  https://www.youtube.com/watch?v=2UK_RV2tVA8
- **C-95. [NEW] The Nephites are one of four groups to have settled
  in the ancient Americas; the Book of Mormon overlaps with
  Antarctica.** #102: "the nephites are one of four groups to have
  settled in the ancient americas" (4:11:45); #97: "we're seeing
  these characters you know overlapping now man we overlapping the
  book of mormon with antarctica" (1:05:57).
  https://www.youtube.com/watch?v=qB07kWMGWOM
- **C-96. [NEW, title level] Quetzalcoatl is Joshua; the Rainbow
  Dragon; Kitsa Kawada is the Toltec JC.** #96's title: "David's
  Covenant, Rainbow Dragon, Quetzalcoatl is Joshua, Moroni of
  Moor-Man". "Quetzalcoatl" goes 2→28 in the new 27 (#96: 17).
  https://www.youtube.com/watch?v=2UK_RV2tVA8
- **C-97. [NEW] Algiers is in America, near the mouth of the
  Mississippi; the channel is from Algiers, Louisiana.** #100:
  "algiers is located near the mouth of the mississippi river oh you
  mean like the nile river" (14:13); #102: "mud flood flow you know
  what i'm saying my father's daughter i'm actually from algiers
  louisiana" (21:22). https://www.youtube.com/watch?v=zGLePZDc7Vk
- **C-98. [NEW] Tunisia = Tenisa = Tennessee; Kiva = Khyber = Eber;
  the Karankawa are the people of Kiva.** #100's title:
  "Tunisia=Tenisa=Tennesse, KARANKA-HAWAH"; "the people of kiva
  eber" (3:12:13). https://www.youtube.com/watch?v=zGLePZDc7Vk
- **C-99. [NEW] Tupac Amaru was held by a chain of gold round his
  neck; Tupac Amaru a legitimate son, made priest by Titakusa;
  Pizarro found an empty Incan city.** #105's title; "tupac amaru a
  legitimate son" (1:41:46); "did pizarro find empty incan city
  instead of conquered" (1:16:04).
  https://www.youtube.com/watch?v=g4hZzroqXRg
- **C-100. [NEW] David Reubeni (Rubini) is the returning David /
  Ha'Mashiach; the Reubeni mission runs through Habur, Heber,
  Khaibar, Quivira.** #107's title; "david a rubini" (#105, 5:18).
  https://www.youtube.com/watch?v=mS1CuFtp_Ik
- **C-101. [NEW] King David is returning himself — reincarnated or
  descendant; "will David come back reincarnated or did David ever
  leave".** #104: "will david come back reincarnated or did david
  ever leave you know someone" (5:02); "is khan dai we gonna return
  is khan daiwei gonna rise again" (4:17).
  https://www.youtube.com/watch?v=PdGnDqX2WSQ
- **C-102. [NEW] The Mad Arab wrote the Necronomicon (Simon
  Necronomicon); the Moorish Book of Dragon Spells.** #97's title:
  '"The Mad Arab" & Moorish Book of Dragon Spells, Simon
  NECRONICON, Arctic Treaty'; ch. 25 "Necronomicon and rituals",
  ch. 54 "Necronomicon rituals".
  https://www.youtube.com/watch?v=3Nk4Q_kynH4
- **C-103. [NEW] Salazar Slytherin existed as a real historical
  figure; his name sounded somewhat Arabic.** #96: "recently i was
  researching the origin of salazar slytherin's background and name
  and where he might have come from and he existed as a real
  historical figure while re-reading the harry potter books i
  realized that salazar slytherin's name sounded somewhat arabic"
  (4:17:44–4:17:59); #97: "can't make this stuff up harry potter
  books man salazar slytherin" (1:33:40).
  https://www.youtube.com/watch?v=2UK_RV2tVA8
- **C-104. [NEW] Obi-Wan Kenobi = Obi-Wang Khan-Obi; "obi" means a
  ruler.** #86: "obi-wan kanobi ob" (0:00); "meaning a ruler heyo be
  a central building in an ebo" (0:08).
  https://www.youtube.com/watch?v=DeQ1pJbJ8FE
- **C-105. [NEW] Joktan is Yucatan is Khatan is Cathay; the Khan who
  is Joktan is Katana; Arab "proper" vs Arab "pretenders";
  Ishmaelite Arabs were originally of non-Arab stock.** #93's
  title; #94: "the khan who is joktan is katana" (14:53); #99:
  "ishmaelite arabs were originally of non-arab stock" (36:35).
  https://www.youtube.com/watch?v=75I7QntTzK8
- **C-106. [NEW] Sodom and Gomorrah (Amora) was destroyed by two
  dragons / by dragon fire; Gamora is Amor.** #93: "sodom and
  gomorrah was destroyed by two dragons" (1:56:47); "the real name
  is amor it's not gamora it's amor like the amorites" (1:56:55);
  #95: "bombing of sodom and gomorrah amora by dragon fire"
  (1:28:29). https://www.youtube.com/watch?v=75I7QntTzK8
- **C-107. [NEW] The Anunnaki are the Nephilim.** #99: "created by
  the anunnaki aka nephilim being that this is the new or northwest
  of maxim" (2:38:26).
  https://www.youtube.com/watch?v=PtUjGwP53sI
- **C-108. [NEW] The Emerald Tablets of Thoth put a "slave vibration"
  (440 hertz harmonics) on the Nagas.** #91: "these harmonics is 440
  hertz the slave vibration that thoth put on them in the emerald
  tablets making him making them cower at his feet" (1:05:13–
  1:05:20). https://www.youtube.com/watch?v=wjEmdsCdJbU
- **C-109. [NEW] The holy mountain of harmonics is in America (in
  Morocco/Mecca near Indianapolis); harmonics are summoning spells;
  the harmonics cube.** #87: "holy mountain of harmonix" (0:09);
  #85: "mecca over here near indianapolis" (1:57:40); #88:
  "harmonics cube this is the holy mountain of harmonics q of
  ishmael they keep throwing abraham" (46:06).
  https://www.youtube.com/watch?v=1UxAr75n4_8
- **C-110. [NEW] The Christian Antichrist is King David.** #96:
  "appears you know in this investigation things are appearing that
  the same as the christian anti-christ is king david" (3:21) — in
  direct tension with the series' David-as-hero (see §28).
  https://www.youtube.com/watch?v=2UK_RV2tVA8
- **C-111. [NEW] "China is a person" — a man called China; the Kum
  is the Qum.** #84: "where's china china is a person" (0:00); "the
  kum is the qum" (1:29:20).
  https://www.youtube.com/watch?v=w-nXRY5_DU4
- **C-112. [NEW] Moses was king of Cush for 40 years (Book of
  Jasher), thrown in a dungeon for 10 years by Jethro, then pulled
  his scepter out of the ground like King Arthur.** #82: "moshe
  would also be a prester job priest king right he's the king of
  kush for 40 years in the book of jashar king of kush" (1:42:10);
  "gets thrown into the dungeon for 10 years by jethro or red whale
  then comes out with his scepter pulls the scepter out the ground
  like king arthur and saves israel" (1:42:18–1:42:26).
  https://www.youtube.com/watch?v=A5JUrQ8UiBc
- **C-113. [NEW] Genghis Khan became Khan by going to war with the
  Khan/Prester John in 1202; Genghis Khan is depicted as a black
  man (Smirnoff, 1883).** #92: "genghis khan became khan by going
  to war with the khan press the job in 1202" (46:15); #82: "vs
  smirnoff in 1883 noted that genghis khan is depicted as a black
  man right" (37:25). https://www.youtube.com/watch?v=r87F3nDMbeU
- **C-114. [NEW] The Black Saracens are also called Ethiopians; the
  Black Cathayans.** #81: "the black saracens who are also called
  ethiopians" (1:28:21; repeated #84, 2:18:14 and #101, 3:24:32);
  "black cathayans" (#81, 1:23:31).
  https://www.youtube.com/watch?v=O4FOdzIHWm4
- **C-115. [NEW] Lady Hana (Chana=Khan) is Lady Rusadan; Davida is
  the female title of David.** #103's title; #83: "so lady hannah
  is lady rusadan oh gee rusadan and these are davidas" (4:17:48);
  #82: "whether it's david or davida it's still the title"
  (1:44:57). https://www.youtube.com/watch?v=WTz5KOjMJGU
- **C-116. [NEW] David Salsland (David Soslan) — the Georgian
  connection restated with the "Salsland" rendering; Tamar the
  Great, a queen called King.** #103's title; "David Salsland" is a
  chapter title in #103 (ch. 66/68/72/76/81/92).
  https://www.youtube.com/watch?v=BA82VLKbliU
- **C-117. [NEW] The original episode 27 was "snatched off the tube"
  by YouTube and replaced with a supplement 27.** #103: "of the
  27th episode talk about it like yeah i know man apparently there
  was a missing 27 and" (4:02); "didn't skip 27. you know that's
  crazy i didn't go for 26 but we did give a supplement 27 but it
  wasn't the og27" (4:42–4:50).
  https://www.youtube.com/watch?v=BA82VLKbliU
- **C-118. [NEW] Prester John is 562 years old and going strong; the
  Fountain of Youth turns a man back to 32 after six baths.** #102:
  "for the fountain of youth 562 years old and going strong they
  said" (5:40:24); #104: "johnny the baptist is a symbol of
  president john and the fountain of youth where his entire tribe
  has taken six baths and turned back to the age of 32" (1:37:42).
  https://www.youtube.com/watch?v=qB07kWMGWOM
- **C-119. [NEW] The 1530 map in the British Museum shows the Strait
  of Anya and America in the east, and Prester John in America.**
  #98: "in the 1530 map in the british museum shows the strait of
  anya and in the east shows america" (1:23); "1530 a.d british
  museum preston john in america india" (3:14:43).
  https://www.youtube.com/watch?v=bTn692Rq8J4
- **C-120. [NEW] The "noble image of the Negro" — all hope of a noble
  image to counter the one coming with growing force out of the
  West.** #102: "all hope of a noble image of the negro to counter
  the one that was coming with growing force out of west" (2:32:46)
  — a restatement of #76's title claim in the 100th installment.
  https://www.youtube.com/watch?v=qB07kWMGWOM
"""
rep("""- **C-89. [NEW] Rubani, Gadi & Mani are Reuben, Gad & Manasseh;
  David King Reuben is Roger/Raja Chola II.** #57: "we're gonna talk
  a little about the rhubari the gaudy the money the reuben gad
  manasa connection" (6:36); "and this David King Reuben is the
  exact same person is Roger here raja chola ii" (2:53:25).
  https://www.youtube.com/watch?v=Ld6Yck9wLaw""",
    """- **C-89. [NEW] Rubani, Gadi & Mani are Reuben, Gad & Manasseh;
  David King Reuben is Roger/Raja Chola II.** #57: "we're gonna talk
  a little about the rhubari the gaudy the money the reuben gad
  manasa connection" (6:36); "and this David King Reuben is the
  exact same person is Roger here raja chola ii" (2:53:25).
  https://www.youtube.com/watch?v=Ld6Yck9wLaw
""" + NEW_CLAIMS.rstrip('\n'))

# I-14..I-20 appended after I-13
NEW_INF = """- **I-14. [NEW] The series' center of gravity has moved again —
  from genealogy/queens to American history and climate.** The 2022
  arc's dominant terms are American: "Harrison" +104, "Ishmael"
  +190, "Ice age" +185, "Antarctica" +274, "Moroni" +91, "America"
  +1,151. The hunt terms ("Prester John" itself, "Fountain of
  Youth", "Sambatyon") are still present but are now the background;
  the foreground is who took the land and what froze it.
- **I-15. [NEW] The channel now reads 19th-century American histories
  aloud the same way it read the Letter: as coded Davidic history.**
  The shelf now includes James Fenimore Cooper, Peter Partner, the
  Book of Mormon, an Indiana University Press article — the method
  (read aloud, then equate) is unchanged; the shelf is American.
  The reading is verifiable (the source is named); the equation is
  not (it is the channel's move) — the same separation as I-11.
- **I-16. [NEW] "Title" logic now covers places as well as people.**
  Algiers, Mecca, Morocco, Cathay, Kiva are places that can be "over
  here" (in America). The geography is as unfalsifiable as the
  identity chain (I-6, I-12): any place can be re-placed by changing
  which title it holds.
- **I-17. [NEW] The Mormon arc is the channel's first sustained
  engagement with a living religious community's scripture (the Book
  of Mormon), treated the same way as the Letter — read aloud, then
  equated with the Davidic line.** The overlap claim ("overlapping
  the book of mormon with antarctica", #97, 1:05:57) shows the
  method applied to a text the channel's audience may hold sacred.
  The compound records the reading; it does not adopt it.
- **I-18. [NEW] The pop-culture register (Harry Potter, Star Wars,
  Dragon Ball Z, Phineas and Ferb, Marvel) is now a standing method,
  not a one-off (#62).** Fictional names are treated as historical
  renderings ("phoenix and ferb" for Phineas and Ferb, #87, 4:54;
  "obi-wan kanobi" for Obi-Wang Khan, #86, 0:00). The channel's
  source shelf now includes novels and cartoons alongside the Bible,
  Josephus and the Letter — and the method does not distinguish
  them.
- **I-19. [NEW] The channel tracks its own errors and losses on
  camera.** The two-Harrisons disambiguation (#87/#89) and the
  missing-episode-27 account (#103, C-117) show the channel
  correcting and accounting for its own record. The self-correction
  habit (I-3) now extends to the series' own publication history —
  which makes the channel's account of its own losses a claim to
  check, not a fact to take (U-41).
- **I-20. [NEW] The 6-month publication gap (#104 Jul 2022 → #105
  Jan 2023) and the two YouTube strikes (#87, 2:29:59, "we got two
  strikes") are the first external pressures on the series recorded
  on camera.** The series' pace after #104 is not the channel's
  choice alone. #102 is the 100th installment and the longest video
  in the playlist — the series marks its own milestones on camera
  now ("welcome to the 100th", 0:28)."""
rep("""  checked by looking at the community rather than at history.""",
    """  checked by looking at the community rather than at history.
""" + NEW_INF)

# U-33..U-48 appended after U-32
NEW_UNV = """- **U-33. [NEW] The Harrison/Garland genealogy** (Louisa Harrison
  Garland, Israel Garland, Major James Garland) as told in #86–#88.
- **U-34. [NEW] The "Treaty of Fort Wayne's 30,000,000 acres"
  figure** (#88 title; the spoken figure in #100 is "700 530 acres
  in one treaty", 22:10 — the two figures were not reconciled).
- **U-35. [NEW] The Book of Mormon / Moroni / golden plates account**
  as told in #96–#97, #102, #104.
- **U-36. [NEW] The "David Rumsey map" readings** (#96, 0:35; #97,
  0:20) — the map itself not checked.
- **U-37. [NEW] The "James Lee document"** (#98, ch. 32) —
  unidentified.
- **U-38. [NEW] The Book of Jasher Moses-as-king-of-Cush account**
  (#82, 1:42:10) — the passage not checked against a Jasher text.
- **U-39. [NEW] The Simon Necronomicon / "Mad Arab" material** (#97)
  — the book's authorship not checked.
- **U-40. [NEW] Peter Partner, *The Knights Templar and Their Myth*
  (1987) as cited in #91** (52:17) — the citation (author/title/
  year) is the channel's; the reading was not checked against the
  book.
- **U-41. [NEW] The "missing episode 27" account** (#103) — whether
  the original episode 27 was removed by YouTube, and whether the
  transcript file for playlist position 27 (titled "Prester John
  #26") is the original or the supplement, was not established.
- **U-42. [NEW] The Tupac Amaru / Pizarro / empty-Incan-city
  account** (#105).
- **U-43. [NEW] The David Reubeni mission account** (#99, #105,
  #107).
- **U-44. [NEW] The "Noble Drew Ali map"** (#107, ch. 58).
- **U-45. [NEW] The "Emerald Tablets of Thoth" slave-vibration claim**
  (#91, 1:05:13–1:05:20) — the Tablets text not checked.
- **U-46. [NEW] The 1530 southern-hemisphere catastrophe that froze
  Antarctica** (#98, 3:14:13) — and the 1530 British Museum map
  (#98, 1:23) — neither checked.
- **U-47. [NEW] The "two dragons destroyed Sodom and Gomorrah"
  claim** (#93, 1:56:47).
- **U-48. [NEW] The "Anunnaki aka Nephilim" equation** (#99,
  2:38:26)."""
rep("""- **U-32. [NEW] The "Rapture" mentions (#58, #73).** Two hits, both
  passing, no source named on camera. The channel's eschatology is
  not developed in the extracted segments; nothing further can be
  said.""",
    """- **U-32. [NEW] The "Rapture" mentions (#58, #73).** Two hits, both
  passing, no source named on camera. The channel's eschatology is
  not developed in the extracted segments; nothing further can be
  said.
""" + NEW_UNV)

# ---------------------------------------------------------------- Corrections to v3.0
CORR_V3 = """## Corrections to v3.0

Numbered, each with the evidence. "v3.0 said" is quoted or
paraphrased from analysis/COMPOUND.md; the correction is verified
from the 102 files on disk. The 75-file subset reproduces v3.0's
headline counts exactly (72,528 / 1,234,791 / 1,805 / 166.2h), so
no v3.0 headline count is corrected — only the term rows and prose
items below.

1. **Aleppo Codex v3.0 column.** v3.0's table printed v2.0 = 10 (the
   phrase "Aleppo Codex" in #49) while Hits counted the word
   "aleppo" (19). The two columns used different patterns. v4.0
   uses the word pattern throughout: v3.0 column = 19, Hits (102) =
   20 (9 files, 1 new hit in #83).
2. **Hawah 116→111.** v3.0 printed 116 hits. The clean pattern
   (`\\bhawa\\b|\\bhawah\\b`) reproduces Files (25), v2.0 (7) and
   #66 (21) exactly but gives 111 hits, 5 short of 116 (#75: 10 vs
   printed 11). The 5-hit gap is unexplained; v4.0 uses 111 and
   flags the gap. (Note: `hawaii` alone gives 657 hits — it is NOT
   the pattern; the pattern is the word "hawa"/"hawah".)
3. **Lady Hana 110→27 (v3.0 column) / 42 (102-file).** v3.0 printed
   110 hits / 19 files / v2.0 20 with #60=24, #67=15, #77=11,
   #72=10. No clean pattern reproduces those numbers: 15 candidate
   patterns were tested (including `hana`, `hannah`,
   `\\bhana\\b|\\bhannah\\b`, `hana|hannah`, `hana(?![hn])`,
   `kana`, `\\bana\\b`) and none reproduces 110/19/20 with those
   per-file peaks. Restated on the word 'hana' (`\\bhana\\b`): 27
   hits in 13 files (75-file), 42 in 20 files (102-file). The
   channel treats Hana/Hannah/Hanan/Khanna/Ana as interchangeable
   ("they use them interchangeably so this hanan is also ana", #60,
   32:19), which is likely how the v3.0 count was inflated — but
   the v3.0 pattern is not recoverable, so the row is restated, not
   reproduced.
4. **Meshach 12→7.** v3.0 printed 12 hits / 5 files. The clean
   pattern `meshach` gives 7 hits in 3 files (v2.0 column 1
   reproduces). #65 has 5 'meshach' segments + 1 'meshech' segment
   (2:27:23); the pattern `meshach|meshech` gives 45 total because
   'meshech' (son of Japheth) has 20 hits in #58. Restated on
   `meshach`.
5. **Antarctica item 6 is internally inconsistent.** v3.0's
   Corrections item 6 says "add 135 hits (60→195 total, 19 files)"
   but the term table says 196 total / 20 files and §14 says +130.
   Correct: +130, 66→196, 20 files. The table's figures are right;
   item 6's "60→195, 19 files" is wrong.
6. **Review-note row counts wrong.** v3.0's review note says "all 178
   rows checked" and "110 script-counted rows" — the file actually
   holds 183 term-table rows (110+63=173 in the review's
   arithmetic; the 10 comma-formatted big-number rows — David,
   King, John (rough), Priest, Khan, America, Israel/Israelite,
   India, China/Chinese, Dragon — were missed in that count).
   Corrected here: 183 rows, 120 script-counted, 63 direct-grep.
7. **Koba returns — the v2.0/v3.0 "never returns" hold is BROKEN.**
   v3.0's Corrections item 22 said "Koba and Vibranium still never
   return — the hold stands. The new 24 add 0 hits for each." True
   for #57–#80; overturned in the new 27: "Koba" has 4 hits in #99
   ("koba is habba or heber habor or hive", 42:21; "it was possible
   that they fled to where jiddah island and koba c-h-o-b-a-h",
   40:01; "ah which is koba c-h-o-b-a-h so again they put the c's
   on it sometimes", 41:09). Vibranium still never returns (0 new
   hits; 28 total, all #33). Koba is now a place-name (Jiddah
   island / modern-day Bahrain), not only the #32 dragon's
   companion.
8. **Phineas returns again — and "phoenix" is the new rendering.**
   v3.0's Corrections item 1 recorded Phineas's return (5 hits in
   the new 24). The new 27 add 22 more (65→87), led by #87 (8) —
   where the caption renders it "phoenix": "phoenix and ferb is
   taking place in danville" (#87, 4:54) alongside "the phineas and
   ferb mystery" (#87, 5:11).
9. **The Sambatyon is nearly silent in the new 27.** v3.0's
   Corrections item 2 said the Sambatyon returns as the series'
   stated goal. The new 27 add only 4 variant hits (36→40); the
   river is not carried forward as a topic. The goal (C-75) is
   stated, not pursued, in #81–#107.
10. **"Tusayan", "Nehushta", "G'birah" — the v3.0 note is now
    testable, and partly wrong.** v3.0's Absent note said these are
    0 in the 75 "because they are #82–#83 titles, not yet
    transcribed". Now transcribed: "Tusayan" as spelled is still 0
    (spoken "Tusaya", 5 hits); "Nehushta" as spelled is still 0
    (spoken "Nahushta/Nahushtan", 16 hits — and 2 of those are in
    the v3.0 set, #66 and #68, so the rendering predates #82);
    "G'birah" as spelled is still 0 (spoken "gabera/gabriela", 4
    hits in #83).
11. **Survey misattributions corrected.** The v4.0 survey draft placed
    "i'm actually from algiers louisiana" in #100 at 21:22; the line
    is in #102 at 21:22 ("mud flood flow you know what i'm saying
    my father's daughter i'm actually from algiers louisiana"). The
    #100 21:22/21:56 "algiers ferry" quotes in the survey draft
    were likewise misattributed; the ferry line is #100 27:25 ("hop
    on a ferry and head to old algiers"). Both corrected in this
    version; the survey file is the source of the error, not the
    transcripts. The verbatim check caught all seven first-pass
    failures of this kind; the final count is 119 checked, 0 fail.
12. **Scale and coverage figures.** v3.0 covered 75 transcripts
    (44.4% of videos, 35.3% of hours). v4.0 covers 102 (60.4%,
    54.0%). The 75-file subset reproduces v3.0's headline counts
    exactly, so no v3.0 headline count is corrected.

"""
rep("## Corrections to v2.0", CORR_V3 + "## Corrections to v2.0")

# ---------------------------------------------------------------- Books
rep("""**Direct (read aloud or named on camera in the transcripts):**
Baum & Winkler, *The Church of the East: A Concise History*
(#73, 1:20:56 — author names garbled in the captions, the
identification is inference); Columbus, *Libro de las Profecías*
(the Book of Prophecies, #79, 2:08:49) and a study the channel
calls "Exegesis of Empire... El Libro de las Profecías" (#79,
2:06:46 — author not named in the segment); Hapgood, *Maps of the
Ancient Sea Kings* (#57, 12:08 — the Piri Reis map of 1513 is
discussed at 8:01); Targum Sheni (#64 — the Sheba=Lilith
attribution, U-17); the 1911 Encyclopaedia Britannica, Prester John
entry (#80 — read in prison per the channel, U-23); Dante,
*Inferno* (#71, 2:52:22 — correlated with the Mongol flow); the
Book of Jubilees (#75, 27:04 — Moses's emerald staff); the Letter
of Prester John, stones passage (#70, 8:26 and 15:06 — the five
magical stones and the river of stones); Josephus (continued
through the new 24); the Quran, Sheba passages (#65 — read aloud
in the Sheba arc); "Entangled Stories" (#58 — the Red Jews source,
unidentified, U-19); Daniel Stein [Kokin] (#77, 3:27:01 — the
Sambatyon/Red Jews source, unidentified, U-18).""",
    """**Direct (read aloud or named on camera in the transcripts):**
Baum & Winkler, *The Church of the East: A Concise History*
(#73, 1:20:56 — author names garbled in the captions, the
identification is inference); Columbus, *Libro de las Profecías*
(the Book of Prophecies, #79, 2:08:49) and a study the channel
calls "Exegesis of Empire... El Libro de las Profecías" (#79,
2:06:46 — author not named in the segment); Hapgood, *Maps of the
Ancient Sea Kings* (#57, 12:08 — the Piri Reis map of 1513 is
discussed at 8:01); Targum Sheni (#64 — the Sheba=Lilith
attribution, U-17); the 1911 Encyclopaedia Britannica, Prester John
entry (#80 — read in prison per the channel, U-23); Dante,
*Inferno* (#71, 2:52:22 — correlated with the Mongol flow); the
Book of Jubilees (#75, 27:04 — Moses's emerald staff); the Letter
of Prester John, stones passage (#70, 8:26 and 15:06 — the five
magical stones and the river of stones); Josephus (continued
through the new 24); the Quran, Sheba passages (#65 — read aloud
in the Sheba arc); "Entangled Stories" (#58 — the Red Jews source,
unidentified, U-19); Daniel Stein [Kokin] (#77, 3:27:01 — the
Sambatyon/Red Jews source, unidentified, U-18).
**New in v4.0 (direct):** Peter Partner, *The Knights Templar and
Their Myth* (1987) (#91, 52:17 — "peter parder partner states in
his 1987 book the knights templar and their myth"; the reading was
not checked against the book, U-40); Andrew Tomas, *Shambhala:
Oasis of Light* (Sphere, 1977) (#105, 2:29:24 — the channel
renders the author "Andrew Toma"/"Andrew Thomas"; the book's ch. 9
is "Prester John's Kingdom" — identified against the published
book, archive.org scan); the Book of Mormon (#96, #97, #102, #104
— Moroni, Captain Moroni/Maroney, the Nephites, the golden plates;
U-35); the Book of Jasher (#82, 1:42:10 — Moses king of Cush 40
years; U-38); the Emerald Tablets of Thoth (#91, 1:05:20; #93,
1:48:47; #98, 1:32:30 — the "slave vibration"; U-45); the Simon
Necronomicon (#97 — the Mad Arab; U-39); an Indiana University
Press article on Pushmataha (#86, 1:23:41 — the article not
identified beyond the publisher); James Fenimore Cooper (#88,
1:06:57 — "james fenimore's cooper's 1872", garbled; the work not
identified); David R. M. Beck (#90, 42:18 — on self-determination;
the work not identified); "George Jones" on Tecumseh (#91, 16:06 —
not identified); the David Rumsey map (#96, 0:35; #97, 0:20 —
U-36); the Qumran / Dead Sea Scrolls (#102, 5:10:00 — "qumran was
not christian"; #104, 1:58:45; #106, 27:58); Wolfram von Eschenbach
(#96, 4:39:00; #105, 2:41:37 — rendered "etchenbach"/
"etchingbot"); Mandeville's Accounts (#83, ch. 11 — chapter title
only); the Toledo Manuscripts (#83, ch. 10 — chapter title only);
"Monthly journal volume 104" (#99, 6:21 — not identified); the
"James Lee document" (#98, ch. 32 — chapter title only, U-37);
Noble Drew Ali (#97, ch. 24; #107, ch. 58, "Noble Drew Ali map" —
U-44).""")
rep("## Books and sources cited (direct vs indirect) — updated for v3.0",
    "## Books and sources cited (direct vs indirect) — updated for v4.0")
rep("## Title-vs-spoken gaps — updated for v3.0",
    "## Title-vs-spoken gaps — updated for v4.0")

# ---------------------------------------------------------------- Title-vs-spoken gaps (append new items)
rep("""- **#75:** "ANIAN" — 0 spoken in #75 despite the title. The
  emerald, the foundation stone and the pillars ARE spoken
  (emerald 17 hits in #75; "the world has a foundation stone",
  24:28; "hugh said that he wielded an emerald scepter", 3:00:39).""",
    """- **#75:** "ANIAN" — 0 spoken in #75 despite the title. The
  emerald, the foundation stone and the pillars ARE spoken
  (emerald 17 hits in #75; "the world has a foundation stone",
  24:28; "hugh said that he wielded an emerald scepter", 3:00:39).
New in v4.0:
- **#82:** "Tusayan" — 0 spoken as spelled; spoken "Tusaya" (5
  hits: #82: 3, #83: 1, #86: 1; ch. 1 is "Introduction to Tusaya").
  "Nehushta" — 0 spoken as spelled; spoken "Nahushta/Nahushtan"
  (16 hits: #82: 4, #83: 10 — and 2 in the v3.0 set, #66 and #68,
  where Nahushta is the brass serpent of the Toltecs). "Queen
  Mother of Judah" — the title's Nehushta is the Queen Mother; the
  spoken form is the brass serpent ("nahushta right hebrew they
  call it a brass object it's the serpent of brass made by moshe",
  #82, 1:42:00).
- **#83:** "G'birah" — 0 spoken as spelled; spoken "gabera/
  gabriela" (4 hits, all #83; "this gabera gabriela", 4:18:21).
  "Rusadan" — spoken (21 hits in 102 files; #83: 3).
- **#84:** "KHIVA" — spoken as "kiva" (33 hits, #84: 30). "Kara
  Khatai" — spoken; "gurkhan" spoken (#84: 7).
- **#86:** "HARMONICS" — spoken (94 new hits). "Obi-Wang Khan-Obi"
  — spoken as "obi-wan kanobi" (0:00).
- **#87:** "Acadian Dragon Preserve" / "Akkadian Empire" — the
  chapter titles; "Phineas and Ferb" rendered "phoenix and ferb"
  (4:54).
- **#88:** "Treaty of Fort Wayne's 30,000,000 ACRES" — the title's
  figure; the spoken figure in #100 is "700 530 acres in one
  treaty" (22:10).
- **#92:** "Terra FUEGO" / "ICE WALL" — spoken ("there wasn't no
  cap on antarctica's chest", 0:02).
- **#93:** "JOKTAN" — spoken as "jocktan/katan" (28 new hits for
  joktan|jocktan). "Khatan" — spoken.
- **#95:** "AMORAH" — spoken as "amora" (13 hits, #95: 9).
- **#99:** "Anian Regnum" — "anian" 6 hits in the new 27 (vs 37 in
  the 75-file set).
- **#100:** "KARANKA-HAWAH" — spoken as "karakawa" (21 hits) and
  "karanka" (2 hits). "Algiers" — spoken (42 hits in #100).
- **#103:** "Chana=Khan" — "chana" not counted; the equation is the
  title's, the spoken form is "hana". "David Salsland" — spoken as
  "Salsland" (Soslan rendering; ch. 66/68/72/76/81/92). "Tamar The
  Great" — spoken.
- **#105:** "Tupac Amaru" — spoken (32 hits in #105). "Golden
  'Apple' of Eden" — spoken.
- **#107:** "David Reubeni" — spoken as "Rubini" (#99 ch. 7/11;
  #105 5:18; #107 ch. 41/46/47). "Habur, Heber, Khaibar, Quivira"
  — spoken as "kivara/cavaria" (#107, 2:40:49–2:41:15).""")

# ---------------------------------------------------------------- What remains
rep("""## What remains

1. Transcribe #81–#169 (next: #81 O4FOdzIHWm4, #82 A5JUrQ8UiBc,
   #83 WTz5KOjMJGU). 94 stubs remain.""",
    """## What remains

1. Transcribe #108–#169 (next: #108 jzQF7UugwQw, #109 eOFTniUt_tE,
   #110 nTWDSu1z1JU). 67 stubs remain.""")
rep("""4. Resolve the Three Moses list (I-5) — still unresolved after 24
   more videos; the inference is now weaker, not stronger.""",
    """4. Resolve the Three Moses list (I-5) — still unresolved after 27
   more videos; "Maimonides" and "Mendelssohn" add 0, "Three Moses"
   adds 2 (9 total); the inference is weaker still, not stronger.""")
rep("""5. Re-run the term counts at 100 transcripts (the next compound
   milestone).""",
    """5. Re-run the term counts at 125 transcripts (the next compound
   milestone — the 100-transcript milestone is this draft).""")
rep("""   1:31:23–1:31:54. The genuine gaps are recorded, not filled —
   the captions simply do not cover them.""",
    """   1:31:23–1:31:54. The genuine gaps are recorded, not filled —
   the captions simply do not cover them.
10. Establish whether the transcript file for playlist position 27
    (titled "Prester John #26") is the original episode 27 or the
    supplement (U-41/C-117).
11. Identify the "James Lee document" (U-37), the "Noble Drew Ali
    map" (U-44), the Indiana University Press Pushmataha article,
    and the Peter Partner reading (U-40).""")

# ---------------------------------------------------------------- Appendix
rep("""Do not cite it as transcript-verified. Where v1.0, v2.0 or v3.0
contradicts it, the transcript-based version governs; the
contradictions are listed in "Corrections to v0.2" (v1.0),
"Corrections to v1.0" (v2.0) and "Corrections to v2.0" (v3.0) above.""",
    """Do not cite it as transcript-verified. Where v1.0, v2.0, v3.0 or
v4.0 contradicts it, the transcript-based version governs; the
contradictions are listed in "Corrections to v0.2" (v1.0),
"Corrections to v1.0" (v2.0), "Corrections to v2.0" (v3.0) and
"Corrections to v3.0" (v4.0) above.
[v4.0 note: "Qum" is now 16 hits in the transcripts (8 in the v3.0
set, 8 new); "Qumran" is spoken in #52/#55/#60/#65 and "qumran was
not christian" is spoken in #102 (5:10:00). "Patreon" is still never
spoken in 102 transcripts. "Anunnaki" has now left the zero list (2
hits, #91/#99). "Koba" has returned (#99, 4 hits). "Rockefeller"
has returned (#81/#82, 16 new hits). "Fomenko" has returned thinly
(#82/#85/#87, 6 new hits).]""")
rep("""[v3.0 note: the transcript counts are now Ethiopia 657→(see term
tables above), Dragon 1,139, Qumran 8 (spoken, #52/#55/#60/#65),
"Silk Road" 20, "Quran" 42. The v2.0 note's Dragon 740 is the
pre-seam-fill count; the corrected 51-file figure is 741.]""",
    """[v3.0 note: the transcript counts are now Ethiopia 657→(see term
tables above), Dragon 1,139, Qumran 8 (spoken, #52/#55/#60/#65),
"Silk Road" 20, "Quran" 42. The v2.0 note's Dragon 740 is the
pre-seam-fill count; the corrected 51-file figure is 741.]
[v4.0 note: the transcript counts are now Ethiopia 1,134, Moses
1,129, Solomon 1,003, India 1,538, Dragon 2,108, Qumran 16 (spoken,
#52/#55/#60/#65/#102), "Silk Road" 30, "Quran" 61.]""")
rep("""[v3.0 note: 80 videos now checked; 75 with captions, the same 5
without. The 5 no-caption videos are still un-transcribed.]""",
    """[v3.0 note: 80 videos now checked; 75 with captions, the same 5
without. The 5 no-caption videos are still un-transcribed.]
[v4.0 note: 107 videos now checked; 102 with captions, the same 5
without. The 5 no-caption videos are still un-transcribed.]""")
rep("""   [v3.0: #57–#80 banked 2026-11-30; 75 full transcripts on file.
   Next: #81–#83. The 5 no-caption videos are still un-transcribed.]""",
    """   [v3.0: #57–#80 banked 2026-11-30; 75 full transcripts on file.
   Next: #81–#83. The 5 no-caption videos are still un-transcribed.]
   [v4.0: #81–#107 banked 2026-12-01; 102 full transcripts on file.
   Next: #108–#110. The 5 no-caption videos are still
   un-transcribed.]""")
rep("""   [v3.0: DONE — this draft is the 75-transcript milestone. Next
   milestone: 100 transcripts.]""",
    """   [v3.0: DONE — this draft is the 75-transcript milestone. Next
   milestone: 100 transcripts.]
   [v4.0: DONE — this draft is the 100-transcript milestone. Next
   milestone: 125 transcripts.]""")

# ---------------------------------------------------------------- Work files
rep("""---
## Work files for v3.0 (DRAFT — not in analysis/, per the draft-only instruction)
- /tmp/count_terms_v3.py — term-count script (the v2 script with FULL
  extended to 75 files; segment-line grep; word-boundary patterns).
- /tmp/term_counts_v3.json — full counts with per-file breakdowns,
  plus totals (75 files, 72,528 segments, 1,234,791 segment-words,
  1,805 chapters, 166.2 hours).
- /tmp/count_terms_v2disk.py and /tmp/term_counts_v2_disk.json — the
  51-file re-count from disk, reproducing v2.0's published totals
  exactly (40,337 / 702,456 / 975 / 92.7h) except the six
  seam-affected terms (Dragon 740→741, Nation 497→499, Restore
  434→435, City 310→311, Wall 145→146, Sword 106→108).
- /tmp/survey_v3_new.txt — chapter lists + first/last segments for
  #57–#80 (1,837 lines).
- /tmp/quotes_v3_new.txt — targeted verbatim quote extraction per
  video with timestamps for #57–#80, 80 topics (660 lines; every new
  quote in this compound comes from a file listed here).
- /tmp/new_terms_v3.txt and /tmp/new_terms_v3.json — the new-vocabulary
  scan (terms with 0 hits in the first 51 and hits in the new 24).
- analysis/COMPOUND.md — v2.0 (51 transcripts, reviewed and promoted
  2026-11-29; v1.0 archived as analysis/COMPOUND_v1.0.md). NOT edited
  by this draft.
- analysis/COMPOUND_v3_DRAFT.md — this file (75 transcripts, draft
  only, 2026-11-30; not promoted, not pushed).""",
    """---
## Work files for v4.0 (DRAFT — saved in analysis/, unlike v3.0's /tmp-only files)
- analysis/count_terms_v4.py — term-count script (the v2 script with
  FULL extended to 102 files; segment-line grep; word-boundary
  patterns; also parses v3.0's tables out of COMPOUND.md and
  compares published values against the disk re-count).
- analysis/term_counts_v4.json — full counts with per-file
  breakdowns, plus totals (102 files, 110,283 segments, 1,862,082
  segment-words, 2,790 chapters, 254.5 hours; 75-file subset
  72,528 / 1,234,791 / 1,805 / 166.2h; 51-file subset 40,337 /
  702,456 / 975 / 92.7h).
- analysis/survey_v4.py and analysis/survey_v4_new.txt — chapter
  lists + first/last segments and targeted verbatim quote extraction
  for #81–#107 (3,337 lines).
- analysis/verify_quotes_v4.py — verbatim check of every new quoted
  citation against its transcript file (119 checked, 0 fail).
- analysis/build_compound_v4.py and
  analysis/build_compound_v4_part2.py — the build scripts for this
  draft (table regeneration from term_counts_v4.json + all prose
  edits).
- analysis/COMPOUND.md — v3.0 (75 transcripts, reviewed and promoted
  2026-11-30; v2.0 archived as analysis/COMPOUND_v2.0.md). NOT edited
  by this draft.
- analysis/COMPOUND_v3_DRAFT.md — the v3.0 pre-review draft (75
  transcripts, 2026-11-30). NOT edited by this draft.
- analysis/COMPOUND_v4_DRAFT.md — this file (102 transcripts, draft
  only, 2026-12-01; not promoted, not pushed).""")

# fix the one stale v3.0 sentence in §7 that the Koba return overturns
rep("  Vibranium and Koba still never return (0 new hits).",
    "  Vibranium still never returns (0 new hits). [v4.0: Koba DOES return — 4 hits in #99; see Corrections to v3.0, item 7.]")

open(os.path.join(A, 'COMPOUND_v4_DRAFT.md'), 'w').write(text)
print("draft written:", os.path.join(A, 'COMPOUND_v4_DRAFT.md'))
print("lines:", text.count('\n') + 1)
# ---- verification of the finished draft ----
import json as _json
lines = text.split('\n')
def count_rows(marker):
    i = next(idx for idx, l in enumerate(lines) if l.startswith(marker))
    n = 0
    for l in lines[i:]:
        if l.startswith('| ') and not l.startswith('| Term'):
            n += 1
        elif l.startswith('|---'):
            continue
        elif n > 0:
            break
    return n
print("table rows: People", count_rows('### People'), "Places", count_rows('### Places'),
      "Topics", count_rows('### Topics'), "NewVoc57-80", count_rows('### New vocabulary of the #57'),
      "NewVoc81-107", count_rows('### New vocabulary of the #81'))
print("v3.0-column check (Hits - v3.0 == Delta) on all 183+73 rows:")
bad = 0
for l in lines:
    if l.startswith('| ') and not l.startswith('| Term') and not l.startswith('|---'):
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        if len(cells) >= 5:
            try:
                hits = int(cells[2].replace(',', '')); v = int(cells[3].replace(',', ''))
                d = cells[4].replace('+', '').replace(',', '')
                dv = int(d)
                if hits - v != dv:
                    bad += 1; print("  MISMATCH:", l[:120])
            except ValueError:
                pass
print("mismatches:", bad)
# ledger numbering completeness
for prefix, rng in [('V-', range(1, 22)), ('C-', range(1, 121)), ('I-', range(1, 21)), ('U-', range(1, 49))]:
    have = set()
    for m in re.finditer(r'\*\*' + prefix + r'(\d+)\.', text):
        have.add(int(m.group(1)))
    missing = [n for n in rng if n not in have]
    extra = sorted(have - set(rng))
    print(f"{prefix}: found {len(have)}, missing {missing}, extra {extra}")
# leftover v3.0-only markers that should be gone
for probe in ['(75 transcripts; segment-line hits)', '0 hits in all 75', '44.4%), 166.2 of 471.1',
              '94 videos not yet transcribed', '94 stubs remain', '75 of 80 checked']:
    print(f"leftover probe {probe!r}: {'PRESENT (check)' if probe in text else 'absent (good)'}")
print("v4.0 title present:", '# Prester John — Compound Analysis (v4.0 DRAFT' in text)
print("COMPOUND.md untouched check: (separate)")
