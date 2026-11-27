# Maps — inventory of every map the host found

Date: 2026-11-27. Status: INVENTORY + FETCHED IMAGES, staged in
`analysis/maps/` for the next repo sync. Not yet on GitHub (see §5: the
connector has no binary route — images are staged locally, not pushed).

Bias tags used throughout: **Verified** / **Channel claim** / **Inference** /
**Unverified**. Nothing here adopts the channel's claims as fact.

## Counts (verified 2026-11-27)

- Map/image links in descriptions: **157 occurrences** across 165
  descriptions with text, resolving to **18 URL stems = 17 distinct
  resources** (the imgur image appears under both http and https).
- Image files fetched into `analysis/maps/`: **45 files, 11 MB**.
  Map images proper: **44**. Non-map image kept with them: **1** (see §4).
- Named maps spoken on camera in the 35 transcripts: **7 distinct**
  (Catalan, Hyborian War, Toscanelli, Abyssinia, Majorcan 1320s,
  Global Chronological, America-as-India-Superior maps).

## 1. Maps linked in descriptions — what was fetched

| # | Map / resource | Rows cited | URL status | Fetched file |
|---|---|---|---|---|
| 1 | Hyborian War map (Aurelian NPK) | 44: n=1–13, 15–27, 29–44, 125, 126 | Complete URL | `hyborian-war-map_aurelian-npk.png` (2499×1976, 773 KB) |
| 2 | HWKingdomMaps directory (grimfinger) | 4: n=92, 93, 137, 151 | Directory URL; listing resolved it | `hw-kingdom-maps/` — 36 kingdom PNGs + `HyborianWarWallMap.jpg` (2488×1962) + `wealthmap.gif` + `AurelianNPKMapsmall.gif` |
| 3 | Gleason's New Standard Map of the World, 1892 | 25: n=1–13, 15–17, 19, 21, 22, 36, 37, 41, 51–53 | Truncated in descriptions; resolved via Boston Public Library / Wikimedia Commons | `gleason-1892-new-standard-map-of-the-world.jpg` (562×800, 122 KB) |
| 4 | Bible Atlas — Arnon (Arnon River) | 4: n=42, 63, 64, 100 | Complete URL; page fetched 2026-11-27, image located in its `Images:` footnote | `bible-atlas_arnon-river.jpg` (400×400, 77 KB) |
| 5 | Imgur pZ0WtGq.jpg ("Drop Library") | 7: n=29–31, 81–84 | Complete URL | `icon_prophet-david_imgur_pZ0WtGq.jpg` — **NOT a map** (see §4) |
| 6 | Catalan Atlas, 1375 | Spoken, #001 1:05:17 + 1:05:55 (no description link) | Resolved via Wikimedia Commons | `catalan-atlas-1375_full-sheet_1920px.jpg` (1920×626) + `catalan-atlas-1375_ooni-of-ife.jpg` (802×680, the African-king detail) |

## 2. Maps linked in descriptions — NOT fetched (unresolved, needs live browser)

These URLs arrived truncated with `...` in text fetch. They are **not
guessed or completed**. Each needs live-browser re-resolution.

| # | Resource | Occurrences / rows | Why unfetched |
|---|---|---|---|
| 7 | atlantismaps.com forum thread (Spirit Science 12, link 5 of 5) | 24: n=1–13, 15–22, 27, 36, 37 | URL truncated; destination is a forum thread, not a direct image |
| 8 | earth.nullschool.net (Azimuthal Equidistant) | 23: n=1, 2, 3, 4, 6–8, 10–13, 15–17, 19, 21, 22, 36, 37, 41, 51–53 | **Interactive web app, not a static image** — no image file exists to fetch; link only |
| 9 | raremaps.com gallery detail | 6: n=77, 85–89 | URL truncated |
| 10 | eBay map listing | 5: n=42–46 | URL truncated; listing likely expired |
| 11 | MapMania | 4: n=43–46 | URL truncated |
| 12 | The Map Archive (battle-…) | 3: n=38–40 | URL truncated |
| 13 | NLR expositions (Russian National Library, old maps) | 2: n=63, 64 | URL truncated |
| 14 | BigThink strange-maps article | 2: n=158, 159 | URL truncated |
| 15 | zoom-maps.com (South America page) | 1: n=57 | URL truncated |
| 16 | Utah geology map publication | 1: n=155 | URL truncated |
| 17 | Google Maps place link | 1: n=156 | URL truncated; interactive, not a static image |

Also: the "1000 Year-old Japanese Flat Earth Map" (n=53) is a **YouTube
video**, not an image — recorded here, not fetched as a map.

## 3. Maps named on camera (transcripts, 35 full) — spoken only

