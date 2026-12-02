# Prester John — Compound Analysis (v4.0, transcript-based, 2026-12-02)

Date: 2026-12-02. Status: v4.0 — REVIEWED and PROMOTED (review 2026-12-02, overnight cron; see REVIEW NOTE below). Supersedes v3.0 (archived as analysis/COMPOUND_v3.0.md). The pre-review draft is preserved as analysis/COMPOUND_v4_DRAFT.md.
The fourth TRANSCRIPT-BASED compound, built from the 102 full verbatim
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
be read as transcript-verified.

REVIEW NOTE (v4.0, 2026-12-02, overnight cron review of the 2026-12-01 draft):
- Headline counts re-verified by TWO independent scripts from the 102 transcript files on disk: 110,283 segments, 1,862,082 segment-words (1,751,799 caption text-words), 2,790 chapter headings, 254.5 hours — all exact in both implementations (analysis/count_terms_v4.py and analysis/review_v4_independent.py). The 75-file subset reproduces v3.0's published counts exactly (72,528 / 1,234,791 / 1,805 / 166.2h); the 51-file subset reproduces v2.0's exactly (40,337 / 702,456 / 975 / 92.7h). The new-27 subset: 37,755 segments, 627,291 segment-words (589,536 text-words), 985 chapters, 88.3h. Header 'segments:' counts match counted segments in all 102 files (0 mismatches).
- All 119 new quoted citations with (#NN, timestamp) references checked verbatim against the transcript files (analysis/verify_quotes_v4.py): 119 PASS / 0 FAIL. (The script initially failed with KeyError: 81 because it was run from analysis/ instead of the workspace root — a runner error, not a quote error; re-run from the root passes cleanly.)
- Term tables: all 256 rows checked against analysis/term_counts_v4.json. 183 carried-forward rows match exactly (Hits, v3.0 column, Delta, Files) and are internally consistent (Hits − v3.0 = Delta). All 73 new-vocabulary rows verified by direct grep from the documented patterns (102-file Hits, 75-file v3.0 column, 27-new Delta, Files) — 0 mismatches. The v3.0 column in every row is the recomputed 75-file hits, not copied from v3.0's table — the v3.0 bug class (63 rows holding new-file counts) does not recur.
- Claims ledger numbering verified complete: V-1–V-21, C-1–C-120, I-1–I-20, U-1–U-48 = 209 items, no gaps. (The v3.0 review note below still cites v3.0's 152 items — that is v3.0's historical count, not this version's.)
- ONE genuine error found in the draft and fixed here: the "Sign in" bleed was printed as 2,286 occurrences (1,104 in the new 27); disk re-count gives 2,283 total (1,103 in the new 27), matching the harness ledger (pj-signin-bleed 2283). Corrected in the Method note.
- The four v3.0 non-reproducing rows are documented in Corrections to v3.0 items 1–4 (Aleppo Codex v2.0 10→12 word-pattern, Hawah 116→111, Lady Hana 110→27, Meshach 12→7) and the v4.0 tables use the corrected values.
- Limit recorded: the v4.0 counting work files are saved in analysis/ (count_terms_v4.py, term_counts_v4.json, verify_quotes_v4.py, review_v4_independent.py, survey_v4_new.txt) — an improvement over v3.0, whose intermediates lived in /tmp.
- Bank note: this version's evidence base is the 102 transcripts (#1, #4, #6–#15, #17–#28, #30–#107). The bank has since moved to 102 FULL — no newer transcripts exist yet; #108–#110 are captured but not finalized, so they are NOT in this version's evidence base; the next compound milestone (125 transcripts) will cover them.

REVIEW NOTE (v3.0, 2026-11-30 ~03:30 PST, overnight cron review of the 02:54 PST draft):
- Headline counts re-verified by script from the 75 transcript files on disk: 72,528 segments, 1,234,791 segment-words (1,162,263 caption text-words), 1,805 chapter headings, 166.2 hours — all exact. The 51-file range reproduces v2.0's published review totals exactly (40,337 / 702,456 / 975 / 92.7h). The 24-new table counts all match the files.
- All 152 quoted citations with (#NN, timestamp) references checked verbatim against the transcript files (ellipsis + cross-segment-span tolerance): 146 pass cleanly. The 5 carried-from-v2.0 flags are presentation choices, not errors (ellipsis-compressed spans cited at the end timestamp; "prestor" vs "priest" is the captions' own alternate rendering of the same name in #1). ONE genuine misquote found in new v3.0 content and fixed here: §22 (#62, 1:14:25) quoted "who's the shaper of worlds man..." — the file says "who's the shape of worlds man..." (first occurrence "shape", second "shaper"); corrected to verbatim.
- Term tables: all 178 rows checked. 110 script-counted rows reproduce exactly from analysis/count_terms_v2.py patterns over the 75 files (files, hits, v2.0, delta). 63 direct-grep rows were internally inconsistent (hits − v2.0 ≠ delta): the v2.0 column in those rows held the new-24 FILES count, not the 51-file hits — e.g. Sheba 18 (should be 95), MHOE 10 (should be 0), Emerald 7 (should be 22). The Hits and Delta columns are correct (Delta = Hits − true 51-file hits, verified against disk where the pattern is known: Sheba 544−95=449, Templar 218−124=94, Emerald 65−22=43). All 63 v2.0-column values are corrected here to (Hits − Delta). The prose cites the correct values throughout ("Sheba" 95→544), so no prose changes were needed.
- Claims ledger numbering verified complete: V-1–V-18, C-1–C-89, I-1–I-13, U-1–U-32 = 152 items, matching the header counts.
- Limit recorded: the draft's counting work files (/tmp/count_terms_v3.py, /tmp/term_counts_v3.json, /tmp/count_terms_v2disk.py, /tmp/term_counts_v2_disk.json, /tmp/survey_v3_new.txt, /tmp/quotes_v3_new.txt) were built in /tmp and are NOT saved in analysis/ — the counts are reproducible from analysis/count_terms_v2.py + the transcript files (done in this review), but the subagent's intermediate artifacts are not preserved.
- Bank note: this version's evidence base is the 75 transcripts (#1, #4, #6–#15, #17–#28, #30–#80). The bank has since moved to 81 FULL (#84–#86 banked 2026-11-30 ~03:15 PST, 1212/1491/1461 segments) — #81–#86 are NOT in this version's evidence base; the next compound milestone (100 transcripts) will cover them.

Coverage: 102 of 169 videos compounded here (60.4%), 254.5 of 471.1
hours (54.0%). 5 videos confirmed without captions (#2, #3, #5, #16,
#29 — Whisper-from-audio only). 67 videos not yet transcribed.
Nothing after #107 is represented here: the #108–#169 material —
the late Qum/Patreon era, the final Prester John videos — is outside
this version's evidence base. Titles of untranscribed videos are
quoted in "What remains" only as titles, never as transcript claims.

DRAFT NOTE (v4.0, 2026-12-01): counts were computed by script from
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
1,862,082); true caption text-words are 1,751,799.

Coverage holes in this version (recorded, not filled): the #58
(111s) and #59 (133s) seam holes from v2.0 are FILLED (see
Corrections item 15). OPEN holes: #76 4:07:13–4:07:34 (21s; 3
hole-anchor segments recovered from a single-read live-panel text,
NOT PDF-corroborated); #79 3:56:56–3:57:12 (1 hole-anchor segment,
3:57:05, same status) plus a genuine 52-second caption gap
3:59:52–4:00:44 inside the tail region; #80 a genuine 20-second
caption gap 1:33–1:53 (chapter 2 heading to first segment); #78 a
genuine 31-second gap 1:31:23–1:31:54 (PDF cutoff to first appended
tail segment). #75 and #77 each carry uncorroborated anchor segments
(text appears nowhere in the PDF; NOT used). The #72/#73/#74 holes
were FILLED 2026-11-30 by clean live-panel re-reads (20 / 24 / 14
segments). The #67/#68 seams were FILLED 2026-11-29 (14 / 13
segments). Every transcript header records its own caption gaps
(timestamp jumps over 20s, nothing invented); those small gaps are
normal caption behaviour, not holes to fill. No new holes were
recorded for #81–#107 in this version; the transcripts were banked
as received. The #103 "missing episode 27" account (C-117/U-41) is
a channel claim about a removed video, not a caption hole in the
files on disk.

## The 24 new transcripts (#57–#80)

| # | Video ID | Published | Duration | Segments | Chapters | Title (short) |
|---|---|---|---|---|---|---|
| 57 | Ld6Yck9wLaw | 2020-06-09 | 3:09:37 | 1,375 | 20 | #56 Antarctica Khans of Rubani, Gadi & Mani |
| 58 | oUJt2Dgy-Ps | 2020-08-31 | 3:27:10 | 1,432 | 17 | #57 Path of the Emerald Staff, Tribes of Moses Beyond the Sambatyon |
| 59 | ZCKaPwnDxpc | 2020-09-02 | 3:19:11 | 1,403 | 38 | #58 Hindu Kush Ethiopian Kofar-al-Turak Kinite Guardians of the GRAIL |
| 60 | vthTNWjK6sA | 2020-09-07 | 3:40:27 | 1,535 | 24 | #59 Kush, Kash, Ashur, & Nimrod the Kassite |
| 61 | r7PDZArmusM | 2020-09-29 | 3:13:30 | 1,374 | 10 | Pt. 60 "Break His Yoke From Off Your Neck" |
| 62 | PUZT8SqM-vE | 2020-10-01 | 1:46:15 | 780 | 24 | #61 [DA BONUS] Animated Suspension of the Magi \| Imagination of a Child |
| 63 | oIPiupaTLAk | 2020-12-21 | 2:53:39 | 1,346 | 26 | #62 A Deified "Phoenician Naga King" Kuvera (Quivira), Kheeber, HEBER |
| 64 | 0gXtnwc3iug | 2020-12-23 | 2:57:36 | 1,337 | 103 | #63 Adam's 1st Wife Sheba (Lilith) Mother of Dragons & Nebuchadnezzar |
| 65 | xrHSgSncWV8 | 2020-12-27 | 2:56:32 | 1,255 | 35 | #64 Queen of Heaven, Reine de Saba "Marking Cakes With Her Image" |
| 66 | IOwHe0RDkmI | 2021-05-28 | 2:16:47 | 1,047 | 16 | #65 Are YOU Living? We Want No Mo' SMOKE with our Creator Halal HAWAH |
| 67 | aR3WmXwLKb8 | 2021-06-01 | 3:02:29 | 1,322 | 37 | #66 Queen Maakhah TAMAR = Bath-Sheba, Wife of DAVID, Daughter of RUS |
| 68 | suL2NTBRFTo | 2021-06-03 | 2:34:11 | 1,132 | 35 | #67 Meskh, Meshekh, Mosokh and Hebrew Exilarchs of Georgia & Babylon |
| 69 | Nt3AYn1CXTs | 2021-06-05 | 2:57:49 | 1,248 | 9 | #68 David "The Innocent" King and Queen |
| 70 | tiNmEDHcJUg | 2021-06-23 | 0:45:19 | 327 | 16 | The Prester's Five Magical Stones and His Cavern of "Infinite Thousands" of DRAGONS |
| 71 | bubO9u4H-kY | 2021-06-07 | 3:24:39 | 1,470 | 86 | Prester John 69 Spiritual Superhero Holy Grail, more of a Dragon than Human Being |
| 72 | a0dGdiWEQxM | 2021-06-20 | 3:20:54 | 1,581 | 25 | #70 AFGHAN, Son of Jeremiah, Grandson of SAUL the Son of Kish RASHID |
| 73 | S7bLNunWE44 | 2021-10-26 | 3:39:01 | 1,543 | 60 | #71 "Church of the East", Mongol Khans, and Japan CIPANGU Land of Gold |
| 74 | MPh7h3S1qI4 | 2021-10-31 | 3:42:28 | 1,657 | 20 | #72 Deliverer Called CHINA, Romance of Parsifal, and the GOLDEN Fruit |
| 75 | hATIw-depPg | 2021-11-04 | 3:45:57 | 1,692 | 36 | #73 Emerald Foundation Stone, Emerald Scepter and Pillars of ANIAN!! |
| 76 | WQXKjMNOQ3c | 2021-11-09 | 4:12:09 | 1,928 | 42 | #74 THE LAST NOBLE IMAGE OF THE NEGRO "Whom I Will Raise Up For Them" |
| 77 | rOsjZHT_ib8 | 2021-11-17 | 4:08:07 | 1,805 | 5 | Part 75 "Red Jews" Beyond the Sambatyon River |
| 78 | 1rDr6ct0HzE | 2022-02-01 | 1:33:26 | 756 | 10 | #76 Did a "BLACK MAN" Discover the Fountain of Youth? What is ZZYZX? |
| 79 | QX8MDtPLBiU | 2022-02-02 | 4:02:13 | 1,661 | 116 | Part 77 Greatest of Earthly Rulers |
| 80 | goN0NShfvCw | 2022-02-13 | 2:45:26 | 1,185 | 20 | Pt 78 Mongols, Israelites, Indians and ICONS |

The 24 add 32,191 segments and 532,335 segment-words (500,144
caption text-words), 830 chapters, ~73.5 hours. The run is unbroken
from #57 to #80, Jun 2020 – Feb 2022, with three publication gaps:
#65 (2020-12-27) to #66 (2021-05-28, ~5 months), #72 (2021-06-20)
to #73 (2021-10-26, ~4 months), #77 (2021-11-17) to #78 (2022-02-01,
~2.5 months). #71 was published 2021-06-07, before #70 (2021-06-23):
the numbering and the publication order disagree for that pair.
#70 is the shortest video in the whole compounded set (45 minutes,
327 segments — a reading of the Letter's stones passage, not a
survey). #79 has the most chapters of any video so far (116);
#64 has the second most (103).
#76 is the longest video compounded so far (4:12:09, 1,928 segments).

## The 27 new transcripts (#81–#107)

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

## Method and bias separation

Every claim is tagged one of:
- **Verified** — checked against a live source (YouTube page,
  archive.org, Google Books, etc.) with a link, or against the
  transcript files themselves by script.
- **Channel claim** — what 432 The Drop Radio says on camera, in the
  transcript text. Recorded, not adopted.
- **Inference** — a deduction from verified facts, labelled as such.
- **Unverified** — stated in the material with no check yet.

No channel belief is adopted as fact. No emotional/narrative framing
is presented as fact. Auto-caption text is quoted exactly as it
appears in the files, misspellings included ("prestor", "gangas",
"Wang Kong", "car is", "exile art", "hawaii", "monkey", "rhubari");
a quote is caption text, not cleaned speech.

### How this version was built
- **Counted by grep:** all 102 full transcript files (same script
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
  Musa, Koba.
- **Surveyed:** #81–#107 by chapter list + first/last segments and by
  targeted verbatim quote extraction per video
  (analysis/survey_v4_new.txt, 3,337 lines). Every new quote in this
  compound comes from a transcript file on disk, with its timestamp
  checked against that file (analysis/verify_quotes_v4.py: 119
  checked, 0 fail). #1 ch. 9 and #4 remain the only full reads from
  v1.0; no video was read fully for v4.0.
- **One external identification was made for v4.0:** Andrew Tomas,
  *Shambhala: Oasis of Light* (Sphere, 1977), the book the channel
  names in #105 — identified against the published book (archive.org
  scan; ch. 9 is "Prester John's Kingdom"). Everything else new in
  this version is a channel claim, an inference from the files, or
  unverified; the Verified section is otherwise carried from v3.0
  unchanged except V-19–V-21 (script-verified scale items).
