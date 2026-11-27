# Builder for Prester John batch 01 (n=1-17) description extraction.
# Input: browser.open text fetches of https://youtu.be/<video_id> on 2026-11-26/27.
# NOTE: the literal https://www.youtube.com/watch?v=<id> form was rejected by the
# browser tool ("user_url_changed" - the ?v= query was stripped), so the equivalent
# https://youtu.be/<id> short link was used for every video. Same video, same page.
# A parallel batch of 4 fetches hit a 429 rate limit once; after a 90s wait all
# remaining fetches were done sequentially and succeeded. 0 fetch failures.
# Link convention: links[] counts http(s):// URL occurrences only. YouTube-internal
# video references rendered by the fetch as bullet titles with no URL (Spirit Science 12,
# The Cosmic 432, Cymatics Experiments, "1000 year old Flat Earth map? by Chris and...")
# are NOT counted as links; they are noted in the diff notes. Leading bullet spacing
# from the crawler is normalized; all other text is verbatim as fetched.
import json, copy

def L(url, truncated, context):
    return {"url": url, "truncated": truncated, "context": context}

BASE_LINKS = [
    L("https://www.gofundme.com/2q4bwxks", False, "GoFundMe: Drop Nation Headed Home"),
    L("http://432thedrop.com/drop-library.html", False, "Drop Virtual Library"),
    L("http://www.case.edu/affil/GAIR/cba/ru...", True, "Columbus' Book of Prophesies (proof Columbus came to America to seize Jerusalem)"),
    L("https://serenityhome.wordpress.com/20...", True, "Dum Diversas \"Doctrine of Discovery\" Papal Bull 1452"),
    L("http://webstersdictionary1828.com/Dic...", True, "1828 Webster Dictionary Definition of Ame'rican (Copper-Colored)"),
    L("http://grimfinger.net/AurelianNPKMap.png", False, "Ancient Map \"Hyborian War\""),
    L("http://freesalim.net/content/censorsh...", True, "Virginia House of Delegates \"Henry Brown\""),
    L("https://books.google.com/books?id=4v5...", True, "\"Menasseh Ben Israel and His World\" -- PDF"),
    L("http://432thedrop.com/uploads/3/3/8/9...", True, "Behold a Pale Horse PDF"),
    L("http://realhistoryww.com/world_histor...", True, "Real History WW | Ancient Americas and Egypt Database"),
    L("https://archive.org/stream/nationsame...", True, "\"THE AMERICAN NATIONS; OR, Outlines of A National History; OF NORTH AND SOUTH AMERICA\" -- PDF"),
    L("http://www.fiaah.org/content/view/24/59/", False, "Who are the Anasazi?"),
    L("http://www.asis.com/stag/starchiv/tra...", True, "\"The Maya Were Israelites\" Transcriptions"),
    L("http://amerique-latine.com/ala/en/cus...", True, "Cuzco, Peru, Navel of the Earth"),
    L("https://www.britannica.com/place/Cuzco", False, "Cuzco, Peru, Navel of the Earth (Britannica)"),
    L("https://moorishnews.wordpress.com/201...", True, "Moorish Treaty / Transfer of Inheritance"),
    L("http://www.moorishnationpublicrecords...", True, "THE MOORISH DIVINE AND NATIONAL MOVEMENT OF THE WORLD"),
    L("http://piedmontvahistory.org/archives...", True, "Virginia Health Bulletin to Preserve Racial Integrity"),
    L("http://www.gizapyramid.com/Leone1.htm", False, "Pyramids in 440hz, Kings Chamber research"),
    L("http://www.crystalinks.com/emerald8bw...", True, "Emerald Tablet / Thoth / Egypt links"),
    L("http://www.ancientegyptonline.co.uk/t...", True, "Spirit Science 12 ~ The Human History Movie (link 1 of 5)"),
    L("http://allpeace.blogspot.com/2005/08/...", True, "Spirit Science 12 ~ The Human History Movie (link 2 of 5)"),
    L("http://www.theoi.com/Phylos/Atlantes....", True, "Spirit Science 12 ~ The Human History Movie (link 3 of 5)"),
    L("http://2.bp.blogspot.com/-ZA4USbu_V30...", True, "Spirit Science 12 ~ The Human History Movie (link 4 of 5)"),
    L("http://www.atlantismaps.com/forum/ind...", True, "Spirit Science 12 ~ The Human History Movie (link 5 of 5)"),
    L("https://www.digitalcommonwealth.org/s...", True, "Gleason's Flat Earth Map of the Standard World"),
    L("https://earth.nullschool.net/#current...", True, "Azimuthal Equidistant Map Projection / Earth Nullschool"),
    L("http://www.nasa.gov/centers/dryden/pd...", True, "NASA documents (\"flat stationary fixed surface\")"),
    L("https://www.lhup.edu/~dsimanek/febibl...", True, "The Flat-Earth Bible"),
    L("https://drive.google.com/drive/folder...", True, "Worlds Beyond the Poles PDF Download Link"),
]

