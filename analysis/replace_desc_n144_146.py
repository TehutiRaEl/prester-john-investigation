#!/usr/bin/env python3
"""Replace the failed n=144, 145, 146 description rows with the
2026-11-27 ~00:14-00:16 PST browser.open youtu.be fetches (zero 429s).
Guards: each row must have fetch_failed is True (the n=112-115/144-146
schema) and the expected video_id. Description text is read verbatim
from analysis/raw_n144.txt / raw_n145.txt / raw_n146.txt.
Modeled on replace_desc_n115.py."""
import json, shutil, datetime

BASE = '/home/hatch/workspace/prester-john/analysis'

def lk(url, truncated, ctx):
    return {'url': url, 'truncated': truncated, 'context': ctx}

def desc(n):
    with open(f'{BASE}/raw_n{n}.txt') as f:
        return f.read().rstrip('\n')

LINKS_144 = [
    lk('http://www.walkinginplace.org/march/0...', True, 'Featured Links'),
    lk('https://grimfinger.net/HWKingdomMaps/...', True, 'Featured Links'),
    lk('https://michaelruark.wordpress.com/20...', True, 'Featured Links'),
    lk('https://en.wikipedia.org/wiki/Rimmon#....', True, 'Featured Links'),
    lk('https://en.wikipedia.org/wiki/Rome_(d...)', True, 'Featured Links'),
    lk('https://www.amazon.com/Calalus-Jewish...', True, 'Featured Links'),
    lk('https://calalus.com/fifty-facts-tucso...', True, 'Featured Links'),
    lk('https://www.pinterest.com/pin/5110178...', True, 'Featured Links'),
    lk('https://www.google.com/search?q=rimon...', True, 'Featured Links'),
    lk('https://www.geni.com/people/Rajadhira...', True, 'Featured Links'),
    lk('https://en.wikipedia.org/wiki/Chickam...', True, 'Featured Links'),
    lk('https://www.020mag.com/en/news/207/us...', True, 'Featured Links'),
    lk('https://www.davidrumsey.com/luna/serv...', True, 'Featured Links'),
    lk('https://i.pinimg.com/564x/70/5c/65/70...', True, 'Featured Links'),
    lk('https://books.google.com/books?id=VqA...', True, 'Featured Links'),
    lk('https://ohr.edu/explore_judaism/ask_t....', True, 'Featured Links'),
    lk('https://books.google.com/books?id=VHc...', True, 'Featured Links'),
    lk('http://www.viewzone.com/baboquivari.html', False, 'Featured Links'),
    lk('https://www.shavei.org/blog/2011/05/2...', True, 'Featured Links'),
    lk('https://biblehub.com/jps/jeremiah/30.htm', False, 'Featured Links'),
    lk('https://upload.wikimedia.org/wikipedi...', True, 'Featured Links'),
    lk('https://webstersdictionary1828.com/Di...', True, 'Featured Links'),
    lk('https://www.amazon.com/Books-Gene-Mat...', True, 'Featured Links'),
    lk('https://www.geni.com/people/Giorgi-II...', True, 'Featured Links'),
    lk('https://2.bp.blogspot.com/-T0PAwm-Nzn...', True, 'Featured Links'),
    lk('https://en.wikipedia.org/wiki/Kafir', False, 'Featured Links'),
    lk('https://2.bp.blogspot.com/-T0PAwm-Nzn...', True, 'Featured Links'),
    lk('https://www.etymonline.com/search?q=s...', True, 'Featured Links'),
    lk('https://www.jewishencyclopedia.com/ar....', True, 'Featured Links'),
    lk('https://webstersdictionary1828.com/Di...', True, 'Featured Links'),
    lk('https://www.etymonline.com/word/germa...', True, 'Featured Links'),
    lk('https://i.pinimg.com/originals/52/14/...', True, 'Featured Links'),
    lk('https://www.cabq.gov/artsculture/kimo...', True, 'Featured Links'),
    lk('https://moguldom.com/370401/the-real-...', True, 'Featured Links'),
    lk('https://www.ictj.org/sites/default/fi...', True, 'Featured Links'),
    lk('https://www.taotv.org/wp-content/uplo...', True, 'Featured Links'),
    lk('https://www.etymonline.com/search?q=p...', True, 'Featured Links'),
    lk('https://www.mhoe.clothing/', False, 'First 25 orders get 50% off MHOE'),
    lk('https://www.mhoe.clothing/', False, 'Shop M.H.O.E today!!'),
    lk('https://www.gofundme.com/f/help-us-bu...', True, 'Please support JoiWorld!'),
    lk('https://www.paypal.com/donate/?cmd=_s...', True, 'Support 432 on Paypal:'),
]

