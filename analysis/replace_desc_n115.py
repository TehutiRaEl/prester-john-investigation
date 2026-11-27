#!/usr/bin/env python3
"""Replace the failed n=115 description row (wfFY-7dd2R8) with the
2026-11-27 ~06:59 PST browser.open youtu.be fetch (zero 429s).
Guard: row must have fetch_failed is True (the n=112-115/144-146 schema).
Modeled on n=114's row (same THIRD description family)."""
import json, shutil, datetime

BASE = '/home/hatch/workspace/prester-john/analysis'
NBSP = '\xa0'

DESC = (
"description: For JoiWorld: https://www.gofundme.com/f/help-us-bu...\n\n"
"Featured Links: Drop Library: https://432thedrop.com/NewDrop/drop-l...      (password:1234)\n\n"
"https://www.stmaron.org/miriam-mary-a..., https://www.quora.com/Why-does-the-Qu..., https://books.google.com/books?id=q2B...,\n"
"https://en.wikipedia.org/wiki/Chola_d..., https://biblehub.com/hebrew/5391.htm, https://biblehub.com/lexicon/numbers/...,\n"
"https://scholarsarchive.byu.edu/cgi/v..., https://jbqnew.jewishbible.org/jbq-pa..., https://en.wikipedia.org/wiki/Serpent...,\n"
"http://www.blackdrago.com/topics/alch..., https://biblehub.com/context/numbers/..., https://www.globaldata.com/data-insig....,\n"
"https://www.livescience.com/king-solo..., https://www.google.com/search?q=coppe...,\n"
"https://www.google.com/search?q=coppe...[[48.2707806,-87.458372],[45.2568549,-90.0834343]];tbs:lrf:!1m4!1u3!2m2!3m1!1e1!1m4!1u2!2m2!2m1!1e1!2m1!1e2!2m1!1e3!3sIAE,lf:1,lf_ui:1,\n"
" https://www.google.com/search?q=utah+..., https://webstersdictionary1828.com/Di..., https://www.etymonline.com/search?q=s...,\n"
"http://432thedrop.com/uploads/3/5/3/3..., https://books.google.com/books?id=Isp..., https://432thedrop.com/NewDrop/2017/1...,\n"
"https://stolenhistory.net/threads/con..., https://www.jewishencyclopedia.com/ar..., https://rumbletalk-images-upload.s3.a..., Halal HaWah\n\n"
"ThaWaDa my Khans for surfing this Wave 9 above the Barrier!!!\n\n"
"Join the Prester investigation: " + NBSP*3 + "•" + NBSP + "Priest" + NBSP + "King" + NBSP + "Prester" + NBSP + "John\n\n"
"Sign up for your \"Drop Session\" one on one Rekhan powwow in the Drop Chatroom! Just email us at 432thedrop@gmail.com or CashApp $432TheDropRadio ($10 10\n"
"minutes, $25 30 minutes, $50 a full hour of popoffness) \U0001f30b\n\n"
"Drop Chattabox (Chatroom) https://432thedrop.com/NewDrop/drop-c...\n\n"
"(Password is 1234)\n\n"
"M.H.O.E is Up!!!!! https://mhoe.clothing/\n\n"
"Official Tribe UP Muzik Playlist on Mahxiggah's Channel: " + NBSP*3 + "•" + NBSP + "Missing" + NBSP + "Vibration" + NBSP + "X" + NBSP + "Gaining" + NBSP + "Vibration" + NBSP + "(432...\n\n"
"http://432thedrop.com/\n\n"
"#dropclips #thepresterinvestigation #whoispresterjohn\n\n"
"keywords: video, sharing, camera phone, video phone, free, upload\n\n"
"title: Prester John #113 | Mariam of the Qur’an, Dragon Bodies, Saraph, Angels & Kings of the Highest Order"
)

def lk(url, truncated, ctx):
    return {'url': url, 'truncated': truncated, 'context': ctx}

def group(urls, n):
    return [lk(u, True, f'Featured Links: Drop Library (link {i+1} of {n})') for i, u in enumerate(urls)]

LINKS = [
    lk('https://www.gofundme.com/f/help-us-bu...', True, 'description: For JoiWorld'),
    lk('https://432thedrop.com/NewDrop/drop-l...', True, 'Featured Links: Drop Library'),
]
LINKS += group(['https://www.stmaron.org/miriam-mary-a...',
                'https://www.quora.com/Why-does-the-Qu...',
                'https://books.google.com/books?id=q2B...'], 3)
