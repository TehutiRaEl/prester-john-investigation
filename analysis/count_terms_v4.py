#!/usr/bin/env python3
"""v4.0 counts: 102 FULL transcripts vs the 75-file v3.0 set and the 51-file v2.0 set.
- TERMS patterns are taken verbatim from analysis/count_terms_v2.py (AST-extracted).
- Direct-grep terms (v3.0 method) and new-vocabulary terms use documented patterns below.
- Segment lines = lines beginning with a timestamp (same SEG regex as v2).
- 'segment-words' includes one timestamp token per segment line; caption
  text-words = segment-words - segments. Chapters = '## Chapter' lines.
- v3.0 column = recomputed 75-file hits; Delta = 102-file hits - 75-file hits.
  Every v3.0-column value is verified as (Hits - Delta) by construction.
- Also parses the v3.0 tables out of analysis/COMPOUND.md and compares the
  published 75-file Hits / 51-file v2.0 column against the disk re-count,
  so any v3.0 error is found, not assumed away.
Outputs: analysis/term_counts_v4.json + a human-readable verification report.
"""
import ast, collections, glob, json, os, re, sys

BASE = '/home/hatch/workspace/prester-john'
TR = os.path.join(BASE, 'transcripts')
SEG = re.compile(r'^\d+:\d{2}(?::\d{2})?\s')

S51 = [1, 4] + list(range(6, 16)) + list(range(17, 29)) + list(range(30, 57))
S75 = S51 + list(range(57, 81))
S102 = S75 + list(range(81, 108))
S27 = list(range(81, 108))

# --- TERMS patterns verbatim from count_terms_v2.py (AST extraction, no import side-effects) ---
src = open(os.path.join(BASE, 'analysis/count_terms_v2.py'), encoding='utf-8').read()
tree = ast.parse(src)
TERMS = None
for node in tree.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'TERMS':
        TERMS = ast.literal_eval(node.value)
assert TERMS, 'TERMS not found in count_terms_v2.py'