PAYPAL = L("https://www.paypal.com/donate/?token=<redacted>", False, "Peace & Power for supporting our platform 43.2 The Drop Radio! — PayPal donate link; token value redacted by the text-fetch tool, so this is NOT a complete usable URL as fetched")

SEG_A = '''Drop Virtual Library: http://432thedrop.com/drop-library.html
Columbus' Book of Prophesies (proof Columbus came to America to seize Jerusalem)
http://www.case.edu/affil/GAIR/cba/ru...
Dum Diversas "Doctrine of Discovery" Papal Bull 1452
https://serenityhome.wordpress.com/20...
1828 Webster Dictionary Definition of Ame'rican (Copper-Colored)
http://webstersdictionary1828.com/Dic...
Ancient Map "Hyborian War": http://grimfinger.net/AurelianNPKMap.png
Virginia House of Delegates "Henry Brown": http://freesalim.net/content/censorsh...
"Menasseh Ben Israel and His World" -- PDF
https://books.google.com/books?id=4v5...
Behold a Pale Horse PDF
http://432thedrop.com/uploads/3/3/8/9...
Real History WW | Ancient Americas and Egypt Database
http://realhistoryww.com/world_histor...
"THE AMERICAN NATIONS; OR,  Outlines of A National History;
OF NORTH AND SOUTH AMERICA "-- PDF
https://archive.org/stream/nationsame...
Who are the Anasazi?
http://www.fiaah.org/content/view/24/59/
"The Maya Were Israelites" Transcriptions: http://www.asis.com/stag/starchiv/tra...
Cuzco, Peru, Navel of the Earth: http://amerique-latine.com/ala/en/cus...
https://www.britannica.com/place/Cuzco
Moorish Treaty / Transfer of Inheritance
https://moorishnews.wordpress.com/201...
THE MOORISH DIVINE AND NATIONAL MOVEMENT OF THE WORLD
http://www.moorishnationpublicrecords...
Virginia Health Bulletin to Preserve Racial Integrity
http://piedmontvahistory.org/archives...
*** Emerald Tablet, Thoth, Egypt links:
Pyramids in 440hz, Kings Chamber research
http://www.gizapyramid.com/Leone1.htm
http://www.crystalinks.com/emerald8bw...
• Spirit Science 12 ~ The Human History Movie
http://www.ancientegyptonline.co.uk/t..., http://allpeace.blogspot.com/2005/08/..., http://www.theoi.com/Phylos/Atlantes....,
http://2.bp.blogspot.com/-ZA4USbu_V30..., http://www.atlantismaps.com/forum/ind...
Cymatics Experient 432hz vs 440hz
• Video
The Cosmic 432 part 1
• The Cosmic 432 - Part 1
Divine Imprint Cymatics and Sacred Geometry Ancient Knowledge
• Video
Cymatics Experiments - Harmonics - Sacred Geometry
• Video'''

