#!/usr/bin/env python3
"""Build COMPOUND v4.0 DRAFT from v3.0 (analysis/COMPOUND.md).
Reads the 183 v3.0 term-table rows, regenerates every table from
analysis/term_counts_v4.json (102-file counts; v3.0 column = recomputed
75-file hits; Delta = 27-new hits), adds the new-vocabulary table for
the #81-#107 arc (counted fresh from disk here), and applies all
v4.0 text edits. Writes analysis/COMPOUND_v4_DRAFT.md only.
Run: python3 analysis/build_compound_v4.py (from ~/workspace/prester-john)
"""
import json, re, glob, os, sys

BASE = os.path.expanduser('~/workspace/prester-john')
A = os.path.join(BASE, 'analysis')
SRC = os.path.join(A, 'COMPOUND.md')
DST = os.path.join(A, 'COMPOUND_v4_DRAFT.md')
JC = json.load(open(os.path.join(A, 'term_counts_v4.json')))
TERMS = JC['terms']
SEG = re.compile(r'^\d+:\d{2}(?::\d{2})?\s')
S51 = [1, 4] + list(range(6, 16)) + list(range(17, 29)) + list(range(30, 57))
S75 = S51 + list(range(57, 81)); S102 = S75 + list(range(81, 108)); S27 = list(range(81, 108))

def fmt(n): return f"{n:,}"
def fdelta(d): return f"+{d:,}" if d > 0 else "0"

text = open(SRC, encoding='utf-8').read()

# ---------------------------------------------------------------- tables
def parse_table(txt, start_marker, end_marker=None):
    """Return (start_idx, end_idx, rows) where rows = list of
    (term, files, hits, col4, delta, conc) for the markdown table that
    begins after start_marker."""
    i = txt.index(start_marker)
    j = txt.index('| Term |', i)
    k = txt.index('\n', j)
    # skip header + separator line
    k = txt.index('\n', k + 1) + 1
    rows = []
    end = k
    while True:
        nl = txt.find('\n', end)
        line = txt[end:nl] if nl != -1 else txt[end:]
        if not line.startswith('|'):
            break
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        rows.append(cells)
        end = nl + 1
    return j, end, rows

def top27(t):
    per = t.get('per_file27', {})
    top = sorted(per.items(), key=lambda kv: -kv[1])[:3]
    return ", ".join(f"#{n} ({h})" for n, h in top)

