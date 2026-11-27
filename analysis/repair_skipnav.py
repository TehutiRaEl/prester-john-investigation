#!/usr/bin/env python3
"""Repair Skip/navigation UI-token contamination in built transcripts.

The YouTube transcript panel contains a floating 'Skip navigation'
accessibility link. pdftotext -layout interleaves its two words into the
panel text in three layouts (verified against the raw pdftotext output):

  X: 'TS_A <text1>' / 'Skip <text2>' / 'navigation' / 'TS_B' (bare)
     -> seg A = text1 + text2 ; seg B text NOT in print (placeholder)
  Y: 'TS_A <text1>' / 'TS_B' (bare) / 'Skip <text2>' / 'navigation' / [more text2]
     -> seg A = text1 ; seg B = text2 (+ continuation after 'navigation')
  M: embedded timestamp mid-line: 'TS_A <text1> Skip <textB> navigation TS_B'
     or 'TS_A <text1> <TS_B>navigation <textB>' -> split into two segments.

Genuine speech is preserved: #010 'navigation barrier' and #012
'Henry the Navigator' are real caption words, NOT the UI token.
Placeholders use the literal text '[segment text not captured in panel print]'.
Every repair below is keyed on the exact current line and asserted.
"""
import re, sys

PLACEHOLDER = "[segment text not captured in panel print]"