FLAT_FULL = '''*** Flat Earth / Melanated True Earth Plane links:
1000 Year-old Japanese Flat Earth Map
• 1000 year old Flat Earth map? by Chris and...
Gleason's Flat Earth Map of the Standard World
https://www.digitalcommonwealth.org/s...
Azimuthal Equidistant Map Projection / Earth Nullschool
https://earth.nullschool.net/#current...
NASA documents ("flat stationary fixed surface"
http://www.nasa.gov/centers/dryden/pd...
The Flat-Earth Bible: https://www.lhup.edu/~dsimanek/febibl...
Worlds Beyond the Poles PDF Download Link
https://drive.google.com/drive/folder...'''

FLAT_GLEASON_ONLY = '''*** Flat Earth / Melanated True Earth Plane links:
1000 Year-old Japanese Flat Earth Map
• 1000 year old Flat Earth map? by Chris and...
Gleason's Flat Earth Map of the Standard World
https://www.digitalcommonwealth.org/s...'''

FLAT_NO_DRIVE = '''*** Flat Earth / Melanated True Earth Plane links:
1000 Year-old Japanese Flat Earth Map
• 1000 year old Flat Earth map? by Chris and...
Gleason's Flat Earth Map of the Standard World
https://www.digitalcommonwealth.org/s...
Azimuthal Equidistant Map Projection / Earth Nullschool
https://earth.nullschool.net/#current...
NASA documents ("flat stationary fixed surface"
http://www.nasa.gov/centers/dryden/pd...
The Flat-Earth Bible: https://www.lhup.edu/~dsimanek/febibl...'''

FLAT_TO_NULLS = '''*** Flat Earth / Melanated True Earth Plane links:
1000 Year-old Japanese Flat Earth Map
• 1000 year old Flat Earth map? by Chris and...
Gleason's Flat Earth Map of the Standard World
https://www.digitalcommonwealth.org/s...
Azimuthal Equidistant Map Projection / Earth Nullschool
https://earth.nullschool.net/#current...'''

SUBSCRIBE = 'Please subscribe for the latest drop. Our goal is to raise the frequency of our indigenous community by promoting "Vibration Awareness" and discussing our most relevant topics and solutions.'
KW_SHORT = 'keywords: video, sharing, camera phone, video phone, free, upload'
KW_EXP = 'keywords: 432hz, thedrop, drop, 432thedrop, hertz, vibration, frequency, radio, swag frequency, healthy, health, healing, organic, king drop, the drop off, indie, artists, producers, hip hop, rock, jazz, soul, 432 the drop radio, the drop radio, the drop, 432, 432 hertz, 440 hz, tuning, indians, aztecs, maya, aboriginal, indigenous, negro, africa, african, african american, american, hebrew, israel, israelites, black, columbus, slavery, exodus, lexwill, utah, egypt, grand canyon, atlantis, flat earth'
END_SHORT = SUBSCRIBE + '\n' + KW_SHORT
END_EXP = SUBSCRIBE + '\n' + KW_EXP

GOFUNDME_PLEASE = 'Please support our new Go Fund Me "Drop Nation Headed Home"\nhttps://www.gofundme.com/2q4bwxks'
PARA = 'We are awakening. We are returning. We are making our Exodus from the concrete prisons "cites", to once again vibrate with our Creator and our sacred trees.\nThese funds will offer emergency support to any of our Youtube family seeking assistance during their trials and transition on the road (i.e. travel, food, and other essential survival requirements).\nJoin us. Support us. We are Drop Nation.'
THANKYOU_NEW = 'Thank you for supporting our new Go Fund Me "Drop Nation Headed Home"\nhttps://www.gofundme.com/2q4bwxks'
THANKYOU_1LINE = 'Thank you for supporting our Go Fund Me "Drop Nation Headed Home" https://www.gofundme.com/2q4bwxks'
THANKYOU_HEADED = 'Thank you for supporting "Drop Nation Headed Home" https://www.gofundme.com/2q4bwxks'
THANKYOU_HEADING = 'Thank you for supporting "Drop Nation Heading Home" https://www.gofundme.com/2q4bwxks'
PEACE_PAYPAL = 'Peace & Power for supporting our platform 43.2 The Drop Radio!\nhttps://www.paypal.com/donate/?token=<redacted>'