| Map | Video / timestamp | What the host does with it | Image in repo? |
|---|---|---|---|
| Catalan map | #001, 1:05:17 + 1:05:55 — "a place south of Egypt on the Catalan map, a Sarasan king … always at war with the Christians of Nubia" | Treats it as evidence for a king south of Egypt | Yes — §1 #6 (public-domain atlas, fetched from Commons) |
| Hyborian War map | #027 0:57; #038 56:25 + 59:58; #039 (video-level) | Pulls it up repeatedly as "that Hyborian war map"; displays kingdom maps on screen | Yes — §1 #1–2 (the full set) |
| Toscanelli's map | #021 49:16 — "Paulo de Posa Tosskanelli [caption spelling] who provided Columbus … with a map, instructions for reaching the spice islands" | Cited as Columbus's sailing instructions | **No** — spoken only; the surviving Toscanelli chart is a later reconstruction, not yet fetched |
| Map of Abyssinia | #030 (video-level; caption spelling "abisinia") | Displayed/discussed on screen | **No** — spoken only; which Abyssinia map is unidentified |
| Majorcan maps, 1320s | #010 (video-level; caption "majerAn majoron") | "Majorcan maps from the 1320s" | **No** — spoken only; the Majorcan school includes the Catalan Atlas (§1 #6) and earlier portolans |
| Global Chronological Map | #031 44:15 — "This map was named global chronological map" | Discusses its time axis and repeated historical events | **No** — spoken only; unidentified which chart this is |
| Maps showing America as India Superior / "maps flipped upside down" / ancient German maps / map of Atlantis profile | Scattered across #001, #010, #012, #013, #018, #022, #033, #034, #038 | The host's recurring claim: old maps show the Americas as India/Asia and show north flipped | **No** — spoken only; no single map identified |

## 4. The one non-map in the set (correction)

`icon_prophet-david_imgur_pZ0WtGq.jpg` is **not a map**. Viewed
2026-11-27: it is a photograph of a page in a book showing a medieval
Orthodox icon of a Black crowned king/saint holding a gift box and a
scroll, with Church Slavonic lettering (readable fragments "ПРРКЪ" /
"ДВЪ" — consistent with "Prophet David"). It was linked as "Drop Library
(link 2 of 4)" in 7 descriptions. **Channel claim:** the host's
library presents it alongside maps; **Verified:** the image itself is
an icon photograph, not a map. Kept in the set, correctly labelled,
because it is part of the visual evidence he was showing.

## 5. Repo route — BLOCKER (verified, not a guess)

Images **cannot** reach GitHub through the GitHub connector:

- `push_files` accepts file `content` as a **string** only (text).
- `create_or_update_file` schema states verbatim: *"Content of the
  file, exactly as it should appear once written. Do not base64-encode
  it; this server does that before calling the REST API."* The server
  base64-encodes the submitted string itself — so passing a base64
  image string would double-encode it and store a corrupt text file,
  not a PNG/JPG. No binary route exists in the connector's 46 tools
  (checked `github list-tools`, 2026-11-27).
- No test binary push was attempted: deliberately writing a corrupt
  file into the repo would be worse than staging locally.

What this means: the 45 images are staged in `analysis/maps/` and
ready for the next sync, but that sync can only carry them if a binary
route exists. Routes that would work (for Mac to decide): a real `git`
clone/commit/push from a machine with credentials, or GitHub's web
upload. **Never** `gh auth login`, PATs, or tokens in chat. The panel
PDFs (34 files, 74 MB) hit the same wall for the same reason.

## 6. What the maps actually are (bias-separated)

- **Verified:** The Hyborian War map is a modern fan-made fantasy
  map of Robert E. Howard's Hyborian Age (Conan) world — kingdoms
  Aquilonia, Cimmeria, Stygia, Kush, Vendhya, Khitai, numbered
  provinces, drawn for a game. It is **not** an ancient map.
  **Channel claim:** the host presents it on screen as the
  "Hyborian War" map and treats its kingdoms (Kush, Punt, Zembabwei,
  Stygia…) as real geography. That treatment is his claim, not the
  map's nature.
- **Verified:** Gleason's map (1892, Buffalo) and the Catalan Atlas
  (1375, Abraham Cresques) are genuine historical artifacts, both
  public domain by age. Gleason's is a flat-earth advocacy sheet
  (US Patent 497,917, "Time-Chart"); its publication is **not**
  evidence its world model is accurate. The Catalan Atlas is a real
  medieval portolan atlas; the African king on it is a real depiction.
- **Verified:** The Bible Atlas Arnon map is a modern map (Biblemapper
  3.0) of a biblical river, not an ancient artifact.
- **Inference:** The host's map habit is consistent: he lays historical
  maps (Catalan, Gleason), modern Bible maps, and a fantasy game map
  side by side and reads them all as one continuous record. The repo
  now holds the images so each one can be checked for what it is,
  instead of taking the on-screen presentation at face value.
- **Unverified:** Which exact Abyssinia map, Majorcan 1320s maps, and
  "Global Chronological Map" he displays — spoken only, unidentified.

## 7. What remains open

1. Live-browser re-resolution of the 10 truncated map URLs in §2
   (atlantismaps, raremaps, eBay, MapMania, Map Archive, NLR,
   BigThink, zoom-maps, Utah geology, Google Maps).
2. High-resolution Gleason: the BPL full scan is 4,773×6,794
   (ARK ark:/50959/7h149v85z, "No known copyright restrictions") —
   the file in the repo is the 562×800 Commons copy. A live-browser
   download of the full scan is still open.
3. Toscanelli reconstruction, Abyssinia map, Majorcan 1320s maps,
   Global Chronological Map — identify from the video frames and
   fetch where a public-domain image exists.
4. Binary route into the repo — Mac's decision (see §5).
5. Bible Atlas arnon page itself returned an empty reply over curl
   (2026-11-27) but loaded via text fetch; the image was taken from
   that page's `Images:` footnote — the direct image URL is recorded
   in PROVENANCE.md.