LINKS_145 = [
    lk('https://www.bitchute.com/video/Xzw4np...', True, 'Featured Links'),
    lk('https://www.bitchute.com/video/6h6ui1...', True, 'Featured Links'),
    lk('https://biblehub.com/jps/jeremiah/30.htm', False, 'Featured Links'),
    lk('https://biblehub.com/jps/psalms/89.htm', False, 'Featured Links'),
    lk('https://upload.wikimedia.org/wikipedi...', True, 'Featured Links'),
    lk('https://www.etymonline.com/word/Ethio...', True, 'Featured Links'),
    lk('https://www.geni.com/people/Exilarch-...', True, 'Featured Links'),
    lk('https://2.bp.blogspot.com/-T0PAwm-Nzn...', True, 'Featured Links'),
    lk('https://www.mhoe.clothing/', False, 'Shop M.H.O.E today!!'),
    lk('https://www.mhoe.clothing/', False, 'First 25 orders get 50% off MHOE'),
    lk('https://www.gofundme.com/f/help-us-bu...', True, 'Please support JoiWorld!'),
    lk('https://www.paypal.com/donate/?cmd=_s...', True, 'Support 432 on Paypal:'),
]

LINKS_146 = [
    lk('https://www.mhoe.clothing/', False, 'Shop M.H.O.E here:!!'),
    lk('https://www.mhoe.clothing/', False, 'First 25 orders get 50% off MHOE'),
    lk('https://www.gofundme.com/f/help-us-bu...', True, 'Please support JoiWorld!'),
    lk('https://www.paypal.com/donate/?cmd=_s...', True, 'Support 432 on Paypal:'),
]

SPECS = {
    144: ('YJ0h7tqLbDU', LINKS_144,
          "Prester Pak promo family (same as n=143): opens 'LAST CHANCE to purchase ALL THREE Prester Paks (Prester 1-140)...'; "
          "37 Featured Links incl. walkinginplace, grimfinger kingdom maps, Rimmon/Rome, Calalus, geni Rajadhiraja/Giorgi II, "
          "davidrumsey, ohr.edu, viewzone baboquivari (complete), biblehub jeremiah 30 (complete), wikipedia Kafir (complete); "
          "interleaved video-link lines (Full Prester John playlist, #62, Italian P&C, Second Ring, Extended World Map); "
          "support block (Patreon/Discord/JoiWorld gofundme/PayPal/mhoe); closes 'Halal HaWah' + hashtags #whoispresterjohn #dropnation #MHOE."),
    145: ('Ck3fsIjg2jg', LINKS_145,
          "Prester Pak promo family, short variant: opens 'Purchase ALL THREE Prester Paks (Prester 1-140)...'; "
          "8 Featured Links only (2 bitchute, biblehub jeremiah 30 + psalms 89 complete, wikimedia, etymonline Ethiopia, geni Exilarch, blogspot); "
          "interleaved video-link lines (Second Ring, Kendrick Lamar x2, Primitive Technology); fair-use section 107 line; "
          "support block; closes 'Halal HaWah / Leeeegggooo / HWH HWH' + hashtags #dropnation #keepthecode #HWH."),
    146: ('xg-VaIdMNQk', LINKS_146,
          "NO Featured Links at all — promo + support block only: opens 'Halal HaWah'; Prester Pak promo (1-140, $45/$25); "
          "mhoe.clothing x2 (complete), gofundme + PayPal (truncated); closes 'Halal HaWah / Leeeegggooo / HWH HWH' + "
          "hashtags #dropnation #keepthecode #HWH. Interview video (MHOE 5EyesMah), not a numbered Prester John part."),
}

def main():
    path = f'{BASE}/descriptions.jsonl'
    rows = [json.loads(l) for l in open(path)]
    assert len(rows) == 169, f'expected 169 rows, got {len(rows)}'
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M')
    shutil.copy(path, f'{path}.bak-{ts}')
    for n, (vid, links, note) in SPECS.items():
        idx = [i for i, r in enumerate(rows) if r.get('n') == n]
        assert len(idx) == 1, f'n={n} rows found: {len(idx)}'
        old = rows[idx[0]]
        assert old.get('fetch_failed') is True, f'GUARD FAILED: n={n} row is not fetch_failed=True'
        assert old.get('video_id') == vid, f'n={n} video_id mismatch: {old.get("video_id")}'
        new = {
            'n': n,
            'video_id': vid,
            'title': old['title'],
            'duration_seconds': old['duration_seconds'],
            'url': f'https://www.youtube.com/watch?v={vid}',
            'fetched_date': '2026-11-27',
            'source': 'browser.open text fetch',
            'fetch_url': f'https://youtu.be/{vid}',
            'template_match': False,
            'diff_note': note,
            'description_text': desc(n),
            'template_ref': None,
            'links': links,
        }
        rows[idx[0]] = new
        complete = sum(1 for l in links if not l['truncated'])
        print(f'n={n} replaced: {len(links)} links ({complete} complete, {len(links)-complete} truncated)')
    with open(path, 'w') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print(f'backup {path}.bak-{ts}')

if __name__ == '__main__':
    main()