def rec(n, vid, title, dur, match, desc, links, diff_note=""):
    d = {"n": n, "video_id": vid, "title": title, "duration_seconds": dur,
         "url": "https://www.youtube.com/watch?v=" + vid,
         "fetched_date": "2026-11-26", "source": "browser.open text fetch via https://youtu.be/" + vid,
         "template_match": match,
         "description_text": desc,
         "template_ref": "analysis/template_description_video001.md" if match else None,
         "diff_note": diff_note,
         "links": links}
    return d

RECORDS = []
# n=1 — exact template match
RECORDS.append(rec(1, "CmJBFdpvS1s", "kingdrop 2016 | Prester John or The Noble Ethiopian | pt 1", 6909,
    True, None, copy.deepcopy(BASE_LINKS), "Exact match to template."))
# n=2 — added GoFundMe paragraph, ends HAWAH
RECORDS.append(rec(2, "bsYAterFClA", "kingdrop 2016 | Prester John or The Noble Ethiopian | Lost Tribes & Promised Lands | pt 2", 7176,
    False, GOFUNDME_PLEASE + "\n" + PARA + "\nHAWAH\n" + SEG_A + "\n" + FLAT_FULL + "\n" + END_SHORT,
    copy.deepcopy(BASE_LINKS),
    "Added GoFundMe paragraph after the gofundme link ('We are awakening... Join us. Support us. We are Drop Nation. HAWAH'); no links added or removed."))
# n=3 — same paragraph, ends HAYA HAYA
RECORDS.append(rec(3, "9bSXSSm36ic", "kingdrop 2016 | Prester John or The Noble Ethiopian | Lost Tribes & Promised Lands | pt 3", 6117,
    False, GOFUNDME_PLEASE + "\n" + PARA + "\nHAYA HAYA\n" + SEG_A + "\n" + FLAT_FULL + "\n" + END_SHORT,
    copy.deepcopy(BASE_LINKS),
    "Added GoFundMe paragraph after the gofundme link, ending 'HAYA HAYA'; no links added or removed."))
# n=4 — same as n=3
RECORDS.append(rec(4, "Tuh7DVWBgMw", "kingdrop 2016 | Prester John or The Noble Ethiopian | Sambatyon (Sabbath) River | Abyssinia pt 3.5", 538,
    False, GOFUNDME_PLEASE + "\n" + PARA + "\nHAYA HAYA\n" + SEG_A + "\n" + FLAT_FULL + "\n" + END_SHORT,
    copy.deepcopy(BASE_LINKS),
    "Added GoFundMe paragraph after the gofundme link, ending 'HAYA HAYA'; no links added or removed."))
# n=5 — prepended 4 Featured links; Flat Earth tail (Nullschool, NASA, Flat-Earth Bible, Worlds Beyond the Poles) removed
feat5 = [
    L("http://432thedrop.com/uploads/3/3/8/9...", True, "Featured links (link 1)"),
    L("http://www.theroot.com/articles/histo...", True, "Featured links (link 2)"),
    L("http://grandpoohbah.blogspot.com/2013...", True, "Featured links (link 3)"),
    L("https://books.google.com/books?id=VqA...", True, "Featured links (link 4)"),
]
links5 = feat5 + copy.deepcopy(BASE_LINKS[:26])
RECORDS.append(rec(5, "Ja4Aob91CJk", "kingdrop 2016 | Prester John or The Noble Ethiopian | Lost Tribes & Promised Lands | pt 4", 6626,
    False, "Featured links: http://432thedrop.com/uploads/3/3/8/9...\nhttp://www.theroot.com/articles/histo...\nhttp://grandpoohbah.blogspot.com/2013...\nhttps://books.google.com/books?id=VqA...\n" + GOFUNDME_PLEASE + "\n" + PARA + "\nHAYA HAYA\n" + SEG_A + "\n" + FLAT_GLEASON_ONLY + "\n" + END_SHORT,
    links5,
    "Prepended 4 'Featured links' (432thedrop uploads, theroot.com, grandpoohbah.blogspot.com, books.google.com VqA); added GoFundMe paragraph ending 'HAYA HAYA'; REMOVED Flat Earth tail: Earth Nullschool, NASA documents, Flat-Earth Bible, Worlds Beyond the Poles links."))