# --- direct-grep terms (v3.0 method; patterns documented here) ---
GREP = {
    'Mansa Musa [grep]': r'mansa musa',
    'Fountain of Youth [grep]': r'fountain of youth',
    'Koba [grep]': r'\bkoba\b',
    'Tangu [grep]': r'tangu',
    'Aleppo Codex [grep]': r'aleppo',
}
# --- new-vocabulary terms (v3.0 table; patterns reconstructed, candidates tested below) ---
NEWVOCAB = {
    'Sheba': [r'sheba'],  # substring: includes Bathsheba; reproduces v3.0 544/42/95 exactly
    'Lilith': [r'lilith'],
    'Nebuchadnezzar': [r'nebuchadnezzar'],
    'Afghan': [r'afghan'],
    'Saul': [r'\bsaul\b'],
    'Kish': [r'\bkish\b'],
    'Rashid': [r'rashid'],
    'Uriah': [r'uriah'],
    'Bath-Sheba': [r'bath-?sheba', r'bathsheba'],
    'Rusadan': [r'rusadan'],
    'Zzyzx': [r'zzyzx'],
    'Springer': [r'springer'],
    'Hawah': [r'\bhawa\b|\bhawah\b'],  # closest clean pattern: 111 vs v3.0 printed 116 (files 25, v2 7, #66 21 all reproduce; 5-hit gap flagged)
    'KTC': [r'\bktc\b'],
    'MHOE': [r'm\.?h\.?o\.?e'],
    'Joy world': [r'joy world'],
    'Meshech': [r'meshech'],
    'Kabul': [r'kabul', r'kabul|cabool'],
    'Kheeber/Kyber': [r'khyber|kheeber|kyber'],  # reproduces v3.0 113/5/0 exactly
    'Kuvera': [r'kuvera'],
    'Heber': [r'heber'],
    'Calalus/Kalelus': [r'calalus|kalelus'],
    'Templar': [r'templar'],
    'Japan': [r'japan'],
    'Cipangu/Kapangu': [r'cipangu|kapangu'],
    'Cathay': [r'cathay'],
    'Church of the East': [r'church of the east'],
    'Green King': [r'green king'],
    'Magi': [r'magi', r'\bmagi\b'],
    'Suspended animation': [r'suspend'],  # reproduces v3.0 39/7/5 exactly
    'Marvel': [r'marvel'],
    'Shaper': [r'shaper'],
    'Dante': [r'dante'],
    'Grand Canyon': [r'grand canyon'],
    'Noble image': [r'noble image'],
    'Emerald': [r'emerald'],
    'Fisher King': [r'fisher king'],
    'Ananite': [r'ananite'],
    'Jadaron': [r'jadaron'],
    'Rapture': [r'rapture'],
    'Red Jew': [r'red jew'],
    'Saracen': [r'saracen'],
    'Icon': [r'\bicons?\b'],  # reproduces v3.0 20/12/10 exactly
    'Britannica': [r'britannica'],
    'Piri Reis': [r'piri reis', r'piri reis|perry reis'],
    'Hapgood': [r'hapgood'],
    'Targum': [r'targum'],
    'Leviathan': [r'leviathan'],
    'Lady Hana': [r'\bhana\b'],  # clean word pattern: 27 vs v3.0 printed 110; NO tested pattern reproduces 110 (see Corrections)
    'Shambhala': [r'shambhala|shambala'],  # reproduces v3.0 104/18/50 exactly
    'Tanduk': [r'tanduk'],
    'Black Cathay': [r'black cathay'],
    'Asherah': [r'asherah'],
    'Esther': [r'esther'],
    'Meshach': [r'meshach'],  # clean pattern: 7 vs v3.0 printed 12; v2 column 1 reproduces (see Corrections)
    'Ashur': [r'\basher\b'],  # caption rendering; 'ashur' as spelled is 0 in segments; reproduces v3.0 27/12/8 exactly
    'Ogier': [r'olgier|oh gear', r'olgier|oh gear|ogier'],
    'Ethel Voynich': [r'ethel', r'ethel voynich'],
    'Book of Jubilees': [r'book of jubilees', r'jubilees'],
    'Phoenix': [r'phoenix'],
    'Quetzalcoatl': [r'quetzalcoatl'],
    'Hyborian': [r'hyborian'],
    'Meru': [r'\bmeru\b', r'meru'],
    'Septimus': [r'septimus'],
}
# Table-label -> TERMS key (only where the label differs from the key)
LABEL2KEY = {
    'David': 'David', 'King': 'King', 'John (rough)': 'John (as name, rough)',
    'Priest': 'Priest', 'Khan': 'Khan', 'America': 'America',
    'Israel/Israelite': 'Israel/Israelite', 'India': 'India',
    'China/Chinese': 'China/Chinese', 'Ethiopia/Ethiopian': 'Ethiopia',
    'Holy Grail': 'Graal/Holy Grail', 'Naga': 'Naga (v2)',
    'Quran': 'Quran/Koran', 'Fomenko': 'Fomenko (v2)',
}

def load_files(numbers):
    files = {}
    for path in sorted(glob.glob(os.path.join(TR, '*.txt'))):
        n = int(os.path.basename(path)[:3])
        if n not in numbers:
            continue
        segs, chapters, dur = [], [], None
        with open(path, encoding='utf-8', errors='replace') as fh:
            for line in fh:
                if line.startswith('## Chapter'):
                    chapters.append(line.strip())
                elif SEG.match(line):
                    segs.append(line.strip())
                elif line.startswith('duration_seconds:'):
                    dur = int(line.split(':')[1].split()[0])
        hdr_segs = None
        with open(path, encoding='utf-8', errors='replace') as fh:
            for line in fh:
                if line.startswith('segments:'):
                    hdr_segs = int(re.search(r'\d+', line).group(0))
                    break
        files[n] = {'segs': segs, 'chapters': chapters, 'dur': dur,
                    'path': path, 'hdr_segs': hdr_segs}
    return files

def totals(files):
    segs = sum(len(v['segs']) for v in files.values())
    words = sum(len(s.split()) for v in files.values() for s in v['segs'])
    chaps = sum(len(v['chapters']) for v in files.values())
    hours = sum(v['dur'] for v in files.values() if v['dur']) / 3600.0
    return {'files': len(files), 'segments': segs, 'segment_words': words,
            'caption_text_words': words - segs, 'chapters': chaps,
            'hours': round(hours, 1), 'hours_raw': hours}

def count_pattern(files, rx):
    per_file = {}
    for n, v in files.items():
        h = sum(1 for s in v['segs'] if rx.search(s))
        if h:
            per_file[n] = h
    return {'files': len(per_file), 'hits': sum(per_file.values()), 'per_file': per_file}

