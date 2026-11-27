#!/usr/bin/env python3
"""Build the Prester John genealogy family tree from the staged files.

Single source of truth: the NODES and EDGES lists below, drawn ONLY from
analysis/genealogy/GENEALOGY.md, segments_index.md and COMPARE_CONTRAST.md
(35 full transcripts + 165 descriptions, 2026-11-27). Nothing is invented:
every edge carries its citation and its bias tag. Re-run to regenerate
FAMILY_TREE.md and tree.json when transcripts #41-169 land.

Outputs (in this directory):
  FAMILY_TREE.md  - Mermaid flowchart + full edge table
  tree.json       - machine-readable edges (plus node metadata)
GAPS.md is written separately (prose lists).
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

# id -> (label, class, note)
# classes: verified | claim | unverified | conflict | hub
NODES = {
    # --- Biblical / Davidic root ---
    "boaz": ("Boaz", "verified", "Ruth 4:21-22."),
    "david_king": ("King David of Israel (c. 1000 BC)", "verified", "Biblical king; the name the whole tree hangs on."),
    "solomon_king": ("Solomon, son of David", "verified", "Biblical king, 10th c. BC."),
    "sheba": ("Queen of Sheba", "claim", "Kebra Nagast tradition."),
    "menelik": ("Menelik I", "claim", "Son of Solomon and Sheba in the Kebra Nagast tradition."),
    "abyssinia_kings": ("Kings of Abyssinia / Ethiopia", "claim", "Said to descend from Solomon son of David."),
    "zerubbabel": ("Zerubbabel", "claim", "Named once as the bridge from David to the Exilarchs."),
    "aaron_b": ("Aaron", "verified", "Biblical."),
    "eleazar": ("Eleazar, son of Aaron", "verified", "Biblical."),
    "phinehas": ("Phinehas, grandson of Aaron", "verified", "Biblical."),
    "rechab": ("Rechab", "verified", "Biblical (Jeremiah 35)."),
    "jonadab": ("Jonadab, son of Rechab", "verified", "Biblical (Jeremiah 35)."),
    "sargon": ("Sargon of Akkad", "verified", "Historical."),
    "naram_sin": ("Naram-Sin, grandson of Sargon", "verified", "Historical."),
    "cush": ("Cush", "claim", "Genesis 10, as read by the host."),
    "havilah": ("Havilah, son of Cush", "claim", "Genesis 10, as read by the host; ASR garbled."),
    "magi": ("The Three Magi", "claim", "Prester John is claimed as their descendant."),
    "bagratid_david": ("David, 78th descendant (Bagratid claim)", "unverified", "78 generations claimed, none listed."),
    # --- Exilarch line (Babylon) ---
    "exilarch_office": ("The Exilarch (office, Babylon)", "verified", "Hereditary head of the Babylonian Jewish community, tracing descent from David. Definition verified; the chain as the host builds it is Channel claim."),
    "hezekiah": ("Hezekiah, last Exilarch (d. 1040)", "verified", "Wikipedia: last exilarch, tortured to death 1040."),
    "david10": ("David X, 'last Exilarch' (d. 1305)", "conflict", "Host calls him the last exilarch of his lineage to reign in Babylon in 1305 - 265 years after Hezekiah."),
    "solomon1_ex": ("Solomon I, Exilarch (king of Telmas)", "unverified", "Claimed son of Prester John."),
    "solomon2_ex": ("Solomon II, Babylonian Exilarch", "unverified", "Named by the host; no independent check in the record."),
    "makir": ("Makir, grandson of Solomon II", "unverified", "Named once by the host."),
    "hasdai6": ("Hasdai VI of Babylon", "unverified", "Claimed son of Prester John / David."),
    "david_nathan": ("David Nathan (second Exilarch line)", "unverified", "Named once; never placed (no father, son, or dates)."),
    "ben_david": ("Ben David (Exilarch claimant)", "unverified", "Competed with his brother for the post of exilarch."),
    "jacob": ("Jacob (married into the Exilarch family)", "unverified", "Named once by the host."),
    "hannah": ("Hannah, daughter of the Babylonian Exilarch", "unverified", "First wife of Prester John / Jadon, mother of Solomon I."),
    "exilarch_david_sain": ("Exilarch David Sain of Babylon", "conflict", "Claimed son of Rajadhiraja Chola II; the name is also part of the failed 'David VI Soslan' merge."),
    # --- Chola (South India) ---
    "rajaraja1": ("Rajaraja Chola I", "verified", "Historical Chola king."),
    "rajendra1": ("Rajendra Chola I", "verified", "Historical; son and successor of Rajaraja I."),
    "kulothunga1": ("Kulothunga Chola I", "verified", "Historical Chola king."),
    "kulothunga2": ("Kulothunga Chola II", "verified", "Historical Chola king, reigned 1133-1146."),
    "vikrama_chola": ("Vikrama Chola", "verified", "Historical Chola king, reigned 1118-1133; son of Kulothunga I, father of Kulothunga II and of Neriyudaiperumal."),
    "neriyudaiperumal": ("Neriyudaiperumal (Sangama Chola)", "verified", "Father of Rajadhiraja Chola II, per the Pallavarayanpettai inscription; per some historians a brother of Kulothunga II."),
    "sister_kulothunga": ("Sister of Kulothunga II (host's claim - unnamed)", "conflict", "The host's claim. CONTRADICTED by the Pallavarayanpettai inscription as reported on Wikipedia: Rajadhiraja II's father was Neriyudaiperumal (Sangama), grandson of Vikrama Chola - not a sister of Kulothunga II. The host misread 'maternal grandson of Vikrama Chola' as 'grandson through his mother of Kulothunga Chola II'. Kept as a fork - see CONFLICT_RESEARCH.md section 9."),
    "rajadhiraja2": ("Rajadhiraja Chola II (r. 1166-1178)", "verified", "Historical 12th-century Tamil king."),
    "son_david_chola": ("Son of Rajadhiraja II ('a David')", "unverified", "Claimed son; unnamed."),
    # --- Georgia / Tamar ---
    "bagrat2": ("Bagrat II of Georgia", "verified", "Historical Bagratid."),
    "bagrat3": ("Bagrat III of Georgia", "verified", "Historical; son of Gurgen II, grandson of Bagrat II."),
    "george1": ("George I of Georgia", "verified", "Historical; son of Bagrat III."),
    "david_soslan": ("David Soslan - MERGED NODE", "conflict", "ONE node carrying TWO claimed identities: Alan prince (Verified, Wikipedia) and Babylonian Exilarch (Channel claim). The merge fails - see GAPS A-1. Shown as one node deliberately so the merge is visible."),
    "tamar": ("Queen Tamar of Georgia", "verified", "Historical queen, r. 1184-1213."),
    "george4": ("George IV of Georgia", "verified", "Son of Tamar and David Soslan."),
    "rusudan_daughter": ("Rusudan, daughter of Tamar", "verified", "Historical; daughter of Tamar and David Soslan."),
    "rusudan_aunt": ("Rusudan, paternal aunt of Tamar", "verified", "Historical; daughter of Demetrius I."),
    "demetrius1": ("Demetrius I of Georgia", "verified", "Historical king; father of Rusudan the aunt."),
    "borena": ("Borena, mother of Tamar (Alan princess)", "verified", "Historical; Tamar's mother."),
    # --- Khazar / Taman ---
    "khazar_kagan": ("The Khazar Kagan", "claim", "Unnamed ruler; host gives two versions of who he is."),
    "aaron2": ("King Aaron II (Khazar)", "unverified", "Host gives him as an alternative to the Kagan as David of Taman's grandfather."),
    "daughter_kagan": ("Daughter of the Khazar Kagan (unnamed)", "claim", "Mother of King David of Taman."),
    "david_taman": ("King David of Taman (Khazar)", "claim", "A real figure in the literature: purported Khazar ruler, reigned 986-998, known from a single document of uncertain authenticity (possibly a Firkovich forgery). The host's 'grandson of the Khazar Kagan' and marriage to Princess Tamar are not in that record. See CONFLICT_RESEARCH.md section 11."),
    "tamar_ross": ("Princess Tamar (Ross / Khazar line)", "conflict", "A SECOND Tamar, distinct from Queen Tamar of Georgia - same name, different person. See GAPS A-2."),
    "george_taman": ("George, son of David of Taman and Tamar", "unverified", "ASR garbled ('George zul zenobius'); claimed son."),
    # --- Khan / Prester John hub ---
    "prester_john": ("PRESTER JOHN (claimed hub)", "hub", "The hub every line converges on. Every identity edge into this node is a Channel claim unless marked Verified."),
    "wang_khan": ("Wang Khan (Ong Khan)", "claim", "Historical Kerait ruler (d. 1203); identity with Prester John is Channel claim."),
    "caras": ("Caras / Karas", "unverified", "Claimed father of Wang Khan."),
    "genghis": ("Genghis Khan", "verified", "Historical (1162-1227)."),
    "batu": ("Batu Khan, grandson of Genghis", "verified", "Historical."),
    "daughter_pj": ("Daughter of Prester John (unnamed)", "claim", "Claimed to marry a Khan to establish a maternal lineage."),
    "daughter_gk": ("Daughter of the Great Khan (unnamed)", "claim", "Claimed wife of Prester John."),
    "great_khan": ("The Great Khan", "claim", "Unnamed; father of Prester John's claimed wife."),
    "parsifal": ("Parsifal / Parzival", "unverified", "Prester John is claimed as his son, grandson, or nephew - the host himself does not know which."),
    "lebna_dengal": ("Lebna Dengal (David II of Ethiopia, r. 1508-1540)", "verified", "Real Ethiopian emperor, also called David II. Existence Verified; identity with Prester John is Channel claim."),
    "david_title": ("'David' - the title (office)", "claim", "The merge mechanism: 'David is a title being passed on... Solomon is still a David' (#19 13:18)."),
    # --- Ross / Andrews ---
    "clan_ross": ("Clan Ross", "verified", "Real Scottish Highland clan."),
    "roose": ("Roose / Rus", "claim", "Sound-alike bridge to Russia."),
    "russia": ("Russia", "claim", "Claimed to take its name from Clan Ross / Roose."),
    "picts": ("The Picts", "claim", "Claimed to be Clan Ross."),
    "druses": ("The Druses", "claim", "Claimed to be Clan Ross / Roose."),
    "andrews": ("The Andrews family", "claim", "Host's family; claimed kindred of the kings of Jerusalem."),
    "st_andrew": ("St Andrew", "verified", "Scotland's patron saint."),
    "jerusalem_kings": ("Kings of Jerusalem", "claim", "The Andrews are claimed as their kindred."),
    "host_andrews": ("The host (Andrews)", "verified", "The host says on camera his last name is Andrews (#1 1:39:51). The genealogy ends at the genealogist."),
    "pharaoh": ("The Hebrew Pharaoh", "claim", "Legendary; father of Princess Scotia."),
    "scotia": ("Princess Scotia", "claim", "Legendary eponym of Scotland; daughter of the Pharaoh."),
}

# (parent, child, relation, kind, video, timestamp, tag, note)
# kind: descent | spouse | identity | association | same_name
# tag: Verified | Channel claim | Inference | Unverified
EDGES = [
    # --- Biblical / Davidic root ---
    ("boaz", "david_king", "great-grandfather of", "descent", 22, "36:09", "Verified",
     "Ruth 4:21-22: David is the great-grandson of Boaz."),
    ("david_king", "solomon_king", "father of", "descent", 12, "1:34:13", "Verified",
     "Bible: Solomon son of David, king of Israel."),
    ("solomon_king", "menelik", "father of", "descent", 7, "29:29", "Channel claim",
     "Kebra Nagast tradition: Menelik son of Solomon and the Queen of Sheba."),
    ("sheba", "menelik", "mother of", "descent", 7, "29:29", "Channel claim",
     "Kebra Nagast tradition."),
    ("menelik", "abyssinia_kings", "ancestor of", "descent", 12, "1:34:13", "Channel claim",
     "Kings of Abyssinia are said to be descended from Solomon son of David."),
    ("david_king", "zerubbabel", "descendant of (via the exile line)", "descent", 19, "53:32", "Channel claim",
     "Hezekiah traced descent from David through Zerubbabel; the generations between are never given (GAPS M-8)."),
    ("david_king", "bagratid_david", "78th descendant of (claimed)", "descent", 10, "1:14:30", "Unverified",
     "78 generations claimed, none listed (GAPS M-5)."),
    ("aaron_b", "eleazar", "father of", "descent", 32, "19:39", "Verified",
     "Bible: Eleazar son of Aaron."),
    ("eleazar", "phinehas", "father of", "descent", 32, "19:39", "Verified",
     "Bible: Phinehas, grandson of Aaron, son of Eleazar."),
    ("rechab", "jonadab", "father of", "descent", 23, "1:25:41", "Verified",
     "Bible (Jeremiah 35): Jonadab son of Rechab forbade his descendants wine."),
    ("sargon", "naram_sin", "grandfather of", "descent", 11, "1:12:47", "Verified",
     "Standard history: Naram-Sin was Sargon's grandson."),
    ("cush", "havilah", "father of", "descent", 24, "1:09:33", "Channel claim",
     "Host reading Genesis 10; ASR garbled ('Havila the son of Kusha')."),
    ("magi", "prester_john", "ancestor of", "descent", 17, "9:38", "Channel claim",
     "Prester John claimed as a descendant of the Three Magi; also #22 1:23:49, #30 47:16."),
    # --- The merge mechanism ---
    ("david_king", "david_title", "becomes (David as a title)", "identity", 19, "13:18", "Channel claim",
     "The merge mechanism, stated by the host: 'David is a title being passed on... Solomon is still a David.'"),
    ("prester_john", "david_title", "IS", "identity", 19, "13:18", "Channel claim",
     "Prester John is a David because David is a title, not a person."),
    # --- Exilarch line ---
    ("prester_john", "exilarch_office", "father of (the Exilarchs)", "descent", 27, "14:01", "Channel claim",
     "Also #23 1:02:36: 'Prester John being the father of exilarch.'"),
    ("prester_john", "solomon1_ex", "father of", "descent", 31, "51:04", "Channel claim",
     "'Prester John, father of Solomon the first, the Israelite king of Telmas.' Also #32 1:16:11."),
    ("prester_john", "hasdai6", "father of", "descent", 19, "1:03:27", "Channel claim",
     "'Father of Hasdai the sixth of Babylon.'"),
    ("exilarch_office", "hannah", "father of", "descent", 25, "1:15:04", "Channel claim",
     "Hannah, daughter of the Babylonian Exilarch; also #19 1:02:33."),
    ("hannah", "prester_john", "spouse of (first wife)", "spouse", 19, "1:21:46", "Channel claim",
     "'Jadon married his first wife... Hannah the daughter of the Babylonian [Exilarch].' Also #31 38:48."),
    ("hannah", "solomon1_ex", "mother of", "descent", 31, "38:48", "Channel claim",
     "Husband of Lady Hannah of Babylon, father of Solomon the first."),
    ("solomon1_ex", "solomon2_ex", "successor of (Exilarch)", "descent", 27, "1:25:06", "Channel claim",
     "'Solomon II, Babylonian exilarch.' Succession asserted, not traced."),
    ("solomon2_ex", "makir", "grandfather of", "descent", 27, "1:31:38", "Channel claim",
     "'Solomon II and his grandson Makir.'"),
    ("exilarch_office", "hezekiah", "last of (d. 1040)", "descent", 19, "53:32", "Verified",
     "Wikipedia (COMPARE_CONTRAST §1): last exilarch, Hezekiah, imprisoned and tortured to death in 1040."),
    ("exilarch_office", "david10", "last of his lineage (d. 1305)", "descent", 25, "1:19:21", "Channel claim",
     "'The last exilarch of his lineage to reign in Babylon was David the 10th, 1305.' CONFLICTS with Hezekiah (d. 1040) - see GAPS A-4."),
    ("david_king", "david_nathan", "descendant of (second Exilarch line)", "descent", 14, "1:30:20", "Channel claim",
     "'Second exilarch line of descendant of King David is David Nathan.' Never placed: no father, son, or dates (GAPS M-11)."),
    ("exilarch_office", "ben_david", "claimant of", "association", 25, "1:13:34", "Channel claim",
     "Competition between Ben David and his brother for the post of exilarch."),
    ("jacob", "exilarch_office", "married into", "association", 27, "1:35:15", "Channel claim",
     "'Jacob married into the Davidic exilarch family, married into the line of David.'"),
    ("rajadhiraja2", "exilarch_david_sain", "father of", "descent", 31, "35:43", "Channel claim",
     "'Exilarch David Sain of Babylon, son of Rajaraja Chola II.' Also phrased as 'exilarch father of exilarch David Sain' (#14 1:24:10) - same claim, since Rajadhiraja = Prester John = father of exilarchs."),
    # --- Chola ---
    ("rajaraja1", "rajendra1", "father of / successor", "descent", 14, "36:05", "Verified",
     "Standard Chola history as read by the host: Rajendra I, son and successor of Rajaraja I."),
    ("rajendra1", "kulothunga1", "ancestor of", "descent", 13, "1:36:45", "Channel claim",
     "Generations between Rajendra I and Kulothunga I (Rajadhiraja I, Rajendra II, Virarajendra, Athirajendra) are never traced (GAPS M-9)."),
    ("kulothunga1", "vikrama_chola", "father of", "descent", 9, "1:01:59", "Verified",
     "Vikrama Chola, son of Kulothunga I. The verified chain fills the gap the host leaves between Kulothunga I and Kulothunga II."),
    ("vikrama_chola", "kulothunga2", "father of", "descent", 9, "1:01:59", "Verified",
     "Chellur plates: Kulothunga II was the son of Vikrama Chola. Some secondary sources call him grandson instead - the sources disagree; see CONFLICT_RESEARCH.md section 9."),
    ("vikrama_chola", "neriyudaiperumal", "father of", "descent", 10, "32:27", "Verified",
     "Pallavarayanpettai inscription as reported on Wikipedia: Ediriliperumal (Rajadhiraja II) was 'the son of Neriyudaiperumal and the grandson of Vikrama Chola.'"),
    ("neriyudaiperumal", "rajadhiraja2", "father of", "descent", 10, "32:27", "Verified",
     "Wikipedia infobox: Father - Sangama Chola (aka Neriyudaiperumal). This is the verified chain; the host's 'grandson through his mother of Kulothunga II' is a misreading - see the fork edges below."),
    ("vikrama_chola", "rajadhiraja2", "grandfather of", "descent", 10, "32:27", "Verified",
     "Wikipedia: Rajadhiraja II was 'a maternal grandson of Vikrama Chola.' Maternal vs paternal is itself a fork in the sources: the inscription gives the line through his father Neriyudaiperumal, which would make him a paternal grandson."),
    ("kulothunga2", "neriyudaiperumal", "brothers (per some historians)", "association", 10, "32:27", "Verified",
     "Wikipedia: 'According to some historians, Neriyudaiperumal the father of Rajadhiraja Chola II was a brother of Kulothunga Chola II and another son of Vikrama Chola.' So Rajadhiraja II is Kulothunga II's NEPHEW, not his grandson."),
    ("kulothunga2", "sister_kulothunga", "father of (HOST'S CLAIM - contradicted)", "descent", 10, "32:27", "Channel claim",
     "FORK - the host's claim, kept, not deleted. CONTRADICTED by the Pallavarayanpettai inscription (Wikipedia): Rajadhiraja II's father was Neriyudaiperumal, grandson of Vikrama Chola. The host misread 'maternal grandson of Vikrama Chola' as 'grandson through his mother of Kulothunga Chola II.' See CONFLICT_RESEARCH.md section 9."),
    ("sister_kulothunga", "rajadhiraja2", "mother of (HOST'S CLAIM - contradicted)", "descent", 9, "1:01:59", "Channel claim",
     "FORK - the host's claim, kept, not deleted. 'Grandson through his mother of Kulothunga Chola II' (#9 1:01:59; #10 32:07; #13 1:35:54). The verified chain runs through his FATHER Neriyudaiperumal. See CONFLICT_RESEARCH.md section 9."),
    ("rajadhiraja2", "son_david_chola", "father of", "descent", 35, "6:24", "Channel claim",
     "'His son is a David, he's a David and a Chola.'"),
    ("rajadhiraja2", "prester_john", "IS", "identity", 7, "1:13:17", "Channel claim",
     "'Prester John was Rajadhiraja Chola II.' Also #7 1:13:46, #10 31:40, #14 9:10."),
    # --- Khan / hub identities ---
    ("prester_john", "wang_khan", "IS (also called)", "identity", 19, "4:07", "Channel claim",
     "'Prester John is also called Wang Khan.' Also #21 43:08, #25 1:05:59."),
    ("caras", "wang_khan", "father of", "descent", 26, "1:13:22", "Channel claim",
     "'John also known as Wang Khan, son of Caras.' Inference: 'Caras' is plausibly ASR for Kurchakus (Khurchakus) Buyruk Khan, Toghrul's father per the sources. See CONFLICT_RESEARCH.md section 6."),
    ("prester_john", "genghis", "foster father of", "descent", 12, "13:13", "Channel claim",
     "'They're calling Prester John the foster father of Genghis.' Also #14 46:43, #26 1:13:39 (blood uncle or foster father)."),
    ("genghis", "batu", "grandfather of", "descent", 26, "54:15", "Verified",
     "Standard Mongol history: Batu Khan, grandson of Genghis Khan. Also #26 1:37:00."),
    ("prester_john", "daughter_pj", "father of", "descent", 38, "1:26:13", "Channel claim",
     "'Khan wants to marry Prester John's daughter to establish a lineage... a maternal lineage.' Daughter unnamed (GAPS M-7)."),
    ("great_khan", "daughter_gk", "father of", "descent", 6, "15:51", "Channel claim",
     "'Emperor Prester John taketh always to his wife the daughter of the Great Khan.' Daughter unnamed (GAPS M-3)."),
    ("daughter_gk", "prester_john", "spouse of", "spouse", 6, "15:51", "Channel claim",
     "One of Prester John's two claimed wives - never reconciled with Hannah (GAPS M-3)."),
    ("parsifal", "prester_john", "father / grandfather / nephew of (unsure)", "descent", 32, "42:29", "Unverified",
     "'Prester John is like the son of Parsifal or grandson or nephew.' The host himself flags the uncertainty (#40 1:16:57). RESOLVED by the source: in Wolfram's Parzival, Prester John is the son of Feirefiz, Parzival's half-brother - i.e. Parzival's NEPHEW. See CONFLICT_RESEARCH.md section 10 and GAPS A-11."),
    ("prester_john", "lebna_dengal", "IS", "identity", 15, "23:54", "Channel claim",
     "'Call King David many of times: Lebna Dengal... Rajadhiraja Chola.' Also #31 0:55. Lebna Dengal's existence is Verified; the identity is Channel claim."),
    ("prester_john", "lebna_dengal", "ancestor of (descendant of earlier Prester Johns)", "descent", 22, "41:28", "Channel claim",
     "'The Prester John in the 1500s is just a descendant of the previous Prester Johns.' CONTRADICTS the identity edge above - the host claims both (GAPS A-8)."),
    # --- Georgia / Tamar (verified core) ---
    ("bagrat2", "bagrat3", "grandfather of", "descent", 19, "1:11:42", "Channel claim",
     "Host's chain is garbled ('George I was the son of Bagrat III who was the grandson of...'); the intermediate generation (Gurgen II) is not named."),
    ("bagrat3", "george1", "father of", "descent", 19, "1:11:42", "Verified",
     "Standard Georgian history: George I was the son of Bagrat III."),
    ("george1", "david_soslan", "ancestor of (ascribed)", "descent", 7, "1:10:05", "Verified",
     "18th-century scholar Prince Vakhushti ascribed David Soslan's descent to George I of Georgia. Also #26 1:10:02."),
    ("demetrius1", "rusudan_aunt", "father of", "descent", 7, "1:16:14", "Verified",
     "Rusudan, daughter of Demetrius I; Tamar's paternal aunt. Also #7 1:16:22."),
    ("rusudan_aunt", "david_soslan", "patron of", "association", 25, "1:00:19", "Verified",
     "Wikipedia: David was under the patronage of Tamar's paternal aunt Rusudan. Also #7 1:10:21."),
    ("david_soslan", "tamar", "spouse of (second husband)", "spouse", 7, "1:15:37", "Verified",
     "David Soslan, Alan prince, second husband of Queen Tamar (married c. 1191, died 1207). Also #7 1:10:38, #25 41:01."),
    ("tamar", "george4", "mother of", "descent", 26, "1:09:38", "Verified",
     "George IV, son of Tamar and David Soslan."),
    ("david_soslan", "george4", "father of", "descent", 26, "1:09:38", "Verified",
     "George IV, son of Tamar and David Soslan."),
    ("tamar", "rusudan_daughter", "mother of", "descent", 7, "1:15:37", "Verified",
     "Wikipedia (COMPARE_CONTRAST §1): David Soslan's two children were George and Rusudan, successive monarchs of Georgia."),
    ("borena", "tamar", "mother of", "descent", 19, "1:19:30", "Verified",
     "Borena, Alan princess, mother of Tamar."),
    ("david_soslan", "borena", "cousin through (Alan kin)", "association", 19, "1:19:30", "Verified",
     "David Soslan was a cousin of Queen Tamar through her Alan mother Borena."),
    # --- The failed merge + the name collisions ---
    ("rusudan_aunt", "david_soslan", "mother of (host's reading)", "descent", 10, "1:09:30", "Channel claim",
     "CONFLICTS with the verified record: 'Princess Rusudan, mother of David Soslan, King of Georgia.' Also #13 29:10, 29:25. David Soslan's mother is not Rusudan in the standard record. See GAPS A-3."),
    ("david_soslan", "exilarch_office", "IS (merged: 'Exilarch David VI Soslan')", "identity", 10, "43:55", "Channel claim",
     "THE FAILED MERGE (COMPARE_CONTRAST §1): 'Sain became a Babylonian exilarch and the husband of Queen Tamar.' The exilarchate ended in 1040, ~150 years before Tamar's marriage in c. 1191. Geni link context 'Exilarch David VI Soslan of Babylon and Georgia' is the bridge - and the link is truncated, so it cannot be opened. Tag is Channel claim; the merge itself is disproven. See GAPS A-1."),
    ("tamar", "tamar_ross", "SAME NAME - two different Tamars", "same_name", 19, "1:13:47", "Unverified",
     "Queen Tamar of Georgia (12th c., Verified) and 'Princess Tamar' of the Ross/Khazar line are two different people sharing one name in the telling. No distinction is drawn on camera. See GAPS A-2."),
    ("rusudan_aunt", "rusudan_daughter", "SAME NAME - two different Rusudans", "same_name", 7, "1:16:14", "Unverified",
     "Rusudan the paternal aunt (daughter of Demetrius I) and Rusudan the daughter of Tamar and David Soslan. Same name, two generations. See GAPS A-3."),
    # --- Khazar / Taman ---
    ("khazar_kagan", "daughter_kagan", "father of", "descent", 22, "1:28:58", "Channel claim",
     "King David of Taman was a grandson of the Khazar Kagan via his daughter."),
    ("daughter_kagan", "david_taman", "mother of", "descent", 22, "1:28:58", "Channel claim",
     "Grandson of the Khazar Kagan through his mother; mother unnamed."),
    ("khazar_kagan", "david_taman", "grandfather of", "descent", 22, "1:28:50", "Channel claim",
     "'King David of Taman was a grandson of the Khazar Kagan.' Also #23 1:17:34, #25 1:03:31."),
    ("khazar_kagan", "aaron2", "IS (possibly the same person)", "identity", 22, "1:28:58", "Unverified",
     "The host gives two versions: grandson of the Khazar Kagan OR of King Aaron II. It is not clear whether Aaron II IS the Kagan."),
    ("david_taman", "tamar_ross", "spouse of", "spouse", 19, "1:13:47", "Channel claim",
     "'Ross princess Tamar... Khazar King David of Taman and their son.' Also #19 1:16:38."),
    ("david_taman", "george_taman", "father of", "descent", 25, "1:03:15", "Channel claim",
     "'King David of Tamar and their son George... was also a king of the Kard.' ASR garbled ('George zul zenobius')."),
    ("tamar_ross", "george_taman", "mother of", "descent", 25, "1:03:15", "Channel claim",
     "Same garbled segment as above."),
    # --- Ross / Andrews ---
    ("clan_ross", "roose", "IS", "identity", 9, "1:27:55", "Channel claim",
     "'Roose... also is that Russia, also is the Clan Ross.' Also #10 38:53."),
    ("roose", "russia", "IS ('Russia gets his name')", "identity", 10, "38:53", "Channel claim",
     "'Russia, remember Roose... Russia's named after [Clan Ross].' Also #20 17:41, #22 45:16."),
    ("clan_ross", "picts", "IS", "identity", 20, "57:51", "Channel claim",
     "'Roose, land of Roose, princes of Roose, which is Ross, Clan Ross are the Picts.' No cited source equates a Scottish clan with the Picts or with Russia (COMPARE_CONTRAST §2)."),
    ("clan_ross", "druses", "IS", "identity", 23, "1:30:42", "Channel claim",
     "'The Druses and Clan Ross and Roose who lived in the wilderness.'"),
    ("andrews", "clan_ross", "strongly associated with", "association", 1, "1:42:57", "Channel claim",
     "'This family was strongly associated with Clan Ross... originally known as Clan Seol Andrea.' Also #21 1:22:44."),
    ("andrews", "st_andrew", "from the race of", "association", 23, "43:21", "Channel claim",
     "'Andrews, from the race of St Andrew and the Kindred of the kings of Jerusalem.'"),
    ("andrews", "jerusalem_kings", "kindred of", "association", 23, "43:21", "Channel claim",
     "No generational chain from the kings of Jerusalem to the Andrews family is ever given (GAPS M-4)."),
    ("host_andrews", "andrews", "member of", "association", 1, "1:39:51", "Verified",
     "'My last name is Andrews, as many of y'all know.' The genealogy ends at the genealogist."),
    ("clan_ross", "tamar_ross", "ancestor of (Ross princess Tamar)", "descent", 19, "1:13:47", "Channel claim",
     "'Ross princess Tamar... from these offspring come kings... and Princess Scotia of Egypt.' Generations between not given."),
    ("pharaoh", "scotia", "father of", "descent", 40, "31:51", "Channel claim",
     "'Princess Scotia, daughter of the Hebrew Pharaoh.' Scotia is the legendary eponym of Scotland."),
    ("tamar_ross", "scotia", "ancestor of", "descent", 19, "1:13:47", "Channel claim",
     "'From these offspring come kings... and Princess Scotia of Egypt.' Garbled ASR; generations between not given."),
]

SUBGRAPHS = [
    ("sg_biblical", "Biblical root", ["boaz", "david_king", "solomon_king", "sheba", "menelik",
     "abyssinia_kings", "zerubbabel", "aaron_b", "eleazar", "phinehas", "rechab", "jonadab",
     "sargon", "naram_sin", "cush", "havilah", "magi", "bagratid_david"]),
    ("sg_exilarch", "The Exilarch line (Babylon)", ["exilarch_office", "hezekiah", "david10",
     "solomon1_ex", "solomon2_ex", "makir", "hasdai6", "david_nathan", "ben_david", "jacob",
     "hannah", "exilarch_david_sain"]),
    ("sg_chola", "Chola (South India)", ["rajaraja1", "rajendra1", "kulothunga1", "vikrama_chola",
     "kulothunga2", "neriyudaiperumal", "sister_kulothunga", "rajadhiraja2", "son_david_chola"]),
    ("sg_georgia", "Georgia / Tamar", ["bagrat2", "bagrat3", "george1", "david_soslan", "tamar",
     "george4", "rusudan_daughter", "rusudan_aunt", "demetrius1", "borena"]),
    ("sg_khazar", "Khazar / Taman", ["khazar_kagan", "aaron2", "daughter_kagan", "david_taman",
     "tamar_ross", "george_taman"]),
    ("sg_khan", "The hub: Prester John / Khan / David", ["prester_john", "wang_khan", "caras",
     "genghis", "batu", "daughter_pj", "daughter_gk", "great_khan", "parsifal", "lebna_dengal",
     "david_title"]),
    ("sg_ross", "Ross / Andrews (the host's own line)", ["clan_ross", "roose", "russia", "picts",
     "druses", "andrews", "st_andrew", "jerusalem_kings", "host_andrews", "pharaoh", "scotia"]),
]

CLASS_STYLE = {
    "verified": "fill:#c8e6c9,stroke:#2e7d32",
    "claim": "fill:#e3f2fd,stroke:#1565c0",
    "unverified": "fill:#fff9c4,stroke:#f9a825",
    "conflict": "fill:#ffcdd2,stroke:#c62828,stroke-width:2px",
    "hub": "fill:#e1bee7,stroke:#6a1b9a,stroke-width:3px",
}


def mermaid_label(label):
    # Mermaid node labels: keep plain, no double quotes inside.
    return label.replace('"', "'")


def build_mermaid():
    lines = ["flowchart TD"]
    for cls, style in CLASS_STYLE.items():
        lines.append(f"    classDef {cls} {style}")
    lines.append("")
    for sg_id, title, members in SUBGRAPHS:
        lines.append(f'    subgraph {sg_id}["{title}"]')
        for m in members:
            label, cls, _note = NODES[m]
            lines.append(f'        {m}["{mermaid_label(label)}"]')
        lines.append("    end")
        lines.append("")
    for (p, c, rel, kind, _v, _t, _tag, _note) in EDGES:
        if kind == "descent":
            lines.append(f'    {p} -- "{rel}" --> {c}')
        elif kind == "spouse":
            lines.append(f'    {p} -- "{rel}" --- {c}')
        elif kind == "identity":
            lines.append(f'    {p} -. "{rel}" .-> {c}')
        elif kind == "same_name":
            lines.append(f'    {p} -. "{rel}" .-> {c}')
        else:  # association
            lines.append(f'    {p} --- "{rel}" --- {c}')
    lines.append("")
    for nid, (_label, cls, _note) in NODES.items():
        lines.append(f"    class {nid} {cls}")
    return "\n".join(lines)


def build_tree_md():
    out = []
    out.append("# Family tree — the genealogy as the channel claims it")
    out.append("")
    out.append("Date: 2026-11-27. Status: v1, from the 35 full transcripts + 165")
    out.append("descriptions. Source files: `GENEALOGY.md` (6 claimed lines),")
    out.append("`segments_index.md` (478 genealogy segments), `COMPARE_CONTRAST.md`.")
    out.append("Machine-readable edges: `tree.json`. Gaps and anomalies: `GAPS.md`.")
    out.append("")
    out.append("## How to read this tree")
    out.append("")
    out.append("This is the **channel's claimed tree**, not verified history. Every edge")
    out.append("carries a citation (video + timestamp) and a bias tag:")
    out.append("")
    out.append("- **Verified** — checked against an independent source (Wikipedia where")
    out.append("  already checked, the Bible for biblical links, standard history).")
    out.append("- **Channel claim** — the host says it on camera; recorded, not adopted.")
    out.append("- **Inference** — a conclusion drawn from the record, labelled as such.")
    out.append("- **Unverified** — the record does not support it, or it rests only on a")
    out.append("  truncated Geni link (all 193 Geni links are unopenable from the record).")
    out.append("")
    out.append("Node colours (in the diagram): green = Verified existence, blue = Channel")
    out.append("claim, yellow = Unverified, red = conflict / failed merge, purple = the")
    out.append("hub node (Prester John). Solid arrows are descent. Dashed arrows are")
    out.append("identity claims ('X IS Y'). Plain lines are spouses and associations.")
    out.append("The point of the tree, in Mac's words: a tree is easier to decode from —")
    out.append("it shows what is supposed to be there that is not there, and what is")
    out.append("there that should not be there. Those two checks are in `GAPS.md`.")
    out.append("")
    out.append("**The single most important structural fact:** the tree only holds")
    out.append("together because of one move the host states himself (#19 13:18):")
    out.append("'David is a title being passed on... Solomon is still a David.' Once")
    out.append("'David' is an office rather than a person, Prester John = David =")
    out.append("Solomon = Rajadhiraja Chola II = Wang Khan = the Exilarch. Every")
    out.append("identity edge in this tree runs through that one sentence.")
    out.append("")
    out.append("## The tree (Mermaid — GitHub renders this)")
    out.append("")
    out.append("```mermaid")
    out.append(build_mermaid())
    out.append("```")
    out.append("")
    out.append("## Every edge, with citations")
    out.append("")
    out.append("| # | From | To | Relation | Video | Timestamp | Tag | Note |")
    out.append("|---|---|---|---|---|---|---|---|")
    for i, (p, c, rel, kind, v, t, tag, note) in enumerate(EDGES, 1):
        pl = NODES[p][0].replace("|", "/")
        cl = NODES[c][0].replace("|", "/")
        nt = note.replace("|", "/").replace("\n", " ")
        out.append(f"| {i} | {pl} | {cl} | {rel} ({kind}) | #{v} | {t} | **{tag}** | {nt} |")
    out.append("")
    out.append("## Nodes that carry two identities (the merges, shown, not hidden)")
    out.append("")
    out.append("- **David Soslan (MERGED NODE).** Alan prince, second husband of Queen")
    out.append("  Tamar (Verified, Wikipedia) — and, in the channel's telling, a")
    out.append("  Babylonian Exilarch (Channel claim, #10 43:55; Geni 'Exilarch David VI")
    out.append("  Soslan'). The merge is impossible: the exilarchate ended in 1040,")
    out.append("  Tamar married c. 1191. Kept as ONE node on purpose so the merge is")
    out.append("  visible instead of split across two clean-looking people.")
    out.append("- **Prester John (hub).** One node absorbing Rajadhiraja Chola II, Wang")
    out.append("  Khan, David (as a title), Solomon (as a title), Lebna Dengal, and the")
    out.append("  father of the Exilarchs. The identity edges are all Channel claims.")
    out.append("- **Tamar.** Two different people share the name: Queen Tamar of Georgia")
    out.append("  (Verified) and Princess Tamar of the Ross/Khazar line (Channel claim).")
    out.append("  Shown as two nodes joined by a 'SAME NAME' edge, not merged.")
    out.append("- **Rusudan.** Three roles, one name: paternal aunt of Tamar (Verified),")
    out.append("  daughter of Tamar (Verified), and mother of David Soslan (Channel")
    out.append("  claim, conflicts with the record). Shown as two nodes joined by a")
    out.append("  'SAME NAME' edge; the mother-of-David-Soslan claim is a separate edge.")
    out.append("- **Solomon.** Two people, one name: Solomon son of David (10th c. BC,")
    out.append("  Verified biblical) and Solomon I, son of Prester John, king of Telmas")
    out.append("  (12th c. AD, Channel claim). Shown as two nodes.")
    out.append("- **David.** One name doing the work of at least six people across 3,000")
    out.append("  years (King David, David Soslan, David of Taman, David X, David")
    out.append("  Nathan, Lebna Dengal/David II). The title node ('David' — the title)")
    out.append("  is drawn separately from King David so the move is visible.")
    out.append("")
    out.append("## Counts")
    out.append("")
    n_verified = sum(1 for e in EDGES if e[6] == "Verified")
    n_claim = sum(1 for e in EDGES if e[6] == "Channel claim")
    n_unver = sum(1 for e in EDGES if e[6] == "Unverified")
    out.append(f"- Nodes: **{len(NODES)}**")
    out.append(f"- Edges: **{len(EDGES)}** — Verified {n_verified}, Channel claim {n_claim}, Unverified {n_unver}, Inference 0")
    out.append("- Identity edges ('X IS Y'): "
               f"{sum(1 for e in EDGES if e[3] == 'identity')}")
    out.append("- Descent edges: "
               f"{sum(1 for e in EDGES if e[3] == 'descent')}")
    out.append("- Spouse / association / same-name edges: "
               f"{sum(1 for e in EDGES if e[3] in ('spouse', 'association', 'same_name'))}")
    out.append("")
    out.append("## What remains open")
    out.append("")
    out.append("- 134 of 169 videos are still untranscribed. The Geni-heavy later videos")
    out.append("  (#96-#169) will add lines this tree does not yet have.")
    out.append("- All 193 Geni links are truncated. Any edge resting only on a Geni link")
    out.append("  stays Unverified until a live browser re-resolves it.")
    out.append("- The host shows crests, maps, and family trees on camera; what the")
    out.append("  images themselves show is Unverified until watched.")
    out.append("")
    return "\n".join(out)


def build_tree_json():
    nodes = [
        {"id": nid, "label": label, "class": cls, "note": note}
        for nid, (label, cls, note) in NODES.items()
    ]
    edges = [
        {"parent": p, "child": c, "relation": rel, "kind": kind,
         "source_video": v, "timestamp": t, "tag": tag, "note": note}
        for (p, c, rel, kind, v, t, tag, note) in EDGES
    ]
    return {
        "meta": {
            "title": "Prester John genealogy — the channel's claimed family tree",
            "date": "2026-11-27",
            "status": "v1",
            "sources": ["GENEALOGY.md", "segments_index.md", "COMPARE_CONTRAST.md"],
            "coverage": "35 full transcripts + 165 descriptions",
            "rule": "The tree is the CHANNEL'S claimed tree unless an edge is marked Verified against an independent source. Channel claims are recorded, not adopted.",
            "node_count": len(nodes),
            "edge_count": len(edges),
        },
        "nodes": nodes,
        "edges": edges,
    }


if __name__ == "__main__":
    with open(os.path.join(HERE, "FAMILY_TREE.md"), "w") as f:
        f.write(build_tree_md())
    with open(os.path.join(HERE, "tree.json"), "w") as f:
        json.dump(build_tree_json(), f, indent=2)
    print(f"nodes={len(NODES)} edges={len(EDGES)}")
    print("verified:", sum(1 for e in EDGES if e[6] == "Verified"),
          "claim:", sum(1 for e in EDGES if e[6] == "Channel claim"),
          "unverified:", sum(1 for e in EDGES if e[6] == "Unverified"))