# n=6 — bare uploads link prepended at top
links6 = [L("http://432thedrop.com/uploads/3/3/8/9...", True, "Bare link at top of description, no label")] + copy.deepcopy(BASE_LINKS)
RECORDS.append(rec(6, "AqnZ6lcG1mY", "kingdrop 2016 | Prester John or The Noble Ethiopian | Lost Tribes & Promised Lands | pt 5", 6435,
    False, "http://432thedrop.com/uploads/3/3/8/9...\n" + GOFUNDME_PLEASE + "\n" + SEG_A + "\n" + FLAT_FULL + "\n" + END_SHORT,
    links6,
    "Prepended one bare 432thedrop uploads link at the very top (same truncated URL also appears later as the Behold a Pale Horse PDF link); no GoFundMe paragraph; otherwise template."))
# n=7 — Featured Links (Parallel Timelines video + blackpast + theroot); 'Thank you for supporting our new Go Fund Me'; Worlds Beyond the Poles removed
feat7 = [
    L("http://www.blackpast.org/gah/prester-...", True, "Featured Links: Parallel times in history (blackpast.org Prester John)"),
    L("http://www.theroot.com/articles/histo...", True, "Featured Links (theroot.com)"),
]
links7 = feat7 + copy.deepcopy(BASE_LINKS[:29])
RECORDS.append(rec(7, "k4ZPjIScjiE", "kingdrop 2016 | Prester John or The Noble Ethiopian | pt 6 | King David Hidden in Time & Chronology", 6741,
    False, "Featured Links:\nParallel times in history: • Parallel Timelines in History\nhttp://www.blackpast.org/gah/prester-...\nhttp://www.theroot.com/articles/histo...\n" + THANKYOU_NEW + "\n" + SEG_A + "\n" + FLAT_NO_DRIVE + "\n" + END_SHORT,
    links7,
    "Prepended 'Featured Links:' (Parallel Timelines YouTube video reference with no URL, blackpast.org, theroot.com); GoFundMe line changed to 'Thank you for supporting our new Go Fund Me'; REMOVED Worlds Beyond the Poles PDF link (last link)."))
# n=8 — only first line differs
RECORDS.append(rec(8, "16G_se-EqBo", "kingdrop 2016 | Prester John or The Noble Ethiopian | Letter of King David | pt 7", 6361,
    False, THANKYOU_1LINE + "\n" + SEG_A + "\n" + FLAT_FULL + "\n" + END_SHORT,
    copy.deepcopy(BASE_LINKS),
    "Only the first line differs: 'Thank you for supporting our Go Fund Me ... <url>' on one line instead of template's 'Please support our new Go Fund Me ...' with the URL on the next line; all links identical."))