# Special concentration overrides: term -> full new concentration text
# (None value = keep v3.0 text + auto-append; '' = keep v3.0 text as-is)
SPECIAL = {
 'Lady Hana': "Restated on the word 'hana' — see Corrections to v3.0, item 3. New 27: {TOP}",
 'Meshach': "Restated on 'meshach' — see Corrections to v3.0, item 4. #65 (5); 'meshech' (son of Japheth) is a different word (20 hits in #58)",
 'Aleppo Codex [grep]': "Word pattern 'aleppo' throughout — see Corrections to v3.0, item 1. New 27: #83 (1)",
 'Hawah': "#66 (21) — captioned 'hawaii' (#75 has 10, not the printed 11). New 27: {TOP}. v3.0 total corrected 116→111 — see Corrections to v3.0, item 2",
 'Koba [grep]': "RETURNS in #99: #99 (4) — 'koba is habba or heber habor or hive' (42:21); #32 (11)",
 'Anunnaki': "Never spoken in any of the 75. New 27: #91 (1), #99 (1) — first spoken: 'created by the anunnaki aka nephilim' (#99, 2:38:26)",
 'Rockefeller': "#31 only. New 27: #82 (9), #81 (7) — RETURNS: 5→21",
 'Fomenko': "Nearly silent: #57 (1), #65 (1). New 27: #82 (3), #85 (1), #87 (1) — returns thinly: 21→27",
 'Phineas': "RETURNS, thinly: #61, #62, #69, #70, #79 (1 each). New 27: #87 (8), #103 (3), #85 (2) — 'phoenix and ferb' (#87, 4:54); 65→87",
 'Vibranium': "#33 only — still unchanged",
 'Joy world': "ALL in the new 24; two-word form of description-era 'JoiWorld'. New 27: #90 (6), #91 (5), #99 (5) — 59 more hits; now 81 in 30 files",
 'Calalus/Kalelus': "ALL in the new 24: #65 (8), #63 (6). New 27: #92 (30), #94 (24), #88 (17) — RETURNS strongly: 41→169",
 'America': "Every transcript but one. New 27: {TOP} — 1,641→2,792",
 'Israel/Israelite': "In all 102 transcripts. New 27: {TOP} — 1,531→2,422",
 'John (rough)': "Includes 'Prester John' + gospel references. New 27: {TOP} — 3,993→4,944; now in all 102 transcripts",
 'David': "Everywhere; new peak #67 (258), #69 (130), #71 (124), #68 (111). New 27: {TOP} — 3,736→5,298",
 'Dragon': "REIGNITES: #66 (34), #64 (33), #70 (30), #74 (30); ~16.6/video in the new 24. New 27: {TOP} — ~35.9/video in the new 27; 1,139→2,108",
 'Naga': "THE new-arc word: #61 (61), #63 (56), #76 (52) — the dragon peoples. New 27: {TOP} — 805→1,531",
 'King': "Generic; includes 'king' generally. New 27: {TOP} — 4,142→5,384",
 'Khan': "New 27: {TOP} — 1,363→1,971",
 'Queen': "THE new-arc word: #65 (112), #64 (102), #67 (100). New 27: {TOP} — 818→1,184",
 'Antarctica': "RETURNS: #57 (41), #64 (30), #73 (16), #77 (16). New 27: {TOP} — the ice-age arc: 196→470",
 'Elijah': "New 27: {TOP} — the Elijah arc continues, concentrated in #104: 67→183",
 'Swan': "The Swan Knights run on. New 27: {TOP} — 118→220",
 'Code': "In ALL 24 new videos; 'KTC' is the community form. New 27: {TOP} — 402→602",
 'Islam/Muslim': "#72 (8 Quran context), #65 (7). New 27: {TOP} — 480→869",
 'Leviathan': "#64 (28). New 27: {TOP} — 47→136",
 'Quetzalcoatl': "ALL in #68. New 27: {TOP} — 2→28; Quetzalcoatl is Joshua (#96 title)",
 'Sambatyon variants': "#58 (8), #77 (6), #76 (4) — the river RETURNS. New 27: {TOP} — nearly silent: 36→40",
 'Tamar': "THE new-arc name: #67 (84), #68 (31), #69 (34). New 27: {TOP} — 223→264",
 'Jeremiah': "THE new-arc prophet: #72 (83), #75 (29), #77 (23), #76 (21). New 27: {TOP} — 330→435",
 'Afghan': "#72 (145), #77 (49), #75 (42). New 27: {TOP} — 292→407",
 'Sheba': "#67 (116), #65 (87), #64 (81). New 27: {TOP} — 544→668; Sheba is Shambhala (#96, #102)",
 'Shambhala': "#57 (40). New 27: {TOP} — 104→197",
 'KTC': "ALL in the new 24: #66 (27), #69 (20), #71 (20). New 27: {TOP} — 141→184",
 'MHOE': "ALL in the new 24; defined #77 1:06:10. New 27: {TOP} — 15→37",
 'Kabul': "ALL in the new 24: #75 (37), #77 (17), #72 (14). New 27: #82 (1) — 77→78; nearly silent",
 'Zzyzx': "ALL in the new 24: #79 (23), #78 (15) — no new hits",
 'Olmec': "Arc ends at #56 — no new hits",
 'Church of the East': "ALL 18 in #73 — no new hits",
 'Dante': "ALL in the new 24: #71 (4), #62 (2) — no new hits",
 'Maimonides': "Arc ends at #49 — no new hits",
 'Green King': "ALL in #58 — no new hits",
 'Hyborian': "#68 (2) — no new hits",
 'Meru': "No new hits",
 'Septimus': "ALL in the new 24: #68 (3) — no new hits",
 'Meshach': "Restated on 'meshach' — see Corrections to v3.0, item 4. #65 (5); 'meshech' (son of Japheth) is a different word (20 hits in #58)",
 'Piri Reis': "ALL in #57 — no new hits",
 'Tanduk': "ALL in the new 24: #74 (5), #68 (1) — no new hits",
 'Ananite': "ALL in the new 24: #65 (1), #75 (1) — no new hits",
 'Exilarch': "As spelled; renderings continue ('exile arks', 'ex-larp') — no new hits",
 'Kenite(s)': "#59 adds 2 — no new hits",
 'Tangut': "As spelled, once, in #17 only — no new hits",
 'Petavius': "No new hits",
 'Sefer/Mitzvot': "Arc ends at #47 — no new hits",
 'Mendelssohn': "Arc ends at #49 — no new hits",
 'Springer': "ALL in the new 24: #79 (26), #78 (6) — no new hits",
 'Sabbath': "New 27: #95 (4) — 152→157; nearly silent in the new 27",
 'Three Moses': "Arc ends at #49. New 27: #102 (1), #104 (1) — 7→9; still never spoken as a list",
 'Red Jew': "#58 (10), #77 (8), #79 (4); #41 had 9 — v2.0 never counted it. New 27: #99 (1) — 32→33",
 'Scaliger': "No new hits",
 'Sambatyon (as spelled)': "Caption-spelling artifact — see Method; the river IS #58/#77's subject",
 'Rothschild': "No hits in any of the 102",
 'Patreon': "No hits in any of the 102 — still never spoken",
}