- **Caption-spelling limit (material):** auto-captions misspell proper
  names, so term counts UNDERCOUNT them. New renderings established
  in #57–#80: "HaWah" is rendered "hawaii" (#66, throughout — the
  Creator's name, spoken as HaWah, captioned as the island);
  "Möngke/Mangu Khan" is rendered "monkey" (#73–#74; the channel
  says so: "this mangi is monkey", #74, 42:07); "Meshech" is the
  spoken form of the title's "Meskh/Meshekh/Mosokh" (39 hits, all in
  #58–#72); "Karaite" is rendered "car is" (#60 2:41:53, #68
  2:14:30 — but "car is" also occurs as ordinary English, so no clean
  count is given for the new 24); "Ogier" is rendered "olgier"/"oh
  gear" (#71); "Bagrationi" is rendered "bagrats" (#68 45:16);
  "Kebra Nagast" is rendered "ethiopian camera" (#65 1:48:26);
  "Cipangu" is rendered "kapangu" (#73); "Rubani/Gadi/Mani" are
  rendered "rhubari/gaudy/money" (#57 6:36) but the channel names
  them as Reuben/Gad/Manasseh in the same breath; "Khyber" is
  rendered "kyber/kiber/keever" (#63); "exilarch" is rendered
  "ex-larp" (#75 1:56:52) and "exile arks" (#68 24:06); "Uriah" is
  rendered "yuri/jury" (#68); "Hittite" is rendered "hit type"
  (#68 1:00:00); "Targum Sheni" is rendered "targum shani" (#64
  23:54); "Chemehuevi" is rendered "kame hawaii" (#78 1:14:21);
  "Piri Reis" is rendered "perry reis" (#57); "Calalus" is rendered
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
  bleeds into the captions: 2,283 occurrences in segment lines
  across the 102 files (1,103 in the new 27). It is UI text, not
  spoken content; it is counted in the segment-words totals (as in
  v3.0) and recorded here, not subtracted.
  A zero count therefore means "the word as spelled never occurs in
  the captions", not "the topic is absent". Title and chapter-heading
  words are NOT counted in the transcript totals.

## Verified scale (updated 2026-12-01)
- Channel: 432 The Drop Radio, @432thedropradio, UCInS9NQEpFedHXP0lyuzPgQ.
  45.6K subscribers, 2,361 videos, joined July 2014, music@432thedrop.com.
- Playlist: "Priest King Prester John", PLgUAWdp3QxDNQZIrxRcUsIg4w2bDn-rS1.
  169 videos, 471.1 hours total (verified by summing
  playlist_index.csv: 1,696,033 seconds), avg 167.3 min, 81,706 views
  (screenshot). Description: Hosea 3:4-5.
- Series span: kingdrop 2016 pt 1 through Prester John #164 (2026-era posts).
- Transcripts on file: **102 FULL** compounded here (#1, #4, #6–#15,
  #17–#28, #30–#107), **110,283 segments, 1,862,082 segment-words
  (1,751,799 caption text-words), 2,790 chapter headings**,
  254.5 hours = 54.0% of the playlist. 67 stubs remain (5 confirmed
  no-caption, 62 unchecked).
- Descriptions with text on file: **169/169** (168 with description
  text in analysis/descriptions.jsonl + n=1 via template_ref in
  analysis/template_description_video001.md). Failed: none.
- Links: **5,803 occurrences, 1,288 unique URLs, 570 domains**
  (analysis/all_links.md, link_stats.json, 2026-11-27). 1,228 complete,
  4,489 truncated with "...", 86 null-url. Truncated URLs are flagged,
  never guessed. (Unchanged from v2.0 — the descriptions set is complete.)
- Caption coverage checked so far: 107 videos — 102 with captions, 5
  without (#2, #3, #5, #16, #29, all panel-verified). Captions are
  the rule in the videos checked so far (102 of 107).

## Transcript term counts (102 transcripts; segment-line hits)
Method: see above. "Files" = of 102. Concentrations matter more than
totals: several big totals sit in a handful of videos. Deltas are vs
v3.0 (75 transcripts), baselined on the disk-75 re-count, which
reproduces v3.0's published headline totals exactly — so the
asterisk convention for seam-affected terms (v3.0, Corrections item
20) is retired in this version; no seam adjustments apply. The
'v3.0' column is the recomputed 75-file hits, NOT copied from
v3.0's table (four rows do not reproduce — see Corrections to v3.0,
items 1–4). Terms marked [grep] were counted by direct grep, not by
the v2 count script.

### People (names the channel returns to)
| Term | Files | Hits | v3.0 | Delta | Concentration |
| David | 99 | 5,298 | 3,736 | +1,562 | Everywhere; new peak #67 (258), #69 (130), #71 (124), #68 (111). New 27: #104 (232), #99 (158), #96 (107) — 3,736→5,298 |
| King | 102 | 5,384 | 4,142 | +1,242 | Generic; includes 'king' generally. New 27: #83 (124), #99 (118), #102 (92) — 4,142→5,384 |
| John (rough) | 102 | 4,944 | 3,993 | +951 | Includes 'Prester John' + gospel references. New 27: #101 (100), #102 (96), #98 (74) — 3,993→4,944; now in all 102 transcripts |
| Priest | 100 | 1,288 | 1,013 | +275 | New 27: #106 (25), #96 (22), #105 (21) |
| Khan | 101 | 1,971 | 1,363 | +608 | New 27: #84 (76), #83 (50), #81 (44) — 1,363→1,971 |
| Moses | 89 | 1,129 | 903 | +226 | New 27: #96 (39), #104 (32), #86 (22) |
| Solomon | 89 | 1,003 | 785 | +218 | #65 (78 Nebuchadnezzar context), #67, #68 New 27: #99 (39), #83 (30), #92 (28) |
| Prester | 93 | 621 | 532 | +89 | absent in #4 ("press John") and #49 New 27: #84 (12), #101 (11), #102 (8) |
| Genghis | 78 | 882 | 597 | +285 | #74 (29), #73 (22), #75 (22), #80 (22) New 27: #84 (44), #105 (44), #83 (39) |
| Mongol | 80 | 628 | 476 | +152 | New 27: #83 (30), #84 (29), #81 (16) |
| Daniel | 64 | 741 | 507 | +234 | new peaks #65 (69), #60 (39) — the arc continues New 27: #102 (86), #99 (45), #96 (29) |
| Jesse | 27 | 113 | 77 | +36 | New 27: #104 (12), #96 (8), #107 (7) |
| Elijah | 29 | 183 | 67 | +116 | New 27: #104 (90), #87 (5), #86 (4) — the Elijah arc continues, concentrated in #104: 67→183 |
| John the Baptist | 31 | 121 | 105 | +16 | New 27: #84 (5), #104 (5), #96 (2) |
| Anan (Ben David) | 22 | 41 | 37 | +4 | New 27: #102 (2), #81 (1), #85 (1) |
| Maimonides | 6 | 11 | 11 | 0 | Arc ends at #49 — no new hits |
| Mendelssohn | 2 | 6 | 6 | 0 | Arc ends at #49 — no new hits |
| Marco Polo | 61 | 226 | 178 | +48 | #73 (10), #74 (9) New 27: #81 (12), #85 (5), #102 (5) |
| Alexander | 43 | 199 | 167 | +32 | #13 (29), #15 (42) still dominate New 27: #94 (9), #95 (9), #98 (3) |
| Mansa Musa [grep] | 8 | 10 | 7 | +3 | 1 hit each in #9, #10, #41, #47, #50, #52, #57 — still barely named aloud New 27: #105 (3) |
| Kenite(s) | 10 | 51 | 51 | 0 | #59 adds 2 — no new hits |
| Cush | 35 | 123 | 112 | +11 | New 27: #103 (3), #81 (1), #84 (1) |
| Canaan | 39 | 109 | 80 | +29 | New 27: #96 (11), #92 (4), #99 (3) |
| Tamar | 35 | 264 | 223 | +41 | THE new-arc name: #67 (84), #68 (31), #69 (34). New 27: #103 (29), #102 (4), #83 (3) — 223→264 |
| Enoch | 11 | 16 | 12 | +4 | New 27: #98 (2), #92 (1), #95 (1) |
| Isaiah | 39 | 86 | 54 | +32 | New 27: #81 (4), #83 (4), #91 (4) |
| Jeremiah | 56 | 435 | 330 | +105 | THE new-arc prophet: #72 (83), #75 (29), #77 (23), #76 (21). New 27: #104 (15), #95 (12), #93 (11) — 330→435 |
| Hosea | 58 | 183 | 134 | +49 | #73 closes on Hosea 3:5; #66 ch. 4 "Hosea 3 and captivity" New 27: #104 (12), #81 (5), #102 (5) |
| Ezekiel | 41 | 140 | 94 | +46 | New 27: #81 (11), #104 (9), #96 (5) |
| Joseph | 72 | 409 | 264 | +145 | #72 (Grand Canyon Joseph), #58 (emerald staff) New 27: #99 (19), #86 (17), #100 (14) |
| Abraham | 59 | 264 | 153 | +111 | #11 (49) dominates New 27: #96 (28), #100 (15), #102 (15) |
| Jacob | 60 | 232 | 125 | +107 | New 27: #91 (28), #92 (12), #87 (10) |
| Cain | 10 | 45 | 44 | +1 | New 27: #88 (1) |
| Chola | 85 | 493 | 400 | +93 | #56 (36) still the peak; #67 (11 Rusadan) New 27: #101 (24), #102 (9), #95 (8) |
| Queen | 82 | 1,184 | 818 | +366 | THE new-arc word: #65 (112), #64 (102), #67 (100). New 27: #83 (73), #82 (45), #103 (45) — 818→1,184 |
| Prince | 99 | 828 | 655 | +173 | New 27: #83 (20), #99 (16), #103 (15) |
| Phineas | 21 | 87 | 65 | +22 | RETURNS, thinly: #61, #62, #69, #70, #79 (1 each). New 27: #87 (8), #103 (3), #85 (2) — 'phoenix and ferb' (#87, 4:54); 65→87 |
| Exilarch | 7 | 18 | 18 | 0 | As spelled; renderings continue ('exile arks', 'ex-larp') — no new hits |
| Kublai | 12 | 30 | 24 | +6 | #73 (10), with dates 1260–1294 New 27: #101 (3), #103 (3) |

### Places and peoples
| Term | Files | Hits | v3.0 | Delta | Concentration |
| America | 101 | 2,792 | 1,641 | +1,151 | Every transcript but one. New 27: #88 (123), #85 (93), #92 (81) — 1,641→2,792 |
| Israel/Israelite | 102 | 2,422 | 1,531 | +891 | In all 102 transcripts. New 27: #96 (89), #89 (69), #102 (69) — 1,531→2,422 |
| Tribe | 98 | 935 | 576 | +359 | New 27: #90 (26), #87 (23), #86 (22) |
| Ethiopia/Ethiopian | 85 | 1,134 | 978 | +156 | New 27: #102 (39), #81 (28), #84 (18) |
| Abyssinia | 36 | 165 | 136 | +29 | #60 (10), #76 New 27: #102 (6), #81 (5), #84 (5) |
| Maya | 13 | 16 | 15 | +1 | New 27: #101 (1) |
| India | 100 | 1,538 | 1,157 | +381 | New 27: #81 (56), #102 (45), #84 (32) |
| China/Chinese | 100 | 1,757 | 1,201 | +556 | #73 (31 Japan/Cipangu context), #74 (15) New 27: #84 (86), #83 (67), #92 (48) |
| Georgia | 61 | 599 | 501 | +98 | New 27: #103 (36), #101 (20), #102 (19) |
| Tartaria/Tartar | 63 | 322 | 273 | +49 | New 27: #100 (16), #102 (9), #98 (6) |
| Egypt | 83 | 518 | 370 | +148 | New 27: #96 (15), #102 (13), #98 (12) |
| Rome/Roman | 83 | 499 | 331 | +168 | New 27: #83 (24), #82 (16), #103 (16) |
| Babylon | 80 | 562 | 454 | +108 | New 27: #99 (15), #83 (14), #101 (11) |
| Jerusalem | 75 | 348 | 271 | +77 | New 27: #83 (19), #99 (13), #92 (8) |
| Africa | 92 | 766 | 520 | +246 | New 27: #102 (55), #100 (21), #94 (17) |
| Asia | 87 | 661 | 436 | +225 | New 27: #85 (23), #99 (21), #105 (21) |
| Europe | 94 | 873 | 577 | +296 | New 27: #90 (39), #88 (30), #102 (25) |
| Russia | 67 | 379 | 260 | +119 | New 27: #83 (40), #84 (21), #103 (21) |
| Atlantis | 57 | 223 | 128 | +95 | New 27: #94 (18), #92 (12), #102 (9) |
| Antarctica | 40 | 470 | 196 | +274 | RETURNS: #57 (41), #64 (30), #73 (16), #77 (16). New 27: #95 (79), #97 (42), #92 (31) — the ice-age arc: 196→470 |
| Eden | 44 | 131 | 94 | +37 | New 27: #83 (18), #105 (5), #96 (3) |
| Paradise | 58 | 237 | 171 | +66 | New 27: #105 (11), #101 (8), #96 (6) |
| Zion | 55 | 197 | 103 | +94 | New 27: #82 (41), #105 (7), #92 (6) |
| Amazon | 60 | 455 | 324 | +131 | queens arc continues: #57 (40 "queen" context), #64–#65 New 27: #95 (28), #83 (22), #82 (20) |
| Appalachia | 5 | 15 | 9 | +6 | New 27: #88 (5), #82 (1) |

### Topics and objects
| Term | Files | Hits | v3.0 | Delta | Concentration |
| Dragon | 82 | 2,108 | 1,139 | +969 | REIGNITES: #66 (34), #64 (33), #70 (30), #74 (30); ~16.6/video in the new 24. New 27: #98 (116), #83 (83), #87 (78) — ~35.9/video in the new 27; 1,139→2,108 |
| Copper | 84 | 530 | 308 | +222 | #63 (Kuvera = copper) New 27: #83 (38), #82 (37), #85 (26) |
| Gold | 83 | 464 | 289 | +175 | New 27: #102 (22), #105 (20), #83 (18) |
| Holy Grail | 36 | 247 | 183 | +64 | #71 (Grail dynasty), #59 (Kinite Guardians) New 27: #83 (24), #96 (10), #105 (8) |
| Vibranium | 1 | 28 | 28 | 0 | #33 only — still unchanged |
| Fountain of Youth [grep] | 69 | 236 | 203 | +33 | #78 (16), #79 (12) — the Zzyzx turn New 27: #102 (7), #92 (4), #96 (4) |
| Naga | 87 | 1,531 | 805 | +726 | THE new-arc word: #61 (61), #63 (56), #76 (52) — the dragon peoples. New 27: #85 (59), #102 (52), #91 (49) — 805→1,531 |
| Koba [grep] | 2 | 15 | 11 | +4 | RETURNS in #99: #99 (4) — 'koba is habba or heber habor or hive' (42:21); #32 (11) |
| Voynich | 14 | 69 | 46 | +23 | #76 (12, Ethel Voynich history), #68 (3) New 27: #101 (18), #102 (2), #82 (1) |
| Sambatyon (as spelled) | 0 | 0 | 0 | 0 | Caption-spelling artifact — see Method; the river IS #58/#77's subject |
| Sambatyon variants | 17 | 40 | 36 | +4 | #58 (8), #77 (6), #76 (4) — the river RETURNS. New 27: #95 (2), #81 (1), #102 (1) — nearly silent: 36→40 |
| Lost Tribes | 67 | 289 | 221 | +68 | New 27: #102 (16), #81 (6), #85 (6) |
| Bloodline | 32 | 60 | 42 | +18 | New 27: #104 (5), #98 (3), #88 (2) |
| Serpent | 49 | 298 | 124 | +174 | New 27: #91 (37), #101 (25), #83 (24) |
| Firmament | 20 | 44 | 36 | +8 | #77 (15, long reading) New 27: #98 (4), #82 (2), #83 (1) |
| Flat earth | 9 | 10 | 7 | +3 | small — still not a leading topic New 27: #81 (1), #97 (1), #106 (1) |
| Gog/Magog | 36 | 74 | 65 | +9 | New 27: #98 (3), #99 (2), #86 (1) |
| Nephilim | 3 | 3 | 2 | +1 | New 27: #99 (1) |
| Anunnaki | 2 | 2 | 0 | +2 | Never spoken in any of the 75. New 27: #91 (1), #99 (1) — first spoken: 'created by the anunnaki aka nephilim' (#99, 2:38:26) |
| Reptilian | 7 | 17 | 14 | +3 | New 27: #102 (2), #91 (1) |
| Melanin | 14 | 17 | 9 | +8 | New 27: #91 (3), #81 (1), #83 (1) |
| DNA | 16 | 48 | 14 | +34 | New 27: #82 (9), #88 (7), #83 (4) |
| Islam/Muslim | 81 | 869 | 480 | +389 | #72 (8 Quran context), #65 (7). New 27: #101 (43), #84 (37), #102 (37) — 480→869 |
| Quran | 25 | 61 | 42 | +19 | #72 (8), #65 (7) — the Sheba passages New 27: #107 (4), #96 (3), #93 (2) |
| Vatican/Pope | 60 | 262 | 181 | +81 | New 27: #84 (14), #83 (13), #99 (7) |
| Jesuit | 9 | 19 | 12 | +7 | New 27: #101 (3), #81 (2), #82 (1) |
| Freemason | 15 | 48 | 22 | +26 | New 27: #98 (8), #97 (7), #89 (4) |
| Illuminati | 6 | 8 | 4 | +4 | New 27: #102 (3), #87 (1) |
| Rothschild | 0 | 0 | 0 | 0 | No hits in any of the 102 |
| Rockefeller | 3 | 21 | 5 | +16 | #31 only. New 27: #82 (9), #81 (7) — RETURNS: 5→21 |
| CIA | 4 | 5 | 2 | +3 | New 27: #101 (2), #97 (1) |
| NASA | 9 | 15 | 4 | +11 | New 27: #96 (4), #101 (3), #90 (2) |
| Smithsonian | 2 | 6 | 5 | +1 | #24 only New 27: #88 (1) |
| Silk Road | 13 | 30 | 20 | +10 | #74 (9) — "the silk road ain't over there" New 27: #103 (8), #81 (1), #82 (1) |
| Great Wall | 5 | 8 | 7 | +1 | New 27: #82 (1) |
| Sabbath | 30 | 157 | 152 | +5 | New 27: #95 (4) — 152→157; nearly silent in the new 27 |
| Code | 78 | 602 | 402 | +200 | In ALL 24 new videos; 'KTC' is the community form. New 27: #101 (26), #102 (26), #96 (15) — 402→602 |
| Sword | 62 | 198 | 147 | +51 | v2.0 printed 106; disk-51 is 108 — see Corrections 20 New 27: #106 (8), #105 (7), #96 (5) |
| Scepter | 46 | 119 | 87 | +32 | the emerald scepter: #75 (12), #71 New 27: #102 (6), #99 (4), #100 (3) |
| Knight | 81 | 477 | 361 | +116 | New 27: #83 (30), #92 (22), #99 (8) |
| Romance | 47 | 194 | 154 | +40 | #74 defines it; #71, #73 New 27: #83 (11), #98 (5), #101 (4) |
| Swan | 39 | 220 | 118 | +102 | The Swan Knights run on. New 27: #83 (29), #92 (26), #94 (13) — 118→220 |
| Olmec | 4 | 43 | 43 | 0 | Arc ends at #56 — no new hits |
| Cathar | 10 | 34 | 30 | +4 | New 27: #101 (2), #93 (1), #100 (1) |
| Katai | 38 | 121 | 72 | +49 | New 27: #84 (10), #85 (9), #93 (5) |
| Qumran/Qum | 9 | 16 | 8 | +8 | #60 (1), #65 (1) New 27: #104 (3), #102 (2), #84 (1) |
| Tangu [grep] | 27 | 152 | 136 | +16 | #74 (21), #75 (8) — still the spoken form of Tangut New 27: #83 (4), #81 (3), #85 (3) |
| Tangut | 1 | 1 | 1 | 0 | As spelled, once, in #17 only — no new hits |
| Xia | 2 | 2 | 1 | +1 | as spelled, once, in #53 only New 27: #105 (1) |
| Three Moses | 4 | 9 | 7 | +2 | Arc ends at #49. New 27: #102 (1), #104 (1) — 7→9; still never spoken as a list |
| Fomenko | 14 | 27 | 21 | +6 | Nearly silent: #57 (1), #65 (1). New 27: #82 (3), #85 (1), #87 (1) — returns thinly: 21→27 |
| Scaliger | 5 | 6 | 6 | 0 | No new hits |
| Petavius | 4 | 4 | 4 | 0 | No new hits |
| Sefer/Mitzvot | 2 | 2 | 2 | 0 | Arc ends at #47 — no new hits |
| Aleppo Codex [grep] | 9 | 20 | 19 | +1 | Word pattern 'aleppo' throughout — see Corrections to v3.0, item 1. New 27: #83 (1) |

Note on Aleppo Codex (v4.0): v2.0 reported 10 hits in #49 for the
phrase "Aleppo Codex"; v3.0's table printed that 10 in the v2.0
column while Hits counted the word "aleppo" (19) — a pattern
mismatch between columns (see Corrections to v3.0, item 1). v4.0
uses the word pattern throughout: 20 hits in 9 files (19 in the
75-file set, 1 in #83). The phrase "Aleppo Codex" itself was not
re-counted in v4.0; the word count is the table's figure.

### New vocabulary of the #57–#80 arc (first counted in v3.0)
All counts are direct grep over the 75 files; "new24" is the
contribution of #57–#80 alone.
| Term | Files | Hits | v3.0 | Delta | Concentration |
| Sheba | 59 | 668 | 544 | +124 | #67 (116), #65 (87), #64 (81). New 27: #94 (25), #93 (14), #84 (13) — 544→668; Sheba is Shambhala (#96, #102) |
| Lilith | 8 | 105 | 100 | +5 | ALL in the new 24: #64 (48), #65 (33), #63 (12) New 27: #83 (4), #96 (1) |
| Nebuchadnezzar | 26 | 232 | 181 | +51 | #65 (78), #64 (27) New 27: #99 (12), #102 (11), #96 (9) |
| Afghan | 25 | 407 | 292 | +115 | #72 (145), #77 (49), #75 (42). New 27: #95 (32), #93 (25), #99 (23) — 292→407 |
| Saul | 34 | 160 | 110 | +50 | #72 (45), #75 (12), #77 (10) New 27: #98 (11), #93 (9), #95 (8) |
| Kish | 11 | 65 | 45 | +20 | #72 (33), #77 (7) New 27: #95 (9), #93 (6), #96 (3) |
| Rashid | 7 | 14 | 8 | +6 | #72 (5) New 27: #95 (3), #93 (2), #96 (1) |
| Uriah | 7 | 85 | 69 | +16 | ALL in the new 24: #68 (27), #69 (24), #67 (10) New 27: #103 (13), #82 (3) |
| Bath-Sheba | 19 | 84 | 72 | +12 | #67 (23), #68 (11), #69 (11) New 27: #103 (6), #84 (2), #102 (2) |
| Rusadan | 6 | 21 | 16 | +5 | ALL in the new 24: #67 (11) New 27: #83 (3), #102 (2) |
| Zzyzx | 2 | 38 | 38 | 0 | ALL in the new 24: #79 (23), #78 (15) — no new hits |
| Springer | 2 | 32 | 32 | 0 | ALL in the new 24: #79 (26), #78 (6) — no new hits |
| Hawah | 49 | 246 | 111 | +135 | #66 (21) — captioned 'hawaii' (#75 has 10, not the printed 11). New 27: #104 (23), #96 (21), #100 (14). v3.0 total corrected 116→111 — see Corrections to v3.0, item 2 |
| KTC | 31 | 184 | 141 | +43 | ALL in the new 24: #66 (27), #69 (20), #71 (20). New 27: #91 (6), #104 (5), #84 (4) — 141→184 |
| MHOE | 23 | 37 | 15 | +22 | ALL in the new 24; defined #77 1:06:10. New 27: #91 (3), #102 (3), #104 (3) — 15→37 |
| Joy world | 30 | 81 | 22 | +59 | ALL in the new 24; two-word form of description-era 'JoiWorld'. New 27: #90 (6), #91 (5), #99 (5) — 59 more hits; now 81 in 30 files |
| Meshech | 9 | 50 | 39 | +11 | ALL in the new 24: #58 (19), #59 (7), #68 (6) New 27: #86 (9), #89 (1), #93 (1) |
| Kabul | 6 | 78 | 77 | +1 | ALL in the new 24: #75 (37), #77 (17), #72 (14). New 27: #82 (1) — 77→78; nearly silent |
| Kheeber/Kyber | 11 | 150 | 113 | +37 | ALL in the new 24: #72 (57), #63 (21), #77 (21) New 27: #94 (13), #107 (11), #84 (8) |
| Kuvera | 10 | 25 | 17 | +8 | #63 (6) New 27: #84 (6), #94 (1), #102 (1) |
| Heber | 28 | 65 | 25 | +40 | #63 (7) New 27: #107 (9), #96 (5), #95 (4) |
| Calalus/Kalelus | 24 | 169 | 41 | +128 | ALL in the new 24: #65 (8), #63 (6). New 27: #92 (30), #94 (24), #88 (17) — RETURNS strongly: 41→169 |
| Templar | 71 | 285 | 218 | +67 | #79 (33) — the trial chapters New 27: #83 (10), #102 (10), #98 (8) |
| Japan | 43 | 164 | 114 | +50 | #73 (31), #74 (15), #76 (13) New 27: #84 (13), #82 (10), #83 (7) |
| Cipangu/Kapangu | 5 | 11 | 10 | +1 | ALL in the new 24: #73 (4), #76 (4) New 27: #84 (1) |
| Cathay | 45 | 194 | 108 | +86 | #74 (15), #76 (10), #78 (8), #80 (8) New 27: #81 (19), #85 (10), #82 (8) |
| Church of the East | 8 | 28 | 28 | 0 | ALL 18 in #73 — no new hits |
| Green King | 1 | 15 | 15 | 0 | ALL in #58 — no new hits |
| Magi | 55 | 204 | 139 | +65 | #57 (18) New 27: #102 (12), #96 (11), #101 (11) |
| Suspended animation | 13 | 70 | 39 | +31 | #62 (20) New 27: #91 (14), #104 (10), #99 (3) |
| Marvel | 51 | 162 | 120 | +42 | #62 (27) New 27: #91 (16), #104 (5), #100 (4) |
| Shaper | 36 | 113 | 77 | +36 | #62 (24) New 27: #82 (19), #81 (4), #91 (2) |
| Dante | 2 | 6 | 6 | 0 | ALL in the new 24: #71 (4), #62 (2) — no new hits |
| Grand Canyon | 31 | 92 | 65 | +27 | #72 (11), #68 (9) New 27: #82 (13), #81 (8), #107 (2) |
| Noble image | 39 | 178 | 163 | +15 | #71 (14), #73 (10), #76 (10) New 27: #102 (15) |
| Emerald | 28 | 84 | 65 | +19 | #75 (17), #80 (12), #58 (9) New 27: #102 (4), #105 (4), #98 (3) |
| Fisher King | 8 | 13 | 6 | +7 | ALL in the new 24: #59 (2), #71 (2) New 27: #83 (3), #88 (2), #82 (1) |
| Ananite | 2 | 2 | 2 | 0 | ALL in the new 24: #65 (1), #75 (1) — no new hits |
| Jadaron | 12 | 20 | 12 | +8 | ALL in the new 24: #67 (4), #60 (3) New 27: #102 (3), #81 (1), #96 (1) |
| Rapture | 3 | 3 | 2 | +1 | ALL in the new 24: #58 (1), #73 (1) New 27: #104 (1) |
| Red Jew | 6 | 33 | 32 | +1 | #58 (10), #77 (8), #79 (4); #41 had 9 — v2.0 never counted it. New 27: #99 (1) — 32→33 |
| Saracen | 29 | 117 | 71 | +46 | #74 (8) New 27: #81 (7), #85 (7), #83 (6) |
| Icon | 16 | 25 | 20 | +5 | #80 (8) New 27: #81 (2), #91 (1), #92 (1) |
| Britannica | 11 | 20 | 19 | +1 | #80 (8) New 27: #88 (1) |
| Piri Reis | 1 | 6 | 6 | 0 | ALL in #57 — no new hits |
| Hapgood | 2 | 7 | 5 | +2 | ALL in #57 New 27: #92 (2) |
| Targum | 9 | 29 | 17 | +12 | ALL in the new 24: #57 (6), #64 (3) New 27: #100 (9), #104 (3) |
| Leviathan | 15 | 136 | 47 | +89 | #64 (28). New 27: #98 (56), #100 (14), #97 (7) — 47→136 |
| Lady Hana | 20 | 42 | 27 | +15 | Restated on the word 'hana' — see Corrections to v3.0, item 3. New 27: #83 (4), #99 (4), #102 (2) |
| Shambhala | 32 | 197 | 104 | +93 | #57 (40). New 27: #98 (21), #94 (17), #96 (12) — 104→197 |
| Tanduk | 2 | 6 | 6 | 0 | ALL in the new 24: #74 (5), #68 (1) — no new hits |
| Black Cathay | 4 | 9 | 2 | +7 | ALL in the new 24: #74 (1), #78 (1) New 27: #81 (6), #101 (1) |
| Asherah | 16 | 24 | 8 | +16 | ALL in the new 24: #64 (3) New 27: #93 (3), #88 (2), #96 (2) |
| Esther | 19 | 35 | 30 | +5 | #57 (4), #64 (4) New 27: #102 (2), #81 (1), #90 (1) |
| Meshach | 3 | 7 | 7 | 0 | Restated on 'meshach' — see Corrections to v3.0, item 4. #65 (5); 'meshech' (son of Japheth) is a different word (20 hits in #58) |
| Ashur | 16 | 58 | 27 | +31 | #60 (10) New 27: #93 (25), #95 (3), #96 (2) |
| Ogier | 11 | 30 | 22 | +8 | rendered "olgier"/"oh gear": #71 (15) New 27: #92 (4), #99 (2), #96 (1) |
| Ethel Voynich | 8 | 11 | 8 | +3 | #76 (4) New 27: #96 (1), #104 (1), #105 (1) |
| Book of Jubilees | 4 | 5 | 4 | +1 | #75 (1) New 27: #93 (1) |
| Phoenix | 29 | 77 | 50 | +27 | New 27: #87 (9), #85 (6), #97 (3) |
| Quetzalcoatl | 4 | 28 | 2 | +26 | ALL in #68. New 27: #96 (17), #104 (8), #92 (1) — 2→28; Quetzalcoatl is Joshua (#96 title) |
| Hyborian | 6 | 8 | 8 | 0 | #68 (2) — no new hits |
| Meru | 4 | 5 | 5 | 0 | No new hits |
| Septimus | 2 | 4 | 4 | 0 | ALL in the new 24: #68 (3) — no new hits |

### New vocabulary of the #81–#107 arc (first counted in v4.0)
Terms counted for the first time in v4.0, by direct grep over the 102 files (patterns in the Method note below). 'v3.0' is the 75-file hits; 'Delta' is the contribution of #81–#107 alone. Terms with a v3.0 count are not new to the series — they are new to the tables. Patterns: Harrison `harrison`; Moroni `moroni`; Harmonics `harmonic`; Glaciation `glaciation`; Garland `garland`; Wabash `wabash`; Glaciers `glacier`; Chickasaw `chickasaw`; Tippecanoe `tippecanoe`; Delaware `delaware`; Kiva `\bkiva\b`; Taha `\btaha\b`; Kamehameha `kamehameha`; Indianapolis `indianapolis`; Philippine `philippine`; Shawnee `shawnee`; Gomorrah `gomorrah`; Impersonal `impersonal`; Morgan `morgan`; Orleans `orleans`; Danville `danville`; Davida `davida`; Lazar `lazar` (covers Lazar/Lazarus/Eleazar); Pizarro `pizarro`; Karakawa `karakawa|karanka`; Mercurius `mercurius`; Maroney `maroney`; Amora `\bamora\b`; Gamora `gamora`; Muskogee `muskogee`; Androgyny `androgyny`; Kawada `kawada`; Hibernation `hibernation`; Slytherin `slytherin`; Obi-Wan `obi-wan|obi wan`; Mitochondria `mitochondri`; Tacoma `tacoma`; Kumsay `kumsay`; Tupac `tupac`; Amaru `amaru`; Algiers `algiers`; Cathayan `cathayan`; Black Saracen `black saracen`; Mormon `\bmormon\b`; Nephi `nephi`; Nephite `nephite`; Tecumseh `tecumseh`; Pushmataha `pushmataha|push my taha`; Ishmael `ishmael`; Jaredite `jaredite`; Golden plates `golden plates`; Ice age `ice age`; Little Ice Age `little ice age`; Mecca `\bmecca\b`; Necronomicon `necronomicon`; Mad Arab `mad arab`; Harry Potter `harry potter`; Thoth `\bthoth\b`; Emerald Tablets `emerald tablets`; Baphomet `baphomet`; Tusayan `tusaya` (matches 'Tusaya' and 'Tusayan'); G'birah `g'birah|gabera|gabriela`; Nehushta `nehushta|nahushta`; Sodom `sodom`; Dragon Ball `dragon ball`; Joktan `joktan|jocktan`; Yucatan `yucatan`; Cibola `cibola`; Solstice `solstice`; Mosque `mosque`; Armageddon `armageddon`; Kumisi `kumisi`; Gurkhan `gurkhan`.
| Term | Files | Hits | v3.0 | Delta | Concentration |
|---|---|---|---|---|---|
| Harrison | 9 | 104 | 0 | +104 | THE new-arc name: #86 (46), #89 (28), #88 (11) — two William Harrisons (§25) |
| Moroni | 8 | 91 | 0 | +91 | #97 (40), #96 (27), #102 (17) — Moroni of Moor-Man (§28) |
| Harmonics | 13 | 95 | 1 | +94 | #86 (19), #91 (14), #87 (13) — the holy mountain of harmonics (§26); 1 hit in the 75-file set |
| Glaciation | 9 | 72 | 0 | +72 | #88 (29), #91 (15), #90 (14) — the ice-age arc (§27) |
| Garland | 4 | 51 | 0 | +51 | #86 (33), #88 (9), #87 (5) — the Garland family (§25) |
| Wabash | 10 | 44 | 0 | +44 | #86 (14), #90 (9), #88 (7) |
| Glaciers | 8 | 53 | 1 | +52 | #88 (17), #90 (17), #91 (7); 1 hit in the 75-file set |
| Chickasaw | 12 | 44 | 0 | +44 | #90 (11), #86 (9), #82 (5) |
| Tippecanoe | 9 | 37 | 0 | +37 | #86 (11), #85 (5), #89 (5) — the 1811 battle (§25) |
| Delaware | 7 | 42 | 0 | +42 | #88 (20), #90 (8), #89 (7) — the Delaware Moors |
| Kiva | 3 | 33 | 0 | +33 | #84 (30), #100 (2), #81 (1) — Kiva is Khiva is Khyber (§30) |
| Taha | 7 | 34 | 0 | +34 | #86 (10), #87 (8), #89 (6) — Pushmataha, 'push my taha' |
| Kamehameha | 4 | 28 | 0 | +28 | #103 (14), #92 (12) — the Hawaiian king in the Georgia arc |
| Indianapolis | 10 | 28 | 0 | +28 | #88 (8), #86 (4), #91 (4) — Mecca near Indianapolis (§26) |
| Philippine | 17 | 83 | 3 | +80 | #92 (33), #85 (13), #86 (12); 3 hits in the 75-file set |
| Shawnee | 7 | 36 | 0 | +36 | #90 (15), #86 (13), #88 (4) |
| Gomorrah | 6 | 23 | 0 | +23 | #95 (11), #96 (7), #99 (2) — Sodom and Gomorrah destroyed by dragon fire (§30) |
| Impersonal | 7 | 21 | 0 | +21 | #91 (9), #101 (5), #82 (2) — 'impersonal nature' (#98 title) |
| Morgan | 5 | 23 | 1 | +22 | #86 (13), #88 (7); 1 hit in the 75-file set |
| Orleans | 6 | 20 | 0 | +20 | #100 (12), #102 (4) — Greater New Orleans (§30) |
| Danville | 4 | 16 | 0 | +16 | #87 (6), #86 (4), #88 (4) — Phineas and Ferb's Danville (§29) |
| Davida | 10 | 22 | 1 | +21 | #83 (8), #82 (3), #88 (3) — the female title of David (§31); 1 hit in the 75-file set |
| Lazar | 5 | 32 | 5 | +27 | #103 (19), #96 (4), #97 (3) — 'from kazaar to lazar to eleazar' (#103, 24:30); covers Lazar/Lazarus/Eleazar; 5 hits in the 75-file set |
| Pizarro | 2 | 17 | 0 | +17 | #105 (15), #85 (2) — 1533, Francisco Pizarro (§30) |
| Karakawa | 1 | 23 | 0 | +23 | The Karankawa of the title's 'KARANKA-HAWAH' (#100) — pattern covers 'karakawa' and 'karanka' |
| Mercurius | 6 | 17 | 0 | +17 | #92 (10), #91 (3) — Mercurius the dragon |
| Maroney | 3 | 15 | 0 | +15 | #97 (8), #102 (5), #96 (2) — Captain Maroney = Moroni (§28) |
| Amora | 3 | 13 | 0 | +13 | #95 (9), #96 (3) — 'the real name is amor' (#93, 1:56:55) |
| Gamora | 4 | 13 | 0 | +13 | #95 (8), #93 (2), #96 (2) — Gamora is Amor |
| Muskogee | 5 | 13 | 0 | +13 | #88 (6), #86 (4) — 'muskogee muscovy my skull' (#86, 52:57) |
| Androgyny | 6 | 12 | 0 | +12 | #91 (6), #96 (2) — the androgynous David |
| Kawada | 5 | 11 | 0 | +11 | #96 (5), #92 (3) — Kitsa Kawada, the Toltec JC |
| Hibernation | 2 | 10 | 0 | +10 | #91 (9), #92 (1) — hibernation as suspended animation |
| Slytherin | 3 | 13 | 0 | +13 | #96 (7), #97 (3), #98 (3) — Salazar Slytherin, 'a real historical figure' (§29) |
| Obi-Wan | 1 | 11 | 0 | +11 | ALL in #86 (11) — Obi-Wang Khan-Obi (§29) |
| Mitochondria | 4 | 19 | 0 | +19 | #82 (8), #88 (8) — mitochondria as the Davidic line |
| Tacoma | 7 | 11 | 0 | +11 | #86 (3), #87 (2), #100 (2) — 'tacoma say' for Tecumseh |
| Kumsay | 6 | 18 | 0 | +18 | #86 (6), #90 (4), #88 (3) — 'kumsay'/'takumsay' for Tecumseh |
| Tupac | 8 | 43 | 6 | +37 | #105 (32), #90 (2) — Tupac Amaru (§30); 6 hits in the 75-file set |
| Amaru | 18 | 26 | 10 | +16 | #105 (5), #86 (3), #91 (2); 10 hits in the 75-file set |
| Algiers | 6 | 58 | 6 | +52 | #100 (42), #102 (6), #94 (3) — Algiers in America (§30); 6 hits in the 75-file set |
| Cathayan | 2 | 5 | 0 | +5 | #106 (3), #81 (2) — 'black cathayans' (#81, 1:23:31) |
| Black Saracen | 3 | 8 | 0 | +8 | #81 (5), #84 (2), #101 (1) — 'the black saracens who are also called ethiopians' (#81, 1:28:21) |
| Mormon | 11 | 54 | 3 | +51 | #96 (27), #97 (7), #102 (6) — the Mormon arc (§28); 3 hits in the 75-file set |
| Nephi | 8 | 18 | 5 | +13 | #96 (5), #97 (3), #102 (3); 5 hits in the 75-file set |
| Nephite | 4 | 11 | 0 | +11 | #96 (5), #102 (3), #97 (2) — the Nephites (§28) |
| Tecumseh | 14 | 54 | 4 | +50 | #86 (11), #90 (11), #89 (10) — Tecumseh the Prophet's brother (§25); 4 hits in the 75-file set |
| Pushmataha | 7 | 26 | 0 | +26 | #86 (8), #87 (6), #89 (4) — Pushmataha, 'push my taha' |
| Ishmael | 29 | 211 | 21 | +190 | #88 (46), #93 (28), #94 (17) — Ishmael explodes: 21→211 |
| Jaredite | 1 | 1 | 0 | +1 | #96 (1) — one hit, in the Book of Mormon reading |
| Golden plates | 3 | 4 | 0 | +4 | #97 (2), #96 (1), #102 (1) — the plates Joseph Smith received |
| Ice age | 15 | 185 | 0 | +185 | #91 (39), #88 (32), #95 (32) — 'these treaties cause an ice age' (#91, 0:02) |
| Little Ice Age | 11 | 78 | 0 | +78 | #88 (23), #95 (16), #90 (9) — the Little Ice Age froze Antarctica |
| Mecca | 24 | 63 | 19 | +44 | #86 (11), #88 (7), #93 (4) — Mecca in Indiana (§26); 19 hits in the 75-file set |
| Necronomicon | 5 | 16 | 2 | +14 | #96 (7), #97 (5) — the Simon Necronomicon (§29); 2 hits in the 75-file set |
| Mad Arab | 6 | 23 | 1 | +22 | #97 (7), #98 (7), #96 (6) — 'The Mad Arab' (§29); 1 hit in the 75-file set |
| Harry Potter | 4 | 11 | 1 | +10 | #97 (7), #96 (2), #98 (1) — 'real life harry potter stuff' (§29); 1 hit in the 75-file set |
| Thoth | 22 | 42 | 13 | +29 | #93 (8), #98 (7), #92 (4) — Thoth and the Emerald Tablets (§26); 13 hits in the 75-file set |
| Emerald Tablets | 3 | 4 | 0 | +4 | #98 (2), #91 (1), #93 (1) — the 'slave vibration' (§26) |
| Baphomet | 2 | 7 | 0 | +7 | #91 (6), #101 (1) |
| Tusayan | 3 | 5 | 0 | +5 | #82 (3), #83 (1), #86 (1) — spoken 'Tusaya'; 'Tusayan' as spelled is 0 |
| G'birah | 1 | 4 | 0 | +4 | ALL in #83 (4) — spoken 'gabera/gabriela'; 'G'birah' as spelled is 0 |
| Nehushta | 4 | 16 | 2 | +14 | #83 (10), #82 (4) — spoken 'Nahushta/Nahushtan'; 'Nehushta' as spelled is 0; 2 hits in the 75-file set (#66, #68) |
| Sodom | 11 | 47 | 3 | +44 | #95 (18), #96 (18) — Sodom and Gomorrah-Amorah (§30); 3 hits in the 75-file set |
| Dragon Ball | 4 | 13 | 2 | +11 | #103 (8), #101 (2), #92 (1) — Dragon Ball Z (§29); 2 hits in the 75-file set |
| Joktan | 9 | 30 | 2 | +28 | #93 (11), #94 (4), #99 (4) — Joktan is Yucatan is Khatan (§30); 2 hits in the 75-file set |
| Yucatan | 13 | 45 | 5 | +40 | #93 (18), #94 (6), #99 (5); 5 hits in the 75-file set |
| Cibola | 11 | 20 | 16 | +4 | One hit each in four files (#94, #96, #105, #107); 16 hits in the 75-file set |
| Solstice | 1 | 3 | 0 | +3 | ALL in #82 (3) — leaves the zero list |
| Mosque | 2 | 2 | 0 | +2 | #91 (1), #104 (1) — leaves the zero list |
| Armageddon | 1 | 1 | 0 | +1 | #92 (1) — leaves the zero list |
| Kumisi | 3 | 4 | 0 | +4 | #96 (2), #83 (1), #102 (1) — leaves the zero list (as spelled 'kumisi') |
| Gurkhan | 3 | 9 | 0 | +9 | #84 (7), #93 (1), #94 (1) — 'garkin gurkhan' (#93, 51:47); leaves the zero list |

### Absent from the spoken transcripts (0 hits in all 102)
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
  gurkhan", #93, 51:47).

### Chapter-title inventory (2,790 headings, 2,625 distinct)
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
David's return.

## What the transcripts actually say — the channel's thesis (channel claims, quoted)

The series' own question, stated in #43's opening: "who is Preston
jaw is he David is he Joshua is he Jesse is he Moshe is he
Melchisedec" (#43, 0:01–0:22, https://www.youtube.com/watch?v=l9I66MytixQ).
The investigation is an identity hunt: one figure under many names.
#44–#56 keep asking it and keep adding names to the list — Daniel,
Anan, Killya, Jesse, Elijah, John the Baptist. #57–#80 keep asking
it and add Sheba, Lilith, Tamar, Afghan, the Green King, the Magi.
#81–#107 keep asking it and add Harrison, Tecumseh, Moroni, Tupac
Amaru, David Reubeni — and the question itself changes in #104:
"will david come back reincarnated or did david ever leave"
(#104, 5:02).

### 1. The identity chain: Prester John = King David = the Great Khan
- #7 opens on it: "just cuz they put you back in 750 BC we ain't
  going to find you in 1100" (#7, 0:18,
  https://www.youtube.com/watch?v=k4ZPjIScjiE) — the channel's
  chronology-collapse claim, that the same king is hidden across
  centuries by invented timelines.
- #8: "this is a letter from prestor John AKA King David in 1165"
  (#8, 34:02, https://www.youtube.com/watch?v=16G_se-EqBo).
- #13, ch. 4 is titled "Prester John is Genghis Khan" (43:30), and
  the spoken text runs the Alexander parallel: "Alexander... was the
  first to unite the legend of the Holy Grail with the history of
  pror John" (#13, 16:27, https://www.youtube.com/watch?v=jjfVokGNLaw).
- #36: "they keep calling him King David and now we know Genghis
  Khan started calling himself King David" (#36, 35:34,
  https://www.youtube.com/watch?v=OQZv08jUIwc); "this particular one
  is talking about Genghis Khan and how he called himself King David"
  (#36, 36:10).
- #9 floats a further identity: "pror John might be King Solomon"
  (#9, 31:41, https://www.youtube.com/watch?v=T-4kKMhmMJo).
- #15: "Alexander... Lion of Judah King of Kings... they're calling
  him David So this King David they're also calling Alexander" (#15,
  18:32–18:41, https://www.youtube.com/watch?v=39h8IeGVEkg).
- #28: "talking Arthur you're talking President John you're talking
  King David" (#28, 5:48, https://www.youtube.com/watch?v=Dl3DLMxN3RA);
  "Merlin is Moses author is King David" (#28, 3:30).
- #23's close: "Moses Wan khong also known as prestor John also known
  as prestor John Emperor delos alinos" (#23, 1:44:46,
  https://www.youtube.com/watch?v=VZg6Tq3ie4w) — Wang Khan = Moses =
  Prester John.
- #40: "King Arthur... Camelot" is "false genealogy" and the real
  Arthur is David (#40, 1:26:01–1:26:42,
  https://www.youtube.com/watch?v=SZh2ApSc9HY).
- **Internal contradiction, recorded not resolved:** #31 says both
  "Parzival becomes the spiritual son of Prester John" (#31, 1:09:22)
  and "Prester John is the son of Parzival in the Dutch Lancelot"
  (#31, 1:09:31, https://www.youtube.com/watch?v=MXct2n5mNCg).
  The chain cannot hold in both directions at once.
- **v2.0 — the chain extends in #44–#56:** #49: "yeah King
  Charlemagne the great who also called himself David it's one big
  happy" (#49, 15:40, https://www.youtube.com/watch?v=rM0PrOQxo48);
  #53: "the title David now you got it Genghis Khan calling himself
  King David after that" (#53, 18:27,
  https://www.youtube.com/watch?v=6WpBjxgYius); #51: "if Daniel is
  the son of David he's a David Solomon's are David" (#51, 12:47,
  https://www.youtube.com/watch?v=sYwkR9rvJyg) — "David" becomes a
  title any son in the line can hold; #47: "David it started with
  Jesse right Jesse yesi Isa who's also a pressor John David's dad
  is" (#47, 1:26:20,
  https://www.youtube.com/watch?v=2hEnSsOILrg); #50 floats "think
  Joshua is the son of David" (#50, 26:21,
  https://www.youtube.com/watch?v=qW6BDCe00vU); #55: "Genghis Khan
  uh becomes press teacher he becomes king day" (#55, 1:09:49,
  https://www.youtube.com/watch?v=oqFJF6uLsOI).
- **v3.0 — the chain extends in #57–#80, and "David" gets denser
  than ever:** "David" adds 1,799 hits (3,736 total), with #67 alone
  contributing 258 — the densest David video in the series. #57:
  "and this David King Reuben is the exact same person is Roger here
  raja chola ii" (#57, 2:53:25,
  https://www.youtube.com/watch?v=Ld6Yck9wLaw) — David = Reuben =
  Roger/Raja Chola II. #67: "david his mother is rusadan" (#67,
  1:23:13, https://www.youtube.com/watch?v=aR3WmXwLKb8). #69: "king
  david is innocent of murder" (#69, 2:22:25,
  https://www.youtube.com/watch?v=Nt3AYn1CXTs) — David "the
  Innocent". #71: "King David and Prester John" is ch. 56 (2:04:39).
  The chain now runs through the queens too: Sheba, Tamar and
  Rusadan are David's mother, wife and line (section 17).

### 2. The 1165 Letter is the load-bearing document
- #8, ch. 9 "The 1165 letter" and ch. 11 "The hoax letter": "the
  letter was written from prester John to Emperor uel Comm menus of
  the Byzantine Empire" (#8, 26:16); "The Letter... letter of King
  David 1165" (#8, 52:49). The channel itself raises the forgery
  possibility: "it could have been a clever fabrication just
  literature it could have just just been written as a hoax
  regardless of the who the how the why" (#8, 34:51).
- #1 ch. 9 reads the Letter's contents at length: "John claims to
  have exceeded all me in riches virtue and power" (#1, 1:31:16);
  "72 Kings pay tribute to him" (#1, 1:32:59); "13,000 men eat at
  his table every day" (#1, 1:32:59) — then later in the same video
  "30,000 men ate at prestor John's table every day" (#1, 1:49:27).
  The two figures come from different recensions of the Letter; the
  channel reads both without noting the difference.
- #1 also reads the Letter's palace: "the table itself is made of
  emerald supported by legs of amethyst... the place built after the
  pattern of one erected fo gavor gundor by the Apostle Thomas" (#1,
  1:49:51–1:50:07).
- **v2.0 — the Letter stays load-bearing in #44–#56:** #45: "this
  pressure John letter Dillon with his Fountain of Youth is 1165
  Genghis Khan Wars supposedly was" (#45, 53:43); #55 reads the
  emerald-scepter passage again: "have such wealth that he used a
  scepter of solid emerald" (#55, 1:53:51).
- **v3.0 — the Letter is read again, whole, in #70:** the shortest
  video in the set (45 minutes) is a reading of the Letter's stones
  passage: "so let's belly flop right here in the interpolation e of
  the presta john letter" (#70, 2:23,
  https://www.youtube.com/watch?v=tiNmEDHcJUg); "precious stones my
  this the president john letter 11 65 let's go our serenity abounds
  in gold and silver" (#70, 17:30). #70 also reads the river-of-
  stones passage: "truly beyond the river of stones are the 10
  tribes of jews" (#70, 15:06). #75 reads the Letter's foundation
  stone and pillars: "the world has a foundation stone" (#75,
  24:28); "hugh said that he wielded an emerald scepter" (#75,
  3:00:39, https://www.youtube.com/watch?v=hATIw-depPg). The Letter
  is still the load-bearing document at #80.

### 3. The Three Indias are the Americas
- #1: "prestor John must be related to these Indies these Americas"
  (#1, 1:07:23); "the land of the Indies and of the land of prester
  John" (#1, 1:07:41). "prestor John had not originally been placed
  in Africa at all" (#1, 1:12:28).
- #21: Columbus "wasn't looking for India as you know it. He
  considered the three indas" (#21, 10:21–10:28,
  https://www.youtube.com/watch?v=zA_CauW__Ug); "Prester John... is
  absent postc colombian post Columbus of any discussion... Why is
  that?" (#21, 12:16–12:25).
- #18: "looking for paradise. He was looking for Pre John. He was
  looking for the Israelite king across the river" (#18, 25:04);
  "the river Euphrates in America" (#18, 21:14–21:21).
- #42 equates the biblical Arnon with the Anian: "you see this ante
  on and Arnon sort of switch" (#42, 5:24,
  https://www.youtube.com/watch?v=Xt5CYelKLr8); the title's claim is
  "Anion = Arnon River", the Kingdom of Anian in Peru.
- #43: "Cibola... Seven Cities of Cibola" (#43, 1:37:27); "Quivira
  located on the other side of the Great Plains" (#43, 1:39:28);
  "Anan Ben David" in Quivira (#43, 1:46:33).
- **v2.0 — the Americas strand continues:** #44: "Deuteronomy it's
  the river arnon does that make sense in numbers it's the Amazon
  but in Deuteronomy stammers" (#44, 29:51,
  https://www.youtube.com/watch?v=yDEcXBXeiZ0) — the Arnon is now
  also the Amazon; #44: "in the kingdom of Mexico set off on a
  search of corvara a fabled city of gold" (#44, 54:07) — the
  Seven Cities search, with Etzanoa discussed as the city of gold
  but never named aloud; #45: "we're about to get he loves try the
  promised land the three India's is the ruler of Atlantica scepter
  mania Seven" (#45, 49:00) — Septimania joins the Three Indias as
  a promised-land kingdom; #46, ch. 26 "The three Indies" (2:00:21).
- **v3.0 — the Americas strand is now read off the maps:** #78:
  "will the real asia please stand up because i see america but i
  don't see north america i see india superior" (#78, 31:54,
  https://www.youtube.com/watch?v=1rDr6ct0HzE); "i see cathay i see
  mexico i see india superior prestige" (#78, 32:04); "black cathay
  as they call him these nagas in india superior" (#78, 32:49).
  #74: "which meant black cathay or these melanated tribes of the
  promised land right here in asia or india superior" (#74, 1:02:49,
  https://www.youtube.com/watch?v=MPh7h3S1qI4). #68, ch. 33–34 "The
  three Indias" / "The three Indias civil war" (2:15:21 / 2:20:20) —
  the Three Indias are now at war with each other. #63: "so sibola
  is interchangeable with kalelus they talk roman jewish colonies
  we're talking hebrew" (#63, 2:22:13,
  https://www.youtube.com/watch?v=oIPiupaTLAk) — Cibola = Calalus,
  a Roman-Jewish colony. #65: "kalelus means promised land" (#65,
  1:57:48, https://www.youtube.com/watch?v=xrHSgSncWV8).

### 4. The Sambatyon and the Lost Tribes (the Eldad ha-Dani strand)
- #4, read in full, is the channel reading a scholarly account of
  Eldad ha-Dani and the Sambatyon almost verbatim, then spinning it:
  the river "rose during the six days and rest on the Shabbat" (#4,
  0:33); "locating the river in Ethiopia or Kush" (#4, 1:43); "the
  tribe of Moses... Moses is mosaka mosak" (#4, 2:25); "yanis is
  simply a Hebrew word that means fleeing" (#4, 4:10); then the
  channel's turn: "isn't presbyter priest a likely notion to have
  emerged out of the legend of the tribe of Levites" (#4, 5:08);
  "whoa It's priest Johnna levite" (#4, 5:15); "2 and a half
  millenniums ago King Salon... exiled the last 10 tribes the date
  was 556 BC so they say" (#4, 5:24–5:33).
- #4's close states the series' framing of the whole figure: "if
  there is indeed a Jewish identity buried in Legend personality of
  President John then he is a significant symbol... of the judeo
  Christian relationship of the Middle Ages but also of the peculiar
  complexities of the emerging racial complexities and consciousness
  of the Renaissance" (#4, 7:52–8:08).
- #27: "the entire nation once [called Mosoch]" (#27, 10:54, from
  Josephus, *Antiquities*); "mosak... is Moses" (#22, 1:29:59);
  "kesar is mosak is mosaka it's Moses" (#22, 1:28:16).
- #25: "the Dead Sea Scrolls of prestor John" (#25, 1:12:53).
- **v2.0 — the Sambatyon goes quiet, the Lost Tribes do not:**
  "Sambatyon" variants stop entirely after #42 (0 hits in #44–#56),
  and the river is not named in the new 13. "Lost Tribes" adds 24
  hits (105 total). The strand's energy moves into the Daniel/code
  arc (section 10) and into Josephus: #53 reads Josephus on the ten
  tribes at length (ch. 26–27, 37–38; 23 "Josephus" hits, the most
  in any video).
- **v3.0 — CORRECTION: the Sambatyon RETURNS, as the series' stated
  goal.** "Sambatyon" variants add 21 hits in the new 24 (#58: 8,
  #77: 6, #76: 4, #59: 2, #73: 1). #58 closes on it: "fifty seven
  and together we are searching for the sambanyan" (#58, 3:26:39,
  https://www.youtube.com/watch?v=oUJt2Dgy-Ps). #58 reads a second
  source on the river: "the gentile pliny so here's another source
  on the sabbath river" (#58, 2:13:18); "once they have called it
  the seb sabbatical river" (#58, 2:12:50). #77: "we've been talking
  about this sabbath river since presta john 3.5" (#77, 2:17:28,
  https://www.youtube.com/watch?v=rOsjZHT_ib8); "this sabbatical
  river plays heavy places where now they are hidden away" (#77,
  2:15:59). "Lost Tribes" adds 116 hits (221 total). The strand's
  energy now runs through the Red Jews (section 19) and the Afghan
  genealogy (section 18).

### 5. The hijack / chronology frame
- #7: "they invented these timelines" (#7, 10:06); "the creators of
  modern chronology namely scaller and pavus" [Scaliger and Petavius]
  (#7, 14:18); "the Russian scientists that have put the chronology
  all back together again" (#7, 15:42) — i.e. Fomenko; #13 ch. 7 is
  "Fomenko's Chronology Method" (1:01:03), though the name Fomenko is
  never spoken in #13's captions. "1,00 years shifts of time
  projections duplicates Phantoms" (#13, 1:13:31).
- #1: "750 BC is really 1200s" (#1, 1:28:58).
- #6, ch. 23 "Legal hijack of 1871": "the date is February 21st 1871
  and the 41st Congress... the act of 1871 was passed... this Act
  formed the corporation" (#6, 1:12:08–1:14:32).
- #1 reads *Dum Diversas* at length: "to invade search out capture
  Vanquish and subdue all sarasins black people dark people and
  pagans" (#1, 1:38:21–1:38:46); "to reduce their persons the Negro
  the Indios to Perpetual slavery" (#1, 1:47:23–1:47:32).
- The channel's own word for the whole project, repeated across the
  transcripts: "hijack" — histories, identities, and scriptures were
  hijacked; the investigation is a recovery. #6 ch. 9 is "Hijacked
  history" (20:08).
- **v2.0 — Fomenko is now spoken by name, often:** 19 hits in 8
  files, all from #38 onward except one: #46: "Anatoly Fomenko true
  chronology" (#46, 7:33); #53: "also connected with the chronology
  of Anatoly Fomenko and Navasky" (#53, 1:22:00) — "Navasky" is
  Nosovsky, Fomenko's collaborator, named for the first time; #54:
  "Charlemagne back to the Anatoly Fomenko Recon phantoms and
  duplications" (#54, 28:32). "Phantom"/"duplicates" language runs
  through all 13 new videos (e.g. #47 ch. 20 "Phantoms and
  duplicates", #50 ch. 4, #46 ch. 25 "The phantom chronology").
- **v3.0 — the chronology-method strand goes nearly silent:**
  Fomenko adds 2 hits in the new 24 (#57: 1, #65: 1); Scaliger and
  Petavius add 0. The "phantom"/"duplicates" vocabulary continues
  (e.g. #61 ch. 1 "The chronological investigation", #67 ch. 11
  "Typology and phantoms", #79 ch. 2 "Chronological shifts", ch. 113
  "The timeline contradiction"), but the named method drops out.
  The hijack frame itself does not: #73 ch. 12 "Hijacking of
  history" (16:55), #79 ch. 23 "Distinguishing the hijack" (33:33),
  ch. 64 "Hijacked royalty" (1:54:50), #80 ch. 11 "Refuting False
  Unity Narratives" (30:23) and ch. 15 "Cartography and Historical
  Erasure" (52:11).

### 6. The copper-colored Americans (Webster 1828 strand)
- #30: "the 1828 Noah Webster dictionary the definition of an
  American is a native of America or rigidly apply to the original"
  (#30, 28:37, https://www.youtube.com/watch?v=IJNyrQEZwNM) — the
  caption cuts off mid-definition.
- #38, reading pp. 166–167 of an unidentified book: "the copper color
  race of America... that race which extended throughout the length
  and breadth of the land of America" (#38, 31:34–31:42); "copper
  color indians that is the true Americans Negro who were the lost
  tribes of Israel" (#38, 32:23–32:38,
  https://www.youtube.com/watch?v=4e7eioqefnQ).
- #37: "American in 1828 is the copper color race is found here"
  (#37, 20:20, https://www.youtube.com/watch?v=rtquNy5mnZA).
- #26: "the Fountain of Youth is right here in America the promised
  land" (#26, 17:56).
- **v2.0 — the strand continues at full strength:** "Copper" adds
  45 hits (180 total), led by #44 (19, ch. 16 "Copper-colored
  races"); #44: "even though they know would be a black Christ
  right feet of bronze" (#44, 52:45); #55: "a black man discover the
  Fountain of Youth and why is it that they just started looking
  over here in America for the Fountain of Youth in the last 500
  years" (#55, 10:46–10:54); #55, ch. 9 "Mongolian blue spots and
  melanin" (1:03:01) — the melanin/body-mark strand, first in #55.
- **v3.0 — the strand gets its etymology:** #63: "we derived our
  word copper from kuvera's name eventually the nagas" (#63,
  1:26:59, https://www.youtube.com/watch?v=oIPiupaTLAk); "so they
  derive the word copper from kuvera or keever they say the
  bulgarian king" (#63, 1:55:53). "Copper" adds 128 hits (308
  total). #77: "red ruddy copper colored khan the red jewels are
  best known from classic yiddish writing" (#77, 3:09:17,
  https://www.youtube.com/watch?v=rOsjZHT_ib8) — the copper-colored
  people are now also the Red Jews. #78: "black cathay as they call
  him these nagas in india superior" (#78, 32:49).

### 7. The dragon arc (#28–#43) — a late-series turn, now revised twice
- Dragons are nearly absent from #1–#27 (6 segment-hits total) and
  dominate #28–#43 (649 of 655 hits). #30: "Phineas is the last
  great dragon still alive today" (#30, 1:21); "Fort Triion Park Zoo
  in upper Manhattan is home to Phineas, a 140-year-old Aadian green
  dragon" (#31, 7:34–7:43); "In 1972, the newly formed World Dragon
  Fund used Phenas as their poster dragon... Templeton Dragon Fund
  currently trading on the New York Stock Exchange under TDF. You
  look it up." (#31, 17:40–17:47).
- #31's equation: "Pster is meteor. Meteor is dragon." (#31, 14:29);
  "You look up prester like Prester John in the 1828 Webster
  dictionary. What do you get again? Meteors." (#31, 1:16:48–1:16:58).
- #32: "Atlantis... Francis Bacon's posthumous work New Atlantis"
  (#32, 1:03:27); "Donnelly's Atlantis the answers moving a world"
  (#32, 1:04:08); "Koba... barnable... pan" (#32, 1:12:12–1:16:20).
- #33: "don't you know that dragons live in either Antarctica or
  near volcanoes" (#33, 3:12); "why did Admiral Richard Byrd get his
  ass kicked" (#33, 4:16); "operation Highjump... this is a military
  mission and it was fully funded by the US Navy" (#33, 5:07);
  "wakandan vibranium absorbs vibratory or kinetic energy" (#33,
  46:24–46:35); "Antarctica known as anti metal" (#33, 50:33).
- #34: "these dragons are like cows amongst you Nagas" (#34, 34:16);
  "the cintamani stone" (#34, 20:27); "mount Roraima or tree Roraima"
  (#34, 41:45); "Dragon Ball Z situation an advanced transformation"
  (#34, 1:22:33).
- #35: the Voynich manuscript "is a 15th century [text] written in
  encrypted hebrew over 600 years old" (#35, 29:05); "Presta John
  was Raja... raja chola ii" (#35, 2:48).
- #43: dragons in South America — "an aquatic dinosaur... 35 feet
  long in the swampy area" (#43, 1:17:12–1:17:18).
- **v2.0 — the dragon arc cools but does not end:** #44–#56 add 86
  "dragon" hits (741 total), spread thinly across all 13 videos
  (~6.6/video vs ~40/video in #28–#43). 14 of the 86 are not the
  creature at all: 8 are "dragon sponsors" — the channel's supporter
  tier ("copper dragons silver dragon or gold", #44, 5:27) — and 6
  are "dragonfly perspective", the channel's idiom for a viewpoint
  (e.g. #52, 40:43; #55, 19:39). The literal dragon survives mainly
  as background: #50 (15 hits, "the last number image they caught
  our dragons", 5:01), #45 (13, "a whole lot like a dragon to me he
  opened glowing coals blazed forth", 24:59), #44 (12). Phineas is
  never named again after #32. Vibranium is never named again after
  #33. The arc's peak is behind the series; its vocabulary lingers.
- **v3.0 — CORRECTION: the dragon arc REIGNITES.** #57–#80 add 398
  "dragon" hits (1,139 total), ~16.6/video — back at #28–#43
  levels in several videos (#66: 34, #64: 33, #70: 30, #74: 30).
  "Naga" adds 631 hits (805 total) and is now the dominant dragon
  vocabulary: #61 (61), #63 (56), #76 (52). #70 is a whole video
  of dragons: "The Prester's Five Magical Stones and His Cavern of
  'Infinite Thousands' of DRAGONS" — "infinite thousands" against
  #30's "Phineas is the last great dragon still alive today": the
  two claims sit in direct tension (see Claims ledger). #71: "more
  of a Dragon than Human Being" (title). #74 gives the etymology:
  "they call it the kundalini rising we say the dragon the dragon
  etymology just means to see" (#74, 33:14,
  https://www.youtube.com/watch?v=MPh7h3S1qI4); "then we're talking
  the burning ones the fiery looking" (#74, 33:31). Phineas DOES
  return, thinly (5 hits: #61, #62, #69, #70, #79): "we might have
  to free phineas huh is that what you say do they move phineas"
  (#79, 1:18:47, https://www.youtube.com/watch?v=QX8MDtPLBiU).
  Vibranium still never returns (0 new hits). [v4.0: Koba DOES return — 4 hits in #99; see Corrections to v3.0, item 7.]

- **v4.0 — the dragon arc reignites again.** "Dragon" adds 969 hits
  in the new 27 (1,139→2,108), ~35.9 per video, and "Naga" adds 726
  (805→1,531). #98 alone has 116 dragon hits — the second-highest
  of any video in the series after #32's 146 — and #83 has 83. The
  dragon is now "impersonal nature" (#98's title) as well as a
  living animal: the arc is at full strength, not cooling. #102
  opens the 100th installment on it: "dragons dragons on the wall
  we did it again" (0:07).

### 8. Georgia, Chola, and the Eastern kings
- #14: "three ancient Tamil Empires... chera Chola and pandia"
  (#14, 11:02); "Rajadhiraja Chola II" is named as Prester John in
  #35 (see above).
- #19's title names "Exilarch David VI Soslan of Georgia, Benjamin
  of Tudela", but neither name is spoken in #19's captions; what IS
  spoken: "Georgia exilarch David King David of Babylon during the
  Babylonian captivity" (#19, 1:01:34) and "the tribes were in South
  America" (#19, 1:38:58).
- #34: "the beautiful sister who reigned as the Queen of Georgia
  1184 for 1213" (#34, 12:59) — Tamar.
- #41: "Malabar was divided into white and black Jews" (#41, 30:06);
  "the Chronicles of Malabar" is the source read aloud (#41, 8:49).
- #39, ch. 10 "Connecting Khan and Cohen": "say Cohen as their
  Jewish priest you see how they changed the kind to a calling"
  (#39, 24:01); "the Kenites are not the Canaanites the kid Knights
  are possibly from Cain" (#39, 1:41:15).
- #17's title names "Zarathustrian King Gushtasp, Wang Khan, Letter
  of Monte Corvino", but none of those names is spoken in #17's
  captions; what is spoken: "Wang Kong... father of gasan" (#17,
  1:08:01) and the channel's term "ISU": "Prophet ISU but this
  predates this hijacked version" (#17, 8:35); "there is a yesu and
  ISU" (#17, 26:49).
- **v2.0 — Georgia peaks again, Chola is series-wide:** "Georgia"
  adds 134 hits (330 total), led by #50 (49, ch. 3 "Ancient
  geography of Georgia") and #56 (33); #48 is the Georgia video
  ("Kingdom of Georgia, Georgiy, Ghenghis Gurkhan | Bagratuni
  Dynasty"), and it names the Bagratuni dynasty once, spoken:
  "dynasty the bagratuni in the island in the Kingdom of" (#47,
  1:27:04 — in #47, not #48). "Chola" is now counted for the first
  time: 256 hits in 47 of 51 files — it was never a late topic, it
  was always there (#14: 34, #13: 15, #10: 13), and it peaks again
  in #56 (36, "Raja Raja Chola II", the spoken form of the title's
  "Rajadhiraja Jadaron").
- **v3.0 — Georgia is now Tamar's kingdom, and the exilarchs return
  under a new spelling:** "Georgia" adds 171 hits (501 total).
  #68 is the exilarch video ("Meskh, Meshekh, Mosokh and Hebrew
  Exilarchs of Georgia & Babylon"), but the exilarchs are spoken as
  "meshech" (39 hits, all in the new 24) and "exile arks": "about
  the exile arks about to unite and collect the jews to collect his
  nagas who live in the mountains of" (#68, 24:06,
  https://www.youtube.com/watch?v=suL2NTBRFTo). "Jadaron" is now
  spoken as spelled (12 hits, 6 files): "jadaron presterjah" (#67,
  1:28:51, https://www.youtube.com/watch?v=aR3WmXwLKb8); "presto
  john was roger roger chola the second jadaron" (#60, 1:58:39,
  https://www.youtube.com/watch?v=vthTNWjK6sA). "Bagrationi" is
  spoken once, as "bagrats": "the georgian kings georgian feudal
  family of bragging toning the bagrats play" (#68, 45:16). #67
  ties Georgia to the queens: "queen tamar ii is bathsheba" (#67,
  46:23); "david his mother is rusadan" (#67, 1:23:13).

### 9. The 1122 Patriarch of the Indians (#37)
- "calling himself John patriarch of the Indians appeared in Rome
  and narrated before Pope colleagues Callixtus ii" (#37, 12:02);
  "remember how he started it in 1122 a mysterious man calling
  himself John patriarch of the Indians" (#37, 19:39).
- #37 also reads the Letter's self-description: "the city which we
  are in charge of by the Lord's grant... the mistress of the Indian
  Kingdom" (#37, 49:29–50:45, via interpreter).
- **v2.0 — no new material:** the 1122 patriarch is not named in
  #44–#56. The Letter strand continues (section 2) but the 1122
  event drops out of the series after #37.
- **v3.0 — CORRECTION: the patriarch returns in #75 and #80.**
  #80: "president john was patriarch john of india who visited pope
  collects this ii in 11 22 uh man so" (#80, 2:44:32,
  https://www.youtube.com/watch?v=goN0NShfvCw); "the patriarch of
  the indians man and now naga's claiming to be indians today don't
  understand that they got a" (#80, 1:36:04). #75: "would be
  president john aka priest john john patriarch of the india's
  ethiopian goose" (#75, 3:37:39,
  https://www.youtube.com/watch?v=hATIw-depPg). The 1122 event is
  back in the series' closing video of this version.

### 10. The Daniel arc (#45–#52): Daniel, Anan, and who wrote the code
This is the largest new development in v2.0. "Daniel" goes from 36
hits in 13 files to 339 in 26; "Code" goes from 32 to 163. The arc
runs #45–#52 and is the series' second major turn, after the dragon
arc.
- The core claim, in #45's title: "Anan Ben David = MOSES who wrote
  'The Code of Laws'". Spoken: "Don Ben David who wrote the code
  who wrote the code who" (#45, 1:21:54); "who wrote the code we're
  talking Moses right" (#45, 1:55:33); "this anon Ben David who
  wrote the code" (#49, 22:16); "mind how many times i gonna play
  with who wrote the code David an odd Daniel" (#51, 53:56).
- Daniel is redefined as the second son of David: "the fact that
  Daniel the Book of Daniel Danny is David's son not only as Daniel
  David's son but Daniel is David's second son that means that
  Daniel is older than" [Solomon] (#46, 6:59–7:08); "Kelly I'm is
  who also known as Daniel was the second son of David" (#45, 4:20)
  — "Kelly I'm" is the caption rendering of "Killya", Daniel's
  alternate name in this arc: "killya which we established now is
  Daniel the second son of David" (#48, 12:53); "is the second son
  of King David Killian" (#51, 8:09). Killya/Killian appears in #45,
  #46, #48, #51, #52 (26 segment hits for the "killy|killian|kill
  you" patterns).
- The code is identified with Justinian's code: "Dian Justinian was
  the author of a widely known code of laws the Justinian Code or
  the mosaic laws" (#47, 56:39); "Moses wrote the code of laws for
  the nation" (#46, 2:17:42). #51's title asks it directly: "Daniel
  al-Kumisi, Who Wrote the Code?" — but "Kumisi" is never spoken in
  #51's captions (title-only); it is rendered "Kumasi" once in #52:
  "we've been connecting this with the Qumran or the Kumasi"
  (#52, 8:07).
- The Karaite sect is #52's subject (38 chapters, the most in any
  video): "entirely erroneous let's go anon was not the founder of
  the car is sect and could not have been because we know that the
  car is because there were cars before his day anon was however the
  founder of the particular faction of the car" (#52, 1:17:04–1:17:12)
  — "car is" is the caption rendering of "Karaite"; "anon" is Anan.
  So: Anan did NOT found the Karaite sect, but founded a faction of
  it. #52, ch. 15 "Anan as founder" (41:49) and ch. 29 "Role of
  Anan" (1:17:04).
- The Babylonian captivity frames the arc: "Babylon" adds 160 hits
  (312 total), led by #46 (66); #46, ch. 3 "The timeline of the
  exiles", ch. 7 "The Babylonian connection", ch. 11–12 "Connecting
  the exilarchs" / "Exilarch pedigree lists". The exilarchs are
  discussed throughout #46 but the word is rendered "exile art" /
  "exile arc" / "XLR" / "eggs a lark": "hereditary exile art I call
  a lose was found in one century BC" (#46, 58:25); "eggs a lark
  David eggs a lark 700 eggs alarm back to" (#46, 1:39:20).
- Ezekiel joins the arc: "Ezekiel" adds 21 hits (32 total), led by
  #46 (12): ch. 22 "Ezekiel's prophetic context", ch. 9 "Ezekiel's
  dry bones" is #39's; #44, ch. 13 "Ezekiel and noble lineage".
- Genghis takes the title David by capturing David's son: "Genghis
  Khan is who had the son of David captured" (#48, 26:54); "Genghis
  Khan hold King David's boy hostage who resembled him" (#52,
  12:58); "Genghis Khan rode upon King David" (#52, 50:16).
- **v3.0 — the Daniel/code arc continues through all 24 new videos:**
  "Daniel" adds 168 hits (507 total), "Code" adds 239 (402 total),
  and "Code" is now spoken in 52 of 75 files. #65 is a Daniel video
  (ch. 16 "Uncovering Daniel's origins", 37:44): "who's daniel man
  y'all remember this man" (#65, 37:44,
  https://www.youtube.com/watch?v=xrHSgSncWV8); "killian also known
  as daniel was the second son of david king of israel" (#65,
  39:52); and a new name variant: "this is achilleb also known as
  daniel" (#65, 38:33). #60 peaks again on Daniel (39 hits). The
  Karaite rendering continues: "now all you need to really know
  about this car is man it's a jewish religious movement okay" (#60,
  2:41:53, https://www.youtube.com/watch?v=vthTNWjK6sA); "goes into
  the car it's the royal dynastic tribe of the tartars which press
  the john belong the car is" (#68, 2:14:30). The Ananites are named
  in #75: "his devoted followers who were called ananites" (#75,
  2:06:46, https://www.youtube.com/watch?v=hATIw-depPg); Anan "when
  anan's proclamation of himself as ex-larp became known he was
  arrested by the authorities one sunday" (#75, 1:56:52). The code
  is now also the community's own code: "ktc that mean keep the
  code" (#67, 0:00) — see section 24.

### 11. The Three Moses (#48–#49): Maimonides, Mendelssohn, the Cathars, the Aleppo Codex
- The channel announces "these three Moses's": "about that other
  Moses and we're gonna get on these three Moses as well" (#48,
  9:53); "we talked about these three Moses's right so we got these
  tires changed all right you got the Moses and" (#49, 51:45 —
  caption cuts off). The three are never enumerated in one clean
  sentence in the transcripts on file; the two named after Moses the
  lawgiver are Moses Maimonides and Moses Mendelssohn: "Moses
  Maimonides foremost intellectual" (#48, 13:44); "Moses Maimonides
  maybe you got the 1700 situation with Moses Mendelssohn" (#48,
  21:18); "do you got this motion Mendel's son son Mendelssohn"
  (#49, 54:43). **Inference:** the Three Moses are Moses, Maimonides
  and Mendelssohn — the channel's structure implies it but the
  transcripts never state the list outright. See Claims ledger.
- #47 is the Maimonides video: "Moses (Anan) Maimonides, Sefer
  Ha-Mitzwot (The Book of Precepts)"; "pops my man rambam's father"
  (#47, 1:42:16); "of the positive mitzvot let's get Negative
  commandment number two" (#47, 1:56:50). "Sefer/Mitzvot" appears
  twice in all 51 transcripts (#45, #47).
- The Aleppo Codex arrives in #49 (10 hits, ch. 9 "The Aleppo Codex
  mystery", 59:20): "you know had to do it this Aleppo codex is
  this a whole thing on this thing man" (#49, 1:14:06); "taking the
  mains cuz with him his family settled in the city of Aleppo"
  (#49, 1:13:39).
- The Cathars are #49's opening topic (21 hits, the most in any
  video): "let's go man a which I let's go we're just talking to
  car yards man the Katai" (#49, 0:16); "the café's the Cathars the
  Cather's" (#49, 0:23). "Cathar" and "Katai" are used
  interchangeably: "division into Cara or Katan and Cara katai the
  13th century author is modernizing these Cara these katai" (#47,
  46:53–47:00). "Katai" adds 15 hits in 8 files; "Cathar" 27 in 4.
- "Khan of Appalachia": #49, ch. 11 "Archaeology of North Georgia"
  (1:33:33); "press the John of Appalachia come to baptize you"
  (#49, 1:47:35); "Charles direct Ford wrote a book that included a
  chapter on the Appalachian Kingdom in North Georgia" (#49,
  1:48:03). "Appalachia" appears only in #47 (3) and #49 (5).
- **v3.0 — the Three Moses arc ENDS at #49:** Maimonides, Mendelssohn,
  "Three Moses" and "Sefer/Mitzvot" add 0 hits in the new 24. The
  list is still never enumerated in one sentence. "Katai" adds 57
  hits (72 total, 23 files) and "Cathar" adds 3 (30 total) — the
  Cathar/Katai vocabulary outlives the Moses arc. "Aleppo" is spoken
  in 5 new videos (#57, #64, #69, #73, #74).

### 12. The Black Christ (#44, #47) and Jesse
- "Black Christ" goes from 1 hit in #8 to 41 in 6 files, with #47
  (21) and #44 (13) carrying it: "images of their lord right of
  esque pulis we're talking black Christ we're talking the OG we're
  talking the image" (#47, 0:51); "Revelation attributed to the
  black Christ convey a clear sense of indigenous identity what came
  first the black Christ or the indigenous" (#47, 2:25–2:34); "this
  black Christ he's a combination of this Daniel who was a worse son
  of David" (#46, 1:20:57). #44, ch. 17 "The black Christ
  symbolism" (1:06:07).
- Jesse becomes a named figure: 64 hits in 13 files, with #43 (25)
  the peak and #44 (8), #48 (8), #46 (6), #49 (6) following:
  "David it started with Jesse right Jesse yesi Isa who's also a
  pressor John David's dad is" (#47, 1:26:20); "Jesse right or you
  could say Roger her Roger Chola or you could say Aton King of the"
  (#47, 1:26:29); "Jesse without blemish young man without playing
  his handsome gifted in all" (#46, 21:43). Jesse is David's father,
  "sinless", and himself a Prester John — the chain now runs
  Jesse → David → Daniel → Solomon, all "Davids".
- **v3.0 — the Black Christ arc ENDS at #47:** 0 new hits in the
  new 24. Jesse adds 13 (77 total). The "black Christ" image is
  replaced in the new arc by the "noble image of the Negro" (#76;
  section 23) and by the Black Cathay (#74, #78).

### 13. Elijah = John the Baptist (#55) and the Swan Knights romance (#54–#55)
- #55's title: ELIJAH "John The Baptist" King of Kings. "Elijah"
  peaks here (14 of 26 total hits): "behold I was senior Elijah the
  Prophet before the coming of the Great and dreadful day" (#55,
  1:15:03); "people also refer to Elijah returning back to
  understand these prophecies about David" (#55, 1:15:27). "John the
  Baptist" peaks here too (17 of 36): ch. 11 "John the Baptist as
  Prester John" (1:17:55). The claim is that Elijah, returning,
  IS John the Baptist, IS the King of Kings — another identity added
  to the chain. #44 already floats it: "baptism John the Baptist
  Prester John get it phantoms duplicates" (#44, 45:42).
- The romance turn: "Romance" 46 hits, with #54 (18) and #55 (10)
  carrying it — the word barely appears before #54 (28 hits spread
  across #8–#41): "the story oppressed Ajay it's too stole your
  romance" (#54, 0:03); "Parsifal tutorial now we got a whole nother
  perspective of what a romance is" (#55, 42:58). #54, ch. 1–3 "The
  history of romance" / "Defining romance and heroes" / "Hebrew
  roots of romance"; ch. 12 "David's return and swan ships" (46:50).
  "Swan" 20 hits: #54 (5), #55 (5); "we're talking the Knights
  we're talking to the Swan Knights" (#55, 29:12). The Swan Knights
  are the romance literature's knights, now read as Davidic — the
  Grail strand (76 hits, #55 adds 10) runs alongside.
- The Fountain of Youth is re-anchored in this arc: "in the Fountain
  of Youth each time turn back to the age of 32" (#54, 44:19) — vs
  age 30 in #50 ("he took six baths and a fountain of youth and
  he's turned he's time turned back to the age of thirty", #50,
  1:13:51). The channel gives two ages for the same renewal; the
  discrepancy is recorded, not resolved.
- **v3.0 — the romance runs on, and the age discrepancy leans to
  32:** "Romance" adds 108 hits (154 total, 32 files); "Swan" adds
  98 (118 total, 22 files). #74 defines the term from a dictionary:
  "romance a story written or recited in a verse telling of the
  adventures of a" (#74, 1:50:43,
  https://www.youtube.com/watch?v=MPh7h3S1qI4); "call it a thorian
  romances but these are king david stories camelot is kalelus and
  sir lancelot" (#74, 1:52:04). "Elijah" adds 41 (67 total); "John
  the Baptist" adds 69 (105 total, 24 files). The Fountain age: "age
  of 32" now has 25 segment hits in 18 files vs "age of thirty/30"
  with 5 hits in 5 files, and #78 confirms 32 twice: "some say
  preston was 1200 at least so he'll regain the age of 32" (#78,
  54:45, https://www.youtube.com/watch?v=1rDr6ct0HzE); "turned back
  to the age of 32 whether it be of a hundred or a" (#78, 1:11:16).
  The 30 reading now stands alone in #50 against 32's 25 witnesses.

### 14. The Amazon Queens and Antarctica (#56); the Voynich returns
- "Amazon" splits in two. The river/region: #43 (23), #45 (11 —
  deforestation as media blackout: "what's going on in the Amazon we
  don't talk Amazon here's a deforestation is it a cover-up is a
  conspiracy there's very little photographs as a media blackout",
  #45, 29:34–29:43). The queens: #56 (66 of 161 total hits, ch. 8
  "Amazon Queens and Sheba", 1:20:05; ch. 9 "Amazonia and
  Antarctica"): "even the Amazon Amazon was was called Tamar a na"
  (#56, 14:23); "that whole situation to Amazon situation" (#56,
  1:14:48). "Queen" peaks in #56 (55 of 255 total).
- Antarctica returns after #34, now as the queens' seat: "the high
  Queen also had a seat on Antarctica" (#56, 1:48:25); "what's really
  in Antarctica frozen over is that a spell the high queen also had
  a high seat on an article before 1530" (#56, 1:49:59); "in
  Antarctica did you the area of Antarctica around Prince Charles
  mountain was part of the Amazonian queendom of Sunda in the Middle
  Ages" (#56, 1:50:34); "Sheba Antarctica the more pyramid which we
  got a dig on some other time" (#56, 2:01:09). Antarctica's 6 new
  hits are all in #56, all Amazon-queen context. The word "Sunda"
  was spoken before (#10, #28, #31, #36, #42–#44, #54); what is new
  in #56 is the claim that Sunda was an Amazonian queendom with
  territory in Antarctica.
- The Voynich returns in #56 after a 20-video absence (last spoken
  in #38): 12 hits, ch. 1 "Voynich manuscript mystery" (0:00):
  "in the Voynich manuscript digging on the Conn David connection
  the Raja Raja" (#56, 0:30); "we can decipher the Voynich mask the"
  (#56, 3:37). #50 adds 1 ("it kind of reminds you of the Voynich
  manuscript a little bit right", #50, 2:18:21). Total now 29 in 5
  files; still zero in #20 despite its title.
- **v3.0 — the queens and Antarctica become standing arcs:**
  "Amazon" adds 163 hits (324 total); "Queen" adds 563 (818 total),
  with #65 (112), #64 (102), #67 (100) passing #56's peak.
  "Antarctica" adds 130 (196 total, 20 files): #57 (41, the
  Antarctica video), #64 (30), #73 (16), #77 (16). #57 opens the
  arc with maps: "piri Reis map another of my favorite maps this
  baffling Perry Reis map of 1513" (#57, 8:01,
  https://www.youtube.com/watch?v=Ld6Yck9wLaw); "this controversy
  was precipitated when Professor Charles Hapgood published" (#57,
  12:08). The Voynich adds 17 (46 total, 9 files), led by #76 (12):
  "in new york city 1960 a musician and writer by the name of ethel
  voynich died in her home at the age of 96" (#76, 3:49:32,
  https://www.youtube.com/watch?v=WQXKjMNOQ3c); "of voynich it of
  course had another name the cipher manuscript at least that is
  what ethel called it" (#76, 3:54:00).

- **v4.0 — the Voynich returns, and Antarctica freezes.** The
  Voynich manuscript returns in #101 (18 hits): "rare book dealer
  wilford voynich in 1912 although mentions of it date back to the
  1600s" (5:09); "it's called the void because wilford voynich"
  (5:18). "Voynich" goes 46→69. "Antarctica" adds 274 hits
  (196→470), led by #95 (79) — the ice-age arc makes Antarctica
  the frozen Holy Land (§27), not the dragon's lair of #33 or the
  map of #57. "Amazon" adds 131 (324→455); the queens arc
  continues alongside the ice.

### 15. The Olmec and Tangu/Xia (#53–#56); the World War; Septimania
- "Olmec" appears for the first time in the series in #53 and runs
  through #56 (43 hits, all in #53–#56): "are the Shia who were the
  Shi the Olmec were the first civilization in the" [Americas]
  (#53, 8:25); "who's the Sheep the Olmec were the first" (#53,
  7:04); "heads of the Olmec our fam see they took that out of the
  book" (#55, 50:25); "the giant heads at the Olmec right here"
  (#56, 2:31:37); "connected with the Olmec Shrek is supposed to be
  there" (#54, 49:45) — Shrek as a mockery/caricature of the Olmec.
  #53, ch. 4–6 "Connecting to the Olmecs" / "The first American
  civilization" / "Olmecs and the She dynasty".
- "Tangu" is the spoken form of Tangut (83 segment hits): #53 (37),
  #50 (15), #54 (14), #52 (8), #56 (4), #55 (3), #51 (1), #17 (1). "Tangut" as spelled appears
  once, in #17. #53, ch. 9 "Location of the Tangu", ch. 14 "Tangu
  and the She connection", ch. 28 "The Tangu as Priest-Kings"
  (1:16:53); #50, ch. 11 "Tangu and the Eastern swords" (59:33).
  "Xia" as spelled appears once (#53, 21:49: "ning xia junsu king i
  saw that that's what it is now right but what was tango") —
  despite #53's title naming "the Xia Dynasty" and ch. 15 "Ningxia
  and the Xia dynasty".
- #53's title frames "The World War, Genghis Khan vs. King David":
  "War" peaks in #53 (18 of 303 total); "know then comes his King
  David but it's his new King David under Genghis Khan right before
  it's the real thing" (#53, 1:11:34). The war is the Genghis-vs-David
  conflict, with the Tangu as priest-kings caught between them.
- Septimania: the Hebrew principality in France, rendered "scepter
  mania" in captions: "of scepter mania or the Hebrew God the Hebrew
  kind of the Seven Cities ago" (#44, 2:08:44); "he is the son of
  the first king of scepter mania Theodoric Thierry I" (#44,
  2:09:18); "none other than the jewish king of scepter mania Seven
  Cities of Gold" (#45, 1:50:40). #54, ch. 8 "Hebrew principality
  in France" (29:05). Theodoric/Theodore I–II of Septimania are the
  Jewish kings of the Seven Cities strand. **Unverified:** whether
  the channel's Theodoric is the historical Theodoric of Septimania
  (d. ~793) — the name is garbled in captions and no source is
  cited on camera.
- **v3.0 — the Olmec stop, the Tangu run on, the war gets a
  battlefield:** "Olmec" adds 0 hits in the new 24 — the topic ends
  at #56. "Tangu" adds 53 (136 total, 19 files), led by #74 (21).
  #74 names the war's battlefield: "he went against him with all
  his people and they went so far that they came to the plane of
  tanduk and there they made camp" (#74, 1:09:23); "mistook this for
  a place name and so tanduk was interpreted as a plane somewhere in
  asia" (#74, 1:07:15). Septimania adds no new material in #57–#80.

### 16. What #44–#56 do NOT do (carried) — and what #57–#80 do NOT do (new)
- The Sambatyon variants stop after #42. "Vibranium" stops after
  #33. "Phineas" stops after #32. "Koba" stops after #32. "Flat
  earth" (5 hits), "Nephilim" (1), "Reptilian" (9), "DNA" (13),
  "Illuminati" (2), "Rockefeller" (5), "CIA" (2), "NASA" (3),
  "Smithsonian" (5), "Jesuit" (11) add zero hits in the new 13.
- Patreon, JoiWorld, MHOE, Rafinesque, "American Nations",
  Rothschild, Anunnaki, Armageddon, Rapture, Kaiser, Lapis, Mizraim,
  Phut, Quartz, Mosque, Myrrh, Solstice are still never spoken in
  any of the 51 transcripts. The late-era description terms
  (Qum/Patreon) remain description-only — except Qumran (section 10
  and Corrections) and the Silk Road, which cross into speech in
  this arc.
- "Quran" crosses into speech: 17 hits in #48 (2), #49 (12), #50
  (1), #56 (2), after zero in #1–#43. #49's 12 are the peak; the
  channel reads/discusses the Quran in the Cathar/Moses context.
  "Silk Road" crosses too: "we're talking Ganga sky Silk Road"
  (#48, 1:09:36); "spice routes in the Silk Roads" (#55, 11:16).
- **v3.0 — what the new 24 do NOT do:** the Three Moses,
  Maimonides, Mendelssohn, Sefer/Mitzvot, Black Christ, Olmec,
  Exilarch (as spelled), Karaite (as spelled), Scaliger, Petavius,
  Vibranium, Koba, Rockefeller, CIA, Smithsonian, Tangut (as
  spelled), Xia (as spelled), Rajadhiraja, Etzanoa, Soslan, Georgiy,
  Gurkhan, Kassite, Maakhah, Orkhon, Kinite add ZERO hits in #57–#80.
  The small "conspiracy" vocabulary breaks its v2.0 zero: "Flat
  earth" +2, "Nephilim" +1, "Reptilian" +5, "Illuminati" +2, "DNA"
  +1, "NASA" +1, "Jesuit" +1 — all small, all passing mentions.
  "Quran" adds 25 (42 total), "Silk Road" adds 18 (20 total),
  "Qumran" adds 2 (8 total) — the late-era description terms keep
  crossing into speech. "Patreon" is still never spoken in any of
  the 75 transcripts.

- **v4.0 — what the new 27 do NOT do:** Zzyzx, Olmec, Church of the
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

### 17. NEW — The Sheba/Lilith queens arc (#63–#69): Adam's first wife, the Queen of Heaven, Tamar
This is the largest new development in v3.0. "Sheba" goes from 95
hits in the first 51 transcripts to 544 in 42 files; "Lilith" goes
from 0 to 100 in 6 files; "Queen" goes from 255 to 818; "Tamar"
from 50 to 223. The arc runs #63–#69 (Dec 2020 – Jun 2021) and is
the series' fourth major turn, after the Daniel/code arc.
- The core claim, in #64's title: "Adam's 1st Wife Sheba (Lilith)
  Mother of Dragons & Nebuchadnezzar". Spoken: "how to get from
  sheba to lilith" (#64, 1:08,
  https://www.youtube.com/watch?v=0gXtnwc3iug); "the targum connects
  her directly with lilly sheba with lilith directly" (#64, 23:45);
  "in kabbalah and zohar sheba isn't identified as a queen of a
  prosperous land but as lilith" (#64, 29:19). The channel attributes
  the identification to the Targum (specifically Targum Sheni, the
  second Targum of Esther: "this targum shani is the second
  elaboration of the book of esther", #64, 23:54) and to Kabbalah
  and the Zohar. Whether those sources actually identify Sheba with
  Lilith was not checked — see Unverified.
- Sheba is the mother of dragons: "but were we just talking about
  queen khalifa and her dragons her queen sheba and her dragons and
  when she's being called the goddess of destruction" (#64, 19:05).
  And of Nebuchadnezzar: "if nebuchadnezzar is the son of solomon
  and sheba clearly he has a lot of a lot of swag" (#65, 12:48,
  https://www.youtube.com/watch?v=xrHSgSncWV8); "we have to get
  nebuchadnezzar's side of" (#65, 33:24). "Nebuchadnezzar" adds 122
  hits in the new 24 (181 total), led by #65 (78).
- #65 is the Queen of Heaven video: "we're digging on lilith we're
  digging on the queen of heaven" (#65, 0:22); "sheba is also a gin
  she's also a demonist" (#65, 7:02); "a jewish and arab myth right
  we're going to get the koran connection a little bit more
  maintains that the queen was actually a gin half human have them"
  (#65, 21:55) — the queen as a jinn, half human, half demon, in the
  Quran's telling. The channel compares three versions of the
  Sheba/Solomon meeting: "queen sheba bill keis and king solomon in
  the quran" (#65, 1:48:12); "in the quran with the event as
  depicted in the hebrew bible and the ethiopian camera" (#65,
  1:48:26) — "ethiopian camera" is the caption rendering of the
  Kebra Nagast.
- #67 is the Tamar video, and the densest "David" video in the
  series (258 hits): "queen tamar ii is bathsheba" (#67, 46:23,
  https://www.youtube.com/watch?v=aR3WmXwLKb8); "who had solomon
  yeah that's his mother okay so queen tamar" (#67, 43:18); "david
  his mother is rusadan" (#67, 1:23:13); "rusadan is a title sheba
  is a title" (#67, 1:23:53). The channel also reads the standard
  Bathsheba story aloud: "bathsheba became pregnant during an
  adulterous affair with david while her husband was on a military
  campaign" (#67, 24:30). #68 adds the husband: "and uriah who's
  married to sheba" (#68, 59:41,
  https://www.youtube.com/watch?v=suL2NTBRFTo); "ex-husband is jury
  and sheba's ex husband is uriah the hit type manager" (#68,
  1:00:00) — Uriah the Hittite, rendered "yuri"/"jury". "Uriah"
  adds 69 hits, all in the new 24 (#68: 27, #69: 24).
- **The channel corrects itself on camera:** #68: "we got it wrong
  but keep that in mind the sheba tamar connection" (#68, 58:57).
  The Sheba–Tamar connection is revised, not just asserted — the
  only self-correction of this kind in the 75 transcripts.
- **Internal tension, recorded not resolved:** "Sheba" is at once
  Adam's first wife (Lilith, #64), Solomon's mother-figure
  (Bathsheba/Tamar II, #67), and a title (Rusadan/Sheba as titles,
  #67 1:23:53). The channel's "title" logic (v2.0: "David" is a
  title) now extends to Sheba — but #64 treats Sheba as a person.
  The two readings are not reconciled in the transcripts on file.

- **v4.0 — Sheba is Shambhala.** #96: "sheba is shambhala or the
  land of shabbat shambhala is literally the son of jocton" (25:09,
  https://www.youtube.com/watch?v=2UK_RV2tVA8); #102: "shambhala
  is sheba the daughter of sheba is the daughter of" (5:34:58,
  https://www.youtube.com/watch?v=qB07kWMGWOM). "Shambhala" adds
  93 hits (104→197), led by #98 (21); "Sheba" adds 124 (544→668),
  led by #94 (25). The queens arc's central name is now also a
  place — Shambhala — and the book that names it is identified in
  #105 (Andrew Tomas, *Shambhala: Oasis of Light*, 1977 — see
  Books). "Davida" is now the female title of David (§31).

### 18. NEW — The Afghan/Kabul genealogy (#72, #75, #77): Jeremiah's son, the Chief, the Missouri town
- #72's title: "AFGHAN, Son of Jeremiah, Grandson of SAUL the Son
  of Kish RASHID". Spoken: "afghan son of jeremiah who's the son of
  king saul" (#72, 29:17,
  https://www.youtube.com/watch?v=a0dGdiWEQxM); "jeremiah had a son
  called afghan" (#72, 36:13); "in the timeline jeremiah had a son
  afghan king saul had jeremiah" (#72, 40:38); "saul's father is
  kish and the leader of the sons of israel was kish" (#72, 32:35);
  "kish's hebrew name was changed to arab arashi" (#72, 33:42).
  "Afghan" adds 287 hits in the new 24 (292 total), led by #72
  (145); "Jeremiah" adds 255 (330 total), led by #72 (83); "Kish"
  adds 43 (45 total), led by #72 (33); "Saul" adds 103 (110 total),
  led by #72 (45). The genealogy is worked out live and left
  tangled: "afghan now if king saul had jonathan that means jeremiah
  would be" (#72, 30:31 — the sentence trails off); "afghana
  jeremiah died approximately at the same time as his father saw"
  (#72, 51:42).
- Kabul is a place in America: "is this the only place in america
  named kabul especially seeing that they're spelling it c-a-b-o-o-l"
  (#75, 57:42, https://www.youtube.com/watch?v=hATIw-depPg);
  "old legends claim that kabul was named after the indian chief who
  lived there" (#77, 40:44,
  https://www.youtube.com/watch?v=rOsjZHT_ib8); "just like the kabul
  missouri they want to put you in afghanistan" (#77, 39:17).
  "Kabul" adds 77 hits, all in the new 24 (#75: 37, #77: 17, #72:
  14). The channel's Kabul is Kabul, Missouri — spelled "Cabool" —
  and the "Chief Kabul" of its chapter titles (#77 ch. 2 "The legend
  of Chief Kabul", 39:17).
- The Khyber strand runs alongside: "kyber is the hebrew heber"
  (#63, 1:29:04); "the hebrew heber h-e-b-e-r pronounced kever"
  (#63, 1:30:51); "heber so where's the land of eber where's the
  quivera kingdom" (#63, 1:32:07). "Kheeber/Kyber" adds 113 hits,
  all in the new 24 (#72: 57, #63: 21, #77: 21). #72 also reads the
  Grand Canyon material: "why are they finding you know these
  egyptian bodies in the grand canyon" (#72, 22:29); "reports of
  them finding the body of joseph so you know within this grand
  canyon" (#72, 23:19); "this is where the press to be right that's
  where the grand khan is right the grand canyon right" (#72,
  1:04:23).

### 19. NEW — The Red Jews and the Sambatyon (#58, #77): the return of the river
- #58 announces the segment as a reading: "we're going right into
  entangled stories the red jews of pre-modern yiddish" (#58,
  1:11:38, https://www.youtube.com/watch?v=oUJt2Dgy-Ps); "the jews
  knew that when the exile will come to an end the red jews" (#58,
  1:29:56); "this ain't no christ business man they were sure that
  the red jews would have come a long way to liberate us if it
  weren't" (#58, 1:31:06). #77 reads the same material at length:
  "other side of the sand beyond there lives a nation known as the
  red jews my naga" (#77, 3:09:10,
  https://www.youtube.com/watch?v=rOsjZHT_ib8); "red ruddy copper
  colored khan the red jewels are best known from classic yiddish
  writing most notably from mendel's kitchens" (#77, 3:09:17); "the
  christian traditions of presterjah there we go and the red jews so
  they put them together preston john and the red jews" (#77,
  3:37:35). The source is named on camera as "Daniel Stein"
  ("sabbatical river legend by daniel stein stein coquin", #77,
  3:27:01) — see Unverified.
- **Correction to v2.0:** "Red Jew" was never counted in v2.0. It
  has 32 hits in 5 files — 9 of them in #41, 1 in #46 — so the Red
  Jews predate the new arc; #58 and #77 are a return, not a debut.
  The Sambatyon and the Red Jews arrive together in both videos:
  the river separates the lost tribes, and the Red Jews beyond it
  will liberate them at the end of exile.

### 20. NEW — The Templar/Zzyzx turn (#78–#79): the Fountain's address, the trial
- #78 asks the title question and answers it with a place: "i did a
  black man discover the fountain of you" (#78, 25:12,
  https://www.youtube.com/watch?v=1rDr6ct0HzE); "to say prestigious
  like 1200 years old he took six baths to the fountain of youth"
  (#78, 25:59); "research the zzzyzx role something tells me this
  is where the fountain of youth is" (#78, 1:04:41); "1944
  everything changed for zzyzx a man named curtis springer" (#78,
  1:15:26); "called soda springs which was used by the mojave and
  the kame hawaii people" (#78, 1:14:21). "Zzyzx" adds 38 hits, all
  in the new 24 (#78: 15, #79: 23); "Springer" adds 32 (#79: 26).
  #79 continues the history: "zzyzx by curtis howe springer there he
  started the zz yzx mineral springs and health spa" (#79, 15:11,
  https://www.youtube.com/watch?v=QX8MDtPLBiU); "the spa ran for
  about 30 years" (#79, 49:09).
- #79 is the Templar video (116 chapters, the most in any video):
  ch. 57 "The Templar connection" (1:42:10), ch. 67 "The Templar
  truth" (2:01:04), ch. 102–110 the arrest and trial. Spoken:
  "nearly 5 000 templars were arrested simultaneously throughout all
  france and put in prison" (#79, 3:19:03); "for the dismount five
  thousand templars were arrested" (#79, 3:23:49). "Templar" adds 94
  hits in the new 24 (218 total, 50 files), led by #79 (33).
- #79's title claim, read from a source: "the greatest of earthly
  rulers chooses to be known by the simple title prester instead of
  by some more" (#79, 3:11:23). #79 also reads Columbus: "because
  the book of prophecies was compiled by christopher columbus" (#79,
  2:08:49); "columbus wasn't just looking to discover some new
  lands he was looking" (#79, 2:10:55 — for Mount Zion, per the
  surrounding passage); and names a scholarly study on camera:
  "exegesis of empire towards a post-colonial reading of christopher
  columbus's el libro de la profess" (#79, 2:06:46).

### 21. NEW — The Emerald Staff, the foundation stone, and the pillars (#58, #70, #75)
- #58 is the Emerald Staff video: "we're going to follow the path
  of the staff we're going to dig on the green king" (#58, 12:37,
  https://www.youtube.com/watch?v=oUJt2Dgy-Ps). The staff's journey:
  "from the garden of eden he took the stick this sapphire staff
  emerald scepter in his hand and went" (#58, 3:22:26); "after the
  death of jake joseph the nobles of egypt came into the house of
  joseph and they took the emerald staff the sapphire" (#58,
  3:23:55). "Emerald" adds 43 hits in the new 24 (65 total).
- The Green King is #58's new figure: "found in the concept of the
  green king found in eastern christian apocalyptic literature"
  (#58, 31:47); "arab arabic that tells of a green king from the
  east to come in the last days" (#58, 32:05); "he's the original
  pope manager he's the original preston david anointed green king"
  (#58, 34:59); "noah green king the green one" (#58, 35:08).
  "Green King" has 15 hits, all in #58. The Green King is Noah, is
  David, is Prester John.
- #75 is the foundation-stone video: "pillars of the world the world
  stands upon pillars" (#75, 7:23,
  https://www.youtube.com/watch?v=hATIw-depPg); "some say it stands
  on twelve pillars according to the number of the tribes of israel"
  (#75, 7:30); "others say that it stands or rests on seven pillars
  god like the seven cities ago" (#75, 7:40); "the world has a
  foundation stone" (#75, 24:28); "hawaii took an emerald" (#75,
  26:41); "emerald scepter you know that moshe has this emerald
  staff in the book of jubilees as well" (#75, 27:04) — the Book of
  Jubilees is named as a source for Moses's emerald staff. The
  title's "ANIAN" is never spoken in #75 (0 hits) — a title-vs-spoken
  gap.

### 22. NEW — The Magi, the Shaper, and the Marvel register (#62)
- #62 is the "[DA BONUS]" video — a different register from the rest
  of the series: "Animated Suspension of the Magi | Imagination of a
  Child". Spoken: "john prepared to sit upon the seat of survival
  which would place him in suspended animation" (#62, 34:54,
  https://www.youtube.com/watch?v=PUZT8SqM-vE); "what is suspended
  animation spinning animation is the temporary slowing or" (#62,
  37:01); "we're going to talk about the imagination of a child"
  (#62, 43:29). "Suspended animation" adds 34 hits in the new 24
  (39 total), led by #62 (20).
- The source is Marvel's Shaper of Worlds: "when the shaper formed
  the world presto john was one of the four muses" (#62, 1:15:36);
  "who's the shape of worlds man while we deal with ij city who's
  the shaper of worlds" (#62, 1:14:25). "Shaper" adds 50 hits in the
  new 24 (77 total), led by #62 (24); "Marvel" adds 66 (120 total),
  led by #62 (27). Comic-book cosmology is used as source material
  alongside the Bible, Josephus and the Letter — the first time in
  the compounded set that a Marvel concept carries a whole video's
  argument. "Dante" is named the same way in #71: "he didn't know
  that dante inferno was so closely correlated with this mongol flow
  and the great khan flow" (#71, 2:52:22,
  https://www.youtube.com/watch?v=bubO9u4H-kY).

### 23. NEW — The noble image and the 1911 Britannica (#76, #80)
- #76's title: 'THE LAST NOBLE IMAGE OF THE NEGRO "Whom I Will
  Raise Up For Them"'. Spoken: "all hope of a noble image of the
  negro so when they demystify" (#76, 3:28:10,
  https://www.youtube.com/watch?v=WQXKjMNOQ3c); "but until then all
  hope of a noble image now you got obama you got martin luther king
  what you got" (#76, 3:32:50); "that's a reflection of your noble
  image over here my naga" (#76, 3:33:05). "Noble image" adds 54
  hits in the new 24 (163 total, 38 files) — the phrase runs through
  the whole series, but #76 makes it the title and the endpoint:
  the noble image was destroyed and will be raised up. #71, ch. 11
  "The noble image of the negro" (15:06) is the earlier statement.
- #80 is the Britannica video: "1911 encyclopedia britannica we're
  just gonna pick it up over here" (#80, 7:07,
  https://www.youtube.com/watch?v=goN0NShfvCw); "i got the
  encyclopedia britannica that was in the library i went right"
  (#80, 24:19) — the channel says he read it in prison ("my days
  behind the wall", #80, 23:47). "Britannica" adds 11 hits in the
  new 24 (19 total), led by #80 (8). #80's recurring figure is
  Charles V: "holy roman emperor charles v 1500 to 1558 say it with
  me naga" (#80, 26:57); "and every time we talk about our press to
  flow we always gotta bring it back to old charlesy boy" (#80,
  0:18). #80 also names iconoclasm as a chapter subject (ch. 9
  "Iconoclasm and Identity", 22:58; ch. 12 "Iconoclasm and Image
  Erasure", 33:41) and reads the Letter's self-description again via
  the Britannica entry.

### 24. NEW — KTC and MHOE: the community code (#66–#80)
- Two acronyms appear for the first time in the series, both defined
  on camera, both used as sign-offs from #66 on. KTC: "ktc that mean
  keep the code enjoy shabbat chillin in my role" (#67, 0:00,
  https://www.youtube.com/watch?v=aR3WmXwLKb8); "return and when you
  return you ktc you keep the code by what seeking hawaii" (#67,
  2:28:38). "KTC" has 141 hits in 15 files, all in the new 24
  (#66: 27, #69: 20, #71: 20). MHOE: "that's mhoe most high over
  everything hey for joy world my keeps" (#77, 1:06:10,
  https://www.youtube.com/watch?v=rOsjZHT_ib8). "MHOE" has 15 hits
  in 10 files, all in the new 24. "Joy world" has 22 hits in 9
  files, all in the new 24: "support joy world help us build a
  fence" (#80, 2:45:12); "you do that by mhoe support mhoe get your
  mob pack one in the drop shop" (#80, 2:45:04). The code is no
  longer only the thing the investigation is about (who wrote the
  Code of Laws) — it is also the community's rule: keep the code,
  most high over everything, support the work. #66 is the Creator's-
  name video that opens this turn: "let there be light so when
  you're seeing was and be and is all that is hawah" (#66, 44:21,
  https://www.youtube.com/watch?v=IOwHe0RDkmI) — HaWah, captioned
  "hawaii", is the name of the Creator: was, and be, and is.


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
  (4:49:15). "David" has 232 hits in #104, 158 in #99, 107 in #96
  (the new 27's top three); "Fountain of Youth" adds 33 (203→236).

## Claims ledger

Counts: Verified 21, Channel claims 120, Inferences 20, Unverified
48 — 209 items total. Every item is numbered so the counts are
auditable. "Carried" items come from v3.0 unchanged unless a v4.0
note says otherwise; V-19–V-21 are new script-verified scale items,
C-90–C-120, I-14–I-20 and U-33–U-48 are new in v4.0. One external
identification was made for v4.0 (Andrew Tomas — see Books).

### Verified (checked live in v1.0/v2.0, or by script against the files)
- **V-1. The 1165 Letter exists as a historical document, and the
  channel's account of it is close to the scholarship.** A letter
  purporting to be from Prester John reached the Byzantine emperor
  Manuel I Komnenos in 1165; Alberic de Trois-Fontaines records it;
  it calls John "King of Kings and Lord of Lords", describes the
  "three Indies", 72 tributary kings, a palace of gems and gold, and
  tables feeding 30,000 a day with 7 kings, 62 dukes and 365 counts
  in attendance. Scholars regard it as a forgery by a Western writer.
  Sources: en.wikipedia.org/wiki/Prester_John,
  britannica.com/topic/Prester-John-legendary-ruler,
  historytoday.com (Prester John: The King Who Wasn't There),
  ebsco.com (Prester John myth). The channel's #8/#1 readings
  (1165, Manuel Comnenus, 72 kings, 30,000 at table) match these
  accounts; the 13,000 figure in #1 is a variant recension.
- **V-2. Hugh of Jabala, 1145.** In 1145 the Syrian bishop Hugh of
  Jabala reached the papal court and told of a Christian king-priest
  named John in the East who had defeated the Persians and was
  marching toward Jerusalem, blocked at the Tigris — the first
  mention of Prester John (Otto of Freising). The channel's #1 ch. 9
  reading matches this. Source: historyskills.com (Prester John),
  1911 Encyclopædia Britannica (Prester John),
  catholic.com/encyclopedia/prester-john.
- **V-3. The 1122 Patriarch of the Indians.** In 1122 a man calling
  himself "John, the patriarch of the Indians" appeared in Rome
  under Pope Calixtus II and told of St Thomas's shrine in India;
  recorded by Odo of Reims. Long treated as an origin point for the
  legend, though scholars note the patriarch and the priest-king
  were only united in one person later. The channel's #37 reading
  matches the event; #80 restates it ("visited pope collects this
  ii in 11 22", #80, 2:44:32). Sources: 1911 Encyclopædia
  Britannica (Prester John), scalar.usc.edu (International Prester
  John Project, De Adventu).
- **V-4. Rafinesque, *American Nations*, 1836.** C. S. Rafinesque,
  *The American Nations; or, Outlines of a National History of the
  Ancient and Modern Nations of North and South America*,
  Philadelphia, 1836, 2 vols; full text on archive.org at the URL
  the #1 description template links
  (archive.org/stream/nationsamerica01rafirich). The template names
  the book title, not the author — the attribution is verified
  externally. Note: vol. 1 also publishes the Walam Olum, now
  regarded as largely or entirely a fabrication.
- **V-5. Gene Matlock, *India Once Ruled the Americas!*** A real book
  by Gene D. Matlock (iUniverse, ISBN 978-0-595-13468-7). The
  channel reads from it in #24 ("This is a uh book called India
  Once Ruled the Americas", 0:25). Its thesis is fringe/revisionist,
  heavily criticized; Matlock himself says his "Atlantis" may not be
  Plato's.
- **V-6. The Granada Columbus DNA study is real — but the channel's
  version of it is wrong.** A 22-year study by José Antonio Lorente
  (University of Granada, not Cambridge) on remains attributed to
  Columbus, presented in the RTVE documentary *Colón ADN* (Oct
  2024), concluded the DNA was "compatible with" a Sephardic Jewish
  origin in the western Mediterranean. It was not peer-reviewed, the
  data were not released, and historians/geneticists disputed it.
  The channel's #25 claim — "new research done by the University of
  Cambridge proves conclusively that Christopher Columbus was black"
  (5:02–5:09) and "DNA is clear Columbus was 100% African" (8:50) —
  gets the institution, the conclusion, and the certainty all wrong.
  See Corrections below.
- **V-7. Templeton Dragon Fund (TDF) is real.** A closed-end fund,
  NYSE: TDF, investing in China companies, incepted 20 Sep 1994. The
  channel's #31 claim that it trades on the NYSE under TDF is true;
  the "World Dragon Fund" name and any connection to literal dragons
  are the channel's own reading. Source: franklintempleton.com.
- **V-8. Webster's 1828 "American" definition is real.**
  "AMER'ICAN, n. A native of America; originally applied to the
  aboriginals, or copper-colored races, found here by the Europeans;
  but now applied to the descendants of Europeans born in America."
  The channel's #30 reading quotes the first clause; the caption
  cuts off before the second clause, which the channel does not read
  aloud in that segment.
- **V-9. Operation Highjump is real.** The United States Navy
  Antarctic Developments Program, 1946–47 (Task Force 68), 4,700
  men, 13 ships, 33 aircraft, organized by Rear Adm. Richard E.
  Byrd; commenced 26 Aug 1946, ended late Feb 1947. Byrd's 5 Mar
  1947 *El Mercurio* interview warning of "hostile planes coming
  from the polar regions" is real and is the usual source of the
  Highjump lore. The channel's #33 framing (military mission, US
  Navy funded) matches the record; "got his ass kicked" and the
  dragon/cover-up reading are channel claims. Source:
  en.wikipedia.org/wiki/Operation_Highjump.
- **V-10. Fomenko's New Chronology is real — and is pseudohistory.**
  Russian mathematician Anatoly Fomenko (from the 1970s, popularized
  in the 1990s) argues ancient history is "phantom reflections" of
  medieval events, with a global empire called Great Tartaria before
  1600; universally rejected by mainstream scholars. The channel's
  #13 "Fomenko's Chronology Method" chapter and "phantom" language
  match Fomenko's terminology. Source:
  en.wikipedia.org/wiki/New_chronology_(Fomenko).
- **V-11. *Dum Diversas* (18 June 1452) and *Romanus Pontifex* (8 Jan
  1455) are real.** Pope Nicholas V authorized Afonso V of Portugal
  to subjugate Saracens, pagans and other unbelievers; *Romanus
  Pontifex* extended the grant. The channel's #1 reading ("to invade
  search out capture Vanquish and subdue all Saracens... to reduce
  their persons to perpetual slavery") follows the bulls' language
  closely. The channel garbles the second bull's date as "January
  5th 1452" (#1, 1:35:25–1:35:35); it is 8 January 1455. Source:
  en.wikipedia.org/wiki/Dum_Diversas, en.wikipedia.org/wiki/Pope_Nicholas_V.
- **V-12. Cooper's Protocols note is verbatim.** *Behold a Pale Horse*
  (Milton William Cooper, 1991) reprints the *Protocols of the Elders
  of Zion* with the author's note the channel reads in #1: "This has
  been written intentionally to deceive people. For clear
  understanding, the word 'Zion' should be 'Sion'; any reference to
  'Jews' should be replaced with the word 'Illuminati'; and the word
  'goyim' should be replaced with the word 'cattle.'" The *Protocols*
  themselves are a known forgery (published 1903, plagiarized);
  Cooper claimed they were an Illuminati work. The channel presents
  them as authentic ("every aspect of this plan to subjugate the
  world has since become reality, validating the authenticity",
  #1, 1:51:59–1:52:14). Sources: en.wikipedia.org/wiki/Milton_William_Cooper,
  skeptic.org.uk (Bill Cooper's book), stopthecrime.net (Cooper PDF
  of ch. 15).
- **V-13. David Soslan is real; "Exilarch David VI" is not.** David
  Soslan (d. 1207) was an Alan/Ossetian prince, second husband of
  Queen Tamar of Georgia (reigned 1184–1213, the Georgian Golden
  Age), father of George IV and Rusudan, a subordinate king consort.
  The channel's #19 title "Exilarch David VI Soslan of Georgia"
  fuses him with a Babylonian exilarchate title that has no "David
  VI"; the fusion is channel synthesis. The channel's #34 line "the
  beautiful sister who reigned as the Queen of Georgia 1184 for
  1213" matches Tamar's reign. Sources:
  en.wikipedia.org/wiki/David_Soslan, en.wikipedia.org/wiki/Tamar_the_Great.
- **V-14. Benjamin of Tudela is real** (12th-century Jewish traveler,
  1159–1173), named in #19's chapter 7 title but never spoken in
  #19's captions. Source: Wikisource, *Curious Myths of the Middle
  Ages* (1876), Prester John.
- **V-15. No zoo exists in Fort Tryon Park.** The park (67 acres,
  Upper Manhattan) holds The Met Cloisters, a medieval-art museum
  opened 1938. Manhattan's zoos are the Central Park Zoo (and the
  Bronx Zoo, in the Bronx). The channel's #30/#31 claim that "Fort
  Triion Park Zoo in upper Manhattan is home to Phineas, a
  140-year-old Aadian green dragon" is false on its face. See
  Corrections below.
- **V-16. [NEW, script-verified] The 75-transcript scale.** 75 full
  transcripts on file (#1, #4, #6–#15, #17–#28, #30–#80): 72,528
  segments, 1,234,791 segment-words (1,162,263 caption text-words),
  1,805 chapter headings, 166.2 hours — verified by counting the
  files on disk. The 51-file range reproduces v2.0's published
  totals exactly (40,337 / 702,456 / 975 / 92.7h). [v4.0 update: see
  V-19 for the 102-transcript scale.]
- **V-17. [NEW, script-verified] The playlist totals.** 169 videos,
  471.1 hours total, verified by summing playlist_index.csv
  (1,696,033 seconds). The compounded 166.2 hours are 35.3% of the
  playlist; the 75 videos are 44.4% of the playlist. [v4.0 update:
  the compounded 254.5 hours are 54.0% of the playlist; the 102
  videos are 60.4%.]
- **V-18. [NEW, script-verified] Caption coverage.** 80 videos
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
  has the most chapters of the new 27 (97).

### Channel claims (recorded, not adopted)
Carried C-1–C-44 from v2.0 (the first bullet is v1.0's list, the
second is v2.0's NEW list, the last is the hijack frame); C-45–C-89
are new in v3.0. Each claim carries the video number and, where a
verbatim quote grounds it, the timestamp and link.
- **C-1.** Prester John = King David = Genghis Khan = Mansa Musa =
  Alexander = Arthur = Solomon (variously).
- **C-2.** Wang Khan = Moses.
- **C-3.** Mosoch/Mosak = Moses.
- **C-4.** Khan = Cohen.
- **C-5.** The Kenites/Rechabites = the lost tribes' law-keepers.
- **C-6.** Georgia = the exilarchs' kingdom.
- **C-7.** Chola II = Prester John.
- **C-8.** The Three Indias = the Americas.
- **C-9.** The Euphrates = a river in America.
- **C-10.** Anian/Anion = the biblical Arnon, in Peru.
- **C-11.** Quivira = a Hebrew kingdom.
- **C-12.** The Sambatyon separates the lost tribes.
- **C-13.** The Fountain of Youth is in America.
- **C-14.** 750 BC is really the 1200s.
- **C-15.** Chronology was invented by Scaliger/Petavius and rebuilt
  by Fomenko's "Russian scientists".
- **C-16.** The Act of 1871 formed a corporation that replaced the
  Constitution.
- **C-17.** Dragons are meteors and are real, living animals
  (Phineas, in captivity in New York).
- **C-18.** Antarctica holds dragons and "vibranium" (Wakandan and
  "anti-metal").
- **C-19.** The Voynich manuscript is 600-year-old "encrypted
  Hebrew".
- **C-20.** The copper-colored race of America are the true Americans
  and the lost tribes of Israel.
- **C-21.** Columbus was "100% African" by DNA.
- **C-22.** Daniel is the second son of David, older than Solomon,
  also called Killya.
- **C-23.** Anan Ben David = Moses, who wrote the Code of Laws.
- **C-24.** The Justinian Code IS the Mosaic law.
- **C-25.** Anan founded a faction of the Karaite sect but not the
  sect itself.
- **C-26.** Daniel al-Kumisi is put forward in #51's title as the
  answer to "Who Wrote the Code?" (a question, not a stated claim).
- **C-27.** Genghis Khan took the title King David after capturing
  David's son.
- **C-28.** Charlemagne called himself David.
- **C-29.** Jesse (David's father, "sinless") is Isa and also Prester
  John.
- **C-30.** Joshua is the son of David.
- **C-31.** The Three Moses are Moses, Maimonides and Mendelssohn.
- **C-32.** The Cathars are the Katai.
- **C-33.** The Khan of Appalachia is Prester John in North Georgia.
- **C-34.** The Black Christ is Daniel/the indigenous image.
- **C-35.** Elijah returning IS John the Baptist IS King of Kings.
- **C-36.** The Swan Knights are Davidic romance.
- **C-37.** The Olmec were the first civilization in the Americas.
- **C-38.** The Tangu are priest-kings and the Tangut in America.
- **C-39.** Genghis Khan fought a World War against King David.
- **C-40.** The Amazon queens (Tamar among them) held seats on
  Antarctica, in Africa and in South America, and the Antarctic
  Prince Charles Mountains were part of the Amazonian queendom of
  Sunda.
- **C-41.** Septimania is a Hebrew principality in France ruled by
  Jewish kings Theodoric I–II over the Seven Cities of Gold.
- **C-42.** The Fountain of Youth turns a man back to age 32 (or 30).
- **C-43.** The Arnon is the Amazon.
- **C-44.** The "hijack" frame: identities, timelines, scriptures
  and histories were deliberately falsified by a "they" (Vatican,
  Holy Roman Empire, Romanovs per Fomenko; "the Invader", the Pope,
  per #1); the investigation recovers the true identity.
- **C-45. [NEW] Sheba IS Lilith, Adam's first wife, mother of
  dragons (and of Nebuchadnezzar).** #64: "how to get from sheba to
  lilith" (1:08); "the targum connects her directly with lilly
  sheba with lilith directly" (23:45); "in kabbalah and zohar sheba
  isn't identified as a queen of a prosperous land but as lilith"
  (29:19). https://www.youtube.com/watch?v=0gXtnwc3iug
- **C-46. [NEW] Tamar II IS Bathsheba; David's mother is Rusadan;
  Rusadan and Sheba are titles.** #67: "queen tamar ii is bathsheba"
  (46:23); "david his mother is rusadan" (1:23:13); "rusadan is a
  title sheba is a title" (1:23:53).
  https://www.youtube.com/watch?v=aR3WmXwLKb8
- **C-47. [NEW] Nebuchadnezzar is the son of Solomon and Sheba.**
  #65: "if nebuchadnezzar is the son of solomon and sheba clearly
  he has a lot of a lot of swag" (12:48).
  https://www.youtube.com/watch?v=xrHSgSncWV8
- **C-48. [NEW] Uriah (Yuri) was Sheba's (ex-)husband; David slew
  him and took Sheba.** #68: "and uriah who's married to sheba"
  (59:41); "ex-husband is jury and sheba's ex husband is uriah the
  hit type manager" (1:00:00).
  https://www.youtube.com/watch?v=suL2NTBRFTo
- **C-49. [NEW] Afghan is the son of Jeremiah, who is the son of
  King Saul; Kish is Saul's father and leader of the sons of
  Israel.** #72: "afghan son of jeremiah who's the son of king saul"
  (29:17); "jeremiah had a son called afghan" (36:13); "saul's
  father is kish and the leader of the sons of israel was kish"
  (32:35). https://www.youtube.com/watch?v=a0dGdiWEQxM
- **C-50. [NEW] Kabul is Kabul, Missouri (spelled Cabool), named for
  an Indian chief.** #75: "is this the only place in america named
  kabul especially seeing that they're spelling it c-a-b-o-o-l"
  (57:42); #77: "old legends claim that kabul was named after the
  indian chief who lived there" (40:44).
  https://www.youtube.com/watch?v=hATIw-depPg
- **C-51. [NEW] The Green King (Noah) comes from the east in the
  last days, from Eastern Christian apocalyptic literature.** #58:
  "found in the concept of the green king found in eastern christian
  apocalyptic literature" (31:47); "noah green king the green one"
  (35:08). https://www.youtube.com/watch?v=oUJt2Dgy-Ps
- **C-52. [NEW] The emerald/sapphire staff passed from Eden to
  Joseph to Egypt.** #58: "from the garden of eden he took the stick
  this sapphire staff emerald scepter in his hand and went"
  (3:22:26); "after the death of jake joseph the nobles of egypt
  came into the house of joseph and they took the emerald staff the
  sapphire" (3:23:55).
- **C-53. [NEW] Kuvera is the origin of the word "copper"; Khyber =
  Heber = Eber; Quivira is the land of Eber.** #63: "we derived our
  word copper from kuvera's name eventually the nagas" (1:26:59);
  "kyber is the hebrew heber" (1:29:04); "heber so where's the land
  of eber where's the quivera kingdom" (1:32:07).
  https://www.youtube.com/watch?v=oIPiupaTLAk
- **C-54. [NEW] HaWah is the Creator's name: "was and be and is".**
  #66: "let there be light so when you're seeing was and be and is
  all that is hawah" (44:21).
  https://www.youtube.com/watch?v=IOwHe0RDkmI
- **C-55. [NEW] Zzyzx is where the Fountain of Youth is; Curtis
  Springer founded it in 1944.** #78: "research the zzzyzx role
  something tells me this is where the fountain of youth is"
  (1:04:41); "1944 everything changed for zzyzx a man named curtis
  springer" (1:15:26); #79: "zzyzx by curtis howe springer there he
  started the zz yzx mineral springs and health spa" (15:11).
  https://www.youtube.com/watch?v=1rDr6ct0HzE
- **C-56. [NEW] The Magi were placed in suspended animation; the
  Shaper of Worlds formed the world with Prester John as one of four
  muses.** #62: "john prepared to sit upon the seat of survival
  which would place him in suspended animation" (34:54); "when the
  shaper formed the world presto john was one of the four muses"
  (1:15:36). https://www.youtube.com/watch?v=PUZT8SqM-vE
- **C-57. [NEW] The five magical stones of the Letter heal, and
  beyond the river of stones are the Ten Tribes.** #70: "a stone a
  stone mine of extraordinary power having the strength in it you
  may say of incredible medicine" (8:26); "truly beyond the river of
  stones are the 10 tribes of jews" (15:06).
  https://www.youtube.com/watch?v=tiNmEDHcJUg
- **C-58. [NEW] Calalus (Kalelus) = Cibola = the promised land,
  founded 1st century BC by a Babylonian exodus; Camelot is
  Calalus.** #63: "so sibola is interchangeable with kalelus they
  talk roman jewish colonies we're talking hebrew" (2:22:13); #65:
  "kalelus was founded in the first century bc by babylonian exodus
  known as sylvanus" (54:45); "kalelus means promised land"
  (1:57:48); #74: "camelot is kalelus and sir lancelot" (1:52:04).
  https://www.youtube.com/watch?v=oIPiupaTLAk
- **C-59. [NEW] Tanduk/Tenduc is the plain where Prester John fought
  the Khan.** #74: "he went against him with all his people and they
  went so far that they came to the plane of tanduk and there they
  made camp" (1:09:23).
  https://www.youtube.com/watch?v=MPh7h3S1qI4
- **C-60. [NEW] The dragon's etymology is "to see"; dragons are the
  burning ones; kundalini is the dragon.** #74: "they call it the
  kundalini rising we say the dragon the dragon etymology just means
  to see" (33:14); "then we're talking the burning ones the fiery
  looking" (33:31).
- **C-61. [NEW] The greatest of earthly rulers chooses the simple
  title "Prester".** #79: "the greatest of earthly rulers chooses
  to be known by the simple title prester instead of by some more"
  (3:11:23). https://www.youtube.com/watch?v=QX8MDtPLBiU
- **C-62. [NEW] Nearly 5,000 Templars were arrested simultaneously
  throughout France.** #79: "nearly 5 000 templars were arrested
  simultaneously throughout all france and put in prison" (3:19:03).
- **C-63. [NEW] Columbus compiled the Book of Prophecies and was
  looking for Mount Zion/the lost tribes, not just new lands.** #79:
  "because the book of prophecies was compiled by christopher
  columbus" (2:08:49); "columbus wasn't just looking to discover
  some new lands he was looking" (2:10:55).
- **C-64. [NEW] The 1122 patriarch (John, patriarch of the Indians)
  visited Pope Callixtus II.** #80: "president john was patriarch
  john of india who visited pope collects this ii in 11 22"
  (2:44:32). https://www.youtube.com/watch?v=goN0NShfvCw
- **C-65. [NEW] Kublai Khan ruled 1260–1294.** #73: "in the meantime
  in china where's china kublai khan 1260-1294" (1:44:06).
  https://www.youtube.com/watch?v=S7bLNunWE44
- **C-66. [NEW] Charles V (1500–1558), Holy Roman Emperor, is the
  recurring "Charlesy boy".** #80: "holy roman emperor charles v
  1500 to 1558 say it with me naga" (26:57); "and every time we talk
  about our press to flow we always gotta bring it back to old
  charlesy boy" (0:18).
- **C-67. [NEW] Dante's Inferno correlates with the Mongol/Great
  Khan flow.** #71: "he didn't know that dante inferno was so
  closely correlated with this mongol flow and the great khan flow"
  (2:52:22). https://www.youtube.com/watch?v=bubO9u4H-kY
- **C-68. [NEW] A king of the Nubian Christians will destroy
  Mecca.** #71: "in addition foretold that a certain king of the
  nubian christians would destroy the city of mecca and cast out the
  scattered bones of the" (3:14:44).
- **C-69. [NEW] Joseph's body/Egyptian bodies were found in the
  Grand Canyon; the Grand Canyon is where the Grand Khan is.** #72:
  "why are they finding you know these egyptian bodies in the grand
  canyon" (22:29); "reports of them finding the body of joseph so
  you know within this grand canyon" (23:19); "this is where the
  press to be right that's where the grand khan is right the grand
  canyon right" (1:04:23).
- **C-70. [NEW] Black Cathay = the melanated tribes of the promised
  land in Asia/India Superior.** #74: "which meant black cathay or
  these melanated tribes of the promised land right here in asia or
  india superior" (1:02:49); #78: "black cathay as they call him
  these nagas in india superior" (32:49).
- **C-71. [NEW] The Red Jews of pre-modern Yiddish folklore will
  liberate the Jews at the end of exile.** #58: "the jews knew that
  when the exile will come to an end the red jews" (1:29:56); "they
  were sure that the red jews would have come a long way to liberate
  us" (1:31:06).
- **C-72. [NEW] The Church of the East operated freely throughout
  China around 1275.** #73: "the church of the east could operate
  freely throughout china around 1275 and east syria arc diocese"
  (1:51:07). https://www.youtube.com/watch?v=S7bLNunWE44
- **C-73. [NEW] Prester John is ~1,200 years old, took six baths in
  the Fountain of Youth, and regains the age of 32.** #78: "to say
  prestigious like 1200 years old he took six baths to the fountain
  of youth" (25:59); "some say preston was 1200 at least so he'll
  regain the age of 32" (54:45).
- **C-74. [NEW] MHOE = "Most High Over Everything"; KTC = "Keep the
  Code" — the community's code.** #67: "ktc that mean keep the code"
  (0:00); #77: "that's mhoe most high over everything" (1:06:10).
- **C-75. [NEW] The Sambatyon is the series' stated goal again:
  "searching for the sambanyan".** #58: "fifty seven and together we
  are searching for the sambanyan" (3:26:39).
- **C-76. [NEW] David is "the Innocent," innocent of murder
  (Uriah).** #69: "innocence see king david is innocent of murder so
  i will compass your altar" (2:22:25).
  https://www.youtube.com/watch?v=Nt3AYn1CXTs
- **C-77. [NEW] The Voynich manuscript is a 15th-century copy; Ethel
  Voynich died in NYC in 1960 at 96; she called it "the cipher
  manuscript".** #76: "the so-called voynich manuscript is a 15th
  century copy" (3:42:16); "in new york city 1960 a musician and
  writer by the name of ethel voynich died in her home at the age of
  96" (3:49:32); "of voynich it of course had another name the
  cipher manuscript at least that is what ethel called it" (3:54:00).
  https://www.youtube.com/watch?v=WQXKjMNOQ3c
- **C-78. [NEW] The Piri Reis map (1513) and Hapgood's work show
  Antarctica.** #57: "piri Reis map another of my favorite maps this
  baffling Perry Reis map of 1513" (8:01); "this controversy was
  precipitated when Professor Charles Hapgood published" (12:08).
- **C-79. [NEW] The Ananites are Anan's followers; Anan proclaimed
  himself exilarch and was arrested.** #75: "his devoted followers
  who were called ananites" (2:06:46); "when anan's proclamation of
  himself as ex-larp became known he was arrested by the authorities
  one sunday" (1:56:52).
- **C-80. [NEW] The Fisher King is the keeper of the Holy Grail.**
  #59: "you know excalibur swords fisher kings is a title given to
  the keeper of the holy grail" (2:54:07).
  https://www.youtube.com/watch?v=ZCKaPwnDxpc
- **C-81. [NEW] The scepter passed from Adam to Moses.** #71: "he
  supposedly carried a scepter carved with pure ammo same scepter
  adam had same scepter you know uh moshe head right" (2:20:11);
  "the scepter the same scepter that moshe had to pluck out of the
  garden of red" (49:23).
- **C-82. [NEW] Phineas is still captive and must be freed ("free
  Phineas").** #61: "or dragons and dragons or real free phineas for
  in fact the princes or the khans of these indians are accustomed
  to" (3:03:06); #79: "we might have to free phineas huh is that
  what you say do they move phineas" (1:18:47).
- **C-83. [NEW, chapter-title level] The Three Indias are at civil
  war.** #68, ch. 34 "The three Indias civil war" (2:20:20) — the
  spoken text does not state it in so many words.
- **C-84. [NEW, chapter-title level] The Queen of Heaven is marked
  with cakes bearing her image.** #65, ch. 5 "Ritual and spiritual
  baking" (7:27) and ch. 13 "The symbolism of cakes" (29:05) — the
  Jeremiah 7:18 motif, stated in chapter titles; the spoken text
  discusses the cakes without one clean sentence.
- **C-85. [NEW] The "noble image of the Negro" is the last noble
  image, destroyed and to be raised up.** #76: "all hope of a noble
  image of the negro so when they demystify" (3:28:10); "but until
  then all hope of a noble image now you got obama you got martin
  luther king" (3:32:50).
- **C-86. [NEW] The world stands on pillars (twelve by the tribes,
  or seven by the Seven Cities); the world has a foundation stone.**
  #75: "some say it stands on twelve pillars according to the number
  of the tribes of israel" (7:30); "others say that it stands or
  rests on seven pillars god like the seven cities ago" (7:40); "the
  world has a foundation stone" (24:28).
- **C-87. [NEW, chapter-title level] Shambhala has seven kingdoms.**
  #67, ch. 5 "Seven kingdoms of Shambhala" (8:24) — chapter-title
  level; "Shambhala" is spoken 5 times in #67.
- **C-88. [NEW, title level] The Emerald Foundation Stone and the
  Pillars of Anian.** #75's title; the foundation stone and the
  pillars are spoken (#75, ch. 7, 13), but "Anian" is never spoken
  in #75 (0 hits) — a title-vs-spoken gap.
- **C-89. [NEW] Rubani, Gadi & Mani are Reuben, Gad & Manasseh;
  David King Reuben is Roger/Raja Chola II.** #57: "we're gonna talk
  a little about the rhubari the gaudy the money the reuben gad
  manasa connection" (6:36); "and this David King Reuben is the
  exact same person is Roger here raja chola ii" (2:53:25).
  https://www.youtube.com/watch?v=Ld6Yck9wLaw
- **C-90. [NEW] Two William Harrisons: William Henry Harrison,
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

### Inferences (by the investigator, from transcript text)
- **I-1. Four arcs, not three.** v2.0 said three arcs (hunt, code,
  war). v3.0: the new 24 add a fourth — the queens/genealogy arc
  (#63–#69) — and a fifth, the community arc (MHOE/KTC, #67/#77),
  is now visible. The arcs are named by the series' own chapter
  titles and by counts: "Queen" 255→818, "Sheba" 95→544, "Lilith"
  0→100, "KTC" 0→141.
- **I-2. The channel reads aloud from books.** v2.0's inference
  stands and is extended: in the new 24 the sources named on camera
  are more scholarly (Baum & Winkler, Hapgood, the 1911
  Encyclopaedia Britannica, the Book of Jubilees, Dante, Targum
  Sheni) and less self-published. The channel still reads long
  passages verbatim — the method is unchanged, the shelf is better.
- **I-3. The channel is aware its sources are contested.** v2.0
  inferred this from the channel's own caveats. v3.0 adds the
  channel's on-camera self-correction: "we got it wrong but keep
  that in mind the sheba tamar connection" (#68, 58:57). A channel
  that corrects itself on camera is a channel that knows its
  identifications are revisable — which makes the identifications
  hypotheses, not findings.
- **I-4. Hosea 3:4-5 is the series' programmatic text.** "Hosea" now
  134 hits in 41 files (v2.0: 44 in 26); #79 alone adds 6. The
  chapter "Hosea 3:4-5 — The Children of Israel" recurs across the
  series. The series' thesis — Israel without king or priest,
  restored at the end of days — is Hosea 3:4-5 read as prophecy.
- **I-5. The Three Moses inference still stands unresolved.** v2.0
  inferred three Moseses (biblical Moses, Maimonides, Mendelssohn)
  from the title "The Three Moses" (#46) and the "Moses" counts. The
  new 24 add 0 hits for "Maimonides" and 0 for "Mendelssohn"; "Three
  Moses" is still never spoken as a list. The inference remains an
  inference, and it is now weaker than it was in v2.0: the channel
  has not returned to it in 24 videos.
- **I-6. "David" is a title — and now "Sheba" is a title too.**
  v2.0 inferred that "David" functions as a title in the channel's
  usage (a role, not a person). #67 makes it explicit for Sheba:
  "rusadan is a title sheba is a title" (1:23:53). The channel's
  resolution to its own identity pile-ups is to turn names into
  titles — which means any equation (X = Y) can be re-made by
  changing which title a person holds. The equations are therefore
  unfalsifiable within the system.
- **I-7. [NEW] "Monkey" is Möngke Khan — and the channel says so.**
  #74: "this mangi is monkey" (42:07). The caption renders the
  Mongol emperor's name as "monkey"; the channel's gloss is the
  evidence for the reading, not the caption alone. Inference: other
  grotesque caption renderings in the new 24 ("hawaii" for HaWah,
  "hit type" for Hittite, "ex-larp" for exilarch) are the same
  phenomenon, and the channel's spoken gloss — where it exists — is
  the only safe way to resolve them.
- **I-8. [NEW] "Joy world" is the spoken form of description-era
  "JoiWorld".** "Joy world" (two words) has 22 hits in 9 files, all
  in #57–#80; the one-word spelling "JoiWorld" still has 0 hits in
  the transcripts. The description-era "JoiWorld" (v0.2) is therefore
  a description artifact; the spoken form is two words. Inference
  only — the channel never says "joy world is what I wrote as
  JoiWorld" on camera.
- **I-9. [NEW] The series' center of gravity has moved from
  identity-hunt to genealogy and queens.** The new 24's dominant
  terms are genealogical: "Sheba" +449, "Tamar" +173, "Afghan" +287,
  "Jeremiah" +255, "Saul" +103, "Kish" +43, "Queen" +563, "Lilith"
  +100, "Kabul" +77, "Kheeber/Kyber" +113. The hunt terms ("Prester
  John" itself, "Fountain of Youth", "Sambatyon") are still present
  but are now the background; the foreground is who begat whom.
- **I-10. [NEW] The Khan-vs-John war is now a named war with a
  battlefield.** v2.0 inferred a "war" arc from the Khan counts and
  the "Genghis Khan fought a World War against King David" claim
  (C-39). #74 names the battlefield (Tanduk, C-59) and #73 names the
  Khan's reign (Kublai 1260–1294, C-65). The war is now a dated,
  placed event in the channel's system — which makes it testable
  against the historical record of the Battle of Yehuling (1211) or
  the Mongol campaigns, none of which the channel cites.
- **I-11. [NEW] The channel's method in the new arc is: read a
  source aloud, then equate its figures with the Davidic line.**
  #64 reads Targum Sheni/Kabbalah/Zohar, then equates Sheba with
  Lilith; #65 reads the Quran, then equates Nebuchadnezzar with
  Solomon's son; #72 reads a genealogy, then equates Afghan with
  Jeremiah's son. The reading is verifiable (the source is named);
  the equation is not (it is the channel's move). Separating the
  two is the whole of this compound's method.
- **I-12. [NEW] "Title" is the channel's resolution to identity
  pile-ups.** When two identifications collide (Sheba is a person
  and also Bathsheba; David's mother is Rusadan and also Sheba),
  the channel resolves it by declaring the name a title (C-46).
  This is a productive move for the channel (it lets the system
  keep growing) and a fatal one for falsifiability (any
  contradiction can be dissolved the same way). The compound records
  the move; it does not adopt it.
- **I-13. [NEW] The community code (KTC/MHOE) is the
  investigation's endpoint turning into an organization.** In #67
  KTC is "keep the code"; in #77 MHOE is "most high over
  everything" and is spoken as the community's name for itself
  (15 hits in 10 files). The investigation is no longer only
  studying a code; it is naming a community by a code. That is a
  new kind of claim in the series — a claim about the present, not
  the past — and it is the only claim in the new 24 that can be
  checked by looking at the community rather than at history.
- **I-14. [NEW] The series' center of gravity has moved again —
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
  now ("welcome to the 100th", 0:28).

### Unverified (the channel asserts it; no live check was run, or the check failed)
Carried U-1–U-15 from v2.0; U-16–U-32 are new in v3.0. "Unverified"
means no check was run in this version — not "false".
- **U-1.** The book read in #38, pp. 166–167 ("The first American
  president was a black man", "John Hanson" — never identified on
  camera, no author named in the extracted segments).
- **U-2.** The "dragon book" read in #30–#31 (the source of the
  Phineas material — no author or title named in the extracted
  segments; the Templeton Dragon Fund is the only dragon source
  that checks out, V-7).
- **U-3.** Hamilton's *Fountain of Youth* (play, named in #4's
  chapter 9 title, never spoken) — not identified.
- **U-4.** The "cipher of the monks" and Newbold's Voynich work
  (#1, 3:01:04–3:01:14) — named, not checked.
- **U-5.** Franklin's "Observations Concerning the Increase of
  Mankind" / essay on complexion (#3) — named, not checked (and #3
  has no captions, so the reading cannot be verified from the
  transcript).
- **U-6.** The *Book of Jehovih* (#1) — named, not checked.
- **U-7.** The 1507 English version of the Letter of Prester John
  (#1, 2:32:31–2:32:40) — named, not checked.
- **U-8.** Alberic's *Chronica* (1232) as the source for the 1165
  Letter (#1) — named, not checked against a specific edition.
- **U-9.** The "Qum Drop Nation GPT" (#1, ch. 7) — a character in
  the series' descriptions; no such GPT is identifiable from the
  transcripts.
- **U-10.** The $999 book (and now "a thousand dollar book", #68,
  56:25 and 56:33) — still unidentified; it is the channel's most
  expensive source and the source of the Uriah=Yuri equation.
- **U-11.** The origin of the name "Killya" (#2) — not identified
  (and #2 has no captions).
- **U-12.** Theodoric of Septimania (#21) — not checked against the
  historical Theodoric.
- **U-13.** The Amazonian queendom of Sunda and the Prince Charles
  Mountains (#16/#17) — not checked (and #16 has no captions).
- **U-14.** Harold Lamb's *Genghis Khan: The Emperor of All Men*
  (#20, ch. 6) — named, not checked.
- **U-15.** The Fountain of Youth ages, 30 vs 32. v2.0 left this
  open; v3.0 updates the count: "age of 32" now 25 hits in 18
  files, "age of thirty/30" 5 hits in 5 files, and the 30 reading
  stands alone in #50. v4.0 updates it again: "age of 32" now 36
  hits in 23 files, "age of thirty/30" still 5 hits in 5 files
  ("age of thirty" 2, "age of 30" 3). Neither age has been checked
  against any source — the count now favors 32, but the count is
  not a source.
- **U-16. [NEW] Curtis Springer and the Zzyzx history as told in
  #78/#79.** The channel reads a Zzyzx history aloud; no live check
  was run in v3.0. The 1944 date and the "mineral springs and health
  spa" account are the channel's reading, not a checked fact.
- **U-17. [NEW] The Targum Sheni identification of Sheba with
  Lilith.** #64 attributes it to the Targum ("the targum connects
  her directly with lilly sheba with lilith directly", 23:45) and
  to Kabbalah and the Zohar (29:19). Whether the Targum Sheni says
  that was not checked in this version.
- **U-18. [NEW] "Daniel Stein [Kokin]" and the Sambatyon/Red Jews
  source.** #77: "i'm reading to daniel stein k-o-k-i-n" (3:27:01).
  The name is garbled in the captions; no identification was made.
- **U-19. [NEW] "Entangled Stories" and the Red Jews source.** #58
  names a source for the Red Jews material ("entangled stories");
  it was not identified in this version.
- **U-20. [NEW] The Kabul, Missouri "Indian chief Kabul" legend.**
  #77: "old legends claim that kabul was named after the indian
  chief who lived there" (40:44). The legend was not checked.
- **U-21. [NEW] The Uriah = Yuri equation and its source.** #68
  reads it from the $999/"thousand dollar" book (U-10); the book is
  unidentified, so the equation is doubly unverified.
- **U-22. [NEW] Calalus as a Roman-Jewish colony founded in the 1st
  century BC by a Babylonian exodus.** #65: "kalelus was founded in
  the first century bc by babylonian exodus known as sylvanus"
  (54:45). The founding date and the "Sylvanus" figure were not
  checked.
- **U-23. [NEW] The 1911 Encyclopaedia Britannica Prester John
  entry as read in #80.** The channel says it read the entry while
  in prison; the entry itself was not checked live in this version.
- **U-24. [NEW] The Ethel Voynich / Voynich history as told in
  #76.** The dates (died NYC 1960, age 96) and the "cipher
  manuscript" name were not checked live in this version.
- **U-25. [NEW] "MHOE" as a community name.** Defined on camera
  (#77, 1:06:10) as "most high over everything", but its origin
  beyond the expansion — who coined it, when — was not checked.
- **U-26. [NEW] Whether "joy world" = "JoiWorld".** The two-word
  spoken form (22 hits) and the one-word description form (0 hits
  in transcripts) are the same term only by inference (I-8). Not
  verified.
- **U-27. [NEW] The "Achilleb" name for Daniel.** #65: "this is
  achilleb also known as daniel" (38:33). The variant is new and
  its origin was not identified.
- **U-28. [NEW] The Green King / Eastern Christian apocalyptic
  literature source.** #58 names the literature but not the book;
  the source was not identified.
- **U-29. [NEW] The "Book of Prophecies" study ("Exegesis of
  Empire...").** #79: "exegesis of empire the exegesis of empire i
  think it's called the book of prophecies" (2:06:46). The title is
  named on camera; the author is not named in the segment, and the
  study was not checked.
- **U-30. [NEW] The Piri Reis / Hapgood reading in #57.** The
  channel reads from a source on Hapgood; the source's title was
  not given on camera in the extracted segments, and the reading
  was not checked.
- **U-31. [NEW] The "noble image" quotation ("Whom I Will Raise Up
  For Them").** #76 reads a passage on the noble image of the Negro;
  the biblical source (Jeremiah) was not checked against the
  transcript's wording in this version.
- **U-32. [NEW] The "Rapture" mentions (#58, #73).** Two hits, both
  passing, no source named on camera. The channel's eschatology is
  not developed in the extracted segments; nothing further can be
  said.
- **U-33. [NEW] The Harrison/Garland genealogy** (Louisa Harrison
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
  2:38:26).

## Corrections to v3.0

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
   (`\bhawa\b|\bhawah\b`) reproduces Files (25), v2.0 (7) and
   #66 (21) exactly but gives 111 hits, 5 short of 116 (#75: 10 vs
   printed 11). The 5-hit gap is unexplained; v4.0 uses 111 and
   flags the gap. (Note: `hawaii` alone gives 657 hits — it is NOT
   the pattern; the pattern is the word "hawa"/"hawah".)
3. **Lady Hana 110→27 (v3.0 column) / 42 (102-file).** v3.0 printed
   110 hits / 19 files / v2.0 20 with #60=24, #67=15, #77=11,
   #72=10. No clean pattern reproduces those numbers: 15 candidate
   patterns were tested (including `hana`, `hannah`,
   `\bhana\b|\bhannah\b`, `hana|hannah`, `hana(?![hn])`,
   `kana`, `\bana\b`) and none reproduces 110/19/20 with those
   per-file peaks. Restated on the word 'hana' (`\bhana\b`): 27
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

## Corrections to v2.0

Numbered, each with the evidence. "v2.0 said" is quoted or
paraphrased from analysis/COMPOUND.md; the correction is verified
from the 75 files on disk.

1. **Phineas returns.** v2.0 said Phineas is "never named again after
   #32". The new 24 add 5 hits: #61, #62, #69, #70, #79, one each —
   including "free phineas" (#61, 3:03:06) and "we might have to
   free phineas huh" (#79, 1:18:47). Phineas is now a prisoner to be
   freed, not a forgotten dragon. Vibranium and Koba still never
   return (0 new hits) — that part of v2.0 holds.
2. **The Sambatyon returns.** v2.0 said it "stops after #42". The new
   24 add 21 hits across the Sambatyon variants (#58: 8, #77: 6,
   #76: 4), and #58 closes on it: "together we are searching for
   the sambanyan" (3:26:39). The series' stated goal is the
   Sambatyon again. "Lost Tribes" likewise rises 105→221 (+116).
3. **The dragon arc reignites.** v2.0 said the dragon arc "cools".
   The new 24 add 398 "Dragon" hits (741→1,139), ~16.6 per video,
   and "Naga" adds 631 (174→805) to become the dominant dragon
   vocabulary. #70 is a whole video of dragons ("Infinite Thousands"
   vs #30's "Phineas is the last great dragon still alive today" —
   a direct tension, recorded in §23).
4. **The 1122 patriarch returns.** v2.0 said the first 51 had "no new
   material" on the 1122 patriarch after #37. True for that range;
   overturned for the new range: #80 restates it ("president john
   was patriarch john of india who visited pope collects this ii in
   11 22", 2:44:32) and #75 mentions it (3:37:39).
5. **The Amazon queens are a standing arc, not a passing claim.**
   v2.0 listed the Amazon queens as one claim (C-40) among many.
   The new 24 make it the fourth major arc: "Sheba" +449 (95→544),
   "Lilith" 0→100, "Tamar" +173 (50→223), "Queen" +563 (255→818).
   #64–#69 are, in effect, a queens arc.
6. **Antarctica returns — as a map, not as a dragon's lair.** v2.0
   treated Antarctica as part of the cooling dragon/Highjump arc
   (60 hits in the first 51, concentrated in #33–#34). The new 24
   add 135 hits (60→195 total, 19 files): #57 alone has 43, #64 has
   34, #73 has 17. The new Antarctica is the Piri Reis/Hapgood
   Antarctica (#57) and the Amazon-queendom Antarctica (#64) — a
   cartographic and genealogical setting, not the Operation Highjump
   setting of #33.
7. **Fomenko is nearly silent.** v2.0 treated Fomenko's New
   Chronology as a live method in the series. The new 24 add 2 hits
   (#57: 1, #65: 1). The chronology-war arc that Fomenko anchored
   in the first 51 is not carried forward; the new arc is genealogy,
   not chronology.
8. **The Fountain of Youth age leans 32, not 30.** v2.0 left the
   30-vs-32 question open. The new 24 settle the count, not the
   source: "age of 32" now 25 hits in 18 files vs "age of
   thirty/30" 5 hits in 5 files, and the 30 reading stands alone in
   #50. #78 confirms 32 twice (54:45, 1:11:16). Neither age has been
   checked against a source (U-15).
9. **Mansa Musa 6→7.** v2.0 counted 6 hits. #57 adds one
   (1:16:34). The identification "Mansa Musa = Prester John" is
   not re-argued in the new 24; it is simply re-asserted once.
10. **MHOE, Jadaron and Rapture leave the zero list.** v2.0 listed
    them as never spoken. MHOE: 15 hits in 10 files, defined on
    camera (#77, 1:06:10). Jadaron: 12 hits in 6 files, now spoken
    as spelled. Rapture: 2 hits (#58, #73). All three are new-24
    vocabulary.
11. **"Joy world" is spoken 22 times — as two words.** v2.0's
    zero-list item "JoiWorld" (one word) still has 0 hits in the
    transcripts. But "joy world" (two words) has 22 hits in 9
    files, all in the new 24. v2.0's zero list was right about the
    spelling and wrong about the term: the spoken form is two
    words (I-8).
12. **"Red Jew" was never counted in v2.0.** v2.0 discussed the Red
    Jews as a new-arc topic but never counted the term. It has 32
    hits in 5 files — 9 in #41, 1 in #46 — so the Red Jews predate
    the new arc; #58/#77 are a return, not an introduction.
13. **The #58/#59 seam holes are FILLED.** v2.0's "What remains"
    item 2 asked for the #58/#59 seam holes to be filled. Done
    2026-11-29: #58 +14 segments, #59 +16 segments, banked from
    the tail reads. The same applies to #67/#68 (+14/+13) and
    #72/#73/#74 (+20/+24/+14).
14. **Three Moses, Maimonides, Black Christ, Olmec, Exilarch
    (as spelled), Karaite (as spelled) — the arcs END.** v2.0
    carried these as live arcs. The new 24 add 0 hits for each:
    "Three Moses" 0, "Maimonides" 0, "Mendelssohn" 0, "Black Christ"
    0, "Olmec" 0, "Exilarch" 0 (as spelled; "ex-larp" and "exile
    arks" are the spoken renderings), "Karaite" 0 (as spelled; "car
    is" continues in #60 and #68). The inference I-5 (Three Moses)
    is now weaker than v2.0 left it.
15. **KTC and the Code continue — the Code is now the community's
    code, not only the object of study.** v2.0 counted "Code" 224
    in 42 files; v3.0 counts 402 in 52 files. KTC (141 hits, 15
    files) and MHOE (15 hits, 10 files) are new-24 vocabulary, and
    the code is now what the community keeps (I-13), not only what
    the investigation decodes.
16. **Four arcs, not three.** v2.0 said three arcs (hunt, code, war).
    v3.0: the queens/genealogy arc (#63–#69) is a fourth, and the
    community arc (MHOE/KTC) is a fifth in formation. The war arc
    is now a named war (Tanduk, C-59) rather than a motif.
17. **Chapter inventory: 1,805 headings, 1,694 distinct.** v2.0
    counted 975 chapters in 51 files. The new 24 add 830. Most
    repeated: "the fountain of youth" 7, "prester john
    investigation" 7, "the quest for prester john" 6, "conclusion"
    5, "the voynich manuscript" 5. #79 has the most chapters (116);
    #64 is second (103).
18. **Six seam-affected term counts.** Re-counting the 51-file range
    from disk reproduces v2.0's published totals exactly — except
    six terms, which differ by 1–2 hits because of the #55/#56
    seam-fill segments banked after v2.0: Dragon 740→741, Nation
    497→499, Restore 434→435, City 310→311, Wall 145→146, Sword
    106→108. Only Dragon was corrected in print in v2.0; the other
    five are recorded here.
19. **The Karaite "car is" rendering continues.** v2.0 noted "car
    is" as the caption rendering of "Karaite". It continues in the
    new 24: #60 (2:41:53) and #68 (2:14:30). No clean count is
    possible — the phrase also occurs as ordinary English.
20. **Qumran 6→8, Silk Road 2→20, Quran 17→42.** v2.0's zero-list
    and low-count items move: Qumran is now spoken in #52, #55,
    #60, #65; "Silk Road" rises 2→20; "Quran" rises 17→42 (#65
    alone reads the Quran's Sheba passages). The v0.2-era claim that
    these terms never appear is now doubly dead.
21. **Scale: 54→75 transcripts banked, 115→94 stubs,
    19.7%→35.3% of playlist hours.** v2.0 covered 51 transcripts
    (92.7 hours). v3.0 covers 75 (166.2 hours). The compounded
    corpus is now 72,528 segments and 1,234,791 segment-words.
    The remaining work is 94 stubs and 5 no-caption videos.
22. **Koba and Vibranium still never return — the hold stands.**
    v2.0 said Koba and Vibranium never return after #32. The new
    24 add 0 hits for each. This is the one v2.0 "never returns"
    claim that survives the new 24 intact, alongside Three Moses
    and the Black Christ.

## Books and sources cited (direct vs indirect) — updated for v4.0

**Direct (read aloud or named on camera in the transcripts):**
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
U-44).

**Indirect (named in chapter titles or descriptions, not read aloud
in the extracted segments):** the *Book of Jehovih* (v2.0, U-6);
Hamilton's *Fountain of Youth* (v2.0, U-3); Harold Lamb's
*Genghis Khan* (v2.0, U-14); the $999/"thousand dollar" book (U-10
— the channel's most expensive source, still unidentified).

**Carried from v2.0 (direct):** Rafinesque, *American Nations*
(1836); Matlock, *India Once Ruled the Americas!*; Cooper, *Behold
a Pale Horse* (Protocols note, verbatim, V-12); the 1165 Letter
(V-1); *Dum Diversas* and *Romanus Pontifex* (V-11); Webster's 1828
dictionary (V-8); Fomenko's New Chronology (V-10); the *Book of
Jubilees* is new in v3.0 (see above).

## Title-vs-spoken gaps — updated for v4.0

Carried from v2.0: #19 Benjamin of Tudela (title only, never
spoken); #46 "The Three Moses" (title only, never spoken as a
list); #51 Daniel al-Kumisi (title only). New in v3.0:
- **#57:** "Orkhon" — 0 spoken hits despite the title.
- **#59:** "Kofar-al-Turak" — 0 spoken in #59; "Kinite" — 0 spoken
  in #59.
- **#60:** "Kash"/"Kassite" — 0 spoken in #60.
- **#67:** "Maakhah" — 0 spoken despite the title.
- **#68:** "Bagrationi" — spoken as "bagrats" (45:16); a rendering,
  not a gap.
- **#70:** the report's chapter titles ("The five magical stones")
  do NOT occur in the PDF — the PDF's titles govern; the stones
  themselves ARE spoken (8:26, 15:06).
- **#71:** "Scepter of Adam" / "Guardian of Adam's body" — the
  exact phrases have 0 hits; the content (the scepter passing
  from Adam to Moses) IS spoken (49:23, 2:20:11).
- **#74:** "Parsifal" — 0 spoken in #74 despite the title; the
  single hit is in #71.
- **#75:** "ANIAN" — 0 spoken in #75 despite the title. The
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
  — spoken as "kivara/cavaria" (#107, 2:40:49–2:41:15).

## What remains

1. Transcribe #108–#169 (next: #108 jzQF7UugwQw, #109 eOFTniUt_tE,
   #110 nTWDSu1z1JU). 67 stubs remain.
2. Whisper-from-audio for the 5 no-caption videos (#2, #3, #5,
   #16, #29) — the only route, not yet done.
3. Identify the #38 book (U-1), the #30–#31 dragon book (U-2),
   and the $999/"thousand dollar" book (U-10).
4. Resolve the Three Moses list (I-5) — still unresolved after 27
   more videos; "Maimonides" and "Mendelssohn" add 0, "Three Moses"
   adds 2 (9 total); the inference is weaker still, not stronger.
5. Re-run the term counts at 125 transcripts (the next compound
   milestone — the 100-transcript milestone is this draft).
6. Build the myth-deciphering synthesis only on
   transcript-verified claims — the Verified pile (V-1–V-18) and
   the channel claims as recorded, never as adopted.
7. Re-resolve the 4,489 truncated description URLs via live
   browser (carried from v2.0 — not done in v3.0).
8. Check the "Qum Drop Nation GPT" descriptions against
   transcripts once the late era is banked (carried from v2.0).
9. Fill the open holes: #76 4:07:13–4:07:34 (21s, 3 hole-anchor
   segments, NOT PDF-corroborated); #79 3:56:56–3:57:12 (1
   hole-anchor, 3:57:05) and the genuine 52s gap 3:59:52–4:00:44;
   #80 the genuine 20s gap 1:33–1:53; #78 the genuine 31s gap
   1:31:23–1:31:54. The genuine gaps are recorded, not filled —
   the captions simply do not cover them.
10. Establish whether the transcript file for playlist position 27
    (titled "Prester John #26") is the original episode 27 or the
    supplement (U-41/C-117).
11. Identify the "James Lee document" (U-37), the "Noble Drew Ali
    map" (U-44), the Indiana University Press Pushmataha article,
    and the Peter Partner reading (U-40).

# APPENDIX — v0.2 sections, preserved, DESCRIPTIONS-ONLY

Everything below is v0.2 (2026-11-27), preserved verbatim except for
the notes in brackets. It rests ONLY on video descriptions (and, for
the external flags, on live site checks) — NOT on transcript text.
Do not cite it as transcript-verified. Where v1.0, v2.0, v3.0 or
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
(#82/#85/#87, 6 new hits).]
[v2.0 note: "Qum 9" is the Qum Drop Nation GPT character, not Qumran
— but Qumran is now spoken in the transcripts (#52, #55), so the two
must be kept apart with extra care. "Silk Road" and "Quran" have also
left the zero list since v0.2.]
[v3.0 note: "Qum 9" is the Qum Drop Nation GPT character, not Qumran
— Qumran is now spoken in #52, #55, #60, #65. "Silk Road" (2→20)
and "Quran" (17→42) have left the zero list since v0.2. MHOE,
Jadaron and Rapture have now left it too — MHOE is defined on camera
in #77 ("most high over everything"), Jadaron is spoken as spelled,
and "joy world" (two words, 22 hits) is the spoken form of the
description-era "JoiWorld".]

## Top linked domains (by occurrence) — DESCRIPTIONS-ONLY, 147-description base, NOT re-run on the final 169-description set
en.wikipedia.org 516; 432thedrop.com 460; books.google.com 259;
geni.com 196; gofundme.com 167; biblehub.com 155; paypal.com 118;
britannica.com 99; webstersdictionary1828.com 98; google.com 87;
streaming.radio.co 78; upload.wikimedia.org 76; jstor.org 57;
etymonline.com 53; serenityhome.wordpress.com 51; archive.org 50;
jewishencyclopedia.com 48; case.edu 47.

## Description-text term counts (147 descriptions; titles excluded) — DESCRIPTIONS-ONLY
Prester 92; Khan 86; America 70; Dragon 50; David 43; Patreon 32;
India 13; Qum 9; Antarctica 5; Solomon 5; Voynich 4; Moses 4;
Mongol 2; Tamar 2; Georgia 1; Ethiopia 0.
Note: "Ethiopia 0" counts description text only — "Ethiopian" appears
in many titles. Do not read term counts as transcript content.
[v1.0 note: the transcript counts are Ethiopia 555, Moses 351,
Solomon 283, India 500, Dragon 655. "Qum 9" is the Qum Drop Nation
GPT character, not Qumran. See Corrections above.]
[v2.0 note: the transcript counts are now Ethiopia 657, Moses 613,
Solomon 398, India 687, Dragon 740, Qumran 6 (spoken, #52/#55).]
[v3.0 note: the transcript counts are now Ethiopia 657→(see term
tables above), Dragon 1,139, Qumran 8 (spoken, #52/#55/#60/#65),
"Silk Road" 20, "Quran" 42. The v2.0 note's Dragon 740 is the
pre-seam-fill count; the corrected 51-file figure is 741.]
[v4.0 note: the transcript counts are now Ethiopia 1,134, Moses
1,129, Solomon 1,003, India 1,538, Dragon 2,108, Qumran 16 (spoken,
#52/#55/#60/#65/#102), "Silk Road" 30, "Quran" 61.]

## Format evolution (channel claim, from descriptions) — DESCRIPTIONS-ONLY
- Early: template link-dump, progressively truncated.
- Middle: cumulative "Featured Links" research dumps.
- Later: support/promo blocks, then Qum / Patreon-redirect era (n=160–169).
- n=167 announces "This will be our FINAL PRESTER JOHN presented here
  on YouTube!" and redirects to Patreon.
- Only n=1 matches the video #1 description template exactly; n=125
  and n=126 partially reuse its tail.

## External flags (verified, 2026-11-27) — DESCRIPTIONS-ONLY context
- Rebuilt 432thedrop.com claims 392 Prester John transmissions vs 169
  videos in the playlist — discrepancy, unresolved.
- Old drop-chat / drop-shop pages are 404. New site gates community
  behind sign-in + $10/mo. Nothing paid or signed up for.
- Video #1 full description links (~35, untruncated via live browser)
  include William Cooper, Behold a Pale Horse (PDF) and Rafinesque,
  American Nations (1836) on archive.org (full text, no sign-in).
  [v1.0 note: the template names the book title and the archive.org
  link, not the author "Rafinesque"; the attribution is verified
  externally in v1.0.]

## Caption coverage (live-browser checks, 2026-11-26–27) — SUPERSEDED by v3.0's Verified scale (75 of 80 checked have captions)
Checked: 40 videos. With captions: 35. Without captions (panel-verified):
5 (#2, #3, #5, #16, #29). Not yet checked: 129.
CORRECTION (2026-11-27): the v0.1 inference is OVERTURNED — captions are
the rule, not the exception, in the videos checked so far (35 of 40).
The live-browser "Show transcript" panel is the main transcript route;
Whisper-from-audio is needed only for the 5 confirmed no-caption videos
(plus any future no-caption finds). The earlier CC-button sweep that
found "no captions" on #2–#7 was method-flawed and is retired.
Blockers: audio cannot be downloaded via yt-dlp in the sandbox (YouTube
cloud-IP block + bot check); faster-whisper 1.2.1 installed as the
Whisper fallback.
[v3.0 note: 80 videos now checked; 75 with captions, the same 5
without. The 5 no-caption videos are still un-transcribed.]
[v4.0 note: 107 videos now checked; 102 with captions, the same 5
without. The 5 no-caption videos are still un-transcribed.]

## v0.2 "What remains" — status at v3.0
1. Re-fetch the 3 failed descriptions (n=144, 145, 146); fill n=1's
   description_text from the template file so the count is unambiguous.
   [DONE 2026-11-27: n=144–146 recovered; descriptions 169/169;
   n=1 via template_ref.]
2. Transcribe: live-browser captions where they exist (35 of 40 checked
   have them); Whisper for the 5 confirmed no-caption videos. Next videos
   #41–#43 resume at midnight, 12:00–7:00 AM window. Never invent
   transcript text. [PARTLY DONE: #41–#43 banked 2026-11-27; #44–#56
   banked 2026-11-29; 51 full transcripts on file. Next: #57–#59.]
   [v3.0: #57–#80 banked 2026-11-30; 75 full transcripts on file.
   Next: #81–#83. The 5 no-caption videos are still un-transcribed.]
   [v4.0: #81–#107 banked 2026-12-01; 102 full transcripts on file.
   Next: #108–#110. The 5 no-caption videos are still
   un-transcribed.]
3. Re-resolve the 4,443 truncated URLs via a live browser. [OPEN;
   now 4,489 truncated.]
4. Build the myth-deciphering synthesis only on transcript-verified
   claims, keeping Verified / Channel claim / Inference / Unverified
   separate throughout. The every-25-videos milestone is now due (35
   transcripts banked) — the next compound version must be
   transcript-based, not descriptions-only. [DONE in v1.0: 38
   transcripts. v2.0: 51 transcripts. Next milestone: 75.]
   [v3.0: DONE — this draft is the 75-transcript milestone. Next
   milestone: 100 transcripts.]
   [v4.0: DONE — this draft is the 100-transcript milestone. Next
   milestone: 125 transcripts.]

---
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
  only, 2026-12-01; not promoted, not pushed).
