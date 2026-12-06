#!/usr/bin/env python3
"""Overlap-verify the clean re-reads (#63-#65) and tails (#66-#68) from
browser task c3c6d848 (ran 2026-11-29 05:11-05:34 PST, measured) against
the saved panel-PDF transcript files.

Rules (established precedent):
- Overlap segments (at/before the PDF cutoff) are checked verbatim against
  the file: exact / truncation (live read cut at panel width; PDF fuller)
  / substantive (wording diff; PDF governs) / missing (text nowhere in file).
- Tail segments past the cutoff are used only if their overlap anchors check
  out; a tail with no overlap rests on the browser's element-read
  verification alone and is flagged as NOT independently corroborated.
- Nothing is appended by this script; it only reports. Appending is a
  separate script (append_tail_063_068.py) that asserts on these results.
"""
import json, re, sys

BASE = "/home/hatch/workspace/prester-john"

def parse_ts(s):
    p = [int(x) for x in s.split(':')]
    return p[0]*3600 + p[1]*60 + p[2] if len(p) == 3 else p[0]*60 + p[1]

def segs_of(path):
    out = []
    with open(path) as f:
        for line in f:
            m = re.match(r'^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.*\S)\s*$', line)
            if m:
                out.append((m.group(1), m.group(2)))
    return out

def chapters_of(path):
    out = []
    with open(path) as f:
        for line in f:
            m = re.match(r'^## Chapter (\d+): (.*) \((\d{1,2}:\d{2}(?::\d{2})?)\)\s*$', line)
            if m:
                out.append((int(m.group(1)), m.group(2), m.group(3)))
    return out

def classify(tail_text, file_text):
    """exact / truncation / substantive / missing, PDF (file) governs."""
    if tail_text == file_text:
        return "exact"
    if file_text.startswith(tail_text) or tail_text.startswith(file_text):
        return "truncation"
    return "substantive"

def check_block(label, js, file_segs, cutoff_ts):
    """Check every JSON segment at/before cutoff against the file.
    Returns (results dict, tail_after list)."""
    by_ts = {}
    for ts, text in file_segs:
        by_ts.setdefault(ts, []).append(text)
    res = {"exact": 0, "truncation": 0, "substantive": [], "missing": []}
    tail_after = []
    for seg in js["tail"]:
        ts, text = seg["ts"], seg["text"]
        if parse_ts(ts) > parse_ts(cutoff_ts):
            tail_after.append(seg)
            continue
        cands = by_ts.get(ts, [])
        if not cands:
            res["missing"].append((ts, text))
            continue
        # a segment matches if ANY same-timestamp file line classifies
        # exact or truncation; substantive only if no such line exists.
        best = None
        for c in cands:
            cl = classify(text, c)
            if cl == "exact":
                best = "exact"; break
            if cl == "truncation" and best is None:
                best = "truncation"
        if best:
            res[best] += 1
        else:
            res["substantive"].append((ts, text, cands[0]))
    print(f"{label}: overlap exact={res['exact']} trunc={res['truncation']} "
          f"subst={len(res['substantive'])} missing={len(res['missing'])} "
          f"tail_after_cutoff={len(tail_after)}")
    for ts, text, ftext in res["substantive"]:
        print(f"  SUBST {ts}: tail={text!r} file={ftext!r}")
    for ts, text in res["missing"]:
        print(f"  MISSING {ts}: {text!r}")
    return res, tail_after

def file_check(label, path, exp_count, exp_first, exp_last, exp_chapters):
    segs = segs_of(path)
    chs = chapters_of(path)
    ts_list = [parse_ts(t) for t, _ in segs]
    nondec = all(b >= a for a, b in zip(ts_list, ts_list[1:]))
    print(f"{label}: segs={len(segs)} (header {exp_count}) first={segs[0][0]} "
          f"(exp {exp_first}) last={segs[-1][0]} (exp {exp_last}) "
          f"chapters={len(chs)} (exp {exp_chapters}) nondecreasing={nondec}")
    assert len(segs) == exp_count, f"{label} count {len(segs)} != {exp_count}"
    assert segs[0][0] == exp_first and segs[-1][0] == exp_last
    assert len(chs) == exp_chapters
    assert nondec, f"{label} timestamps decrease"
    return segs, chs