def regen_table(txt, start_marker, header):
    j, end, rows = parse_table(txt, start_marker)
    out = [header]
    missing = []
    for cells in rows:
        term = cells[0]
        t = TERMS.get(term)
        if t is None:
            missing.append(term)
            out.append('| ' + ' | '.join(cells) + ' |')
            continue
        conc = SPECIAL.get(term)
        if conc is not None and '{TOP}' in conc:
            conc = conc.replace('{TOP}', top27(t))
        if conc is None:
            old = cells[5] if len(cells) > 5 else ''
            top = top27(t)
            if t['delta27'] > 0 and top:
                conc = (old + f" New 27: {top}" if old else f"New 27: {top}")
            else:
                conc = old
        out.append(f"| {term} | {fmt(t['files102'])} | {fmt(t['hits102'])} | {fmt(t['hits75'])} | {fdelta(t['delta27'])} | {conc} |")
    new_table = '\n'.join(out) + '\n'
    txt2 = txt[:j] + new_table + txt[end:]
    return txt2, len(rows), missing

# --- new-vocabulary terms for the #81-#107 arc (counted fresh here) ---
NEWVOC = {
 'Harrison': r'harrison', 'Moroni': r'moroni', 'Harmonics': r'harmonic',
 'Glaciation': r'glaciation', 'Garland': r'garland', 'Wabash': r'wabash',
 'Glaciers': r'glacier', 'Chickasaw': r'chickasaw', 'Tippecanoe': r'tippecanoe',
 'Delaware': r'delaware', 'Kiva': r'\bkiva\b', 'Taha': r'\btaha\b',
 'Kamehameha': r'kamehameha', 'Indianapolis': r'indianapolis',
 'Philippine': r'philippine', 'Shawnee': r'shawnee', 'Gomorrah': r'gomorrah',
 'Impersonal': r'impersonal', 'Morgan': r'morgan', 'Orleans': r'orleans',
 'Danville': r'danville', 'Davida': r'davida', 'Lazar': r'lazar',
 'Pizarro': r'pizarro', 'Karakawa': r'karakawa|karanka', 'Mercurius': r'mercurius',
 'Maroney': r'maroney', 'Amora': r'\bamora\b', 'Gamora': r'gamora',
 'Muskogee': r'muskogee', 'Androgyny': r'androgyny', 'Kawada': r'kawada',
 'Hibernation': r'hibernation', 'Slytherin': r'slytherin',
 'Obi-Wan': r'obi-wan|obi wan', 'Mitochondria': r'mitochondri',
 'Tacoma': r'tacoma', 'Kumsay': r'kumsay', 'Tupac': r'tupac', 'Amaru': r'amaru',
 'Algiers': r'algiers', 'Cathayan': r'cathayan', 'Black Saracen': r'black saracen',
 'Mormon': r'\bmormon\b', 'Nephi': r'nephi', 'Nephite': r'nephite',
 'Tecumseh': r'tecumseh', 'Pushmataha': r'pushmataha|push my taha',
 'Ishmael': r'ishmael', 'Jaredite': r'jaredite', 'Golden plates': r'golden plates',
 'Ice age': r'ice age', 'Little Ice Age': r'little ice age',
 'Mecca': r'\bmecca\b', 'Necronomicon': r'necronomicon', 'Mad Arab': r'mad arab',
 'Harry Potter': r'harry potter', 'Thoth': r'\bthoth\b',
 'Emerald Tablets': r'emerald tablets', 'Baphomet': r'baphomet',
 'Tusayan': r'tusaya', "G'birah": r"g'birah|gabera|gabriela",
 'Nehushta': r'nehushta|nahushta', 'Sodom': r'sodom', 'Dragon Ball': r'dragon ball',
 'Joktan': r'joktan|jocktan', 'Yucatan': r'yucatan', 'Cibola': r'cibola',
 'Solstice': r'solstice', 'Mosque': r'mosque', 'Armageddon': r'armageddon',
 'Kumisi': r'kumisi', 'Gurkhan': r'gurkhan',
}
NEWVOC_CONC = {
 'Harrison': "THE new-arc name: #86 (46), #89 (28), #88 (11) — two William Harrisons (§25)",
 'Moroni': "#97 (40), #96 (27), #102 (17) — Moroni of Moor-Man (§28)",
 'Harmonics': "#86 (19), #91 (14), #87 (13) — the holy mountain of harmonics (§26); 1 hit in the 75-file set",
 'Glaciation': "#88 (29), #91 (15), #90 (14) — the ice-age arc (§27)",
 'Garland': "#86 (33), #88 (9), #87 (5) — the Garland family (§25)",
 'Wabash': "#86 (14), #90 (9), #88 (7)",
 'Glaciers': "#88 (17), #90 (17), #91 (7); 1 hit in the 75-file set",
 'Chickasaw': "#90 (11), #86 (9), #82 (5)",
 'Tippecanoe': "#86 (11), #85 (5), #89 (5) — the 1811 battle (§25)",
 'Delaware': "#88 (20), #90 (8), #89 (7) — the Delaware Moors",
 'Kiva': "#84 (30), #100 (2), #81 (1) — Kiva is Khiva is Khyber (§30)",
 'Taha': "#86 (10), #87 (8), #89 (6) — Pushmataha, 'push my taha'",
 'Kamehameha': "#103 (14), #92 (12) — the Hawaiian king in the Georgia arc",
 'Indianapolis': "#88 (8), #86 (4), #91 (4) — Mecca near Indianapolis (§26)",
 'Philippine': "#92 (33), #85 (13), #86 (12); 3 hits in the 75-file set",
 'Shawnee': "#90 (15), #86 (13), #88 (4)",
 'Gomorrah': "#95 (11), #96 (7), #99 (2) — Sodom and Gomorrah destroyed by dragon fire (§30)",
 'Impersonal': "#91 (9), #101 (5), #82 (2) — 'impersonal nature' (#98 title)",
 'Morgan': "#86 (13), #88 (7); 1 hit in the 75-file set",
 'Orleans': "#100 (12), #102 (4) — Greater New Orleans (§30)",
 'Danville': "#87 (6), #86 (4), #88 (4) — Phineas and Ferb's Danville (§29)",
 'Davida': "#83 (8), #82 (3), #88 (3) — the female title of David (§31); 1 hit in the 75-file set",
 'Lazar': "#103 (19), #96 (4), #97 (3) — 'from kazaar to lazar to eleazar' (#103, 24:30); covers Lazar/Lazarus/Eleazar; 5 hits in the 75-file set",
 'Pizarro': "#105 (15), #85 (2) — 1533, Francisco Pizarro (§30)",
 'Karakawa': "The Karankawa of the title's 'KARANKA-HAWAH' (#100) — pattern covers 'karakawa' and 'karanka'",
 'Mercurius': "#92 (10), #91 (3) — Mercurius the dragon",
 'Maroney': "#97 (8), #102 (5), #96 (2) — Captain Maroney = Moroni (§28)",
 'Amora': "#95 (9), #96 (3) — 'the real name is amor' (#93, 1:56:55)",
 'Gamora': "#95 (8), #93 (2), #96 (2) — Gamora is Amor",
 'Muskogee': "#88 (6), #86 (4) — 'muskogee muscovy my skull' (#86, 52:57)",
 'Androgyny': "#91 (6), #96 (2) — the androgynous David",
 'Kawada': "#96 (5), #92 (3) — Kitsa Kawada, the Toltec JC",
 'Hibernation': "#91 (9), #92 (1) — hibernation as suspended animation",
 'Slytherin': "#96 (7), #97 (3), #98 (3) — Salazar Slytherin, 'a real historical figure' (§29)",
 'Obi-Wan': "ALL in #86 (11) — Obi-Wang Khan-Obi (§29)",
 'Mitochondria': "#82 (8), #88 (8) — mitochondria as the Davidic line",
 'Tacoma': "#86 (3), #87 (2), #100 (2) — 'tacoma say' for Tecumseh",
 'Kumsay': "#86 (6), #90 (4), #88 (3) — 'kumsay'/'takumsay' for Tecumseh",
 'Tupac': "#105 (32), #90 (2) — Tupac Amaru (§30); 6 hits in the 75-file set",
 'Amaru': "#105 (5), #86 (3), #91 (2); 10 hits in the 75-file set",
 'Algiers': "#100 (42), #102 (6), #94 (3) — Algiers in America (§30); 6 hits in the 75-file set",
 'Cathayan': "#106 (3), #81 (2) — 'black cathayans' (#81, 1:23:31)",
 'Black Saracen': "#81 (5), #84 (2), #101 (1) — 'the black saracens who are also called ethiopians' (#81, 1:28:21)",
 'Mormon': "#96 (27), #97 (7), #102 (6) — the Mormon arc (§28); 3 hits in the 75-file set",
 'Nephi': "#96 (5), #97 (3), #102 (3); 5 hits in the 75-file set",
 'Nephite': "#96 (5), #102 (3), #97 (2) — the Nephites (§28)",
 'Tecumseh': "#86 (11), #90 (11), #89 (10) — Tecumseh the Prophet's brother (§25); 4 hits in the 75-file set",
 'Pushmataha': "#86 (8), #87 (6), #89 (4) — Pushmataha, 'push my taha'",
 'Ishmael': "#88 (46), #93 (28), #94 (17) — Ishmael explodes: 21→211",
 'Jaredite': "#96 (1) — one hit, in the Book of Mormon reading",
 'Golden plates': "#97 (2), #96 (1), #102 (1) — the plates Joseph Smith received",
 'Ice age': "#91 (39), #88 (32), #95 (32) — 'these treaties cause an ice age' (#91, 0:02)",
 'Little Ice Age': "#88 (23), #95 (16), #90 (9) — the Little Ice Age froze Antarctica",
 'Mecca': "#86 (11), #88 (7), #93 (4) — Mecca in Indiana (§26); 19 hits in the 75-file set",
 'Necronomicon': "#96 (7), #97 (5) — the Simon Necronomicon (§29); 2 hits in the 75-file set",
 'Mad Arab': "#97 (7), #98 (7), #96 (6) — 'The Mad Arab' (§29); 1 hit in the 75-file set",
 'Harry Potter': "#97 (7), #96 (2), #98 (1) — 'real life harry potter stuff' (§29); 1 hit in the 75-file set",
 'Thoth': "#93 (8), #98 (7), #92 (4) — Thoth and the Emerald Tablets (§26); 13 hits in the 75-file set",
 'Emerald Tablets': "#98 (2), #91 (1), #93 (1) — the 'slave vibration' (§26)",
 'Baphomet': "#91 (6), #101 (1)",
 'Tusayan': "#82 (3), #83 (1), #86 (1) — spoken 'Tusaya'; 'Tusayan' as spelled is 0",
 'G\'birah': "ALL in #83 (4) — spoken 'gabera/gabriela'; 'G\\'birah' as spelled is 0",
 'Nehushta': "#83 (10), #82 (4) — spoken 'Nahushta/Nahushtan'; 'Nehushta' as spelled is 0; 2 hits in the 75-file set (#66, #68)",
 'Sodom': "#95 (18), #96 (18) — Sodom and Gomorrah-Amorah (§30); 3 hits in the 75-file set",
 'Dragon Ball': "#103 (8), #101 (2), #92 (1) — Dragon Ball Z (§29); 2 hits in the 75-file set",
 'Joktan': "#93 (11), #94 (4), #99 (4) — Joktan is Yucatan is Khatan (§30); 2 hits in the 75-file set",
 'Yucatan': "#93 (18), #94 (6), #99 (5); 5 hits in the 75-file set",
 'Cibola': "One hit each in four files (#94, #96, #105, #107); 16 hits in the 75-file set",
 'Solstice': "ALL in #82 (3) — leaves the zero list",
 'Mosque': "#91 (1), #104 (1) — leaves the zero list",
 'Armageddon': "#92 (1) — leaves the zero list",
 'Kumisi': "#96 (2), #83 (1), #102 (1) — leaves the zero list (as spelled 'kumisi')",
 'Gurkhan': "#84 (7), #93 (1), #94 (1) — 'garkin gurkhan' (#93, 51:47); leaves the zero list",
}