# (filename, old_line_exact, [new lines])
REPAIRS = [
 # --- #006 ---
 ("006_AqnZ6lcG1mY.txt",
  "1:14:14 despised them and held them in check and thus the act of 1871 was passed in essence this Act formed the corporation 1:14:23 Skip known as the United stat States note the capitalization because it is important this Corporation owned by Foreign navigation interests moved right in and shoved the",
  ["1:14:14 despised them and held them in check and thus the act of 1871 was passed in essence this Act formed the corporation",
   "1:14:23 known as the United stat States note the capitalization because it is important this Corporation owned by Foreign interests moved right in and shoved the"]),
 # --- #007 ---
 ("007_k4ZPjIScjiE.txt",
  "1:02:31 prestor John being subjugated in this particular period so far as it is known 1:02:39 Skip Kahan ended his days in Ethiopia he too was a living symbol a living symbol of the navigation demystification of",
  ["1:02:31 prestor John being subjugated in this particular period so far as it is known",
   "1:02:39 Kahan ended his days in Ethiopia he too was a living symbol a living symbol of the demystification of"]),
 # --- #008 ---
 ("008_16G_se-EqBo.txt",
  "6:54 the King was currently stuck on the other side of the Tigress river which had swollen and was impassible he had been there for several years waiting to get across the river and ultimately had decided to return home the king's name was preser John now if that tale sounds a bit anticlimactic 7:03navigation Skip",
  ["6:54 the King was currently stuck on the other side of the Tigress river which had swollen and was impassible he had been there for several years waiting to get across the river and ultimately had decided to return home the king's name was preser John now if that tale sounds a bit anticlimactic",
   "7:03 " + PLACEHOLDER]),
 ("008_16G_se-EqBo.txt",
  "42:09 Atlantis you know and which at the end of this myth it's just you know nothing but brick braws 42:17 Skip for these people at the end of this it's just you know we have no idea we're just going to let it go anything that they allow just navigation",
  ["42:09 Atlantis you know and which at the end of this myth it's just you know nothing but brick braws",
   "42:17 for these people at the end of this it's just you know we have no idea we're just going to let it go anything that they allow just"]),
 ("008_16G_se-EqBo.txt",
  "1:21:33 children of Moses are surrounded by a river resembling a fortress because it contains these stones and sad is this Skip play play we're just talking about the Sabbath River all right so you know you navigation 1:21:40",
  ["1:21:33 children of Moses are surrounded by a river resembling a fortress because it contains these stones and sad is this play play we're just talking about the Sabbath River all right so you know you",
   "1:21:40 " + PLACEHOLDER]),
 # --- #009 ---
 ("009_T-4kKMhmMJo.txt",
  "7:19 were to meet at Cairo so each man went his lonely way Alonso de paa's uh wonderings never will be known whether Skip he reached Ethiopia after all and what befell him there are no records to tell we only hear that he got back to Cairo 7:28navigation",
  ["7:19 were to meet at Cairo so each man went his lonely way Alonso de paa's uh wonderings never will be known whether he reached Ethiopia after all and what befell him there are no records to tell we only hear that he got back to Cairo",
   "7:28 " + PLACEHOLDER]),
 ("009_T-4kKMhmMJo.txt",
  "1:10:25 drop you can send me your songs if you want to hear me 432 you can send me your joints if you want us to feature them on your site and if you want just to send Skip the drop in send the drop in you can send it also to drop Nation at 432 to drop if you got something to you know dig on this navigation 1:10:34 if you don't want to put it",
  ["1:10:25 drop you can send me your songs if you want to hear me 432 you can send me your joints if you want us to feature them on your site and if you want just to send the drop in send the drop in you can send it also to drop Nation at 432 to drop if you got something to you know dig on this",
   "1:10:34 if you don't want to put it"]),
 ("009_T-4kKMhmMJo.txt",
  "1:14:35 900s after the 900s you have your letter from this King David all Skip right okay who's pror John packs of Fame got the drop navigation 1:14:46",
  ["1:14:35 900s after the 900s you have your letter from this King David all right okay who's pror John packs of Fame got the drop",
   "1:14:46 " + PLACEHOLDER]),
 # --- #010 ---
 ("010_Zu2twUfP2yQ.txt",
  "7:36 300 on most of that by the way is from 900 off I mean I played this so much that Skip 7:46navigation you know where we're getting at and there's another video that we'll you know get back to with the Russian",
  ["7:36 300 on most of that by the way is from 900 off I mean I played this so much that",
   "7:46 you know where we're getting at and there's another video that we'll you know get back to with the Russian"]),
 ("010_Zu2twUfP2yQ.txt",
  "1:31:32 at the time in Arabia And Trades Arts crafts two or three centuries before the Christian era they succeeded in forming the kingdom the capital was oxum the Skip seites shemites Israel who settled in upper middle and lower abisinia Ethiopia navigation 1:31:40",
  ["1:31:32 at the time in Arabia And Trades Arts crafts two or three centuries before the Christian era they succeeded in forming the kingdom the capital was oxum the seites shemites Israel who settled in upper middle and lower abisinia Ethiopia",
   "1:31:40 " + PLACEHOLDER]),
 ("010_Zu2twUfP2yQ.txt",
  "1:44:09 press shout out to nitv news subscribe from to protest against the treatment of Skip Aboriginal and Tor stra Islander the first nation's women of Australia ceremonial warp for Freedom will set off navigation 1:44:18",
  ["1:44:09 press shout out to nitv news subscribe from to protest against the treatment of Aboriginal and Tor stra Islander the first nation's women of Australia ceremonial warp for Freedom will set off",
   "1:44:18 " + PLACEHOLDER]),
 # --- #011 ---
 ("011_SftDmavqKXY.txt",
  "7:00 don't think what you think of an Indian today that'll be like thinking of an American or a European when you know those people Skip that navigation",
  ["7:00 don't think what you think of an Indian today that'll be like thinking of an American or a European when you know those people that"]),
 ("011_SftDmavqKXY.txt",
  "19:58 they the same person is Brahman a hijack is Abraham a hijack what's going Skip on right so you know right now I would tend to say that you know we need to surf the navigation 20:06",
  ["19:58 they the same person is Brahman a hijack is Abraham a hijack what's going on right so you know right now I would tend to say that you know we need to surf the",
   "20:06 " + PLACEHOLDER]),
 ("011_SftDmavqKXY.txt",
  "1:36:12 us that the language is a hebreo Georgian now we looked up David slin and Skip and all these uh uh Georgian you know what I'm saying and uh uh brani you know what I'm saying Kings and navigation 1:36:19",
  ["1:36:12 us that the language is a hebreo Georgian now we looked up David slin and and all these uh uh Georgian you know what I'm saying and uh uh brani you know what I'm saying Kings and",
   "1:36:19 " + PLACEHOLDER]),
 # --- #012 ---
 ("012_5ffL70ATPAM.txt",
  "6:47 press John now let's look at this in the 15th century Italy was the center or Rome right was the center of the Skip crossroads of trade between East and West the Portuguese under the guidance of hen the Navigator all right so the 15th 6:55navigation century we're talking about the",
  ["6:47 press John now let's look at this in the 15th century Italy was the center or Rome right was the center of the crossroads of trade between East and West the Portuguese under the guidance of hen the Navigator all right so the 15th",
   "6:55 century we're talking about the"]),
 ("012_5ffL70ATPAM.txt",
  "42:29 occupied the ends of the Earth between the ocean and The Realm of Skip Darkness okay let's keep going so when we hear these three indias and this press of the navigation 42:41",
  ["42:29 occupied the ends of the Earth between the ocean and The Realm of Darkness okay let's keep going so when we hear these three indias and this press of the",
   "42:41 " + PLACEHOLDER]),
 ("012_5ffL70ATPAM.txt",
  "1:10:27 with Solomon you know we might still get some of this cuz I want to lead it Skip into this little conversation here the history of Ethiopia Nubia and navigation 1:10:37",
  ["1:10:27 with Solomon you know we might still get some of this cuz I want to lead it into this little conversation here the history of Ethiopia Nubia and",
   "1:10:37 " + PLACEHOLDER]),
 ("012_5ffL70ATPAM.txt",
  "1:45:32 child or rather not born in that period the 70 might have pronounced him a giant as well as a huntsman they have Skip translated that Hebrew word K which generally signifies strong Mighty by the word Giant and idea that we imagine navigation 1:45:41",
  ["1:45:32 child or rather not born in that period the 70 might have pronounced him a giant as well as a huntsman they have",
   "1:45:41 translated that Hebrew word K which generally signifies strong Mighty by the word Giant and idea that we imagine"]),
 # --- #013 ---
 ("013_jjfVokGNLaw.txt",
  "57:17 take this for granted at all as a matter of fact it's a fair assumption that many ancient writings were had a sort of moralistic purpose Skip they were much more navigation",
  ["57:17 take this for granted at all as a matter of fact it's a fair assumption that many ancient writings were had a sort of moralistic purpose they were much more"]),
 ("013_jjfVokGNLaw.txt",
  "1:00:39 everything of this kind that we here because we don't know what what the the veracity of The Chronicles is what the intention of The Chronicles was or even 1:00:47 Skip what the people really understood by it I don't think anybody is any position really to make a hypothesis you get a million navigation ideas occurring when you really",
  ["1:00:39 everything of this kind that we here because we don't know what what the the veracity of The Chronicles is what the intention of The Chronicles was or even",
   "1:00:47 what the people really understood by it I don't think anybody is any position really to make a hypothesis you get a million ideas occurring when you really"]),
 ("013_jjfVokGNLaw.txt",
  "1:08:19 [Music] Skip thisit first masks were drawn on the graph paper then scann images were transferred to a special navigation 1:08:20",
  ["1:08:19 [Music] thisit first masks were drawn on the graph paper then scann images were transferred to a special",
   "1:08:20 " + PLACEHOLDER]),
 ("013_jjfVokGNLaw.txt",
  "1:17:19 1,800 and instead of putting these accounts simultaneously on the time axis they arranged them in sequence that is one Skip afternavigation",
  ["1:17:19 1,800 and instead of putting these accounts simultaneously on the time axis they arranged them in sequence that is one after"]),
 ("013_jjfVokGNLaw.txt",
  "1:34:57 point is to the story all however the point is that to the story is that the letters of press John had several motifs in common andnavigation Skip the",
  ["1:34:57 point is to the story all however the point is that to the story is that the letters of press John had several motifs in common and the"]),
 ("013_jjfVokGNLaw.txt",
  "1:38:52 wished him to be from Africa but he is the Emperor of the three indias and here's the source here the Emperor of magic Empire of magic Magi Empire of Skip magic Magi what are we saying what are we saying I mean at the end of the day just navigation 1:39:01",
  ["1:38:52 wished him to be from Africa but he is the Emperor of the three indias and here's the source here the Emperor of magic Empire of magic Magi Empire of magic Magi what are we saying what are we saying I mean at the end of the day just",
   "1:39:01 " + PLACEHOLDER]),
]