LINKS += [lk('https://en.wikipedia.org/wiki/Chola_d...', True, 'Featured Links: Drop Library (link 1 of 3)'),
          lk('https://biblehub.com/hebrew/5391.htm', False, 'Featured Links: Drop Library (link 2 of 3)'),
          lk('https://biblehub.com/lexicon/numbers/...', True, 'Featured Links: Drop Library (link 3 of 3)')]
LINKS += group(['https://scholarsarchive.byu.edu/cgi/v...',
                'https://jbqnew.jewishbible.org/jbq-pa...',
                'https://en.wikipedia.org/wiki/Serpent...'], 3)
LINKS += group(['http://www.blackdrago.com/topics/alch...',
                'https://biblehub.com/context/numbers/...',
                'https://www.globaldata.com/data-insig....'], 3)
LINKS += group(['https://www.livescience.com/king-solo...',
                'https://www.google.com/search?q=coppe...'], 2)
LINKS += [lk('https://www.google.com/search?q=coppe...[[48.2707806', True, 'Featured Links: Drop Library')]
LINKS += group(['https://www.google.com/search?q=utah+...',
                'https://webstersdictionary1828.com/Di...',
                'https://www.etymonline.com/search?q=s...'], 3)
LINKS += group(['http://432thedrop.com/uploads/3/5/3/3...',
                'https://books.google.com/books?id=Isp...',
                'https://432thedrop.com/NewDrop/2017/1...'], 3)
LINKS += group(['https://stolenhistory.net/threads/con...',
                'https://www.jewishencyclopedia.com/ar...',
                'https://rumbletalk-images-upload.s3.a...'], 3)
LINKS += [
    lk('https://432thedrop.com/NewDrop/drop-c...', True, 'Drop Chattabox (Chatroom)'),
    lk('https://mhoe.clothing/', False, 'M.H.O.E is Up!!!!!'),
    lk('http://432thedrop.com/', False,
       "Official Tribe UP Muzik Playlist on Mahxiggah's Channel: " + NBSP*3 + "•" + NBSP + "Missing" + NBSP + "Vibration" + NBSP + "X" + NBSP + "Gaining" + NBSP + "Vibration" + NBSP + "(432..."),
]

def main():
    path = f'{BASE}/descriptions.jsonl'
    rows = [json.loads(l) for l in open(path)]
    idx = [i for i, r in enumerate(rows) if r.get('n') == 115]
    assert len(idx) == 1, f'n=115 rows found: {len(idx)}'
    old = rows[idx[0]]
    assert old.get('fetch_failed') is True, 'GUARD FAILED: n=115 row is not fetch_failed=True'
    assert old.get('video_id') == 'wfFY-7dd2R8'
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M')
    shutil.copy(path, f'{path}.bak-{ts}')
    new = {
        'n': 115,
        'video_id': 'wfFY-7dd2R8',
        'title': old['title'],
        'duration_seconds': old['duration_seconds'],
        'url': 'https://www.youtube.com/watch?v=wfFY-7dd2R8',
        'fetched_date': '2026-11-27',
        'source': 'browser.open text fetch',
        'fetch_url': 'https://youtu.be/wfFY-7dd2R8',
        'template_match': False,
        'diff_note': ("THIRD description family (same as n=114): opens 'For JoiWorld: gofundme...' (no 'Please'/'Support'); "
                      "'Featured Links: Drop Library: ... (password:1234)'; link block opens with stmaron.org / quora / books.google q2B + "
                      "Chola / biblehub hebrew/5391 / biblehub lexicon rows that n=114 lacks; 'Halal HaWah' inline at end of link block; "
                      "includes a 'Drop Session' one-on-one ad ($10/10min, $25/30min, $50/hour) + 'Drop Chattabox (Chatroom)' with password 1234; "
                      "M.H.O.E merch line; hashtags #dropclips #thepresterinvestigation #whoispresterjohn; "
                      "closes 'ThaWaDa my Khans for surfing this Wave 9 above the Barrier!!!'."),
        'description_text': DESC,
        'template_ref': None,
        'links': LINKS,
    }
    rows[idx[0]] = new
    with open(path, 'w') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    complete = sum(1 for l in LINKS if not l['truncated'])
    print(f'n=115 replaced: {len(LINKS)} links ({complete} complete, {len(LINKS)-complete} truncated); backup {path}.bak-{ts}')

if __name__ == '__main__':
    main()