def count_newvoc():
    def load(ns):
        d = {}
        for p in sorted(glob.glob(os.path.join(BASE, 'transcripts', '[0-9][0-9][0-9]_*.txt'))):
            n = int(os.path.basename(p)[:3])
            if n not in ns: continue
            segs = []
            for line in open(p, encoding='utf-8', errors='replace'):
                if SEG.match(line): segs.append(line.strip())
            d[n] = segs
        return d
    F75, F102, F27 = load(S75), load(S102), load(S27)
    out = {}
    for label, pat in NEWVOC.items():
        rx = re.compile(pat, re.I)
        def cnt(files):
            per = {n: sum(1 for s in segs if rx.search(s)) for n, segs in files.items()}
            per = {n: h for n, h in per.items() if h}
            return sum(per.values()), len(per), per
        h75, f75, _ = cnt(F75); h102, f102, _ = cnt(F102); h27, f27, per27 = cnt(F27)
        out[label] = dict(hits75=h75, files75=f75, hits102=h102, files102=f102,
                          delta27=h27, files27=f27, per_file27={str(k): v for k, v in per27.items()})
    return out

NEWV = count_newvoc()
# sanity: every new-vocab term's delta must equal hits102 - hits75
for k, v in NEWV.items():
    assert v['hits102'] - v['hits75'] == v['delta27'], (k, v)

