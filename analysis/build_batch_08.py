# -*- coding: utf-8 -*-
"""Build descriptions_batch_08.jsonl + links_batch_08.md from fetched YouTube page text.
Batch 08: videos n=120-136, fetched 2026-11-26 (PST) via browser.open text fetch.
Fetch route: youtu.be short URL (the watch?v= URL is stripped by the fetch tool in
this sandbox; the short URL resolves to the same video page). Watch URL recorded as url.
Template: analysis/template_description_video001.md (video #1 link-dump).
Result: 0 of 17 match the template. n=125 and n=126 reuse the template's link-dump
tail (Columbus' Book of Prophesies .. Virginia Health Bulletin + subscribe line)
but with different per-video intros, so they still count as DIFFERENT.
"""
import json

def L(url, truncated, context):
    return {"url": url, "truncated": truncated, "context": context}

def VID(context):
    # YouTube video/playlist link whose URL is not exposed in the text fetch.
    return {"url": None, "truncated": True, "context": context}

records = []

records.append({
    "n": 120, "video_id": "83UQD56Tqv4",
    "title": "Prester John #117 | Melchizedek, a Mysterious Priest-King called Prince of Salem in Terra Nova ANIAN",
    "duration_seconds": 11617,
    "url": "https://www.youtube.com/watch?v=83UQD56Tqv4",
    "fetched_via": "https://youtu.be/83UQD56Tqv4",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: new per-video description (M.H.O.E promo, Featured Links on nobility/heraldry/Sasanian/David/Exilarch, Fomenko video link). None of the template's link-dump text appears.",
    "description_text": """M.H.O.E is Up!!!!! https://mhoe.clothing/

Featured Links: https://www.nobility-association.com/..., http://the.heraldry.ru/text/bagratide..., http://www.historyguide.org/earlymod/..., https://www.geni.com/people/Davit-Sos..., https://www.geni.com/people/Burdukhan..., https://www.geni.com/people/Exilarch-..., https://www.geni.com/people/Princess-..., https://www.newworldencyclopedia.org/...

\u2022 khandrop 2021 | Prester John #68 | David "...

\u2022 khandrop 2021 | Prester John #66 | Queen M...

https://www.google.com/search?q=Sasan..., https://en.wikipedia.org/wiki/Sasania..., https://en.wikipedia.org/wiki/Sosruko, https://chronologia.org/en/how_it_was..., https://chronologia.org/en/articles/m..., https://upload.wikimedia.org/wikipedi..., https://fliphtml5.com/uymh/zaye, https://users.ox.ac.uk/~ball2185/Mink..., https://img1.wsimg.com/blobby/go/d091..., https://www.encyclopedia.com/religion..., https://www.encyclopedia.com/religion..., https://en.wikipedia.org/wiki/Chera_d..., https://books.google.com/books?id=q2B..., https://www.google.com/search?q=danie..., https://en.wikipedia.org/wiki/Daniel_..., https://www.abarim-publications.com/D..., https://en.wikipedia.org/wiki/Chileab, https://www.britannica.com/topic/Karaism

\u2022 Anatoly Fomenko - History Fiction or Scien...

https://www.jewishencyclopedia.com/ar..., https://rumbletalk-images-upload.s3.a..., https://www.redbubble.com/people/sere..., https://www.researchgate.net/publicat..., https://upload.wikimedia.org/wikipedi..., https://newafrikan77.files.wordpress...., https://www.jstor.org/stable/201238?s..., chrome-extension://mmeijimgabbpbgpdklnllpncmdofkcpn/app.html#/files/5a16fe86-e152-46fc-y03d-2e597838a12d, https://stolenhistory.net/threads/con..., https://www.geni.com/people/Exilarch-..., https://en.wikipedia.org/wiki/Shlomo, https://432thedrop.com/NewDrop/2017/1..., / 511017888949917088, https://trumpet-call.org/2017/08/15/i..., For JoiWorld!!! https://www.gofundme.com/f/help-us-bu..., Halal HaWah

Join the Prester investigation: \u2022 Priest King Prester John

http://432thedrop.com/

#khandrop #thepresterinvestigation #whoispresterjohn

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("https://mhoe.clothing/", False, "M.H.O.E is Up!!!!!"),
        L("https://www.nobility-association.com/...", True, "Featured Links"),
        L("http://the.heraldry.ru/text/bagratide...", True, "Featured Links"),
        L("http://www.historyguide.org/earlymod/...", True, "Featured Links"),
        L("https://www.geni.com/people/Davit-Sos...", True, "Featured Links"),
        L("https://www.geni.com/people/Burdukhan...", True, "Featured Links"),
        L("https://www.geni.com/people/Exilarch-...", True, "Featured Links"),
        L("https://www.geni.com/people/Princess-...", True, "Featured Links"),
        L("https://www.newworldencyclopedia.org/...", True, "Featured Links"),
        VID("YouTube video link: 'khandrop 2021 | Prester John #68 | David \"...' (URL not exposed in text fetch)"),
        VID("YouTube video link: 'khandrop 2021 | Prester John #66 | Queen M...' (URL not exposed in text fetch)"),
        L("https://www.google.com/search?q=Sasan...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Sasania...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Sosruko", False, "Featured Links"),
        L("https://chronologia.org/en/how_it_was...", True, "Featured Links"),
        L("https://chronologia.org/en/articles/m...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links"),
        L("https://fliphtml5.com/uymh/zaye", False, "Featured Links"),
        L("https://users.ox.ac.uk/~ball2185/Mink...", True, "Featured Links"),
        L("https://img1.wsimg.com/blobby/go/d091...", True, "Featured Links"),
        L("https://www.encyclopedia.com/religion...", True, "Featured Links"),
        L("https://www.encyclopedia.com/religion...", True, "Featured Links (2nd occurrence)"),
        L("https://en.wikipedia.org/wiki/Chera_d...", True, "Featured Links"),
        L("https://books.google.com/books?id=q2B...", True, "Featured Links"),
        L("https://www.google.com/search?q=danie...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Daniel_...", True, "Featured Links"),
        L("https://www.abarim-publications.com/D...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Chileab", False, "Featured Links"),
        L("https://www.britannica.com/topic/Karaism", False, "Featured Links"),
        VID("YouTube video link: 'Anatoly Fomenko - History Fiction or Scien...' (URL not exposed in text fetch)"),
        L("https://www.jewishencyclopedia.com/ar...", True, "Featured Links"),
        L("https://rumbletalk-images-upload.s3.a...", True, "Featured Links"),
        L("https://www.redbubble.com/people/sere...", True, "Featured Links"),
        L("https://www.researchgate.net/publicat...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links (2nd occurrence)"),
        L("https://newafrikan77.files.wordpress....", True, "Featured Links"),
        L("https://www.jstor.org/stable/201238?s...", True, "Featured Links"),
        L("chrome-extension://mmeijimgabbpbgpdklnllpncmdofkcpn/app.html#/files/5a16fe86-e152-46fc-y03d-2e597838a12d", False, "Featured Links (Chrome-extension file link pasted in the description, as fetched)"),
        L("https://stolenhistory.net/threads/con...", True, "Featured Links"),
        L("https://www.geni.com/people/Exilarch-...", True, "Featured Links (2nd occurrence)"),
        L("https://en.wikipedia.org/wiki/Shlomo", False, "Featured Links"),
        L("https://432thedrop.com/NewDrop/2017/1...", True, "Featured Links"),
        L("/ 511017888949917088", False, "Featured Links (relative path as fetched)"),
        L("https://trumpet-call.org/2017/08/15/i...", True, "Featured Links"),
        L("https://www.gofundme.com/f/help-us-bu...", True, "For JoiWorld!!! (GoFundMe)"),
        VID("Prester investigation playlist link: 'Priest King Prester John' (URL not exposed in text fetch)"),
        L("http://432thedrop.com/", False, "Channel website"),
    ],
})

records.append({
    "n": 121, "video_id": "T-UrXE6aROE",
    "title": "Prester John #118 | The Broken Staff of the Wicked, Sceptre of Rulers that Smote our People in Wrath",
    "duration_seconds": 11811,
    "url": "https://www.youtube.com/watch?v=T-UrXE6aROE",
    "fetched_via": "https://youtu.be/T-UrXE6aROE",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: short per-video description (JoiWorld GoFundMe, M.H.O.E, 11 Featured Links on Isaiah 14 / Hebrew / archive.org). None of the template's link-dump text appears.",
    "description_text": """Help Build JoiWorld!!! https://www.gofundme.com/f/help-us-bu...

Shop M.H.O.E!!  https://www.mhoe.clothing/, Featured Links: https://aplanetruth.info/2022/12/13/s..., https://www.hebrewpod101.com/blog/201..., https://432thedrop.com/uploads/3/5/3/..., https://newafrikan77.files.wordpress...., https://ia601905.us.archive.org/8/ite..., https://www.jewishencyclopedia.com/ar..., https://biblehub.com/jps/isaiah/14.htm, https://www.google.com/search?q=defin..., https://upload.wikimedia.org/wikipedi..., https://upload.wikimedia.org/wikipedi..., https://www.davidrumsey.com/luna/serv..., Halal HaWah

Join the Prester investigation: \u2022 Priest King Prester John

http://432thedrop.com/

#khandrop #thepresterinvestigation #whoispresterjohn

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("https://www.gofundme.com/f/help-us-bu...", True, "Help Build JoiWorld!!! (GoFundMe)"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E!!"),
        L("https://aplanetruth.info/2022/12/13/s...", True, "Featured Links"),
        L("https://www.hebrewpod101.com/blog/201...", True, "Featured Links"),
        L("https://432thedrop.com/uploads/3/5/3/...", True, "Featured Links"),
        L("https://newafrikan77.files.wordpress....", True, "Featured Links"),
        L("https://ia601905.us.archive.org/8/ite...", True, "Featured Links"),
        L("https://www.jewishencyclopedia.com/ar...", True, "Featured Links"),
        L("https://biblehub.com/jps/isaiah/14.htm", False, "Featured Links"),
        L("https://www.google.com/search?q=defin...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links (2nd occurrence)"),
        L("https://www.davidrumsey.com/luna/serv...", True, "Featured Links"),
        VID("Prester investigation playlist link: 'Priest King Prester John' (URL not exposed in text fetch)"),
        L("http://432thedrop.com/", False, "Channel website"),
    ],
})