# n=9 — prepended 5 Featured links (Land of Prester John PDF); Flat Earth tail removed
feat9 = [
    L("https://drive.google.com/file/d/0Bye0...", True, "Featured links: The Land of Prester John PDF (link 1)"),
    L("http://www.southafrica.net/za/en/arti...", True, "Featured links (link 2)"),
    L("https://books.google.com/books?id=fAI...", True, "Featured links (link 3)"),
    L("http://blogs.reuters.com/photographer...", True, "Featured links (link 4)"),
    L("http://www.thewrap.com/marco-polo-who...", True, "Featured links (link 5)"),
]
links9 = feat9 + copy.deepcopy(BASE_LINKS[:26])
RECORDS.append(rec(9, "T-4kKMhmMJo", "kingdrop 2016 | Prester John or The Noble Ethiopian | Fountain of Youth, Mansa Musa | pt 8", 6609,
    False, "Featured links:\nThe Land of Prester John PDF\nhttps://drive.google.com/file/d/0Bye0..., http://www.southafrica.net/za/en/arti..., https://books.google.com/books?id=fAI...,\nhttp://blogs.reuters.com/photographer..., http://www.thewrap.com/marco-polo-who...\n" + THANKYOU_1LINE + "\n" + SEG_A + "\n" + FLAT_GLEASON_ONLY + "\n" + END_SHORT,
    links9,
    "Prepended 5 'Featured links' under 'The Land of Prester John PDF' (drive.google file, southafrica.net, books.google.com fAI, blogs.reuters.com, thewrap.com); GoFundMe line is the one-line 'Thank you for supporting' form; REMOVED Flat Earth tail: Earth Nullschool, NASA documents, Flat-Earth Bible, Worlds Beyond the Poles links."))

# n=10 — only first line differs (same as n=8)
RECORDS.append(rec(10, "Zu2twUfP2yQ", "kingdrop 2016 | Prestor John or The Noble Ethiopian | Emperor of the Three Indias | pt 9", 6489,
    False, THANKYOU_1LINE + "\n" + SEG_A + "\n" + FLAT_FULL + "\n" + END_SHORT,
    copy.deepcopy(BASE_LINKS),
    "Only the first line differs: one-line 'Thank you for supporting our Go Fund Me ... <url>' instead of template's two-line 'Please support...' form; all links identical."))
# n=11 — first line drops 'our new Go Fund Me'
RECORDS.append(rec(11, "SftDmavqKXY", "kingdrop 2016 | Prester John pt 10 | The Voynich Manuscript, Abram-Brahman Connection", 6758,
    False, THANKYOU_HEADED + "\n" + SEG_A + "\n" + FLAT_FULL + "\n" + END_SHORT,
    copy.deepcopy(BASE_LINKS),
    "Only the first line differs: 'Thank you for supporting \"Drop Nation Headed Home\" <url>' (drops 'our new Go Fund Me'); all links identical."))
# n=12 — prepended 3 Featured links; Peace & Power + PayPal added; NASA/Bible/Worlds removed
feat12 = [
    L("http://432thedrop.com/uploads/3/3/8/9...", True, "Featured links (link 1)"),
    L("https://www.academia.edu/354590/The_E...", True, "Featured links (link 2)"),
    L("https://books.google.com/books?id=BQ5...", True, "Featured links (link 3)"),
]
links12 = feat12 + copy.deepcopy(BASE_LINKS[:27]) + [copy.deepcopy(PAYPAL)]
# BASE[:27] = through digitalcommonwealth (idx 25) + nullschool (idx 26); gofundme is idx 0, PayPal appended at end of list here only for ordering simplicity — fix order below
links12 = feat12 + [copy.deepcopy(BASE_LINKS[0]), copy.deepcopy(PAYPAL)] + copy.deepcopy(BASE_LINKS[1:27])
RECORDS.append(rec(12, "5ffL70ATPAM", "kingdrop 2016 | Prester John or The Noble Ethiopian pt. 11 | Three Indias, History of Abyssinia", 7073,
    False, "Featured links: http://432thedrop.com/uploads/3/3/8/9...\nhttps://www.academia.edu/354590/The_E...\nhttps://books.google.com/books?id=BQ5...\n" + THANKYOU_HEADED + "\n" + PEACE_PAYPAL + "\n" + SEG_A + "\n" + FLAT_TO_NULLS + "\n" + END_SHORT,
    links12,
    "Prepended 3 'Featured links' (432thedrop uploads, academia.edu, books.google.com BQ5); GoFundMe line is the 'Thank you for supporting \"Drop Nation Headed Home\"' form; ADDED 'Peace & Power for supporting our platform 43.2 The Drop Radio!' + PayPal donate link (token redacted by fetch tool); REMOVED Flat Earth tail from NASA documents on: NASA documents, Flat-Earth Bible, Worlds Beyond the Poles links."))