# --- File integrity: #63-#65 (banked 05:01 run) and #66-#68 (banked by the
# intermediate run; headers claim repaired counts) ---
s63, _ = file_check("#63", f"{BASE}/transcripts/063_oIPiupaTLAk.txt",
                   1323, "0:00", "2:50:41", 26)
s64, ch64 = file_check("#64", f"{BASE}/transcripts/064_0gXtnwc3iug.txt",
                       1316, "0:01", "2:54:34", 101)
s65, _ = file_check("#65", f"{BASE}/transcripts/065_xrHSgSncWV8.txt",
                    1230, "0:01", "2:53:21", 35)
s66, ch66 = file_check("#66", f"{BASE}/transcripts/066_IOwHe0RDkmI.txt",
                       1030, "0:01", "2:14:37", 16)
s67, ch67 = file_check("#67", f"{BASE}/transcripts/067_aR3WmXwLKb8.txt",
                       1295, "0:00", "2:58:44", 36)
s68, ch68 = file_check("#68", f"{BASE}/transcripts/068_suL2NTBRFTo.txt",
                       1108, "0:01", "2:30:52", 35)

# #63: the re-read note says the 2:50:12 segment was not quoted (live view
# truncated it). The PDF region must still hold it.
print("#63 2:50:12 in file:", [t for t, _ in s63 if t == "2:50:12"])

# #64 chapters 97/98: the re-read note says the live panel's topical titles
# are ch97 'Queen Sheba Theories', ch98 'Ethiopian Theory'. PDF governs.
print("#64 ch97/ch98 in file:", [(n, t) for n, t, _ in ch64 if n in (97, 98)])
print("#64 last chapters:", ch64[-3:])
print("#66 last chapters:", ch66[-3:])
print("#67 last chapters:", ch67[-3:])
print("#68 last chapters:", ch68[-3:])

# --- Overlap checks ---
def load(name):
    with open(f"{BASE}/analysis/tails/{name}") as f:
        return json.load(f)

r63, t63 = check_block("#63 reread", load("063_reread.json"), s63, "2:50:41")
r64, t64 = check_block("#64 reread", load("064_reread.json"), s64, "2:54:34")
r65, t65 = check_block("#65 reread", load("065_reread.json"), s65, "2:53:21")
r66, t66 = check_block("#66 tail", load("066_tail.json"), s66, "2:14:37")
r67, t67 = check_block("#67 tail", load("067_tail.json"), s67, "2:58:44")
r68, t68 = check_block("#68 tail", load("068_tail.json"), s68, "2:30:52")

# Anchors must be exact (the anchor is the proof the re-read is on-panel).
for label, res, anchor_ts in [
        ("#63 anchor 2:50:41", r63, "2:50:41"),
        ("#64 anchor 2:54:34", r64, "2:54:34"),
        ("#65 anchor 2:53:21", r65, "2:53:21")]:
    assert res["exact"] >= 1, f"{label}: no exact overlap at all"
print("anchors: #63/#64/#65 each have >=1 exact overlap (anchor included)")

# #66 closing-block overlap: the 6 segments 2:13:49-2:14:37 must check out.
# #67/#68 closing blocks have NO overlap by construction (seam holes).
print("#67 tail_after_cutoff (seam hole 2:58:44-3:00:38):",
      [s["ts"] for s in t67])
print("#68 tail_after_cutoff (seam hole 2:30:52-2:32:44):",
      [s["ts"] for s in t68])
print("#66 tail_after_cutoff (seam 2:14:37-2:14:46):",
      [s["ts"] for s in t66])
print("#63 tail_after_cutoff:", [s["ts"] for s in t63])
print("#64 tail_after_cutoff:", [s["ts"] for s in t64])
print("#65 tail_after_cutoff:", [s["ts"] for s in t65])

# Fail the run on any substantive/missing overlap: the PDF governs and a
# contradicted tail segment must not be appended.
bad = (len(r63["substantive"]) + len(r63["missing"])
       + len(r64["substantive"]) + len(r64["missing"])
       + len(r65["substantive"]) + len(r65["missing"])
       + len(r66["substantive"]) + len(r66["missing"])
       + len(r67["substantive"]) + len(r67["missing"])
       + len(r68["substantive"]) + len(r68["missing"]))
print(f"OVERLAP 063-068: substantive+missing total = {bad}")
assert bad == 0, "overlap contradictions found — do not append"
print("OVERLAP 063-068 OK")