# regenerate the four v3.0 tables
HDR = '| Term | Files | Hits | v3.0 | Delta | Concentration |'
text, n_people, miss1 = regen_table(text, '### People (names the channel returns to)', HDR)
text, n_places, miss2 = regen_table(text, '### Places and peoples', HDR)
text, n_topics, miss3 = regen_table(text, '### Topics and objects', HDR)
text, n_newvoc, miss4 = regen_table(text, '### New vocabulary of the #57–#80 arc (first counted in v3.0)', HDR)
assert not (miss1 or miss2 or miss3 or miss4), (miss1, miss2, miss3, miss4)

# new table: New vocabulary of the #81-#107 arc (insert after the #57-#80 table)
rows = []
for label, pat in NEWVOC.items():
    v = NEWV[label]
    conc = NEWVOC_CONC[label]
    rows.append(f"| {label} | {fmt(v['files102'])} | {fmt(v['hits102'])} | {fmt(v['hits75'])} | {fdelta(v['delta27'])} | {conc} |")
new_table = (
 "### New vocabulary of the #81–#107 arc (first counted in v4.0)\n"
 "Terms counted for the first time in v4.0, by direct grep over the 102 files (patterns in the Method note below). 'v3.0' is the 75-file hits; 'Delta' is the contribution of #81–#107 alone. Terms with a v3.0 count are not new to the series — they are new to the tables. Patterns: Harrison `harrison`; Moroni `moroni`; Harmonics `harmonic`; Glaciation `glaciation`; Garland `garland`; Wabash `wabash`; Glaciers `glacier`; Chickasaw `chickasaw`; Tippecanoe `tippecanoe`; Delaware `delaware`; Kiva `\\bkiva\\b`; Taha `\\btaha\\b`; Kamehameha `kamehameha`; Indianapolis `indianapolis`; Philippine `philippine`; Shawnee `shawnee`; Gomorrah `gomorrah`; Impersonal `impersonal`; Morgan `morgan`; Orleans `orleans`; Danville `danville`; Davida `davida`; Lazar `lazar` (covers Lazar/Lazarus/Eleazar); Pizarro `pizarro`; Karakawa `karakawa|karanka`; Mercurius `mercurius`; Maroney `maroney`; Amora `\\bamora\\b`; Gamora `gamora`; Muskogee `muskogee`; Androgyny `androgyny`; Kawada `kawada`; Hibernation `hibernation`; Slytherin `slytherin`; Obi-Wan `obi-wan|obi wan`; Mitochondria `mitochondri`; Tacoma `tacoma`; Kumsay `kumsay`; Tupac `tupac`; Amaru `amaru`; Algiers `algiers`; Cathayan `cathayan`; Black Saracen `black saracen`; Mormon `\\bmormon\\b`; Nephi `nephi`; Nephite `nephite`; Tecumseh `tecumseh`; Pushmataha `pushmataha|push my taha`; Ishmael `ishmael`; Jaredite `jaredite`; Golden plates `golden plates`; Ice age `ice age`; Little Ice Age `little ice age`; Mecca `\\bmecca\\b`; Necronomicon `necronomicon`; Mad Arab `mad arab`; Harry Potter `harry potter`; Thoth `\\bthoth\\b`; Emerald Tablets `emerald tablets`; Baphomet `baphomet`; Tusayan `tusaya` (matches 'Tusaya' and 'Tusayan'); G'birah `g'birah|gabera|gabriela`; Nehushta `nehushta|nahushta`; Sodom `sodom`; Dragon Ball `dragon ball`; Joktan `joktan|jocktan`; Yucatan `yucatan`; Cibola `cibola`; Solstice `solstice`; Mosque `mosque`; Armageddon `armageddon`; Kumisi `kumisi`; Gurkhan `gurkhan`.\n"
 + HDR + "\n|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n"
)
anchor = "### Absent from the spoken transcripts (0 hits in all 75)"
assert anchor in text
text = text.replace(anchor, new_table + "\n" + anchor, 1)

print(f"tables regenerated: People {n_people}, Places {n_places}, Topics {n_topics}, NewVoc57-80 {n_newvoc}, NewVoc81-107 {len(rows)}")
open('/tmp/build_v4_part1.txt', 'w').write(text)
print("part 1 text saved to /tmp/build_v4_part1.txt")
