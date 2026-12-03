#!/usr/bin/env python3
"""Overlap-verify the #69/#70/#71 tails and the #66/#67/#68 seam re-reads from
browser task 7235ea31 (ran 2026-11-29 06:07-06:23 PST, measured) against the
saved panel-PDF transcript files.

Rules (established precedent):
- Overlap segments (at/before the PDF cutoff) are checked verbatim against
  the file: exact / truncation (live read cut at panel width; PDF fuller)
  / substantive (wording diff; PDF governs) / missing (no segment at that ts).
- A tail segment containing a '[' truncation marker is compared on the text
  before the first '[' (prefix must match the file text's start).
- '[Music]' and '[__]' segments compare exactly (they are panel text, not
  truncation markers).
- Tail segments past the cutoff are used only if their overlap anchors check
  out; a tail with no good overlap rests on the browser's element-read
  verification alone and is flagged as NOT independently corroborated.
- A tail whose overlap region is substantively wrong is REJECTED in full;
  nothing from it is appended.
- Nothing is appended by this script; it only reports.
"""
import json, re

BASE = "/home/hatch/workspace/prester-john"

def parse_ts(s):
    p = [int(x) for x in s.split(':')]
    return p[0]*3600 + p[1]*60 + p[2] if len(p) == 3 else p[0]*60 + p[1]

def segs_of(path):
    out = {}
    with open(path) as f:
        for line in f:
            m = re.match(r'^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.*\S)\s*$', line)
            if m:
                out.setdefault(m.group(1), []).append(m.group(2))
    return out

def classify(tail_text, file_text):
    """exact / truncation / substantive. PDF (file) governs."""
    if tail_text == file_text:
        return "exact"
    if '[' in tail_text and tail_text not in ("[Music]", "[__]"):
        prefix = tail_text.split('[')[0].rstrip()
        if prefix and file_text.startswith(prefix):
            return "truncation"
        if not prefix:
            return "substantive"
    return "substantive"

def check_block(label, segments, file_segs):
    counts = {"exact": 0, "truncation": 0, "substantive": 0, "missing": 0}
    bad = []
    for s in segments:
        ts, text = s["ts"], s["text"]
        if ts not in file_segs:
            counts["missing"] += 1
            bad.append((ts, "missing", text[:60]))
            continue
        c = classify(text, file_segs[ts][0])
        counts[c] += 1
        if c in ("substantive",):
            bad.append((ts, c, text[:60] + " || PDF: " + file_segs[ts][0][:60]))
    print(f"{label}: {counts['exact']} exact + {counts['truncation']} trunc + "
          f"{counts['substantive']} subst + {counts['missing']} missing "
          f"(n={len(segments)})")
    for ts, kind, detail in bad:
        print(f"  {kind} {ts}: {detail}")
    return counts

def load(p):
    with open(p) as f:
        return json.load(f)

print("== #69 tail head vs built file (PDF region) ==")
j69 = load(f"{BASE}/analysis/tails/069_tail.json")
f69 = segs_of(f"{BASE}/transcripts/069_Nt3AYn1CXTs.txt")
check_block("#69 rejected_tail 1:40:01-1:43:53", j69["rejected_tail"], f69)

print("== #70 tail vs built file (PDF region 35:00-43:41) ==")
j70 = load(f"{BASE}/analysis/tails/070_tail.json")
f70 = segs_of(f"{BASE}/transcripts/070_tiNmEDHcJUg.txt")
overlap70 = [s for s in j70["tail"] if parse_ts(s["ts"]) <= parse_ts("43:41")]
check_block("#70 tail overlap 35:00-43:41", overlap70, f70)
tailonly70 = [s for s in j70["tail"] if parse_ts(s["ts"]) > parse_ts("43:41")]
print(f"#70 tail-only segments (past PDF cutoff 43:41): {len(tailonly70)} "
      f"{tailonly70[0]['ts']}-{tailonly70[-1]['ts']}")

print("== #71 rejected tail vs built file (PDF region) ==")
j71 = load(f"{BASE}/analysis/tails/071_tail.json")
f71 = segs_of(f"{BASE}/transcripts/071_bubO9u4H-kY.txt")
check_block("#71 rejected_tail end 3:20:21-3:24:34", j71["rejected_tail"], f71)
check_block("#71 spot_checks 3:12/3:17", j71["spot_checks_rejected"], f71)

print("== #66 seam vs banked file ==")
s66 = load(f"{BASE}/analysis/tails/066_seam.json")
f66 = segs_of(f"{BASE}/transcripts/066_IOwHe0RDkmI.txt")
check_block("#66 seam 2:14:00-2:16:42", s66["seam"], f66)

print("== #67 seam vs banked file ==")
s67 = load(f"{BASE}/analysis/tails/067_seam.json")
f67 = segs_of(f"{BASE}/transcripts/067_aR3WmXwLKb8.txt")
check_block("#67 seam anchor+closing 2:58:03-3:02:22", s67["seam"], f67)
new67 = [s for s in s67["seam"]
         if parse_ts("2:58:44") < parse_ts(s["ts"]) < parse_ts("3:00:38")]
print(f"#67 NEW seam segments to insert (2:58:53-3:00:29): {len(new67)}")

print("== #68 seam vs banked file ==")
s68 = load(f"{BASE}/analysis/tails/068_seam.json")
f68 = segs_of(f"{BASE}/transcripts/068_suL2NTBRFTo.txt")
check_block("#68 seam anchor+closing 2:30:04-2:34:03", s68["seam"], f68)
new68 = [s for s in s68["seam"]
         if parse_ts("2:30:52") < parse_ts(s["ts"]) < parse_ts("2:32:44")]
print(f"#68 NEW seam segments to insert (2:31:05-2:32:36): {len(new68)}")