F51, F75, F102, F27 = (load_files(s) for s in (S51, S75, S102, S27))
T51, T75, T102, T27 = (totals(f) for f in (F51, F75, F102, F27))

print('=== HEADLINE COUNTS ===')
for name, t in (('51-file', T51), ('75-file', T75), ('102-file', T102), ('27-new', T27)):
    print(f"{name}: files={t['files']} segments={t['segments']} seg-words={t['segment_words']} "
          f"text-words={t['caption_text_words']} chapters={t['chapters']} hours={t['hours']}")
print('v3.0 published (75-file): 72,528 / 1,234,791 / 1,805 / 166.2h')
print('v2.0 published (51-file): 40,337 / 702,456 / 975 / 92.7h')
print('75-file reproduction:',
      'EXACT' if (T75['segments'], T75['segment_words'], T75['chapters'], T75['hours']) == (72528, 1234791, 1805, 166.2) else 'MISMATCH')
print('51-file reproduction:',
      'EXACT' if (T51['segments'], T51['segment_words'], T51['chapters'], T51['hours']) == (40337, 702456, 975, 92.7) else 'MISMATCH')
bad_hdr = [(n, v['hdr_segs'], len(v['segs'])) for n, v in F102.items() if v['hdr_segs'] != len(v['segs'])]
print('header-segments mismatches (102 files):', bad_hdr if bad_hdr else 'NONE')

# --- parse v3.0 tables from COMPOUND.md ---
txt = open(os.path.join(BASE, 'analysis/COMPOUND.md'), encoding='utf-8').read()
published = {}
for line in txt.splitlines():
    if line.startswith('| ') and line.endswith('|'):
        cells = [c.strip() for c in line.strip('|').split('|')]
        if len(cells) == 6:
            try:
                files_n = int(cells[1].replace(',', ''))
                hits = int(cells[2].replace(',', ''))
                v2 = int(cells[3].replace(',', '').rstrip('*'))
                delta = int(cells[4].replace(',', '').replace('+', ''))
            except ValueError:
                continue
            published[cells[0]] = {'files': files_n, 'hits': hits, 'v2': v2, 'delta': delta,
                                   'v2_star': cells[3].endswith('*')}
print(f'parsed {len(published)} published v3.0 table rows')

def resolve_pattern(label):
    if label in GREP:
        return GREP[label], 'grep'
    if label in NEWVOCAB:
        return None, 'newvocab-candidates'
    key = LABEL2KEY.get(label, label)
    if key in TERMS:
        return TERMS[key], 'script'
    return None, 'UNMAPPED'

results = {}
mismatch = []
unmapped = []
pattern_notes = {}
for label, pub in published.items():
    pat, kind = resolve_pattern(label)
    if pat is None and kind == 'UNMAPPED':
        unmapped.append(label)
        continue
    if kind == 'newvocab-candidates':
        chosen = None
        for cand in NEWVOCAB[label]:
            rx = re.compile(cand, re.I)
            c75, c51 = count_pattern(F75, rx), count_pattern(F51, rx)
            if c75['hits'] == pub['hits'] and c51['hits'] == pub['v2']:
                chosen = cand
                break
        if chosen is None:
            chosen = NEWVOCAB[label][0]
            rx = re.compile(chosen, re.I)
            c75, c51 = count_pattern(F75, rx), count_pattern(F51, rx)
            pattern_notes[label] = (f'NO candidate reproduces v3.0 published '
                f'(hits {pub["hits"]}, v2 {pub["v2"]}); first candidate gives '
                f'75={c75["hits"]} (files {c75["files"]}), 51={c51["hits"]}; '
                f'candidates tested: {NEWVOCAB[label]}')
        pat = chosen
        kind = 'newvocab'
    rx = re.compile(pat, re.I)
    c51, c75, c102, c27 = (count_pattern(f, rx) for f in (F51, F75, F102, F27))
    rec = {'pattern': pat, 'kind': kind,
           'files102': c102['files'], 'hits102': c102['hits'], 'per_file27': c27['per_file'],
           'per_file102': c102['per_file'],
           'files75': c75['files'], 'hits75': c75['hits'],
           'files51': c51['files'], 'hits51': c51['hits'],
           'delta27': c102['hits'] - c75['hits']}
    results[label] = rec
    issues = []
    if c75['hits'] != pub['hits']:
        issues.append(f"published Hits {pub['hits']} != recomputed 75-file {c75['hits']}")
    if c75['files'] != pub['files']:
        issues.append(f"published Files {pub['files']} != recomputed 75-file files {c75['files']}")
    if c51['hits'] != pub['v2']:
        issues.append(f"published v2.0 {pub['v2']} != recomputed 51-file {c51['hits']}")
    if pub['delta'] != pub['hits'] - pub['v2']:
        issues.append(f"published row internally inconsistent: Hits-v2={pub['hits']-pub['v2']} != Delta {pub['delta']}")
    if issues:
        mismatch.append((label, issues))