# n=13 — Peace & Power + PayPal added; expanded keywords
links13 = [copy.deepcopy(BASE_LINKS[0]), copy.deepcopy(PAYPAL)] + copy.deepcopy(BASE_LINKS[1:])
RECORDS.append(rec(13, "jjfVokGNLaw", "kingdrop 2016 | Prester John pt. 12 | or King David, the Great Khan, Musa, Alexander?", 6521,
    False, THANKYOU_HEADED + "\n" + PEACE_PAYPAL + "\n" + SEG_A + "\n" + FLAT_FULL + "\n" + END_EXP,
    links13,
    "GoFundMe line is the 'Thank you for supporting \"Drop Nation Headed Home\"' form; ADDED 'Peace & Power...' + PayPal donate link (token redacted by fetch tool); keywords line replaced with the expanded 432hz keyword list; all template links present."))
# n=14 — radically different: short description, template entirely absent
links14 = [
    L("http://samples.sainsburysebooks.co.uk/9781317649151_sample_660684.pdf", False, "Featured Links (link 1 — sample PDF)"),
    L("https://www.geni.com/people/Exilarch-David-VI-Soslan-of-Babylon-and-Georg...", True, "Featured Links (link 2 — Exilarch David VI Soslan of Babylon and Georgia, Geni)"),
]
RECORDS.append(rec(14, "h-Rr1J4Mdd4", "kingdrop 2016 | Prester John pt. 13 | Rajadhiraja Chola, Lebna Dengal, 3 Crowned Kings of Tamilakam", 6397,
    False, "Featured \nLinks:http://samples.sainsburysebooks.co.uk/9781317649151_sample_660684.pdfhttps://www.geni.com/people/Exilarch-David-VI-Soslan-of-Babylon-and-Georg...\n" + KW_EXP,
    links14,
    "RADICALLY DIFFERENT: entire template description absent. Whole description is 'Featured Links:' + 2 links (sainsburysebooks sample PDF, geni.com Exilarch page) + expanded keywords line only."))
# n=15 — 'Heading Home' wording + Peace & Power + PayPal
links15 = [copy.deepcopy(BASE_LINKS[0]), copy.deepcopy(PAYPAL)] + copy.deepcopy(BASE_LINKS[1:])
RECORDS.append(rec(15, "39h8IeGVEkg", "kingdrop 2016 | Prester John pt. 14 | King Alexander, Mythical Plants & The Fountain of Youth", 6365,
    False, THANKYOU_HEADING + "\n" + PEACE_PAYPAL + "\n" + SEG_A + "\n" + FLAT_FULL + "\n" + END_SHORT,
    links15,
    "GoFundMe line reads 'Thank you for supporting \"Drop Nation Heading Home\"' ('Heading', not 'Headed'); ADDED 'Peace & Power...' + PayPal donate link (token redacted by fetch tool); all template links present."))
# n=16 — same as n=15 but expanded keywords
RECORDS.append(rec(16, "6C7uGNm3PdI", "kingdrop 2016 | Prester John #15 | The Royal Estate, A Marvelous Castle, The Customs of Kings", 6395,
    False, THANKYOU_HEADING + "\n" + PEACE_PAYPAL + "\n" + SEG_A + "\n" + FLAT_FULL + "\n" + END_EXP,
    copy.deepcopy(links15),
    "GoFundMe line reads 'Thank you for supporting \"Drop Nation Heading Home\"' ('Heading', not 'Headed'); ADDED 'Peace & Power...' + PayPal donate link (token redacted by fetch tool); keywords line replaced with the expanded 432hz keyword list; all template links present."))