def ts(s):
    p = s.split(":")
    return int(p[0]) * 3600 + int(p[1]) * 60 + int(p[2]) if len(p) == 3 else int(p[0]) * 60 + int(p[1])

def seg_lines(lines):
    out = []
    for l in lines:
        m = re.match(r"^(\d+:\d+:\d+|\d+:\d+) (.*)$", l)
        if m:
            out.append((m.group(1), m.group(2)))
    return out

def main():
    import os
    base = os.path.expanduser("~/workspace/prester-john/transcripts")
    by_file = {}
    for fn, old, new in REPAIRS:
        by_file.setdefault(fn, []).append((old, new))
    for fn, reps in sorted(by_file.items()):
        path = os.path.join(base, fn)
        text = open(path).read()
        lines = text.split("\n")
        added = 0
        for old, new in reps:
            n = lines.count(old)
            assert n == 1, f"{fn}: old line found {n}x (expected 1): {old[:60]}"
            i = lines.index(old)
            lines[i:i + 1] = new
            added += len(new) - 1
        # update header segment count (total and, where present, the PDF-portion count)
        for i, l in enumerate(lines):
            if l.startswith("segments:"):
                m = re.match(r"segments: (\d+)(.*)$", l)
                old_n = int(m.group(1))
                rest = m.group(2)
                m2 = re.search(r"\((\d+) verified from the saved panel PDF", rest)
                if m2:
                    rest = rest.replace(f"({m2.group(1)} verified from the saved panel PDF",
                                        f"({int(m2.group(1)) + added} verified from the saved panel PDF", 1)
                lines[i] = f"segments: {old_n + added}{rest}"
                print(f"{fn}: segments {old_n} -> {old_n + added}")
                break
        # insert repair note as a bullet under NOTES:
        note = (f"- Skip-navigation repair 2026-11-27: {len(reps)} panel line(s) cleaned — YouTube 'Skip navigation' "
                f"UI tokens stripped, merged segments split, and {sum(1 for _, nw in reps for x in nw if PLACEHOLDER in x)} "
                f"segment(s) whose text the panel print did not render marked '[segment text not captured in panel print]'. "
                f"Genuine caption words kept (e.g. 'navigation barrier'). Split/placeholder assignments verified against the raw pdftotext layout.")
        for i, l in enumerate(lines):
            if l.strip() == "NOTES:":
                lines.insert(i + 1, note)
                break
        open(path, "w").write("\n".join(lines))
        # verify
        lines = open(path).read().split("\n")
        segs = seg_lines(lines)
        assert all(ts(segs[i][0]) < ts(segs[i + 1][0]) for i in range(len(segs) - 1)), f"{fn}: timestamps not strictly increasing"
        assert len({s[0] for s in segs}) == len(segs), f"{fn}: duplicate timestamps"
        bad = [l for l in lines if ("Skip" in l or "navigation" in l) and "navigation barrier" not in l]
        print(f"{fn}: verified {len(segs)} segs, strictly increasing; remaining Skip/navigation lines: {len(bad)}")
        for b in bad:
            print("   REMAINING:", b[:120])
    print("OK — all repairs applied and verified.")

if __name__ == "__main__":
    main()