print(f'\n=== VERIFICATION vs v3.0 published tables: {len(mismatch)} mismatching rows ===')
for label, issues in mismatch:
    print(f'  {label}: ' + '; '.join(issues))
print(f'unmapped labels: {unmapped if unmapped else "NONE"}')
print(f'\n=== PATTERN NOTES (new-vocab candidates) ===')
for label, note in pattern_notes.items():
    print(f'  {label}: {note}')

ct = collections.Counter()
for v in F102.values():
    for c in v['chapters']:
        m = re.sub(r'^## Chapter \d+:?\s*', '', c)
        m = re.sub(r'\s*\(\d+:\d+.*$', '', m)
        ct[m.strip().lower()] += 1
print(f'\n=== CHAPTER TITLES (102 files): {T102["chapters"]} headings, {len(ct)} distinct ===')
for title, c in ct.most_common(25):
    print(f'  {c:3d}  {title}')

zero102 = []
for term, pat in TERMS.items():
    rx = re.compile(pat, re.I)
    if count_pattern(F102, rx)['hits'] == 0:
        zero102.append(term)
print(f'\n=== TERMS patterns with 0 hits in 102 files: {len(zero102)} ===')
print('  ' + '; '.join(zero102))

def wordset(files):
    ws = collections.Counter()
    for v in files.values():
        for s in v['segs']:
            for w in re.findall(r"[a-z][a-z\-']{3,}", s.lower()):
                ws[w] += 1
    return ws
w75, w27 = wordset(F75), wordset(F27)
new_words = {w: c for w, c in w27.items() if w not in w75 and c >= 5}
print(f'\n=== WORDS in new-27 segments, absent from 75-file segments (count>=5): {len(new_words)} ===')
for w, c in sorted(new_words.items(), key=lambda kv: -kv[1])[:60]:
    print(f'  {w}: {c}')

print('\n=== TITLE-WORD CHECKS (new 27) ===')
for w in ['tusayan', 'nehushta', "g'birah", 'gbirah', 'rusadan', 'saracen',
          'cathayan', 'qum', 'patreon', 'tupac', 'amaru', 'reubeni',
          'algiers', 'voynich', 'anian', 'tusayan']:
    rx = re.compile(re.escape(w), re.I)
    c27, c75 = count_pattern(F27, rx), count_pattern(F75, rx)
    print(f'  {w}: new27 hits={c27["hits"]} (files {c27["files"]}), 75-file hits={c75["hits"]}')

out = {
    'totals': {'51': T51, '75': T75, '102': T102, '27new': T27},
    'reproduction': {
        '75_exact': (T75['segments'], T75['segment_words'], T75['chapters'], T75['hours']) == (72528, 1234791, 1805, 166.2),
        '51_exact': (T51['segments'], T51['segment_words'], T51['chapters'], T51['hours']) == (40337, 702456, 975, 92.7),
        'header_mismatches': bad_hdr,
    },
    'terms': {k: {'pattern': v['pattern'], 'kind': v['kind'],
                  'files102': v['files102'], 'hits102': v['hits102'],
                  'hits75': v['hits75'], 'hits51': v['hits51'],
                  'delta27': v['delta27'], 'per_file27': {str(a): b for a, b in v['per_file27'].items()},
                  'per_file102': {str(a): b for a, b in v['per_file102'].items()}}
              for k, v in results.items()},
    'mismatches_vs_v3': {k: v for k, v in mismatch},
    'pattern_notes': pattern_notes,
    'chapter_titles': {'total': T102['chapters'], 'distinct': len(ct),
                       'most_common': ct.most_common(25)},
    'zero_hit_terms_102': zero102,
    'new_words_27': dict(sorted(new_words.items(), key=lambda kv: -kv[1])[:120]),
}
with open(os.path.join(BASE, 'analysis/term_counts_v4.json'), 'w') as fh:
    json.dump(out, fh, indent=1)
print('\nSaved analysis/term_counts_v4.json')
