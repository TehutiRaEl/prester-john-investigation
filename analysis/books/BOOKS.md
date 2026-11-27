# Books the channel host was utilizing / reading — inventory

Date: 2026-11-27. Status: INVENTORY v1, built from 35 full transcripts + 165
descriptions with text (analysis/descriptions.jsonl). Bias tags throughout:
**Verified** / **Channel claim** / **Inference** / **Unverified**. Nothing here
is adopted as fact. No book, link, or passage is invented.

## Counts

- **Distinct book/document items identified: 26**, plus the Bible as a group
  reference (individual books of the Bible are listed, not counted separately).
- **Full texts fetched (public domain): 11 files across 10 titles** — see
  `analysis/books/<slug>/full-text.txt` with `PROVENANCE.md` each.
  Total ~15.4 MB.
- **In copyright, full text NOT reproduced: 5** (Behold a Pale Horse;
  Menasseh Ben Israel and His World; Worlds Beyond the Poles; the Pushmataha
  article; AP World History ch. 14).
- **Public domain by age, NOT fetched (no verified free source found): 2**
  (Protocols of the Elders of Zion; the Voynich Manuscript).
- **Unverified / unidentified: 9** (Land of Prester John PDF; Hindu America;
  Schwartz PDF; Sainsbury sample; Book of Secrets; Book of Plants; "Book of
  Pedigrees"; "Narrative of Elisius" / "Book of Collections" ASR garble;
  Scientific American volumes on the host's local drive).
- **Description-link base:** 404 book-ish link occurrences in descriptions
  (257 Google Books, 75 archive.org, rest PDF contexts). The 63 distinct
  Google Books IDs and all 9 distinct archive.org IDs arrived **truncated**
  (e.g. `id=4v5`, `nationsame...`) and are unresolvable from text fetch —
  they need live-browser re-resolution. Only 12 complete book-ish links
  survived in descriptions at all (see "Complete links" below).

## A. Full texts fetched (public domain)

| # | Book | Author / date | Fetched from | Size | Channel citation |
|---|------|---------------|--------------|------|------------------|
| 1 | The American Nations | C. S. Rafinesque, 1836 | archive.org `americannations02rafigoog` | 322,560 B | Linked 17+8+5 times as PDF; "nationsame…" archive.org link, 32 occurrences |
| 2 | The Book of Jasher (Sefer ha-Yashar) | M. M. Noah ed., 1840 | archive.org `cu31924088174754` | 1,108,810 B | Spoken, videos #39, #40 (11 mentions) |
| 3 | The Book of Jubilees | R. H. Charles, Ethiopic version, 1895 | archive.org `CharlesEthiopicJubilees` | 666,831 B | Spoken, videos #11, #32; linked as Book of Jubilee PDF (baytephraim.com) |
| 4 | The Kebra Nagast (The Queen of Sheba and Her Only Son Menyelek) | E. A. Wallis Budge, 1922 | archive.org `queenofshebahero00kebr` | 742,056 B | Spoken as "Book of the Glory of Kings", videos #1, #10 |
| 5 | The Book of Ser Marco Polo, vols. 1–2 | Marco Polo; Yule–Cordier ed., 1903 | archive.org `booksermarcopol01cordgoog`, `bookofsermarcopo21903polo` | 2,155,560 + 2,249,421 B | Spoken in 19 videos (66 mentions); "Book of Marvels" named in #17 |
| 6 | The Book of Enoch (1 Enoch) | R. H. Charles, 1917 | archive.org `book-of-enoch_202611` | 214,722 B | Spoken, 6 videos (7 mentions) |
| 7 | The Genuine Works of Flavius Josephus | Josephus; Whiston trans., 1821 ed. | archive.org `genuineworksoffl00joserich` | 3,028,793 B | Spoken as "Book of Josephus", videos #11, #32 |
| 8 | Parzival | Wolfram von Eschenbach; Lachmann ed., 1891 (German text) | archive.org `bub_gb_hfs3AQAAIAAJ` | 2,633,297 B | Spoken, video #31 (4 mentions); archive.org "parzivala…" link |
| 9 | Popol Vuh | Brasseur de Bourbourg, 1861 (French) | archive.org `popolvuhlelivres00bras` | 1,587,204 B | Read aloud at length, video #1 (from ~0:40); the host reads it in English — the 1861 French is the public-domain source text, not necessarily his reading text |
| 10 | The Book of the Dead: The Papyrus of Ani | E. A. Wallis Budge trans. | archive.org `EgyptianBookOfTheDeadBudgeWtransl` | 249,433 B | Spoken as "Book of the Dead", videos #1, #10 |

Verification: each file's title page / head was checked and its text grepped
for the title and author (e.g. "Menyelek" 166× in Kebra Nagast, "Marco" 827×
in Polo vol. 1, "Jasher" 299×, "Josephus" 494×). OCR noise is present in
all of them — these are raw DjVu OCR texts, not cleaned editions.

## B. In copyright — full text NOT reproduced

| Book | Author / date | Evidence | Channel citation |
|------|---------------|----------|------------------|
| Behold a Pale Horse | Milton William Cooper, 1991, Light Technology Publishing | Open Library / publisher listings, ISBN 0-929385-22-5 | 36× "Behold a Pale Horse PDF" in descriptions; named aloud #1, #35 |
| Menasseh Ben Israel and His World | eds. Kaplan, Méchoulan, Popkin; Brill, 1989 | Brill catalogue, ISBN 90-04-09114-9 | 29+11 = 40× as PDF in descriptions |
| Worlds Beyond the Poles | F. Amadeo Giannini, 1959, Vantage Press | Copyright 1959; author d. 1973 | 14× "Worlds Beyond the Poles PDF" in descriptions; thesis invoked #8, #10, #18, #27 |
| Pushmataha (War of 1812 article) | "Linda", war1812trails.com, 2021 | PDF metadata, created Aug 2021 | Linked #129, #130 |
| AP World History, ch. 14 | Modern commercial textbook | nralego8.com PDF | Linked #158, #159 |

Each has a `NOTE.md` in its `analysis/books/<slug>/` directory. See those
files for the sourced summary and the reason the text is withheld.

## C. Public domain by age — not fetched

| Book | Reason not fetched |
|------|--------------------|
| The Protocols of the Elders of Zion (1903) | **Verified forgery** (see its NOTE.md). No usable archive.org item; Gutenberg search returned no match. PD by age, but unfetched. |
| The Voynich Manuscript (c. 1404–1438, Beinecke MS 408) | No usable archive.org item found; the manuscript is undeciphered, so there is no "text" to transcribe — only a facsimile. |

## D. Unverified / unidentified

| Item | What is known | Status |
|------|---------------|--------|
| "The Land of Prester John" PDF | Video #9 description, Google Drive link, truncated | Unverified — likely the book read aloud in video #1 ch. 9, but that is **Inference** |
| "Hindu America" (document) | Spoken #8, #10, #18, #27 (10 mentions); one PDF link, truncated | Unverified — author/date unknown |
| Schwartz PDF (files.eshkolot.ru) | Video #75 link, complete URL | Unverified — title/contents unknown |
| Sainsbury sample PDF (ISBN 9781317649151) | Video #14 link; ISBN lookups returned no title | Unverified — Routledge sample, almost certainly in copyright |
| Book of Secrets | Spoken once, video #1 | Unverified — may be Sefer ha-Razim; ASR may be garbled |
| Book of Plants | Spoken once, video #1 ("on plants in the Hebrew") | Unverified |
| "Book of Pedigrees" | Spoken, video #1 — "he possesses a book of pedigrees" | Unverified — a phrase, possibly not a title |
| "Narrative of Elisius" / "Book of Collections" | Spoken, video #1 | Unverified — ASR garble, cannot be identified from the caption text |
| Scientific American volumes | Host's local Chromebook file paths in descriptions #45, #46 | Unretrievable — local files, not web links |

## E. Scripture referenced on camera (group reference, not fetched as a text)

Books of the Bible named aloud in the 35 transcripts: Genesis, Leviticus,
Joshua, Esther, Daniel, Baruch, Wisdom of Solomon, Susanna, plus the
Apocrypha generally. The King James Version is public domain; no separate
Bible text was fetched — the host reads from it on camera and the words are
already in the transcripts. **Channel claim vs Verified:** the host treats
Jasher, Jubilees, and Enoch as scripture alongside the canon; their status
as apocrypha/pseudepigrapha (not in the Protestant canon) is the verified
scholarly position.

## F. Complete book-ish links that survived in descriptions (all 12)

- Video #14: Sainsbury sample PDF (ISBN 9781317649151).
- Video #26, #45, #46: local Chromebook file paths (Scientific American;
  "Short_History_of_Christian_Missions_…") — not web URLs.
- Video #32: `www.baytephraim.com/Book%20of%20Jubilee.pdf`.
- Videos #48, #49: bare `https://books.google.com/books?` with no book id.
- Video #75: `http://files.eshkolot.ru/schwartz.pdf`.
- Videos #129, #130: `http://war1812trails.com/Pushmataha.pdf`.
- Videos #158, #159: `https://nralego8.com/apwh/chapter14.pdf`.
- Everything else book-ish (392 of 404 occurrences) arrived truncated.

## G. What remains

1. Re-resolve the 63 truncated Google Books IDs and 9 truncated archive.org
   IDs in a live browser — that is where most of the channel's cited books
   actually live, and this inventory cannot name them until then.
2. Re-resolve the Google Drive "Land of Prester John" PDF and the "Hindu
   America" PDF links in a live browser.
3. Identify the Schwartz PDF and the Sainsbury sample title.
4. Fetch a verified public-domain Protocols text if one is located, with the
   forgery note attached; add a Beinecke facsimile reference for Voynich.
5. As transcripts #41–#169 land, extend this inventory — the host reads
   from books in nearly every video, and 134 videos are still untranscribed.