# n=17 — same as n=15
RECORDS.append(rec(17, "MEa_RFwi5s0", "kingdrop 2016 | Prester John #16 | Zarathustrian King Gushtasp, Wang Khan, Letter of Monte Corvino", 6258,
    False, THANKYOU_HEADING + "\n" + PEACE_PAYPAL + "\n" + SEG_A + "\n" + FLAT_FULL + "\n" + END_SHORT,
    copy.deepcopy(links15),
    "GoFundMe line reads 'Thank you for supporting \"Drop Nation Heading Home\"' ('Heading', not 'Headed'); ADDED 'Peace & Power...' + PayPal donate link (token redacted by fetch tool); all template links present."))

# ---- write JSONL ----
out_jsonl = "/home/hatch/workspace/prester-john/analysis/descriptions_batch_01.jsonl"
with open(out_jsonl, "w", encoding="utf-8") as f:
    for r in RECORDS:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

# ---- write readable MD ----
total_links = sum(len(r["links"]) for r in RECORDS)
from urllib.parse import urlparse
domains = {}
for r in RECORDS:
    for lk in r["links"]:
        host = urlparse(lk["url"]).netloc or "(no host — redacted)"
        domains.setdefault(host, 0)
        domains[host] += 1

lines = []
lines.append("# Links — Prester John batch 01 (videos n=1–17)")
lines.append("")
lines.append("Source: browser.open text fetch of each video page, fetched 2026-11-26 (crawl timestamps 2026-11-27 03:55–03:59 UTC).")
lines.append("Fetch note: the literal `https://www.youtube.com/watch?v=<id>` form was rejected by the browser tool")
lines.append("(the `?v=` query was stripped, error `user_url_changed`), so the equivalent `https://youtu.be/<id>`")
lines.append("short link was used for every video — same video, same page. One parallel batch of 4 fetches hit a")
lines.append("429 rate limit once; after a 90-second wait all remaining fetches were done sequentially and succeeded.")
lines.append("")
lines.append("Conventions: `links` counts http(s):// URL occurrences only (a URL appearing twice counts twice).")
lines.append("`truncated=true` means the fetched URL ends with `...` — the browser truncates long URLs — and it must")
lines.append("NEVER be presented as a complete working link. YouTube-internal video references rendered by the fetch")
lines.append("as bullet titles with no URL (Spirit Science 12, The Cosmic 432, Cymatics Experiments,")
lines.append("'1000 year old Flat Earth map? by Chris and...') are NOT counted as links. The PayPal donate URL's")
lines.append("token value was redacted by the text-fetch tool (`?token=<redacted>`); it is not a complete usable URL.")
lines.append("")
lines.append(f"Totals: 17 videos, 17 fetched, 0 failed. Template matches: 1 (n=1). Differing: 16.")
lines.append(f"Total link occurrences in batch: {total_links}. Unique domains/hosts: {len(domains)}.")
lines.append("")
lines.append("## Unique domains/hosts (with occurrence counts)")
for host in sorted(domains):
    lines.append(f"- {host} — {domains[host]}")
lines.append("")
for r in RECORDS:
    lines.append(f"## n={r['n']} — {r['title']}")
    lines.append(f"- video_id: {r['video_id']} | duration: {r['duration_seconds']}s | url: {r['url']}")
    lines.append(f"- template_match: {r['template_match']} — {r['diff_note']}")
    lines.append(f"- links: {len(r['links'])}")
    for i, lk in enumerate(r["links"], 1):
        flag = "TRUNCATED" if lk["truncated"] else "complete"
        lines.append(f"  {i}. [{flag}] {lk['url']} — {lk['context']}")
    lines.append("")

with open("/home/hatch/workspace/prester-john/analysis/links_batch_01.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"records={len(RECORDS)} total_links={total_links} unique_domains={len(domains)}")
print(f"matches={sum(1 for r in RECORDS if r['template_match'])} differs={sum(1 for r in RECORDS if not r['template_match'])}")
for r in RECORDS:
    print(r["n"], len(r["links"]), r["template_match"])
