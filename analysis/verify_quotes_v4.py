#!/usr/bin/env python3
"""Verify every NEW quoted citation planned for COMPOUND v4.0 verbatim
against the transcript file it cites (timestamp + file + line).
Method: find the segment line starting with the cited timestamp, take
that line + the next 2 segment lines, normalize (lowercase, strip
punctuation, collapse whitespace) and check the normalized quote is a
substring. A PASS means the quote is verbatim in the file at that
timestamp (cross-segment spans allowed, up to 3 segments).
Run: python3 analysis/verify_quotes_v4.py  (from ~/workspace/prester-john)
"""
import glob, os, re, sys

SEG = re.compile(r'^(\d+:\d{2}(?::\d{2})?)\s+(.*)$')

def files():
    d = {}
    for p in sorted(glob.glob('transcripts/[0-9][0-9][0-9]_*.txt')):
        d[int(os.path.basename(p)[:3])] = p
    return d

def norm(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()

# (video, timestamp, quote-as-planned-in-draft)
QUOTES = [
 (81, "1:28:21", "the black saracens who are also called ethiopians"),
 (81, "1:23:31", "black cathayans"),
 (84, "0:00", "where's china china is a person"),
 (84, "1:29:20", "the kum is the qum"),
 (82, "37:25", "vs smirnoff in 1883 noted that genghis khan is depicted as a black man right"),
 (82, "1:42:10", "moshe would also be a prester job priest king right he's the king of kush for 40 years in the book of jashar king of kush"),
 (82, "1:44:57", "whether it's david or davida it's still the title"),
 (83, "4:17:48", "so lady hannah is lady rusadan oh gee rusadan and these are davidas"),
 (86, "0:00", "obi-wan kanobi ob"),
 (86, "0:08", "meaning a ruler heyo be a central building in an ebo"),
 (87, "1:44:08", "louise is the mother of william henry harrison principal chief of the choctaw nation"),
 (87, "1:45:17", "president william henry harrison"),
 (89, "1:00:10", "was this william henry harrison principal chief of the choctaw right"),
 (91, "0:02", "these treaties cause an ice age these treaties cause an ice age"),
 (91, "52:17", "these confessions peter parder partner states in his 1987 book the knights templar and their myth quote in the"),
 (91, "1:05:13", "these harmonics is 440 hertz the slave vibration that thoth put on them in the emerald tablets making him making them cower at his feet"),
 (92, "46:15", "genghis khan became khan by going to war with the khan press the job in 1202"),
 (93, "1:56:47", "sodom and gomorrah was destroyed by two dragons"),
 (93, "1:56:55", "the real name is amor it's not gamora it's amor like the amorites"),
 (95, "1:28:29", "bombing of sodom and gomorrah amora by dragon fire"),
 (96, "3:21", "appears you know in this investigation things are appearing that the same as the christian anti-christ is king david"),
 (96, "15:23", "moroni according to the book of mormon was the last nephite prophet"),
 (96, "19:48", "moroni shares a name with captain maroney a much earlier book of mormon figure"),
 (96, "25:09", "sheba is shambhala or the land of shabbat shambhala is literally the son of jocton"),
 (96, "4:17:44", "recently i was researching the origin of salazar slytherin's background and name and where he might have come from and he existed as a real historical figure while re-reading the harry potter books i realized that salazar slytherin's name sounded somewhat arabic"),
 (97, "1:33:40", "can't make this stuff up harry potter books man salazar slytherin"),
 (98, "3:14:13", "i mean a little more this ice age a great catastrophe occurred in the southern hemisphere 1530 a.d which changed the hemisphere"),
 (98, "3:21:22", "as we have already proven correct in my previous blog post the americas is atlantis"),
 (99, "2:38:26", "created by the anunnaki aka nephilim being that this is the new or northwest of maxim"),
 (99, "7:18", "the grand khan david himself khan of mount zion"),
 (99, "36:35", "ishmaelite arabs were originally of non-arab stock"),
 (99, "42:21", "koba is habba or heber habor or hive"),
 (100, "14:13", "algiers is located near the mouth of the mississippi river oh you mean like the nile river"),
 (100, "3:12:13", "the people of kiva eber"),
 (101, "5:09", "rare book dealer wilford voynich in 1912 although mentions of it date back to the 1600s"),
 (101, "5:18", "it's called the void because wilford voynich"),
 (102, "0:07", "dragons dragons on the wall we did it again"),
 (102, "0:28", "contributing with investigation with recon welcome to the 100th"),
 (102, "0:36", "installment of the presta john investigation"),
 (102, "4:15:20", "later known as the angel moroni or the dragon who presented the golden plates to joseph smith"),
 (102, "4:11:06", "captain maroney is this important nephite military commander who lived during the 1st century bc"),
 (102, "4:11:45", "the nephites are one of four groups to have settled in the ancient americas"),
 (102, "5:34:58", "shambhala is sheba the daughter of sheba is the daughter of"),
 (102, "5:40:24", "for the fountain of youth 562 years old and going strong they said"),
 (102, "46:21", "they made chris prester from a hebrew king david to a christian"),
 (102, "44:36", "emperor of ethiopia of the land of presterjam"),
 (102, "2:32:46", "all hope of a noble image of the negro to counter the one that was coming with growing force out of west"),
 (102, "5:10:00", "qumran was not christian"),
 (103, "24:30", "from kazaar to lazar to eleazar"),
 (103, "2:28:38", "hannah right rajah raja jataram first presta talking to voynich manuscript"),
 (103, "4:02", "of the 27th episode talk about it like yeah i know man apparently there was a missing 27 and"),
 (103, "4:42", "didn't skip 27. you know that's crazy i didn't go for 26 but we did give a supplement 27 but it wasn't the og27"),
 (104, "5:02", "will david come back reincarnated or did david ever leave you know someone"),
 (104, "4:17", "is khan dai we gonna return is khan daiwei gonna rise again"),
 (104, "1:37:42", "johnny the baptist is a symbol of president john and the fountain of youth where his entire tribe has taken six baths and turned back to the age of 32"),
 (104, "1:36:40", "the mormons are hijacking in today but they ain't telling nobody that their jesus christ"),
 (104, "1:58:45", "even in the qumran text some of this they don't even know if it came from david or moses it's called apocrypha"),
 (105, "1:07:44", "these are kapox like tupac attackra over here tupac attack this is where pockets flow from"),
 (105, "1:15:08", "1533 francisco pizarro"),
 (105, "1:41:46", "tupac amaru a legitimate son"),
 (105, "2:29:24", "uh andrew toma i believe he's the author shambhala oh"),
 (105, "2:41:31", "the order of the templar or the temple was founded 11 18 11 84"),
 (106, "2:29", "the title of david was stolen on so many occasions"),
 (106, "9:14", "a true david a true davida"),
 (107, "11:58", "on a killian flow because kelly it is the second son of king david with abigail"),
 (107, "1:29:50", "nebuchadnezzar just means nebo"),
 (107, "1:57:56", "daniel was put into captivity through uh nebuchadnezzar or genghis khan"),
 (107, "2:40:49", "the kyber its region is wealthy the kivara"),
 (107, "2:57:28", "where they just found the copper color and the copper is the cable and the kyber is the evil"),
 (107, "2:13:39", "indiana walking around a giant cube ishmael was a mcgrady"),
 (88, "1:32:55", "fourteen hundred what tommy delaware's right these delaware moors right"),
 (87, "4:54", "phoenix and ferb is taking place in danville"),
 (87, "2:29:59", "we got two strikes"),
 (91, "2:07:34", "this is prester89 we're just putting together the investigation throughout all these years over six years of dropping the drop"),
 (97, "2:31:09", "the 95th installment of the presidential investigation"),
 (82, "0:10", "on our way to preston john 100"),
 (95, "1:46:36", "the mormon settled in 1847 on their promised land or our promised land"),
 (97, "1:05:57", "we're seeing these characters you know overlapping now man we overlapping the book of mormon with antarctica"),
 (96, "1:19:11", "who directed joseph smith to the location of the berry golden plates in 1820s"),
 (96, "1:32:25", "maroney was resurrected like jc"),
 (85, "1:57:40", "mecca over here near indianapolis"),
 (86, "52:57", "muskogee muscovy my skull"),
 (88, "46:06", "harmonics cube"),
 (93, "2:45", "ghana was orphaned at a young age and brought up by king david"),
 (94, "14:53", "the khan who is joktan is katana"),
 (94, "36:20", "genghis khan did with president john's daughters right intermarried them"),
 (88, "1:06:57", "james fenimore's cooper's 1872"),
 (86, "1:23:41", "indiana university press"),
 (93, "51:47", "garkin gurkhan"),
 (92, "0:02", "there wasn't no cap on antarctica's chest"),
 (90, "2:53:25", "big flood going back 19 000 years"),
 (100, "27:25", "i'm just talking algae things to do hop on a ferry and head to old algiers"),
 (101, "2:53:10", "12 000 year old lost city off new orleans coast"),
 (98, "1:32:30", "emerald tablets"),
 (93, "1:48:47", "emerald tablets"),
 (103, "1:27:52", "genghis khan invades preston john 1202"),
 (105, "1:16:04", "did pizarro find empty incan city instead of conquered"),
 (106, "1:40:59", "jamuka flow"),
 (96, "4:39:00", "wolfram von etchenbach"),
 (105, "2:41:37", "troubadour in the night templar wolf friend bun etchingbot wrote his tutorial"),
 (102, "1:10", "this manuscript is in yale university the authorian joffrey monmouth"),
 (102, "9:28", "david e david ben yahooda"),
 (102, "4:48:05", "and she gives birth to more lady dragons rusadan of georgia"),
 (102, "4:49:15", "rusadan bragatini the mor braggington"),
 (104, "6:06", "davida hey shout out to all my david shout out to all my davies or darwin"),
 (88, "16:36", "the queen was known as davida"),
 (88, "10:11", "davidic amazon queen"),
 (82, "27:49", "queen of tahamah"),
 (85, "21:40", "harmonic mountains morocco"),
 (87, "0:09", "holy mountain of harmonix"),
 (84, "2:18:14", "the black saracens who are also called ethiopians"),
 (101, "3:24:32", "the black saracens who are also called ethiopians"),
 (99, "2:30:37", "atlantis atlanta"),
 (86, "1:00:05", "tecumseh's mother was born in the state of alabama and was a creek ending by birth"),
 (99, "40:01", "it was possible that they fled to where jiddah island and koba c-h-o-b-a-h"),
 (99, "41:09", "ah which is koba c-h-o-b-a-h so again they put the c's on it sometimes"),
 (90, "42:18", "david r. m. beck"),
 (91, "16:06", "george jones"),
 (102, "21:22", "mud flood flow you know what i'm saying my father's daughter i'm actually from algiers louisiana"),
]

def main():
    F = files()
    npass = nfail = 0
    fails = []
    for (n, ts, q) in QUOTES:
        p = F[n]
        lines = open(p, encoding='utf-8', errors='replace').read().splitlines()
        segs = []
        for i, line in enumerate(lines):
            m = SEG.match(line)
            if m: segs.append((i, m.group(1), m.group(2)))
        # find segment with this timestamp
        idx = None
        for j, (i, t, txt) in enumerate(segs):
            if t == ts:
                idx = j; break
        if idx is None:
            print(f"FAIL #{n} {ts}: NO SEGMENT at that timestamp | quote: {q!r}")
            nfail += 1; fails.append((n, ts, q, 'no-segment')); continue
        window = " ".join(txt for (_, _, txt) in segs[idx:idx+3])
        if norm(q) in norm(window):
            npass += 1
        else:
            nfail += 1; fails.append((n, ts, q, window))
            print(f"FAIL #{n} {ts}: quote not found in 3-segment window")
            print(f"  quote: {q!r}")
            for (i, t, txt) in segs[idx:idx+3]:
                print(f"  actual {t}: {txt!r}")
    print(f"\n=== {npass} PASS / {nfail} FAIL / {len(QUOTES)} total ===")
    return fails

if __name__ == '__main__':
    main()