records.append({
    "n": 122, "video_id": "3SJo_AwNo_g",
    "title": "Prester John #119 | Noah's Ark in North Carolina, Mt. Ararat PILOT Mountain, Doctrine of Discovery",
    "duration_seconds": 11105,
    "url": "https://www.youtube.com/watch?v=3SJo_AwNo_g",
    "fetched_via": "https://youtu.be/3SJo_AwNo_g",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: per-video description (JoiWorld GoFundMe, M.H.O.E, 29 Featured Links on Ararat/Pilot Mountain/North Carolina/Doctrine of Discovery). None of the template's link-dump text appears.",
    "description_text": """Help Build JoiWorld!!! https://www.gofundme.com/f/help-us-bu...

Shop M.H.O.E!!  https://www.mhoe.clothing/, Featured Links: https://www.reuters.com/world/europe/..., https://doctrineofdiscovery.org/dum-d..., https://webstersdictionary1828.com/Di..., https://fliphtml5.com/uymh/zaye, https://www.wta.org/go-hiking/hikes/m..., https://aplanetruth.info/2022/12/13/s..., https://en.wikipedia.org/wiki/Ararat,..., https://ncpedia.org/gazetteer/search/..., https://www.google.com/search?q=%22Mt..., https://northcarolinaroom.wordpress.c..., https://books.google.com/books?id=KFv..., https://www.google.com/search?rlz=1CA..., https://www.mtairynews.com/news/90111..., https://www.jomeokeecampground.com/, https://biblehub.com/genesis/8-4.htm, https://en.wikipedia.org/wiki/Searche..., https://www.mtgileadnc.com/, https://en.wikipedia.org/wiki/Mountai..., https://en.wikipedia.org/wiki/Clingma..., https://biblescan.com/searchhebrew.ph..., https://www.csmedia1.com/delreychurch..., https://en.wikipedia.org/wiki/Ararat, https://www.google.com/search?q=arara..., https://www.google.com/search?rlz=1CA..., https://biblehub.com/jps/deuteronomy/..., https://biblehub.com/lexicon/deuteron..., https://www.ancient-hebrew.org/alphab..., https://upload.wikimedia.org/wikipedi..., https://upload.wikimedia.org/wikipedi..., Halal HaWah

Join the Prester investigation: \u2022 Priest King Prester John

http://432thedrop.com/

#khandrop #thepresterinvestigation #whoispresterjohn

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("https://www.gofundme.com/f/help-us-bu...", True, "Help Build JoiWorld!!! (GoFundMe)"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E!!"),
        L("https://www.reuters.com/world/europe/...", True, "Featured Links"),
        L("https://doctrineofdiscovery.org/dum-d...", True, "Featured Links"),
        L("https://webstersdictionary1828.com/Di...", True, "Featured Links"),
        L("https://fliphtml5.com/uymh/zaye", False, "Featured Links"),
        L("https://www.wta.org/go-hiking/hikes/m...", True, "Featured Links"),
        L("https://aplanetruth.info/2022/12/13/s...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Ararat,...", True, "Featured Links"),
        L("https://ncpedia.org/gazetteer/search/...", True, "Featured Links"),
        L("https://www.google.com/search?q=%22Mt...", True, "Featured Links"),
        L("https://northcarolinaroom.wordpress.c...", True, "Featured Links"),
        L("https://books.google.com/books?id=KFv...", True, "Featured Links"),
        L("https://www.google.com/search?rlz=1CA...", True, "Featured Links"),
        L("https://www.mtairynews.com/news/90111...", True, "Featured Links"),
        L("https://www.jomeokeecampground.com/", False, "Featured Links"),
        L("https://biblehub.com/genesis/8-4.htm", False, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Searche...", True, "Featured Links"),
        L("https://www.mtgileadnc.com/", False, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Mountai...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Clingma...", True, "Featured Links"),
        L("https://biblescan.com/searchhebrew.ph...", True, "Featured Links"),
        L("https://www.csmedia1.com/delreychurch...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Ararat", False, "Featured Links"),
        L("https://www.google.com/search?q=arara...", True, "Featured Links"),
        L("https://www.google.com/search?rlz=1CA...", True, "Featured Links (2nd occurrence)"),
        L("https://biblehub.com/jps/deuteronomy/...", True, "Featured Links"),
        L("https://biblehub.com/lexicon/deuteron...", True, "Featured Links"),
        L("https://www.ancient-hebrew.org/alphab...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links (2nd occurrence)"),
        VID("Prester investigation playlist link: 'Priest King Prester John' (URL not exposed in text fetch)"),
        L("http://432thedrop.com/", False, "Channel website"),
    ],
})
records.append({
    "n": 123, "video_id": "o22Mqs3hJAE",
    "title": "Prester John #120 | Clingman's Dome, Kawahi \"Mulberry World Tree\" | Fusang Ameri-Khan Indian Origins",
    "duration_seconds": 13810,
    "url": "https://www.youtube.com/watch?v=o22Mqs3hJAE",
    "fetched_via": "https://youtu.be/o22Mqs3hJAE",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: per-video description (JoiWorld GoFundMe, M.H.O.E, 48 Featured Links on Clingman's Dome/Fusang/Nestorian/Karaism plus the full #119 Ararat link set repeated). None of the template's link-dump text appears.",
    "description_text": """Help Build JoiWorld!!! https://www.gofundme.com/f/help-us-bu...

Shop M.H.O.E!!  https://www.mhoe.clothing/, Featured Links: https://findwords.info/term/nestor, https://www.encyclopedia.com/people/h..., https://www.newadvent.org/cathen/1240..., https://www.britannica.com/topic/Karaism, http://www.aboutlubar.com/, https://www.britannica.com/place/Lumb..., https://en.wikipedia.org/wiki/Clingma..., https://japanesemythology.wordpress.c..., https://www.biblegateway.com/verse/en..., https://www.biblegateway.com/resource..., https://evangelicalfocus.com/zoe/9877..., https://www.askaboutireland.ie/learni..., https://en.wikipedia.org/wiki/Western..., https://www.journals.uchicago.edu/doi..., https://www.americanheritage.com/was-..., http://www.hackerhouse.com/legend1.html, https://www.globalresearch.ca/america..., https://www.geni.com/people/David-I-D..., https://chronologia.org/en/articles/m..., https://www.reuters.com/world/europe/..., https://doctrineofdiscovery.org/dum-d..., https://webstersdictionary1828.com/Di..., https://fliphtml5.com/uymh/zaye, https://www.wta.org/go-hiking/hikes/m..., https://aplanetruth.info/2022/12/13/s..., https://en.wikipedia.org/wiki/Ararat,..., https://ncpedia.org/gazetteer/search/..., https://www.google.com/search?q=%22Mt..., https://northcarolinaroom.wordpress.c..., https://books.google.com/books?id=KFv..., https://www.google.com/search?rlz=1CA..., https://www.mtairynews.com/news/90111..., https://www.jomeokeecampground.com/, https://biblehub.com/genesis/8-4.htm, https://en.wikipedia.org/wiki/Searche..., https://www.mtgileadnc.com/, https://en.wikipedia.org/wiki/Mountai..., https://en.wikipedia.org/wiki/Clingma..., https://biblescan.com/searchhebrew.ph..., https://www.csmedia1.com/delreychurch..., https://en.wikipedia.org/wiki/Ararat, https://www.google.com/search?q=arara..., https://www.google.com/search?rlz=1CA..., https://biblehub.com/jps/deuteronomy/..., https://biblehub.com/lexicon/deuteron..., https://www.ancient-hebrew.org/alphab..., https://upload.wikimedia.org/wikipedi..., https://upload.wikimedia.org/wikipedi..., Halal HaWah

Join the Prester investigation: \u2022 Priest King Prester John

http://432thedrop.com/

#khandrop #thepresterinvestigation #whoispresterjohn

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("https://www.gofundme.com/f/help-us-bu...", True, "Help Build JoiWorld!!! (GoFundMe)"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E!!"),
        L("https://findwords.info/term/nestor", False, "Featured Links"),
        L("https://www.encyclopedia.com/people/h...", True, "Featured Links"),
        L("https://www.newadvent.org/cathen/1240...", True, "Featured Links"),
        L("https://www.britannica.com/topic/Karaism", False, "Featured Links"),
        L("http://www.aboutlubar.com/", False, "Featured Links"),
        L("https://www.britannica.com/place/Lumb...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Clingma...", True, "Featured Links"),
        L("https://japanesemythology.wordpress.c...", True, "Featured Links"),
        L("https://www.biblegateway.com/verse/en...", True, "Featured Links"),
        L("https://www.biblegateway.com/resource...", True, "Featured Links"),
        L("https://evangelicalfocus.com/zoe/9877...", True, "Featured Links"),
        L("https://www.askaboutireland.ie/learni...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Western...", True, "Featured Links"),
        L("https://www.journals.uchicago.edu/doi...", True, "Featured Links"),
        L("https://www.americanheritage.com/was-...", True, "Featured Links"),
        L("http://www.hackerhouse.com/legend1.html", False, "Featured Links"),
        L("https://www.globalresearch.ca/america...", True, "Featured Links"),
        L("https://www.geni.com/people/David-I-D...", True, "Featured Links"),
        L("https://chronologia.org/en/articles/m...", True, "Featured Links"),
        L("https://www.reuters.com/world/europe/...", True, "Featured Links"),
        L("https://doctrineofdiscovery.org/dum-d...", True, "Featured Links"),
        L("https://webstersdictionary1828.com/Di...", True, "Featured Links"),
        L("https://fliphtml5.com/uymh/zaye", False, "Featured Links"),
        L("https://www.wta.org/go-hiking/hikes/m...", True, "Featured Links"),
        L("https://aplanetruth.info/2022/12/13/s...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Ararat,...", True, "Featured Links"),
        L("https://ncpedia.org/gazetteer/search/...", True, "Featured Links"),
        L("https://www.google.com/search?q=%22Mt...", True, "Featured Links"),
        L("https://northcarolinaroom.wordpress.c...", True, "Featured Links"),
        L("https://books.google.com/books?id=KFv...", True, "Featured Links"),
        L("https://www.google.com/search?rlz=1CA...", True, "Featured Links"),
        L("https://www.mtairynews.com/news/90111...", True, "Featured Links"),
        L("https://www.jomeokeecampground.com/", False, "Featured Links"),
        L("https://biblehub.com/genesis/8-4.htm", False, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Searche...", True, "Featured Links"),
        L("https://www.mtgileadnc.com/", False, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Mountai...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Clingma...", True, "Featured Links"),
        L("https://biblescan.com/searchhebrew.ph...", True, "Featured Links"),
        L("https://www.csmedia1.com/delreychurch...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Ararat", False, "Featured Links"),
        L("https://www.google.com/search?q=arara...", True, "Featured Links"),
        L("https://www.google.com/search?rlz=1CA...", True, "Featured Links (2nd occurrence)"),
        L("https://biblehub.com/jps/deuteronomy/...", True, "Featured Links"),
        L("https://biblehub.com/lexicon/deuteron...", True, "Featured Links"),
        L("https://www.ancient-hebrew.org/alphab...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links (2nd occurrence)"),
        VID("Prester investigation playlist link: 'Priest King Prester John' (URL not exposed in text fetch)"),
        L("http://432thedrop.com/", False, "Channel website"),
    ],
})

records.append({
    "n": 124, "video_id": "bCo60gH-3X8",
    "title": "Prester John #121 | Amazon Hebrew Queens and the Imaginary War with Prester John & Eldad the Danite",
    "duration_seconds": 9286,
    "url": "https://www.youtube.com/watch?v=bCo60gH-3X8",
    "fetched_via": "https://youtu.be/bCo60gH-3X8",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: per-video description (JoiWorld GoFundMe, M.H.O.E, 24 Featured Links on Dahomey/Calafia/Sambation/Eldad, Drop Chatroom). None of the template's link-dump text appears.",
    "description_text": """Please support JoiWorld: https://www.gofundme.com/f/help-us-bu...

Shop M.H.O.E!!  https://www.mhoe.clothing/, Featured Links: https://www.academia.edu/6453255/_The..., https://webstersdictionary1828.com/Di..., https://cepuckett.com/inventory/index..., https://www.jstor.org/stable/201238?s..., https://en.wikipedia.org/wiki/Dahomey...., http://solarey.net/published-in-1510-..., https://en.wikipedia.org/wiki/Calafia, https://en.wikipedia.org/wiki/Coxcox, https://aronbengilad.blogspot.com/202..., https://upload.wikimedia.org/wikipedi..., https://biblehub.com/jps/psalms/83.htm, https://biblehub.com/jps/psalms/89.htm, https://biblehub.com/jps/jeremiah/30.htm, https://biblehub.com/jps/hosea/3.htm, https://www.jewishencyclopedia.com/ar..., https://www.shavei.org/blog/2011/05/2..., https://rumbletalk-images-upload.s3.a..., https://stolenhistory.net/threads/con..., https://www.alamy.com/an-imaginary-ma..., https://newafrikan77.files.wordpress...., https://www.globalresearch.ca/america..., https://webstersdictionary1828.com/Di..., https://en.wikipedia.org/wiki/Sambation, https://www.google.com/search?q=black...

Join the Drop Chatroom here: https://432thedrop.com/drop-chat/

*** password is 1234

Halal HaWah

Join the Prester investigation: \u2022 Priest King Prester John

http://432thedrop.com/

#khandrop #thepresterinvestigation #whoispresterjohn

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("https://www.gofundme.com/f/help-us-bu...", True, "Please support JoiWorld (GoFundMe)"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E!!"),
        L("https://www.academia.edu/6453255/_The...", True, "Featured Links"),
        L("https://webstersdictionary1828.com/Di...", True, "Featured Links"),
        L("https://cepuckett.com/inventory/index...", True, "Featured Links"),
        L("https://www.jstor.org/stable/201238?s...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Dahomey....", True, "Featured Links"),
        L("http://solarey.net/published-in-1510-...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Calafia", False, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Coxcox", False, "Featured Links"),
        L("https://aronbengilad.blogspot.com/202...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links"),
        L("https://biblehub.com/jps/psalms/83.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/psalms/89.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/jeremiah/30.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/hosea/3.htm", False, "Featured Links"),
        L("https://www.jewishencyclopedia.com/ar...", True, "Featured Links"),
        L("https://www.shavei.org/blog/2011/05/2...", True, "Featured Links"),
        L("https://rumbletalk-images-upload.s3.a...", True, "Featured Links"),
        L("https://stolenhistory.net/threads/con...", True, "Featured Links"),
        L("https://www.alamy.com/an-imaginary-ma...", True, "Featured Links"),
        L("https://newafrikan77.files.wordpress....", True, "Featured Links"),
        L("https://www.globalresearch.ca/america...", True, "Featured Links"),
        L("https://webstersdictionary1828.com/Di...", True, "Featured Links (2nd occurrence)"),
        L("https://en.wikipedia.org/wiki/Sambation", False, "Featured Links"),
        L("https://www.google.com/search?q=black...", True, "Featured Links"),
        L("https://432thedrop.com/drop-chat/", False, "Join the Drop Chatroom here"),
        VID("Prester investigation playlist link: 'Priest King Prester John' (URL not exposed in text fetch)"),
        L("http://432thedrop.com/", False, "Channel website"),
    ],
})

records.append({
    "n": 125, "video_id": "80ZSig1CrZE",
    "title": "Prester John #122 | Swan Knights and Antarctica Queens, Forbidden History of Calalus and the Bar'bur",
    "duration_seconds": 10026,
    "url": "https://www.youtube.com/watch?v=80ZSig1CrZE",
    "fetched_via": "https://youtu.be/80ZSig1CrZE",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "PARTIAL template reuse: the description's tail (Columbus' Book of Prophesies through Virginia Health Bulletin + subscribe line) matches the template verbatim, but the head is a different per-video intro (JoiWorld GoFundMe, M.H.O.E, 8 Featured Links on Terra Australis/Calalus, Drop Chatroom, Tribe UP Muzik playlist, Drop Shop, Drop Virtual Library, TDR Sponsor, PayPal, streaming app, Live Listen links). Missing from template: GoFundMe header, Menasseh Ben Israel, Real History WW, American Nations, Anasazi, Maya Were Israelites, Emerald Tablet section, Flat Earth section.",
    "description_text": """Please support JoiWorld: https://www.gofundme.com/f/help-us-bu...

Shop M.H.O.E!!  https://www.mhoe.clothing/, Featured Links: https://fliphtml5.com/uymh/zaye, https://webstersdictionary1828.com/Di..., https://www.britannica.com/place/Moun..., https://www.google.com/search?rlz=1CA..., http://xroads.virginia.edu/~Hyper/HNS..., https://stolenhistory.net/threads/con..., https://en.wikipedia.org/wiki/Terra_A..., https://www.ancient-hebrew.org/alphab...

Join the Drop Chatroom here: https://432thedrop.com/drop-chat/

*** password is 1234

Halal HaWah

Join the Prester investigation: \u2022 Priest King Prester John

http://432thedrop.com/

#khandrop #thepresterinvestigation #whoispresterjohn

Official Tribe UP Muzik on Mahxiggah's Playlist: \u2022 KHANG KHAN FU - Mahxiggah | Official 432 h...

Follow @MostHighOva_Everything on IG for the latest M.H.O.E news and apparel!

Shop The Drop Today: http://432thedrop.com/NewDrop/drop-shop/

Home of Drop Nation:  http://432thedrop.com/

Drop Virtual Library: http://432thedrop.com/NewDrop/drop-li...

Learn about becoming a TDR Sponsor at 43.2 The Drop Radio and support our Drop Nation community of educators: http://432thedrop.com/NewDrop/6510-2/

Ahab Shabata for donating directly to help build our platform: https://www.paypal.com/cgi-bin/webscr...

Download our new "432thedrop" streaming App available now:

iPhone (iTunes): https://itunes.apple.com/app/id132730...

Android (GooglePlayStore): https://play.google.com/store/apps/de...

TDR Live Listen Links: https://streaming.radio.co/s96609da25...             (standard)

https://streaming.radio.co/s96609da25...                (mobile)

43.2 The Drop Radio is a community supported educational and artistic platform promoting the indigenous healing vibration 432 hertz. Surf the wave 24/7 and enjoy the flow of redemption. #dropnation

Columbus' Book of Prophesies (proof Columbus came to America to seize Jerusalem)

http://www.case.edu/affil/GAIR/cba/ru...

Dum Diversas "Doctrine of Discovery" Papal Bull 1452

https://serenityhome.wordpress.com/20...

1828 Webster Dictionary Definition of Ame'rican (Copper-Colored)

http://webstersdictionary1828.com/Dic...

Ancient Map "Hyborian War": http://grimfinger.net/AurelianNPKMap.png

Virginia House of Delegates "Henry Brown": http://freesalim.net/content/censorsh...

Behold a Pale Horse PDF

http://432thedrop.com/uploads/3/3/8/9...

Cuzco, Peru, Navel of the Earth: http://amerique-latine.com/ala/en/cus...

https://www.britannica.com/place/Cuzco

Moorish Treaty / Transfer of Inheritance

https://moorishnews.wordpress.com/201...

THE MOORISH DIVINE AND NATIONAL MOVEMENT OF THE WORLD

http://www.moorishnationpublicrecords...

Virginia Health Bulletin to Preserve Racial Integrity

http://piedmontvahistory.org/archives...

Please subscribe for the latest drop. Our goal is to raise the frequency of our indigenous community by promoting "Vibration Awareness" and discussing our most relevant topics and solutions.

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("https://www.gofundme.com/f/help-us-bu...", True, "Please support JoiWorld (GoFundMe)"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E!!"),
        L("https://fliphtml5.com/uymh/zaye", False, "Featured Links"),
        L("https://webstersdictionary1828.com/Di...", True, "Featured Links"),
        L("https://www.britannica.com/place/Moun...", True, "Featured Links"),
        L("https://www.google.com/search?rlz=1CA...", True, "Featured Links"),
        L("http://xroads.virginia.edu/~Hyper/HNS...", True, "Featured Links"),
        L("https://stolenhistory.net/threads/con...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Terra_A...", True, "Featured Links"),
        L("https://www.ancient-hebrew.org/alphab...", True, "Featured Links"),
        L("https://432thedrop.com/drop-chat/", False, "Join the Drop Chatroom here"),
        VID("Prester investigation playlist link: 'Priest King Prester John' (URL not exposed in text fetch)"),
        L("http://432thedrop.com/", False, "Channel website"),
        VID("Tribe UP Muzik playlist link: 'KHANG KHAN FU - Mahxiggah | Official 432 h...' (URL not exposed in text fetch)"),
        L("http://432thedrop.com/NewDrop/drop-shop/", False, "Shop The Drop Today"),
        L("http://432thedrop.com/", False, "Home of Drop Nation (2nd occurrence)"),
        L("http://432thedrop.com/NewDrop/drop-li...", True, "Drop Virtual Library"),
        L("http://432thedrop.com/NewDrop/6510-2/", False, "Learn about becoming a TDR Sponsor"),
        L("https://www.paypal.com/cgi-bin/webscr...", True, "Ahab Shabata donating (PayPal)"),
        L("https://itunes.apple.com/app/id132730...", True, "Download streaming app - iPhone (iTunes)"),
        L("https://play.google.com/store/apps/de...", True, "Download streaming app - Android (GooglePlayStore)"),
        L("https://streaming.radio.co/s96609da25...", True, "TDR Live Listen Links (standard)"),
        L("https://streaming.radio.co/s96609da25...", True, "TDR Live Listen Links (mobile)"),
        L("http://www.case.edu/affil/GAIR/cba/ru...", True, "Columbus' Book of Prophesies"),
        L("https://serenityhome.wordpress.com/20...", True, "Dum Diversas \"Doctrine of Discovery\" Papal Bull 1452"),
        L("http://webstersdictionary1828.com/Dic...", True, "1828 Webster Dictionary Definition of Ame'rican (Copper-Colored)"),
        L("http://grimfinger.net/AurelianNPKMap.png", False, "Ancient Map \"Hyborian War\""),
        L("http://freesalim.net/content/censorsh...", True, "Virginia House of Delegates \"Henry Brown\""),
        L("http://432thedrop.com/uploads/3/3/8/9...", True, "Behold a Pale Horse PDF"),
        L("http://amerique-latine.com/ala/en/cus...", True, "Cuzco, Peru, Navel of the Earth"),
        L("https://www.britannica.com/place/Cuzco", False, "Cuzco, Peru, Navel of the Earth"),
        L("https://moorishnews.wordpress.com/201...", True, "Moorish Treaty / Transfer of Inheritance"),
        L("http://www.moorishnationpublicrecords...", True, "THE MOORISH DIVINE AND NATIONAL MOVEMENT OF THE WORLD"),
        L("http://piedmontvahistory.org/archives...", True, "Virginia Health Bulletin to Preserve Racial Integrity"),
    ],
})

records.append({
    "n": 126, "video_id": "0T0fcsFrjhg",
    "title": "Prester John #123 | Gwinnett/Gwynedd GEORGIA, Barbur, Barbary Treaty, Barbary War, Santa BARBARA",
    "duration_seconds": 15086,
    "url": "https://www.youtube.com/watch?v=0T0fcsFrjhg",
    "fetched_via": "https://youtu.be/0T0fcsFrjhg",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "PARTIAL template reuse: the description's tail (Columbus' Book of Prophesies through Virginia Health Bulletin + subscribe line) matches the template verbatim, but the head is a different per-video intro (Halal HaWah, JoiWorld GoFundMe, M.H.O.E, 19 Featured Links incl. Dialog Channel Inquisition #3 video, Gwinnett/Albany/Calafia, Drop Chatroom, Tribe UP Muzik playlist, Drop Shop, Drop Virtual Library, TDR Sponsor, PayPal, streaming app, Live Listen links). Missing from template: GoFundMe header, Menasseh Ben Israel, Real History WW, American Nations, Anasazi, Maya Were Israelites, Emerald Tablet section, Flat Earth section.",
    "description_text": """Halal HaWah

ThaWaDa For JoiWorld: https://www.gofundme.com/f/help-us-bu...

Shop M.H.O.E!!  https://www.mhoe.clothing/

Featured Links:

Dialog Channel \u2022 The Inquisition #3 - Terra Sancta (Ancient...

https://432thedrop.com/uploads/3/5/3/..., https://www.tiktok.com/@taniatheherba..., https://biblehub.com/jps/hosea/3.htm, https://www.globalresearch.ca/america..., https://en.wikipedia.org/wiki/Calafia, http://solarey.net/published-in-1510-..., https://www.jstor.org/stable/201238?s..., https://cepuckett.com/inventory/index..., https://www.haaretz.com/2013-09-04/ty..., https://www.geni.com/people/Rajadhira..., https://michaelruark.blog/2019/11/21/..., https://en.wikipedia.org/wiki/Chileab, https://www.sbadventureco.com/blog/ho..., https://www.hebrewpod101.com/blog/201..., https://en.wikipedia.org/wiki/Gwinnet..., https://en.wikipedia.org/wiki/Albany,..., https://www.geni.com/people/Exilarch-..., https://fliphtml5.com/uymh/zaye, https://webstersdictionary1828.com/Di..., https://stolenhistory.net/threads/con..., https://www.ancient-hebrew.org/alphab...

Join the Drop Chatroom here: https://432thedrop.com/drop-chat/

*** password is 1234

Halal HaWah

Join the Prester investigation: \u2022 Priest King Prester John

http://432thedrop.com/

#khandrop #thepresterinvestigation #whoispresterjohn

Official Tribe UP Muzik on Mahxiggah's Playlist: \u2022 KHANG KHAN FU - Mahxiggah | Official 432 h...

Follow @MostHighOva_Everything on IG for the latest M.H.O.E news and apparel!

Shop The Drop Today: http://432thedrop.com/NewDrop/drop-shop/

Home of Drop Nation:  http://432thedrop.com/

Drop Virtual Library: http://432thedrop.com/NewDrop/drop-li...

Learn about becoming a TDR Sponsor at 43.2 The Drop Radio and support our Drop Nation community of educators: http://432thedrop.com/NewDrop/6510-2/

Ahab Shabata for donating directly to help build our platform: https://www.paypal.com/cgi-bin/webscr...

Download our new "432thedrop" streaming App available now:

iPhone (iTunes): https://itunes.apple.com/app/id132730...

Android (GooglePlayStore): https://play.google.com/store/apps/de...

TDR Live Listen Links: https://streaming.radio.co/s96609da25...             (standard)

https://streaming.radio.co/s96609da25...                (mobile)

43.2 The Drop Radio is a community supported educational and artistic platform promoting the indigenous healing vibration 432 hertz. Surf the wave 24/7 and enjoy the flow of redemption. #dropnation

Columbus' Book of Prophesies (proof Columbus came to America to seize Jerusalem)

http://www.case.edu/affil/GAIR/cba/ru...

Dum Diversas "Doctrine of Discovery" Papal Bull 1452

https://serenityhome.wordpress.com/20...

1828 Webster Dictionary Definition of Ame'rican (Copper-Colored)

http://webstersdictionary1828.com/Dic...

Ancient Map "Hyborian War": http://grimfinger.net/AurelianNPKMap.png

Virginia House of Delegates "Henry Brown": http://freesalim.net/content/censorsh...

Behold a Pale Horse PDF

http://432thedrop.com/uploads/3/3/8/9...

Cuzco, Peru, Navel of the Earth: http://amerique-latine.com/ala/en/cus...

https://www.britannica.com/place/Cuzco

Moorish Treaty / Transfer of Inheritance

https://moorishnews.wordpress.com/201...

THE MOORISH DIVINE AND NATIONAL MOVEMENT OF THE WORLD

http://www.moorishnationpublicrecords...

Virginia Health Bulletin to Preserve Racial Integrity

http://piedmontvahistory.org/archives...

Please subscribe for the latest drop. Our goal is to raise the frequency of our indigenous community by promoting "Vibration Awareness" and discussing our most relevant topics and solutions.

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("https://www.gofundme.com/f/help-us-bu...", True, "ThaWaDa For JoiWorld (GoFundMe)"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E!!"),
        VID("YouTube video link: Dialog Channel - 'The Inquisition #3 - Terra Sancta (Ancient...' (URL not exposed in text fetch)"),
        L("https://432thedrop.com/uploads/3/5/3/...", True, "Featured Links"),
        L("https://www.tiktok.com/@taniatheherba...", True, "Featured Links"),
        L("https://biblehub.com/jps/hosea/3.htm", False, "Featured Links"),
        L("https://www.globalresearch.ca/america...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Calafia", False, "Featured Links"),
        L("http://solarey.net/published-in-1510-...", True, "Featured Links"),
        L("https://www.jstor.org/stable/201238?s...", True, "Featured Links"),
        L("https://cepuckett.com/inventory/index...", True, "Featured Links"),
        L("https://www.haaretz.com/2013-09-04/ty...", True, "Featured Links"),
        L("https://www.geni.com/people/Rajadhira...", True, "Featured Links"),
        L("https://michaelruark.blog/2019/11/21/...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Chileab", False, "Featured Links"),
        L("https://www.sbadventureco.com/blog/ho...", True, "Featured Links"),
        L("https://www.hebrewpod101.com/blog/201...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Gwinnet...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Albany,...", True, "Featured Links"),
        L("https://www.geni.com/people/Exilarch-...", True, "Featured Links"),
        L("https://fliphtml5.com/uymh/zaye", False, "Featured Links"),
        L("https://webstersdictionary1828.com/Di...", True, "Featured Links"),
        L("https://stolenhistory.net/threads/con...", True, "Featured Links"),
        L("https://www.ancient-hebrew.org/alphab...", True, "Featured Links"),
        L("https://432thedrop.com/drop-chat/", False, "Join the Drop Chatroom here"),
        VID("Prester investigation playlist link: 'Priest King Prester John' (URL not exposed in text fetch)"),
        L("http://432thedrop.com/", False, "Channel website"),
        VID("Tribe UP Muzik playlist link: 'KHANG KHAN FU - Mahxiggah | Official 432 h...' (URL not exposed in text fetch)"),
        L("http://432thedrop.com/NewDrop/drop-shop/", False, "Shop The Drop Today"),
        L("http://432thedrop.com/", False, "Home of Drop Nation (2nd occurrence)"),
        L("http://432thedrop.com/NewDrop/drop-li...", True, "Drop Virtual Library"),
        L("http://432thedrop.com/NewDrop/6510-2/", False, "Learn about becoming a TDR Sponsor"),
        L("https://www.paypal.com/cgi-bin/webscr...", True, "Ahab Shabata donating (PayPal)"),
        L("https://itunes.apple.com/app/id132730...", True, "Download streaming app - iPhone (iTunes)"),
        L("https://play.google.com/store/apps/de...", True, "Download streaming app - Android (GooglePlayStore)"),
        L("https://streaming.radio.co/s96609da25...", True, "TDR Live Listen Links (standard)"),
        L("https://streaming.radio.co/s96609da25...", True, "TDR Live Listen Links (mobile)"),
        L("http://www.case.edu/affil/GAIR/cba/ru...", True, "Columbus' Book of Prophesies"),
        L("https://serenityhome.wordpress.com/20...", True, "Dum Diversas \"Doctrine of Discovery\" Papal Bull 1452"),
        L("http://webstersdictionary1828.com/Dic...", True, "1828 Webster Dictionary Definition of Ame'rican (Copper-Colored)"),
        L("http://grimfinger.net/AurelianNPKMap.png", False, "Ancient Map \"Hyborian War\""),
        L("http://freesalim.net/content/censorsh...", True, "Virginia House of Delegates \"Henry Brown\""),
        L("http://432thedrop.com/uploads/3/3/8/9...", True, "Behold a Pale Horse PDF"),
        L("http://amerique-latine.com/ala/en/cus...", True, "Cuzco, Peru, Navel of the Earth"),
        L("https://www.britannica.com/place/Cuzco", False, "Cuzco, Peru, Navel of the Earth"),
        L("https://moorishnews.wordpress.com/201...", True, "Moorish Treaty / Transfer of Inheritance"),
        L("http://www.moorishnationpublicrecords...", True, "THE MOORISH DIVINE AND NATIONAL MOVEMENT OF THE WORLD"),
        L("http://piedmontvahistory.org/archives...", True, "Virginia Health Bulletin to Preserve Racial Integrity"),
    ],
})
records.append({
    "n": 127, "video_id": "MjnBTYwnThk",
    "title": "Prester John #124 | King David's Covenant of Shalawam is FOREVER Where the TWO CROSSED-STICKS Meet",
    "duration_seconds": 9562,
    "url": "https://www.youtube.com/watch?v=MjnBTYwnThk",
    "fetched_via": "https://youtu.be/MjnBTYwnThk",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: per-video description (11 Featured Links on crossed-sticks/Deuteronomy/Utah, JoiWorld GoFundMe, M.H.O.E, Drop Chatroom, Tribe UP Muzik playlist, TDR Sponsor, PayPal, streaming app, Live Listen links). None of the template's link-dump text appears.",
    "description_text": """HaWah HaWah, Featured Links: https://rumbletalk-images-upload.s3.a..., https://upload.wikimedia.org/wikipedi..., https://biblehub.com/jps/deuteronomy/..., https://bibleapps.com/hebrew/6966.htm, https://www.ancient-hebrew.org/alphab..., https://the-red-thread.net/genealogy/..., https://www.etymonline.com/search?q=utah, https://www.google.com/search?q=%22pr..., https://www.google.com/search?q=state..., https://www.geni.com/people/Rajadhira..., https://webstersdictionary1828.com/Di...

#whoispresterjohn #keepthecode #dropnation

\u2764\ufe0f\U0001F49C\U0001F499

ThaWaDa For JoiWorld: https://www.gofundme.com/f/help-us-bu...

Shop M.H.O.E!!  https://www.mhoe.clothing/

Follow @SolbonePodcast on IG!!!

Join the Drop Chatroom here: https://432thedrop.com/drop-chat/

*** password is 1234

Join the Prester investigation: \u2022 Priest King Prester John

http://432thedrop.com/

Official Tribe UP Muzik on Mahxiggah's Playlist: \u2022 KHANG KHAN FU - Mahxiggah | Official 432 h...

Follow @MostHighOva_Everything on IG for the latest M.H.O.E news and apparel!

43.2 The Drop Radio is a community supported educational and artistic platform promoting the indigenous healing vibration 432 hertz. Surf the wave 24/7 and enjoy the flow of redemption.

Learn about becoming a TDR Sponsor at 43.2 The Drop Radio and support our Drop Nation community of educators: http://432thedrop.com/NewDrop/6510-2/

Ahab Shabata for donating directly to help build our platform: https://www.paypal.com/cgi-bin/webscr...

Download our new "432thedrop" streaming App available now:

iPhone (iTunes): https://itunes.apple.com/app/id132730...

Android (GooglePlayStore): https://play.google.com/store/apps/de...

TDR Live Listen Links: https://streaming.radio.co/s96609da25...             (standard)

https://streaming.radio.co/s96609da25...                (mobile)

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("https://rumbletalk-images-upload.s3.a...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links"),
        L("https://biblehub.com/jps/deuteronomy/...", True, "Featured Links"),
        L("https://bibleapps.com/hebrew/6966.htm", False, "Featured Links"),
        L("https://www.ancient-hebrew.org/alphab...", True, "Featured Links"),
        L("https://the-red-thread.net/genealogy/...", True, "Featured Links"),
        L("https://www.etymonline.com/search?q=utah", False, "Featured Links"),
        L("https://www.google.com/search?q=%22pr...", True, "Featured Links"),
        L("https://www.google.com/search?q=state...", True, "Featured Links"),
        L("https://www.geni.com/people/Rajadhira...", True, "Featured Links"),
        L("https://webstersdictionary1828.com/Di...", True, "Featured Links"),
        L("https://www.gofundme.com/f/help-us-bu...", True, "ThaWaDa For JoiWorld (GoFundMe)"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E!!"),
        L("https://432thedrop.com/drop-chat/", False, "Join the Drop Chatroom here"),
        VID("Prester investigation playlist link: 'Priest King Prester John' (URL not exposed in text fetch)"),
        L("http://432thedrop.com/", False, "Channel website"),
        VID("Tribe UP Muzik playlist link: 'KHANG KHAN FU - Mahxiggah | Official 432 h...' (URL not exposed in text fetch)"),
        L("http://432thedrop.com/NewDrop/6510-2/", False, "Learn about becoming a TDR Sponsor"),
        L("https://www.paypal.com/cgi-bin/webscr...", True, "Ahab Shabata donating (PayPal)"),
        L("https://itunes.apple.com/app/id132730...", True, "Download streaming app - iPhone (iTunes)"),
        L("https://play.google.com/store/apps/de...", True, "Download streaming app - Android (GooglePlayStore)"),
        L("https://streaming.radio.co/s96609da25...", True, "TDR Live Listen Links (standard)"),
        L("https://streaming.radio.co/s96609da25...", True, "TDR Live Listen Links (mobile)"),
    ],
})

records.append({
    "n": 128, "video_id": "o9nO0Tm25aY",
    "title": "Prester John #125 | Tecumseh Wanted the Covenant of Peace, the Code that Unites the Nagaz",
    "duration_seconds": 14230,
    "url": "https://www.youtube.com/watch?v=o9nO0Tm25aY",
    "fetched_via": "https://youtu.be/o9nO0Tm25aY",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: per-video description (16 Featured Links on Tecumseh/Dragging Canoe/Chickamauga, Second Ring video link, Little_ link, Google search link, Full Prester Series Playlist, M.H.O.E). None of the template's link-dump text appears.",
    "description_text": """Featured Links: https://biblehub.com/jps/hosea/3.htm, https://biblehub.com/jps/ezekiel/37.htm, https://biblehub.com/jps/jeremiah/30.htm, https://biblehub.com/jps/psalms/89.htm, https://www.globalresearch.ca/america..., https://en.wikipedia.org/wiki/Draggin..., https://en.wikipedia.org/wiki/Chickam..., https://www.chapatimystery.com/archiv..., http://www.walkinginplace.org/march/0..., https://content.ucpress.edu/chapters/..., https://en.wikipedia.org/wiki/Rimmon, https://courses.lumenlearning.com/sun..., https://study.com/learn/lesson/battle..., https://www.loc.gov/resource/gdcmassb..., https://www.history.com/this-day-in-h..., https://www.britannica.com/biography/...

\u2022 The Second Ring beyond the Ice Walls: Pres...

https://en.wikipedia.org/wiki/Little_...

https://www.google.com/search?sca_esv...

Full Prester Series Playlist: \u2022 kingdrop 2016 | Prester John or The Noble ...

Shop M.H.O.E https://www.mhoe.clothing/

Halal HaWah

#whoispresterjohn #thepresterseries #khandrop

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("https://biblehub.com/jps/hosea/3.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/ezekiel/37.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/jeremiah/30.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/psalms/89.htm", False, "Featured Links"),
        L("https://www.globalresearch.ca/america...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Draggin...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Chickam...", True, "Featured Links"),
        L("https://www.chapatimystery.com/archiv...", True, "Featured Links"),
        L("http://www.walkinginplace.org/march/0...", True, "Featured Links"),
        L("https://content.ucpress.edu/chapters/...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Rimmon", False, "Featured Links"),
        L("https://courses.lumenlearning.com/sun...", True, "Featured Links"),
        L("https://study.com/learn/lesson/battle...", True, "Featured Links"),
        L("https://www.loc.gov/resource/gdcmassb...", True, "Featured Links"),
        L("https://www.history.com/this-day-in-h...", True, "Featured Links"),
        L("https://www.britannica.com/biography/...", True, "Featured Links"),
        VID("YouTube video link: 'The Second Ring beyond the Ice Walls: Pres...' (URL not exposed in text fetch)"),
        L("https://en.wikipedia.org/wiki/Little_...", True, "Featured Links"),
        L("https://www.google.com/search?sca_esv...", True, "Featured Links"),
        VID("Full Prester Series Playlist link: 'kingdrop 2016 | Prester John or The Noble ...' (URL not exposed in text fetch)"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E"),
    ],
})

records.append({
    "n": 129, "video_id": "wEQznHjPNv4",
    "title": "Prester John #126 | Cold War \"Little Ice Age\", Treaties of CUBE Harmonics during Ismael's Migration",
    "duration_seconds": 10307,
    "url": "https://www.youtube.com/watch?v=wEQznHjPNv4",
    "fetched_via": "https://youtu.be/wEQznHjPNv4",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: per-video description (26 Featured Links on treaties/Yale Avalon/Tecumseh/Dragging Canoe, Second Ring video link, Full Prester Series Playlist, M.H.O.E). None of the template's link-dump text appears.",
    "description_text": """Featured Links: https://avalon.law.yale.edu/19th_cent..., https://www.britannica.com/event/Trea..., https://en.wikipedia.org/wiki/Treaty_...., https://en.wikipedia.org/wiki/Treaty_...), https://en.wikipedia.org/wiki/Morocca..., https://thinkafrica.net/esteban-the-e..., https://www.californiaindianeducation..., http://war1812trails.com/Pushmataha.pdf, https://scholarworks.iu.edu/journals/..., https://global.oup.com/us/companion.w..., https://biblehub.com/jps/hosea/3.htm, https://biblehub.com/jps/ezekiel/37.htm, https://biblehub.com/jps/jeremiah/30.htm, https://biblehub.com/jps/psalms/89.htm, https://www.globalresearch.ca/america..., https://en.wikipedia.org/wiki/Draggin..., https://en.wikipedia.org/wiki/Chickam..., https://www.chapatimystery.com/archiv..., http://www.walkinginplace.org/march/0..., https://content.ucpress.edu/chapters/..., https://en.wikipedia.org/wiki/Rimmon, https://courses.lumenlearning.com/sun..., https://study.com/learn/lesson/battle..., https://www.loc.gov/resource/gdcmassb..., https://www.history.com/this-day-in-h..., https://www.britannica.com/biography/...

\u2022 The Second Ring beyond the Ice Walls: Pres...

https://en.wikipedia.org/wiki/Little_...

https://www.google.com/search?sca_esv...

Full Prester Series Playlist: \u2022 kingdrop 2016 | Prester John or The Noble ...

Shop M.H.O.E https://www.mhoe.clothing/

Halal HaWah

#whoispresterjohn #thepresterseries #khandrop

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("https://avalon.law.yale.edu/19th_cent...", True, "Featured Links"),
        L("https://www.britannica.com/event/Trea...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Treaty_....", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Treaty_...)", True, "Featured Links (fetched text ends '...)')"),
        L("https://en.wikipedia.org/wiki/Morocca...", True, "Featured Links"),
        L("https://thinkafrica.net/esteban-the-e...", True, "Featured Links"),
        L("https://www.californiaindianeducation...", True, "Featured Links"),
        L("http://war1812trails.com/Pushmataha.pdf", False, "Featured Links"),
        L("https://scholarworks.iu.edu/journals/...", True, "Featured Links"),
        L("https://global.oup.com/us/companion.w...", True, "Featured Links"),
        L("https://biblehub.com/jps/hosea/3.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/ezekiel/37.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/jeremiah/30.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/psalms/89.htm", False, "Featured Links"),
        L("https://www.globalresearch.ca/america...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Draggin...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Chickam...", True, "Featured Links"),
        L("https://www.chapatimystery.com/archiv...", True, "Featured Links"),
        L("http://www.walkinginplace.org/march/0...", True, "Featured Links"),
        L("https://content.ucpress.edu/chapters/...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Rimmon", False, "Featured Links"),
        L("https://courses.lumenlearning.com/sun...", True, "Featured Links"),
        L("https://study.com/learn/lesson/battle...", True, "Featured Links"),
        L("https://www.loc.gov/resource/gdcmassb...", True, "Featured Links"),
        L("https://www.history.com/this-day-in-h...", True, "Featured Links"),
        L("https://www.britannica.com/biography/...", True, "Featured Links"),
        VID("YouTube video link: 'The Second Ring beyond the Ice Walls: Pres...' (URL not exposed in text fetch)"),
        L("https://en.wikipedia.org/wiki/Little_...", True, "Featured Links"),
        L("https://www.google.com/search?sca_esv...", True, "Featured Links"),
        VID("Full Prester Series Playlist link: 'kingdrop 2016 | Prester John or The Noble ...' (URL not exposed in text fetch)"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E"),
    ],
})

records.append({
    "n": 130, "video_id": "3CuSVg-uE2o",
    "title": "Prester John #127 | DRAGGING CANOE goes on the WARPATH and becomes \u201cDRAGON\u201d Khan",
    "duration_seconds": 12007,
    "url": "https://www.youtube.com/watch?v=3CuSVg-uE2o",
    "fetched_via": "https://youtu.be/3CuSVg-uE2o",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: per-video description (M.H.O.E, Featured Links incl. Squarespace PDF, a relative '/ chasing-path-killer' link, Tecumseh War of 1812 video links, treaty links, Dragging Canoe links). None of the template's link-dump text appears.",
    "description_text": """Shop the latest M.H.O.E today: https://www.mhoe.clothing/

Featured Links: https://static1.squarespace.com/stati..., / chasing-path-killer, https://biblehub.com/lexicon/leviticu..., https://www.ancient-hebrew.org/alphab..., https://www.google.com/search?q=%22wi..., https://www.etymonline.com/search?q=d...

\u2022 Roots of the War of 1812 - Tecumseh's War

\u2022 Harrison destroys Tecumseh at Thames 1813

https://en.wikipedia.org/wiki/Little_..., https://www.kingjamesbibleonline.org/..., https://upload.wikimedia.org/wikipedi..., https://avalon.law.yale.edu/19th_cent..., https://www.britannica.com/event/Trea..., https://en.wikipedia.org/wiki/Treaty_...., https://en.wikipedia.org/wiki/Treaty_...), https://en.wikipedia.org/wiki/Morocca..., https://www.globalresearch.ca/america..., https://www.californiaindianeducation..., http://war1812trails.com/Pushmataha.pdf, https://scholarworks.iu.edu/journals/..., https://global.oup.com/us/companion.w..., https://biblehub.com/jps/jeremiah/30.htm, https://biblehub.com/jps/jeremiah/31.htm, https://en.wikipedia.org/wiki/Draggin..., https://www.chapatimystery.com/archiv..., https://content.ucpress.edu/chapters/..., https://en.wikipedia.org/wiki/Rimmon, https://courses.lumenlearning.com/sun..., https://study.com/learn/lesson/battle..., https://www.loc.gov/resource/gdcmassb..., https://www.history.com/this-day-in-h..., https://www.britannica.com/biography/..., Halal HaWah

#whoispresterjohn #thepresterseries #keepthecode

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("https://www.mhoe.clothing/", False, "Shop the latest M.H.O.E today"),
        L("https://static1.squarespace.com/stati...", True, "Featured Links"),
        L("/ chasing-path-killer", False, "Featured Links (relative path as fetched)"),
        L("https://biblehub.com/lexicon/leviticu...", True, "Featured Links"),
        L("https://www.ancient-hebrew.org/alphab...", True, "Featured Links"),
        L("https://www.google.com/search?q=%22wi...", True, "Featured Links"),
        L("https://www.etymonline.com/search?q=d...", True, "Featured Links"),
        VID("YouTube video link: 'Roots of the War of 1812 - Tecumseh's War' (URL not exposed in text fetch)"),
        VID("YouTube video link: 'Harrison destroys Tecumseh at Thames 1813' (URL not exposed in text fetch)"),
        L("https://en.wikipedia.org/wiki/Little_...", True, "Featured Links"),
        L("https://www.kingjamesbibleonline.org/...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links"),
        L("https://avalon.law.yale.edu/19th_cent...", True, "Featured Links"),
        L("https://www.britannica.com/event/Trea...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Treaty_....", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Treaty_...)", True, "Featured Links (fetched text ends '...)')"),
        L("https://en.wikipedia.org/wiki/Morocca...", True, "Featured Links"),
        L("https://www.globalresearch.ca/america...", True, "Featured Links"),
        L("https://www.californiaindianeducation...", True, "Featured Links"),
        L("http://war1812trails.com/Pushmataha.pdf", False, "Featured Links"),
        L("https://scholarworks.iu.edu/journals/...", True, "Featured Links"),
        L("https://global.oup.com/us/companion.w...", True, "Featured Links"),
        L("https://biblehub.com/jps/jeremiah/30.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/jeremiah/31.htm", False, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Draggin...", True, "Featured Links"),
        L("https://www.chapatimystery.com/archiv...", True, "Featured Links"),
        L("https://content.ucpress.edu/chapters/...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Rimmon", False, "Featured Links"),
        L("https://courses.lumenlearning.com/sun...", True, "Featured Links"),
        L("https://study.com/learn/lesson/battle...", True, "Featured Links"),
        L("https://www.loc.gov/resource/gdcmassb...", True, "Featured Links"),
        L("https://www.history.com/this-day-in-h...", True, "Featured Links"),
        L("https://www.britannica.com/biography/...", True, "Featured Links"),
    ],
})
records.append({
    "n": 131, "video_id": "druWHU2XZgQ",
    "title": "Prester John #128 | Who Backdoored Dragon Canoe on February 29th 1792? George Washington Re-elected?",
    "duration_seconds": 11590,
    "url": "https://www.youtube.com/watch?v=druWHU2XZgQ",
    "fetched_via": "https://youtu.be/druWHU2XZgQ",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: per-video description (21 Featured Links on Dragging Canoe/Chronicling America/Washington/Mount Vernon, Beyond the Ice Walls video link). Note the hashtag typo as fetched: #whoispreterjohn. None of the template's link-dump text appears.",
    "description_text": """Featured Links: https://en.wikipedia.org/wiki/Draggin...

https://www.chapatimystery.com/archiv...

https://chroniclingamerica.loc.gov/da...

\u2022 The world of BEYOND THE ICE WALLS FULL LOR...

https://www.britannica.com/event/Trea..., https://en.wikipedia.org/wiki/Treaty_...., https://en.wikipedia.org/wiki/Morocca..., https://www.globalresearch.ca/america..., https://webstersdictionary1828.com/Di..., https://static1.squarespace.com/stati..., https://www.ancient-hebrew.org/alphab..., http://gnosis.org/naghamm/silvanus.html, https://en.wikipedia.org/wiki/Civil_r..., https://allthingsliberty.com/2015/11/..., https://avalon.law.yale.edu/18th_cent..., https://founders.archives.gov/documen..., https://www.mountvernon.org/george-wa..., https://en.wikipedia.org/wiki/Greenwo..., https://en.wikipedia.org/wiki/George_..., http://www.stateoftheunionhistory.com..., https://en.wikipedia.org/wiki/Cheroke..., https://tngenweb.org/campbell/hist-bo..., https://ap.gilderlehrman.org/essay/in..., https://en.wikipedia.org/wiki/Indian_Act, Halal HaWah

#whoispreterjohn #thepresterinvestigation #dropnation

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("https://en.wikipedia.org/wiki/Draggin...", True, "Featured Links"),
        L("https://www.chapatimystery.com/archiv...", True, "Featured Links"),
        L("https://chroniclingamerica.loc.gov/da...", True, "Featured Links"),
        VID("YouTube video link: 'The world of BEYOND THE ICE WALLS FULL LOR...' (URL not exposed in text fetch)"),
        L("https://www.britannica.com/event/Trea...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Treaty_....", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Morocca...", True, "Featured Links"),
        L("https://www.globalresearch.ca/america...", True, "Featured Links"),
        L("https://webstersdictionary1828.com/Di...", True, "Featured Links"),
        L("https://static1.squarespace.com/stati...", True, "Featured Links"),
        L("https://www.ancient-hebrew.org/alphab...", True, "Featured Links"),
        L("http://gnosis.org/naghamm/silvanus.html", False, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Civil_r...", True, "Featured Links"),
        L("https://allthingsliberty.com/2015/11/...", True, "Featured Links"),
        L("https://avalon.law.yale.edu/18th_cent...", True, "Featured Links"),
        L("https://founders.archives.gov/documen...", True, "Featured Links"),
        L("https://www.mountvernon.org/george-wa...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Greenwo...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/George_...", True, "Featured Links"),
        L("http://www.stateoftheunionhistory.com...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Cheroke...", True, "Featured Links"),
        L("https://tngenweb.org/campbell/hist-bo...", True, "Featured Links"),
        L("https://ap.gilderlehrman.org/essay/in...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Indian_Act", False, "Featured Links"),
    ],
})

records.append({
    "n": 132, "video_id": "lqqbpI2Bkxs",
    "title": "Prester John's \"Space and Time Machine\", Dragon's EVIL EYE, and \"Beyonders\" (Guardians) of the Earth",
    "duration_seconds": 5261,
    "url": "https://www.youtube.com/watch?v=lqqbpI2Bkxs",
    "fetched_via": "https://youtu.be/lqqbpI2Bkxs",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: short per-video description (Marvel Fandom Prester John links, '10 Things about Prester John' video link, Google/New Advent/etymonline/biblehub/blackdrago links). Note 'Featured LInks' typo as fetched. None of the template's link-dump text appears.",
    "description_text": """Enjoy our complete Prester John series: \u2022 Priest King Prester John

Featured LInks: https://marvel.fandom.com/wiki/Concor...

https://marvel.fandom.com/wiki/Preste...)

\u2022 10 Things about Prester John (Explained in...

https://www.google.com/search?q=marve..., https://www.newadvent.org/cathen/1240..., https://www.etymonline.com/search?q=a..., https://biblehub.com/jps/hosea/3.htm, http://www.blackdrago.com/topics/alch..., https://www.google.com/search?q=portu..., https://upload.wikimedia.org/wikipedi..., Halal HaWah

#whoispresterjohn #thepresterseries #dropnation

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        VID("Prester John series playlist link: 'Priest King Prester John' (URL not exposed in text fetch)"),
        L("https://marvel.fandom.com/wiki/Concor...", True, "Featured LInks"),
        L("https://marvel.fandom.com/wiki/Preste...)", True, "Featured LInks (fetched text ends '...)')"),
        VID("YouTube video link: '10 Things about Prester John (Explained in...' (URL not exposed in text fetch)"),
        L("https://www.google.com/search?q=marve...", True, "Featured LInks"),
        L("https://www.newadvent.org/cathen/1240...", True, "Featured LInks"),
        L("https://www.etymonline.com/search?q=a...", True, "Featured LInks"),
        L("https://biblehub.com/jps/hosea/3.htm", False, "Featured LInks"),
        L("http://www.blackdrago.com/topics/alch...", True, "Featured LInks"),
        L("https://www.google.com/search?q=portu...", True, "Featured LInks"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured LInks"),
    ],
})

records.append({
    "n": 133, "video_id": "TjQoHdcodks",
    "title": "Prester John #129 | The Black Full Blooded Gypsies (Egyptians) in the Land of DAVID, Eating DRAGONS",
    "duration_seconds": 12287,
    "url": "https://www.youtube.com/watch?v=TjQoHdcodks",
    "fetched_via": "https://youtu.be/TjQoHdcodks",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: per-video description (Patreon/IG relative links, 21 Featured Links on Hana/geni/SWEAT/terra/rimmon, M.H.O.E, CashApp handle only, JoiWorld GoFundMe). None of the template's link-dump text appears.",
    "description_text": """Join our Patreon for the Extra Drop, Uncensored, and "Blocked Content"!!! ThaWaDa Khans

/ 432thedropradio

Featured Links: 432TheDrop on IG:   / c2e32allswm

https://drive.google.com/file/d/0B4Ri..., https://www.geni.com/people/Hana-Jewi..., https://www.geni.com/people/Lady-Hana..., https://trumpet-call.org/2017/08/15/i..., https://www.dropbox.com/sh/ke3rcr050j..., https://en.m.wikipedia.org/wiki/SWEAT...), https://link.springer.com/chapter/10...., https://www.davidrumsey.com/luna/serv..., https://www.google.com/search?q=terra..., https://www.google.com/search?q=riman..., https://www.etymonline.com/search?q=r..., https://upload.wikimedia.org/wikipedi..., https://doctrineofdiscovery.org/dum-d..., https://the-red-thread.net/genealogy/..., https://www.jewishencyclopedia.com/ar...., https://webstersdictionary1828.com/Di..., https://pontificates54.rssing.com/cha..., https://en.wikipedia.org/wiki/Little_..., https://drive.google.com/drive/u/0/se..., https://www.jstor.org/stable/201238?s..., http://www.walkinginplace.org/march/0...

Shop M.H.O.E today!! https://www.mhoe.clothing/

ThaWaDa for your CashApp: $432TheDropRadio

Please support JoiWorld!! https://www.gofundme.com/f/help-us-bu...

Halal HaWah

#whoispresterjohn #dropnation #khandrop

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("/ 432thedropradio", False, "Join our Patreon (relative path as fetched; target domain not shown)"),
        L("/ c2e32allswm", False, "432TheDrop on IG (relative path as fetched; target domain not shown)"),
        L("https://drive.google.com/file/d/0B4Ri...", True, "Featured Links"),
        L("https://www.geni.com/people/Hana-Jewi...", True, "Featured Links"),
        L("https://www.geni.com/people/Lady-Hana...", True, "Featured Links"),
        L("https://trumpet-call.org/2017/08/15/i...", True, "Featured Links"),
        L("https://www.dropbox.com/sh/ke3rcr050j...", True, "Featured Links"),
        L("https://en.m.wikipedia.org/wiki/SWEAT...)", True, "Featured Links (fetched text ends '...)')"),
        L("https://link.springer.com/chapter/10....", True, "Featured Links"),
        L("https://www.davidrumsey.com/luna/serv...", True, "Featured Links"),
        L("https://www.google.com/search?q=terra...", True, "Featured Links"),
        L("https://www.google.com/search?q=riman...", True, "Featured Links"),
        L("https://www.etymonline.com/search?q=r...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links"),
        L("https://doctrineofdiscovery.org/dum-d...", True, "Featured Links"),
        L("https://the-red-thread.net/genealogy/...", True, "Featured Links"),
        L("https://www.jewishencyclopedia.com/ar....", True, "Featured Links"),
        L("https://webstersdictionary1828.com/Di...", True, "Featured Links"),
        L("https://pontificates54.rssing.com/cha...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Little_...", True, "Featured Links"),
        L("https://drive.google.com/drive/u/0/se...", True, "Featured Links"),
        L("https://www.jstor.org/stable/201238?s...", True, "Featured Links"),
        L("http://www.walkinginplace.org/march/0...", True, "Featured Links"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E today!!"),
        L("$432TheDropRadio", False, "ThaWaDa for your CashApp (handle only as fetched; no URL shown)"),
        L("https://www.gofundme.com/f/help-us-bu...", True, "Please support JoiWorld!! (GoFundMe)"),
    ],
})

records.append({
    "n": 134, "video_id": "oyZxuMpcDU4",
    "title": "Prester John #130 | We Dragons Fly in the Air; Men Imagine Stars Falling From Heaven like Lightning",
    "duration_seconds": 12804,
    "url": "https://www.youtube.com/watch?v=oyZxuMpcDU4",
    "fetched_via": "https://youtu.be/oyZxuMpcDU4",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: per-video description (Patreon relative link, Prester playlist link, 18 Featured Links on Testament/ebible/geni/biblehub/ancient-hebrew, M.H.O.E, CashApp handle only, JoiWorld GoFundMe). None of the template's link-dump text appears.",
    "description_text": """Join our Patreon for the Extra Drop, Uncensored, and "Blocked Content"!!! ThaWaDa Khans

/ 432thedropradio

Get the Full Prester John Investigation \U0001F3AF

\u2022 Priest King Prester John

Featured Links: https://web.mit.edu/mjperson/Desktop/..., https://en.wikipedia.org/wiki/Testame..., https://ebible.org/pdf/eng-kjv/eng-kj..., https://www.geni.com/people/Rajadhira..., https://www.geni.com/people/David-I-D..., https://upload.wikimedia.org/wikipedi..., https://biblehub.com/jps/hosea/3.htm, https://biblehub.com/jps/jeremiah/30.htm, https://biblehub.com/jps/ezekiel/34.htm, https://biblehub.com/jps/ezekiel/37.htm, https://biblehub.com/jps/psalms/89.htm, https://biblehub.com/jps/exodus/20.htm, https://biblehub.com/jps/job/2.htm, https://biblehub.com/jps/proverbs/4.htm, https://biblehub.com/jps/proverbs/8.htm, https://www.ancient-hebrew.org/alphab..., https://webstersdictionary1828.com/Di..., https://www.etymonline.com/search?q=d...

Shop M.H.O.E today!! https://www.mhoe.clothing/

ThaWaDa for your CashApp: $432TheDropRadio

Please support JoiWorld!! https://www.gofundme.com/f/help-us-bu...

Halal HaWah

#whoispresterjohn #dropnation #khandrop

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("/ 432thedropradio", False, "Join our Patreon (relative path as fetched; target domain not shown)"),
        VID("Prester John investigation playlist link: 'Priest King Prester John' (URL not exposed in text fetch)"),
        L("https://web.mit.edu/mjperson/Desktop/...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Testame...", True, "Featured Links"),
        L("https://ebible.org/pdf/eng-kjv/eng-kj...", True, "Featured Links"),
        L("https://www.geni.com/people/Rajadhira...", True, "Featured Links"),
        L("https://www.geni.com/people/David-I-D...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links"),
        L("https://biblehub.com/jps/hosea/3.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/jeremiah/30.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/ezekiel/34.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/ezekiel/37.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/psalms/89.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/exodus/20.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/job/2.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/proverbs/4.htm", False, "Featured Links"),
        L("https://biblehub.com/jps/proverbs/8.htm", False, "Featured Links"),
        L("https://www.ancient-hebrew.org/alphab...", True, "Featured Links"),
        L("https://webstersdictionary1828.com/Di...", True, "Featured Links"),
        L("https://www.etymonline.com/search?q=d...", True, "Featured Links"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E today!!"),
        L("$432TheDropRadio", False, "ThaWaDa for your CashApp (handle only as fetched; no URL shown)"),
        L("https://www.gofundme.com/f/help-us-bu...", True, "Please support JoiWorld!! (GoFundMe)"),
    ],
})

records.append({
    "n": 135, "video_id": "4EGdUiJ3y8Q",
    "title": "Prester John #131 | Battle of the BURNING SANDS, Hebrew-MONGOL-Native American War Against WANG KHAN",
    "duration_seconds": 12651,
    "url": "https://www.youtube.com/watch?v=4EGdUiJ3y8Q",
    "fetched_via": "https://youtu.be/4EGdUiJ3y8Q",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: per-video description (Patreon, FULL Prester playlist, 30 Featured Links on Chileab/Toghrul/Battle/Tangut/Tecumseh's Comet/Rodinia/Great_C, M.H.O.E, CashApp handle only, JoiWorld GoFundMe). None of the template's link-dump text appears.",
    "description_text": """Get the Drop on Patreon!!!   / membership

FULL Prester John Series Playlist: \u2022 kingdrop 2016 | Prester John or The Noble ...

Featured Links: https://www.jstor.org/stable/2847020, https://everything-everywhere.com/the..., https://cgacoursemodule.hosting.nyu.e..., https://en.wikipedia.org/wiki/Chileab, https://en.wikipedia.org/wiki/Toghrul, https://en.wikipedia.org/wiki/Battle_..., https://www.jstor.org/stable/201238?s..., https://2.bp.blogspot.com/-T0PAwm-Nzn..., https://en.wikipedia.org/wiki/Tangut_..., https://biblehub.com/jps/psalms/83.htm

\u2022 Tecumseh's Comet Has Returned \U0001F409\u2604\ufe0f

https://pontificates54.rssing.com/cha..., https://www.davidrumsey.com/luna/serv..., https://jesseben.wordpress.com/2011/0..., https://the-red-thread.net/genealogy/..., https://www.instagram.com/p/Chi6Wmho9..., https://www.instagram.com/p/Chi6Wmho9..., https://www.geni.com/people/David-I-D..., https://en.m.wikipedia.org/wiki/Rodinia, https://link.springer.com/chapter/10...., https://www.google.com/search?q=terra..., https://www.jewishencyclopedia.com/ar...., https://link.springer.com/chapter/10...., https://trumpet-call.org/2017/08/15/i..., https://www.dropbox.com/sh/ke3rcr050j..., https://en.wikipedia.org/wiki/Great_C..., https://www.theroot.com/did-a-black-m..., https://doctrineofdiscovery.org/dum-d..., https://webstersdictionary1828.com/Di..., https://upload.wikimedia.org/wikipedi...

Shop M.H.O.E today!! https://www.mhoe.clothing/

ThaWaDa for your CashApp: $432TheDropRadio

Please support JoiWorld!! https://www.gofundme.com/f/help-us-bu...

Halal HaWah

#whoispresterjohn #thepresterseries #thepresterinvestigation

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("/ membership", False, "Get the Drop on Patreon!!! (relative path as fetched; target domain not shown)"),
        VID("FULL Prester John Series Playlist link: 'kingdrop 2016 | Prester John or The Noble ...' (URL not exposed in text fetch)"),
        L("https://www.jstor.org/stable/2847020", False, "Featured Links"),
        L("https://everything-everywhere.com/the...", True, "Featured Links"),
        L("https://cgacoursemodule.hosting.nyu.e...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Chileab", False, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Toghrul", False, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Battle_...", True, "Featured Links"),
        L("https://www.jstor.org/stable/201238?s...", True, "Featured Links"),
        L("https://2.bp.blogspot.com/-T0PAwm-Nzn...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Tangut_...", True, "Featured Links"),
        L("https://biblehub.com/jps/psalms/83.htm", False, "Featured Links"),
        VID("YouTube video link: \"Tecumseh's Comet Has Returned\" (URL not exposed in text fetch)"),
        L("https://pontificates54.rssing.com/cha...", True, "Featured Links"),
        L("https://www.davidrumsey.com/luna/serv...", True, "Featured Links"),
        L("https://jesseben.wordpress.com/2011/0...", True, "Featured Links"),
        L("https://the-red-thread.net/genealogy/...", True, "Featured Links"),
        L("https://www.instagram.com/p/Chi6Wmho9...", True, "Featured Links"),
        L("https://www.instagram.com/p/Chi6Wmho9...", True, "Featured Links (2nd occurrence)"),
        L("https://www.geni.com/people/David-I-D...", True, "Featured Links"),
        L("https://en.m.wikipedia.org/wiki/Rodinia", False, "Featured Links"),
        L("https://link.springer.com/chapter/10....", True, "Featured Links"),
        L("https://www.google.com/search?q=terra...", True, "Featured Links"),
        L("https://www.jewishencyclopedia.com/ar....", True, "Featured Links"),
        L("https://link.springer.com/chapter/10....", True, "Featured Links (2nd occurrence)"),
        L("https://trumpet-call.org/2017/08/15/i...", True, "Featured Links"),
        L("https://www.dropbox.com/sh/ke3rcr050j...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Great_C...", True, "Featured Links"),
        L("https://www.theroot.com/did-a-black-m...", True, "Featured Links"),
        L("https://doctrineofdiscovery.org/dum-d...", True, "Featured Links"),
        L("https://webstersdictionary1828.com/Di...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E today!!"),
        L("$432TheDropRadio", False, "ThaWaDa for your CashApp (handle only as fetched; no URL shown)"),
        L("https://www.gofundme.com/f/help-us-bu...", True, "Please support JoiWorld!! (GoFundMe)"),
    ],
})

records.append({
    "n": 136, "video_id": "VUu0lR3QIJE",
    "title": "Prester John #132 | The Castle of \"Swarthy\" TANGUT, and the HEBREW Extraction in America",
    "duration_seconds": 11546,
    "url": "https://www.youtube.com/watch?v=VUu0lR3QIJE",
    "fetched_via": "https://youtu.be/VUu0lR3QIJE",
    "fetched_date": "2026-11-26",
    "source": "browser.open text fetch",
    "template_match": False,
    "template_ref": None,
    "diff_note": "Entirely different from template: per-video description (Patreon, FULL Prester playlist, 37 Featured Links — same Tangut/Chileab/Toghrul set as #131 plus 7 extra links on owlcation/amnh/erinrac/pedigreedogsexposed/paradoxplaza/wikidoc and a relative '/ the-mad-stroke-of-fortune-that-was-charles...' link, M.H.O.E, CashApp handle only, JoiWorld GoFundMe). None of the template's link-dump text appears.",
    "description_text": """Get the Drop on Patreon!!!   / membership

FULL Prester John Series Playlist: \u2022 kingdrop 2016 | Prester John or The Noble ...

Featured Links: https://owlcation.com/humanities/The-..., https://www.amnh.org/content/download..., https://erinrac.com/bites-occlusion-i..., https://pedigreedogsexposed.blogspot...., https://forum.paradoxplaza.com/forum/..., / the-mad-stroke-of-fortune-that-was-charles..., https://www.wikidoc.org/index.php/Inb..., https://www.jstor.org/stable/2847020, https://everything-everywhere.com/the..., https://cgacoursemodule.hosting.nyu.e..., https://en.wikipedia.org/wiki/Chileab, https://en.wikipedia.org/wiki/Toghrul, https://en.wikipedia.org/wiki/Battle_..., https://www.jstor.org/stable/201238?s..., https://2.bp.blogspot.com/-T0PAwm-Nzn..., https://en.wikipedia.org/wiki/Tangut_..., https://biblehub.com/jps/psalms/83.htm

\u2022 Tecumseh's Comet Has Returned \U0001F409\u2604\ufe0f

https://pontificates54.rssing.com/cha..., https://www.davidrumsey.com/luna/serv..., https://jesseben.wordpress.com/2011/0..., https://the-red-thread.net/genealogy/..., https://www.instagram.com/p/Chi6Wmho9..., https://www.instagram.com/p/Chi6Wmho9..., https://www.geni.com/people/David-I-D..., https://en.m.wikipedia.org/wiki/Rodinia, https://link.springer.com/chapter/10...., https://www.google.com/search?q=terra..., https://www.jewishencyclopedia.com/ar...., https://link.springer.com/chapter/10...., https://trumpet-call.org/2017/08/15/i..., https://www.dropbox.com/sh/ke3rcr050j..., https://en.wikipedia.org/wiki/Great_C..., https://www.theroot.com/did-a-black-m..., https://doctrineofdiscovery.org/dum-d..., https://webstersdictionary1828.com/Di..., https://upload.wikimedia.org/wikipedi...

Shop M.H.O.E today!! https://www.mhoe.clothing/

ThaWaDa for your CashApp: $432TheDropRadio

Please support JoiWorld!! https://www.gofundme.com/f/help-us-bu...

Halal HaWah

#whoispresterjohn #thepresterseries #thepresterinvestigation

keywords: video, sharing, camera phone, video phone, free, upload""",
    "links": [
        L("/ membership", False, "Get the Drop on Patreon!!! (relative path as fetched; target domain not shown)"),
        VID("FULL Prester John Series Playlist link: 'kingdrop 2016 | Prester John or The Noble ...' (URL not exposed in text fetch)"),
        L("https://owlcation.com/humanities/The-...", True, "Featured Links"),
        L("https://www.amnh.org/content/download...", True, "Featured Links"),
        L("https://erinrac.com/bites-occlusion-i...", True, "Featured Links"),
        L("https://pedigreedogsexposed.blogspot....", True, "Featured Links"),
        L("https://forum.paradoxplaza.com/forum/...", True, "Featured Links"),
        L("/ the-mad-stroke-of-fortune-that-was-charles...", False, "Featured Links (relative path as fetched; truncated)"),
        L("https://www.wikidoc.org/index.php/Inb...", True, "Featured Links"),
        L("https://www.jstor.org/stable/2847020", False, "Featured Links"),
        L("https://everything-everywhere.com/the...", True, "Featured Links"),
        L("https://cgacoursemodule.hosting.nyu.e...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Chileab", False, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Toghrul", False, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Battle_...", True, "Featured Links"),
        L("https://www.jstor.org/stable/201238?s...", True, "Featured Links"),
        L("https://2.bp.blogspot.com/-T0PAwm-Nzn...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Tangut_...", True, "Featured Links"),
        L("https://biblehub.com/jps/psalms/83.htm", False, "Featured Links"),
        VID("YouTube video link: \"Tecumseh's Comet Has Returned\" (URL not exposed in text fetch)"),
        L("https://pontificates54.rssing.com/cha...", True, "Featured Links"),
        L("https://www.davidrumsey.com/luna/serv...", True, "Featured Links"),
        L("https://jesseben.wordpress.com/2011/0...", True, "Featured Links"),
        L("https://the-red-thread.net/genealogy/...", True, "Featured Links"),
        L("https://www.instagram.com/p/Chi6Wmho9...", True, "Featured Links"),
        L("https://www.instagram.com/p/Chi6Wmho9...", True, "Featured Links (2nd occurrence)"),
        L("https://www.geni.com/people/David-I-D...", True, "Featured Links"),
        L("https://en.m.wikipedia.org/wiki/Rodinia", False, "Featured Links"),
        L("https://link.springer.com/chapter/10....", True, "Featured Links"),
        L("https://www.google.com/search?q=terra...", True, "Featured Links"),
        L("https://www.jewishencyclopedia.com/ar....", True, "Featured Links"),
        L("https://link.springer.com/chapter/10....", True, "Featured Links (2nd occurrence)"),
        L("https://trumpet-call.org/2017/08/15/i...", True, "Featured Links"),
        L("https://www.dropbox.com/sh/ke3rcr050j...", True, "Featured Links"),
        L("https://en.wikipedia.org/wiki/Great_C...", True, "Featured Links"),
        L("https://www.theroot.com/did-a-black-m...", True, "Featured Links"),
        L("https://doctrineofdiscovery.org/dum-d...", True, "Featured Links"),
        L("https://webstersdictionary1828.com/Di...", True, "Featured Links"),
        L("https://upload.wikimedia.org/wikipedi...", True, "Featured Links"),
        L("https://www.mhoe.clothing/", False, "Shop M.H.O.E today!!"),
        L("$432TheDropRadio", False, "ThaWaDa for your CashApp (handle only as fetched; no URL shown)"),
        L("https://www.gofundme.com/f/help-us-bu...", True, "Please support JoiWorld!! (GoFundMe)"),
    ],
})

# ---- output ----
import os
from urllib.parse import urlparse

OUT = os.path.expanduser("~/workspace/prester-john/analysis")
assert len(records) == 17, len(records)
assert [r["n"] for r in records] == list(range(120, 137))

with open(os.path.join(OUT, "descriptions_batch_08.jsonl"), "w", encoding="utf-8") as f:
    for r in records:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

total_links = sum(len(r["links"]) for r in records)
truncated = sum(1 for r in records for l in r["links"] if l["truncated"])
domains = {}
for r in records:
    for l in r["links"]:
        u = l["url"]
        if not u:
            continue
        if "://" in u:
            host = urlparse(u).netloc or u.split("/")[0]
        else:
            host = "(relative/no-host)"
        domains[host] = domains.get(host, 0) + 1

lines = []
lines.append("# Links — Prester John batch 08 (videos n=120–136)")
lines.append("")
lines.append("Fetched 2026-11-26 via browser.open text fetch (youtu.be short URL; watch URL recorded in the JSONL).")
lines.append("Template: analysis/template_description_video001.md — 0 of 17 videos match the template.")
lines.append("URLs ending in \"...\" are TRUNCATED as fetched — never present them as complete working links.")
lines.append("Entries with url null are YouTube video/playlist links whose URL is not exposed in the text fetch (title shown as fetched).")
lines.append("")
lines.append(f"Total link occurrences in this batch: {total_links} ({truncated} truncated, {total_links - truncated} complete/non-truncated).")
lines.append("")
lines.append("## Unique domains")
lines.append("")
for host in sorted(domains):
    lines.append(f"- {host} ({domains[host]})")
lines.append("")

for r in records:
    lines.append(f"## n={r['n']} — {r['title']}")
    lines.append("")
    lines.append(f"Video: {r['url']} (id {r['video_id']}, {r['duration_seconds']}s)")
    lines.append(f"Template match: {r['template_match']} — {r['diff_note']}")
    lines.append("")
    for l in r["links"]:
        flag = "TRUNCATED" if l["truncated"] else "complete"
        url = l["url"] if l["url"] is not None else "(YouTube link — URL not exposed in text fetch)"
        lines.append(f"- [{flag}] {url} — {l['context']}")
    lines.append("")

with open(os.path.join(OUT, "links_batch_08.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"records={len(records)} total_links={total_links} truncated={truncated} unique_domains={len(domains)}")
for r in records:
    print(r["n"], r["video_id"], "links=", len(r["links"]), "template_match=", r["template_match"])
print("domains:", sorted(domains))
