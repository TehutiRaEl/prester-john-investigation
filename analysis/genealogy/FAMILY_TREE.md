# Family tree — the genealogy as the channel claims it

Date: 2026-11-27. Status: v1, from the 35 full transcripts + 165
descriptions. Source files: `GENEALOGY.md` (6 claimed lines),
`segments_index.md` (478 genealogy segments), `COMPARE_CONTRAST.md`.
Machine-readable edges: `tree.json`. Gaps and anomalies: `GAPS.md`.

## How to read this tree

This is the **channel's claimed tree**, not verified history. Every edge
carries a citation (video + timestamp) and a bias tag:

- **Verified** — checked against an independent source (Wikipedia where
  already checked, the Bible for biblical links, standard history).
- **Channel claim** — the host says it on camera; recorded, not adopted.
- **Inference** — a conclusion drawn from the record, labelled as such.
- **Unverified** — the record does not support it, or it rests only on a
  truncated Geni link (all 193 Geni links are unopenable from the record).

Node colours (in the diagram): green = Verified existence, blue = Channel
claim, yellow = Unverified, red = conflict / failed merge, purple = the
hub node (Prester John). Solid arrows are descent. Dashed arrows are
identity claims ('X IS Y'). Plain lines are spouses and associations.
The point of the tree, in Mac's words: a tree is easier to decode from —
it shows what is supposed to be there that is not there, and what is
there that should not be there. Those two checks are in `GAPS.md`.

**The single most important structural fact:** the tree only holds
together because of one move the host states himself (#19 13:18):
'David is a title being passed on... Solomon is still a David.' Once
'David' is an office rather than a person, Prester John = David =
Solomon = Rajadhiraja Chola II = Wang Khan = the Exilarch. Every
identity edge in this tree runs through that one sentence.

## The tree (Mermaid — GitHub renders this)

```mermaid
flowchart TD
    classDef verified fill:#c8e6c9,stroke:#2e7d32
    classDef claim fill:#e3f2fd,stroke:#1565c0
    classDef unverified fill:#fff9c4,stroke:#f9a825
    classDef conflict fill:#ffcdd2,stroke:#c62828,stroke-width:2px
    classDef hub fill:#e1bee7,stroke:#6a1b9a,stroke-width:3px

    subgraph sg_biblical["Biblical root"]
        boaz["Boaz"]
        david_king["King David of Israel (c. 1000 BC)"]
        solomon_king["Solomon, son of David"]
        sheba["Queen of Sheba"]
        menelik["Menelik I"]
        abyssinia_kings["Kings of Abyssinia / Ethiopia"]
        zerubbabel["Zerubbabel"]
        aaron_b["Aaron"]
        eleazar["Eleazar, son of Aaron"]
        phinehas["Phinehas, grandson of Aaron"]
        rechab["Rechab"]
        jonadab["Jonadab, son of Rechab"]
        sargon["Sargon of Akkad"]
        naram_sin["Naram-Sin, grandson of Sargon"]
        cush["Cush"]
        havilah["Havilah, son of Cush"]
        magi["The Three Magi"]
        bagratid_david["David, 78th descendant (Bagratid claim)"]
    end

    subgraph sg_exilarch["The Exilarch line (Babylon)"]
        exilarch_office["The Exilarch (office, Babylon)"]
        hezekiah["Hezekiah, last Exilarch (d. 1040)"]
        david10["David X, 'last Exilarch' (d. 1305)"]
        solomon1_ex["Solomon I, Exilarch (king of Telmas)"]
        solomon2_ex["Solomon II, Babylonian Exilarch"]
        makir["Makir, grandson of Solomon II"]
        hasdai6["Hasdai VI of Babylon"]
        david_nathan["David Nathan (second Exilarch line)"]
        ben_david["Ben David (Exilarch claimant)"]
        jacob["Jacob (married into the Exilarch family)"]
        hannah["Hannah, daughter of the Babylonian Exilarch"]
        exilarch_david_sain["Exilarch David Sain of Babylon"]
    end

    subgraph sg_chola["Chola (South India)"]
        rajaraja1["Rajaraja Chola I"]
        rajendra1["Rajendra Chola I"]
        kulothunga1["Kulothunga Chola I"]
        vikrama_chola["Vikrama Chola"]
        kulothunga2["Kulothunga Chola II"]
        neriyudaiperumal["Neriyudaiperumal (Sangama Chola)"]
        sister_kulothunga["Sister of Kulothunga II (host's claim - unnamed)"]
        rajadhiraja2["Rajadhiraja Chola II (r. 1166-1178)"]
        son_david_chola["Son of Rajadhiraja II ('a David')"]
    end

    subgraph sg_georgia["Georgia / Tamar"]
        bagrat2["Bagrat II of Georgia"]
        bagrat3["Bagrat III of Georgia"]
        george1["George I of Georgia"]
        david_soslan["David Soslan - MERGED NODE"]
        tamar["Queen Tamar of Georgia"]
        george4["George IV of Georgia"]
        rusudan_daughter["Rusudan, daughter of Tamar"]
        rusudan_aunt["Rusudan, paternal aunt of Tamar"]
        demetrius1["Demetrius I of Georgia"]
        borena["Borena, mother of Tamar (Alan princess)"]
    end

    subgraph sg_khazar["Khazar / Taman"]
        khazar_kagan["The Khazar Kagan"]
        aaron2["King Aaron II (Khazar)"]
        daughter_kagan["Daughter of the Khazar Kagan (unnamed)"]
        david_taman["King David of Taman (Khazar)"]
        tamar_ross["Princess Tamar (Ross / Khazar line)"]
        george_taman["George, son of David of Taman and Tamar"]
    end

    subgraph sg_khan["The hub: Prester John / Khan / David"]
        prester_john["PRESTER JOHN (claimed hub)"]
        wang_khan["Wang Khan (Ong Khan)"]
        caras["Caras / Karas"]
        genghis["Genghis Khan"]
        batu["Batu Khan, grandson of Genghis"]
        daughter_pj["Daughter of Prester John (unnamed)"]
        daughter_gk["Daughter of the Great Khan (unnamed)"]
        great_khan["The Great Khan"]
        parsifal["Parsifal / Parzival"]
        lebna_dengal["Lebna Dengal (David II of Ethiopia, r. 1508-1540)"]
        david_title["'David' - the title (office)"]
    end

    subgraph sg_ross["Ross / Andrews (the host's own line)"]
        clan_ross["Clan Ross"]
        roose["Roose / Rus"]
        russia["Russia"]
        picts["The Picts"]
        druses["The Druses"]
        andrews["The Andrews family"]
        st_andrew["St Andrew"]
        jerusalem_kings["Kings of Jerusalem"]
        host_andrews["The host (Andrews)"]
        pharaoh["The Hebrew Pharaoh"]
        scotia["Princess Scotia"]
    end

    boaz -- "great-grandfather of" --> david_king
    david_king -- "father of" --> solomon_king
    solomon_king -- "father of" --> menelik
    sheba -- "mother of" --> menelik
    menelik -- "ancestor of" --> abyssinia_kings
    david_king -- "descendant of (via the exile line)" --> zerubbabel
    david_king -- "78th descendant of (claimed)" --> bagratid_david
    aaron_b -- "father of" --> eleazar
    eleazar -- "father of" --> phinehas
    rechab -- "father of" --> jonadab
    sargon -- "grandfather of" --> naram_sin
    cush -- "father of" --> havilah
    magi -- "ancestor of" --> prester_john
    david_king -. "becomes (David as a title)" .-> david_title
    prester_john -. "IS" .-> david_title
    prester_john -- "father of (the Exilarchs)" --> exilarch_office
    prester_john -- "father of" --> solomon1_ex
    prester_john -- "father of" --> hasdai6
    exilarch_office -- "father of" --> hannah
    hannah -- "spouse of (first wife)" --- prester_john
    hannah -- "mother of" --> solomon1_ex
    solomon1_ex -- "successor of (Exilarch)" --> solomon2_ex
    solomon2_ex -- "grandfather of" --> makir
    exilarch_office -- "last of (d. 1040)" --> hezekiah
    exilarch_office -- "last of his lineage (d. 1305)" --> david10
    david_king -- "descendant of (second Exilarch line)" --> david_nathan
    exilarch_office --- "claimant of" --- ben_david
    jacob --- "married into" --- exilarch_office
    rajadhiraja2 -- "father of" --> exilarch_david_sain
    rajaraja1 -- "father of / successor" --> rajendra1
    rajendra1 -- "ancestor of" --> kulothunga1
    kulothunga1 -- "father of" --> vikrama_chola
    vikrama_chola -- "father of" --> kulothunga2
    vikrama_chola -- "father of" --> neriyudaiperumal
    neriyudaiperumal -- "father of" --> rajadhiraja2
    vikrama_chola -- "grandfather of" --> rajadhiraja2
    kulothunga2 --- "brothers (per some historians)" --- neriyudaiperumal
    kulothunga2 -- "father of (HOST'S CLAIM - contradicted)" --> sister_kulothunga
    sister_kulothunga -- "mother of (HOST'S CLAIM - contradicted)" --> rajadhiraja2
    rajadhiraja2 -- "father of" --> son_david_chola
    rajadhiraja2 -. "IS" .-> prester_john
    prester_john -. "IS (also called)" .-> wang_khan
    caras -- "father of" --> wang_khan
    prester_john -- "foster father of" --> genghis
    genghis -- "grandfather of" --> batu
    prester_john -- "father of" --> daughter_pj
    great_khan -- "father of" --> daughter_gk
    daughter_gk -- "spouse of" --- prester_john
    parsifal -- "father / grandfather / nephew of (unsure)" --> prester_john
    prester_john -. "IS" .-> lebna_dengal
    prester_john -- "ancestor of (descendant of earlier Prester Johns)" --> lebna_dengal
    bagrat2 -- "grandfather of" --> bagrat3
    bagrat3 -- "father of" --> george1
    george1 -- "ancestor of (ascribed)" --> david_soslan
    demetrius1 -- "father of" --> rusudan_aunt
    rusudan_aunt --- "patron of" --- david_soslan
    david_soslan -- "spouse of (second husband)" --- tamar
    tamar -- "mother of" --> george4
    david_soslan -- "father of" --> george4
    tamar -- "mother of" --> rusudan_daughter
    borena -- "mother of" --> tamar
    david_soslan --- "cousin through (Alan kin)" --- borena
    rusudan_aunt -- "mother of (host's reading)" --> david_soslan
    david_soslan -. "IS (merged: 'Exilarch David VI Soslan')" .-> exilarch_office
    tamar -. "SAME NAME - two different Tamars" .-> tamar_ross
    rusudan_aunt -. "SAME NAME - two different Rusudans" .-> rusudan_daughter
    khazar_kagan -- "father of" --> daughter_kagan
    daughter_kagan -- "mother of" --> david_taman
    khazar_kagan -- "grandfather of" --> david_taman
    khazar_kagan -. "IS (possibly the same person)" .-> aaron2
    david_taman -- "spouse of" --- tamar_ross
    david_taman -- "father of" --> george_taman
    tamar_ross -- "mother of" --> george_taman
    clan_ross -. "IS" .-> roose
    roose -. "IS ('Russia gets his name')" .-> russia
    clan_ross -. "IS" .-> picts
    clan_ross -. "IS" .-> druses
    andrews --- "strongly associated with" --- clan_ross
    andrews --- "from the race of" --- st_andrew
    andrews --- "kindred of" --- jerusalem_kings
    host_andrews --- "member of" --- andrews
    clan_ross -- "ancestor of (Ross princess Tamar)" --> tamar_ross
    pharaoh -- "father of" --> scotia
    tamar_ross -- "ancestor of" --> scotia

    class boaz verified
    class david_king verified
    class solomon_king verified
    class sheba claim
    class menelik claim
    class abyssinia_kings claim
    class zerubbabel claim
    class aaron_b verified
    class eleazar verified
    class phinehas verified
    class rechab verified
    class jonadab verified
    class sargon verified
    class naram_sin verified
    class cush claim
    class havilah claim
    class magi claim
    class bagratid_david unverified
    class exilarch_office verified
    class hezekiah verified
    class david10 conflict
    class solomon1_ex unverified
    class solomon2_ex unverified
    class makir unverified
    class hasdai6 unverified
    class david_nathan unverified
    class ben_david unverified
    class jacob unverified
    class hannah unverified
    class exilarch_david_sain conflict
    class rajaraja1 verified
    class rajendra1 verified
    class kulothunga1 verified
    class kulothunga2 verified
    class vikrama_chola verified
    class neriyudaiperumal verified
    class sister_kulothunga conflict
    class rajadhiraja2 verified
    class son_david_chola unverified
    class bagrat2 verified
    class bagrat3 verified
    class george1 verified
    class david_soslan conflict
    class tamar verified
    class george4 verified
    class rusudan_daughter verified
    class rusudan_aunt verified
    class demetrius1 verified
    class borena verified
    class khazar_kagan claim
    class aaron2 unverified
    class daughter_kagan claim
    class david_taman claim
    class tamar_ross conflict
    class george_taman unverified
    class prester_john hub
    class wang_khan claim
    class caras unverified
    class genghis verified
    class batu verified
    class daughter_pj claim
    class daughter_gk claim
    class great_khan claim
    class parsifal unverified
    class lebna_dengal verified
    class david_title claim
    class clan_ross verified
    class roose claim
    class russia claim
    class picts claim
    class druses claim
    class andrews claim
    class st_andrew verified
    class jerusalem_kings claim
    class host_andrews verified
    class pharaoh claim
    class scotia claim
```

## Every edge, with citations

| # | From | To | Relation | Video | Timestamp | Tag | Note |
|---|---|---|---|---|---|---|---|
| 1 | Boaz | King David of Israel (c. 1000 BC) | great-grandfather of (descent) | #22 | 36:09 | **Verified** | Ruth 4:21-22: David is the great-grandson of Boaz. |
| 2 | King David of Israel (c. 1000 BC) | Solomon, son of David | father of (descent) | #12 | 1:34:13 | **Verified** | Bible: Solomon son of David, king of Israel. |
| 3 | Solomon, son of David | Menelik I | father of (descent) | #7 | 29:29 | **Channel claim** | Kebra Nagast tradition: Menelik son of Solomon and the Queen of Sheba. |
| 4 | Queen of Sheba | Menelik I | mother of (descent) | #7 | 29:29 | **Channel claim** | Kebra Nagast tradition. |
| 5 | Menelik I | Kings of Abyssinia / Ethiopia | ancestor of (descent) | #12 | 1:34:13 | **Channel claim** | Kings of Abyssinia are said to be descended from Solomon son of David. |
| 6 | King David of Israel (c. 1000 BC) | Zerubbabel | descendant of (via the exile line) (descent) | #19 | 53:32 | **Channel claim** | Hezekiah traced descent from David through Zerubbabel; the generations between are never given (GAPS M-8). |
| 7 | King David of Israel (c. 1000 BC) | David, 78th descendant (Bagratid claim) | 78th descendant of (claimed) (descent) | #10 | 1:14:30 | **Unverified** | 78 generations claimed, none listed (GAPS M-5). |
| 8 | Aaron | Eleazar, son of Aaron | father of (descent) | #32 | 19:39 | **Verified** | Bible: Eleazar son of Aaron. |
| 9 | Eleazar, son of Aaron | Phinehas, grandson of Aaron | father of (descent) | #32 | 19:39 | **Verified** | Bible: Phinehas, grandson of Aaron, son of Eleazar. |
| 10 | Rechab | Jonadab, son of Rechab | father of (descent) | #23 | 1:25:41 | **Verified** | Bible (Jeremiah 35): Jonadab son of Rechab forbade his descendants wine. |
| 11 | Sargon of Akkad | Naram-Sin, grandson of Sargon | grandfather of (descent) | #11 | 1:12:47 | **Verified** | Standard history: Naram-Sin was Sargon's grandson. |
| 12 | Cush | Havilah, son of Cush | father of (descent) | #24 | 1:09:33 | **Channel claim** | Host reading Genesis 10; ASR garbled ('Havila the son of Kusha'). |
| 13 | The Three Magi | PRESTER JOHN (claimed hub) | ancestor of (descent) | #17 | 9:38 | **Channel claim** | Prester John claimed as a descendant of the Three Magi; also #22 1:23:49, #30 47:16. |
| 14 | King David of Israel (c. 1000 BC) | 'David' - the title (office) | becomes (David as a title) (identity) | #19 | 13:18 | **Channel claim** | The merge mechanism, stated by the host: 'David is a title being passed on... Solomon is still a David.' |
| 15 | PRESTER JOHN (claimed hub) | 'David' - the title (office) | IS (identity) | #19 | 13:18 | **Channel claim** | Prester John is a David because David is a title, not a person. |
| 16 | PRESTER JOHN (claimed hub) | The Exilarch (office, Babylon) | father of (the Exilarchs) (descent) | #27 | 14:01 | **Channel claim** | Also #23 1:02:36: 'Prester John being the father of exilarch.' |
| 17 | PRESTER JOHN (claimed hub) | Solomon I, Exilarch (king of Telmas) | father of (descent) | #31 | 51:04 | **Channel claim** | 'Prester John, father of Solomon the first, the Israelite king of Telmas.' Also #32 1:16:11. |
| 18 | PRESTER JOHN (claimed hub) | Hasdai VI of Babylon | father of (descent) | #19 | 1:03:27 | **Channel claim** | 'Father of Hasdai the sixth of Babylon.' |
| 19 | The Exilarch (office, Babylon) | Hannah, daughter of the Babylonian Exilarch | father of (descent) | #25 | 1:15:04 | **Channel claim** | Hannah, daughter of the Babylonian Exilarch; also #19 1:02:33. |
| 20 | Hannah, daughter of the Babylonian Exilarch | PRESTER JOHN (claimed hub) | spouse of (first wife) (spouse) | #19 | 1:21:46 | **Channel claim** | 'Jadon married his first wife... Hannah the daughter of the Babylonian [Exilarch].' Also #31 38:48. |
| 21 | Hannah, daughter of the Babylonian Exilarch | Solomon I, Exilarch (king of Telmas) | mother of (descent) | #31 | 38:48 | **Channel claim** | Husband of Lady Hannah of Babylon, father of Solomon the first. |
| 22 | Solomon I, Exilarch (king of Telmas) | Solomon II, Babylonian Exilarch | successor of (Exilarch) (descent) | #27 | 1:25:06 | **Channel claim** | 'Solomon II, Babylonian exilarch.' Succession asserted, not traced. |
| 23 | Solomon II, Babylonian Exilarch | Makir, grandson of Solomon II | grandfather of (descent) | #27 | 1:31:38 | **Channel claim** | 'Solomon II and his grandson Makir.' |
| 24 | The Exilarch (office, Babylon) | Hezekiah, last Exilarch (d. 1040) | last of (d. 1040) (descent) | #19 | 53:32 | **Verified** | Wikipedia (COMPARE_CONTRAST §1): last exilarch, Hezekiah, imprisoned and tortured to death in 1040. |
| 25 | The Exilarch (office, Babylon) | David X, 'last Exilarch' (d. 1305) | last of his lineage (d. 1305) (descent) | #25 | 1:19:21 | **Channel claim** | 'The last exilarch of his lineage to reign in Babylon was David the 10th, 1305.' CONFLICTS with Hezekiah (d. 1040) - see GAPS A-4. |
| 26 | King David of Israel (c. 1000 BC) | David Nathan (second Exilarch line) | descendant of (second Exilarch line) (descent) | #14 | 1:30:20 | **Channel claim** | 'Second exilarch line of descendant of King David is David Nathan.' Never placed: no father, son, or dates (GAPS M-11). |
| 27 | The Exilarch (office, Babylon) | Ben David (Exilarch claimant) | claimant of (association) | #25 | 1:13:34 | **Channel claim** | Competition between Ben David and his brother for the post of exilarch. |
| 28 | Jacob (married into the Exilarch family) | The Exilarch (office, Babylon) | married into (association) | #27 | 1:35:15 | **Channel claim** | 'Jacob married into the Davidic exilarch family, married into the line of David.' |
| 29 | Rajadhiraja Chola II (r. 1166-1178) | Exilarch David Sain of Babylon | father of (descent) | #31 | 35:43 | **Channel claim** | 'Exilarch David Sain of Babylon, son of Rajaraja Chola II.' Also phrased as 'exilarch father of exilarch David Sain' (#14 1:24:10) - same claim, since Rajadhiraja = Prester John = father of exilarchs. |
| 30 | Rajaraja Chola I | Rajendra Chola I | father of / successor (descent) | #14 | 36:05 | **Verified** | Standard Chola history as read by the host: Rajendra I, son and successor of Rajaraja I. |
| 31 | Rajendra Chola I | Kulothunga Chola I | ancestor of (descent) | #13 | 1:36:45 | **Channel claim** | Generations between Rajendra I and Kulothunga I (Rajadhiraja I, Rajendra II, Virarajendra, Athirajendra) are never traced (GAPS M-9). |
| 32 | Kulothunga Chola I | Vikrama Chola | father of (descent) | #9 | 1:01:59 | **Verified** | Vikrama Chola, son of Kulothunga I. The verified chain fills the gap the host leaves between Kulothunga I and Kulothunga II. |
| 33 | Vikrama Chola | Kulothunga Chola II | father of (descent) | #9 | 1:01:59 | **Verified** | Chellur plates: Kulothunga II was the son of Vikrama Chola. Some secondary sources call him grandson instead - the sources disagree; see CONFLICT_RESEARCH.md section 9. |
| 34 | Vikrama Chola | Neriyudaiperumal (Sangama Chola) | father of (descent) | #10 | 32:27 | **Verified** | Pallavarayanpettai inscription as reported on Wikipedia: Ediriliperumal (Rajadhiraja II) was 'the son of Neriyudaiperumal and the grandson of Vikrama Chola.' |
| 35 | Neriyudaiperumal (Sangama Chola) | Rajadhiraja Chola II (r. 1166-1178) | father of (descent) | #10 | 32:27 | **Verified** | Wikipedia infobox: Father - Sangama Chola (aka Neriyudaiperumal). This is the verified chain; the host's 'grandson through his mother of Kulothunga II' is a misreading - see the fork edges below. |
| 36 | Vikrama Chola | Rajadhiraja Chola II (r. 1166-1178) | grandfather of (descent) | #10 | 32:27 | **Verified** | Wikipedia: Rajadhiraja II was 'a maternal grandson of Vikrama Chola.' Maternal vs paternal is itself a fork in the sources: the inscription gives the line through his father Neriyudaiperumal, which would make him a paternal grandson. |
| 37 | Kulothunga Chola II | Neriyudaiperumal (Sangama Chola) | brothers (per some historians) (association) | #10 | 32:27 | **Verified** | Wikipedia: 'According to some historians, Neriyudaiperumal the father of Rajadhiraja Chola II was a brother of Kulothunga Chola II and another son of Vikrama Chola.' So Rajadhiraja II is Kulothunga II's NEPHEW, not his grandson. |
| 38 | Kulothunga Chola II | Sister of Kulothunga II (host's claim - unnamed) | father of (HOST'S CLAIM - contradicted) (descent) | #10 | 32:27 | **Channel claim** | FORK - the host's claim, kept, not deleted. CONTRADICTED by the Pallavarayanpettai inscription (Wikipedia): Rajadhiraja II's father was Neriyudaiperumal, grandson of Vikrama Chola. The host misread 'maternal grandson of Vikrama Chola' as 'grandson through his mother of Kulothunga Chola II.' See CONFLICT_RESEARCH.md section 9. |
| 39 | Sister of Kulothunga II (host's claim - unnamed) | Rajadhiraja Chola II (r. 1166-1178) | mother of (HOST'S CLAIM - contradicted) (descent) | #9 | 1:01:59 | **Channel claim** | FORK - the host's claim, kept, not deleted. 'Grandson through his mother of Kulothunga Chola II' (#9 1:01:59; #10 32:07; #13 1:35:54). The verified chain runs through his FATHER Neriyudaiperumal. See CONFLICT_RESEARCH.md section 9. |
| 40 | Rajadhiraja Chola II (r. 1166-1178) | Son of Rajadhiraja II ('a David') | father of (descent) | #35 | 6:24 | **Channel claim** | 'His son is a David, he's a David and a Chola.' |
| 41 | Rajadhiraja Chola II (r. 1166-1178) | PRESTER JOHN (claimed hub) | IS (identity) | #7 | 1:13:17 | **Channel claim** | 'Prester John was Rajadhiraja Chola II.' Also #7 1:13:46, #10 31:40, #14 9:10. |
| 42 | PRESTER JOHN (claimed hub) | Wang Khan (Ong Khan) | IS (also called) (identity) | #19 | 4:07 | **Channel claim** | 'Prester John is also called Wang Khan.' Also #21 43:08, #25 1:05:59. |
| 43 | Caras / Karas | Wang Khan (Ong Khan) | father of (descent) | #26 | 1:13:22 | **Channel claim** | 'John also known as Wang Khan, son of Caras.' Inference: 'Caras' is plausibly ASR for Kurchakus (Khurchakus) Buyruk Khan, Toghrul's father per the sources. See CONFLICT_RESEARCH.md section 6. |
| 44 | PRESTER JOHN (claimed hub) | Genghis Khan | foster father of (descent) | #12 | 13:13 | **Channel claim** | 'They're calling Prester John the foster father of Genghis.' Also #14 46:43, #26 1:13:39 (blood uncle or foster father). |
| 45 | Genghis Khan | Batu Khan, grandson of Genghis | grandfather of (descent) | #26 | 54:15 | **Verified** | Standard Mongol history: Batu Khan, grandson of Genghis Khan. Also #26 1:37:00. |
| 46 | PRESTER JOHN (claimed hub) | Daughter of Prester John (unnamed) | father of (descent) | #38 | 1:26:13 | **Channel claim** | 'Khan wants to marry Prester John's daughter to establish a lineage... a maternal lineage.' Daughter unnamed (GAPS M-7). |
| 47 | The Great Khan | Daughter of the Great Khan (unnamed) | father of (descent) | #6 | 15:51 | **Channel claim** | 'Emperor Prester John taketh always to his wife the daughter of the Great Khan.' Daughter unnamed (GAPS M-3). |
| 48 | Daughter of the Great Khan (unnamed) | PRESTER JOHN (claimed hub) | spouse of (spouse) | #6 | 15:51 | **Channel claim** | One of Prester John's two claimed wives - never reconciled with Hannah (GAPS M-3). |
| 49 | Parsifal / Parzival | PRESTER JOHN (claimed hub) | father / grandfather / nephew of (unsure) (descent) | #32 | 42:29 | **Unverified** | 'Prester John is like the son of Parsifal or grandson or nephew.' The host himself flags the uncertainty (#40 1:16:57). RESOLVED by the source: in Wolfram's Parzival, Prester John is the son of Feirefiz, Parzival's half-brother - i.e. Parzival's NEPHEW. See CONFLICT_RESEARCH.md section 10 and GAPS A-11. |
| 50 | PRESTER JOHN (claimed hub) | Lebna Dengal (David II of Ethiopia, r. 1508-1540) | IS (identity) | #15 | 23:54 | **Channel claim** | 'Call King David many of times: Lebna Dengal... Rajadhiraja Chola.' Also #31 0:55. Lebna Dengal's existence is Verified; the identity is Channel claim. |
| 51 | PRESTER JOHN (claimed hub) | Lebna Dengal (David II of Ethiopia, r. 1508-1540) | ancestor of (descendant of earlier Prester Johns) (descent) | #22 | 41:28 | **Channel claim** | 'The Prester John in the 1500s is just a descendant of the previous Prester Johns.' CONTRADICTS the identity edge above - the host claims both (GAPS A-8). |
| 52 | Bagrat II of Georgia | Bagrat III of Georgia | grandfather of (descent) | #19 | 1:11:42 | **Channel claim** | Host's chain is garbled ('George I was the son of Bagrat III who was the grandson of...'); the intermediate generation (Gurgen II) is not named. |
| 53 | Bagrat III of Georgia | George I of Georgia | father of (descent) | #19 | 1:11:42 | **Verified** | Standard Georgian history: George I was the son of Bagrat III. |
| 54 | George I of Georgia | David Soslan - MERGED NODE | ancestor of (ascribed) (descent) | #7 | 1:10:05 | **Verified** | 18th-century scholar Prince Vakhushti ascribed David Soslan's descent to George I of Georgia. Also #26 1:10:02. |
| 55 | Demetrius I of Georgia | Rusudan, paternal aunt of Tamar | father of (descent) | #7 | 1:16:14 | **Verified** | Rusudan, daughter of Demetrius I; Tamar's paternal aunt. Also #7 1:16:22. |
| 56 | Rusudan, paternal aunt of Tamar | David Soslan - MERGED NODE | patron of (association) | #25 | 1:00:19 | **Verified** | Wikipedia: David was under the patronage of Tamar's paternal aunt Rusudan. Also #7 1:10:21. |
| 57 | David Soslan - MERGED NODE | Queen Tamar of Georgia | spouse of (second husband) (spouse) | #7 | 1:15:37 | **Verified** | David Soslan, Alan prince, second husband of Queen Tamar (married c. 1191, died 1207). Also #7 1:10:38, #25 41:01. |
| 58 | Queen Tamar of Georgia | George IV of Georgia | mother of (descent) | #26 | 1:09:38 | **Verified** | George IV, son of Tamar and David Soslan. |
| 59 | David Soslan - MERGED NODE | George IV of Georgia | father of (descent) | #26 | 1:09:38 | **Verified** | George IV, son of Tamar and David Soslan. |
| 60 | Queen Tamar of Georgia | Rusudan, daughter of Tamar | mother of (descent) | #7 | 1:15:37 | **Verified** | Wikipedia (COMPARE_CONTRAST §1): David Soslan's two children were George and Rusudan, successive monarchs of Georgia. |
| 61 | Borena, mother of Tamar (Alan princess) | Queen Tamar of Georgia | mother of (descent) | #19 | 1:19:30 | **Verified** | Borena, Alan princess, mother of Tamar. |
| 62 | David Soslan - MERGED NODE | Borena, mother of Tamar (Alan princess) | cousin through (Alan kin) (association) | #19 | 1:19:30 | **Verified** | David Soslan was a cousin of Queen Tamar through her Alan mother Borena. |
| 63 | Rusudan, paternal aunt of Tamar | David Soslan - MERGED NODE | mother of (host's reading) (descent) | #10 | 1:09:30 | **Channel claim** | CONFLICTS with the verified record: 'Princess Rusudan, mother of David Soslan, King of Georgia.' Also #13 29:10, 29:25. David Soslan's mother is not Rusudan in the standard record. See GAPS A-3. |
| 64 | David Soslan - MERGED NODE | The Exilarch (office, Babylon) | IS (merged: 'Exilarch David VI Soslan') (identity) | #10 | 43:55 | **Channel claim** | THE FAILED MERGE (COMPARE_CONTRAST §1): 'Sain became a Babylonian exilarch and the husband of Queen Tamar.' The exilarchate ended in 1040, ~150 years before Tamar's marriage in c. 1191. Geni link context 'Exilarch David VI Soslan of Babylon and Georgia' is the bridge - and the link is truncated, so it cannot be opened. Tag is Channel claim; the merge itself is disproven. See GAPS A-1. |
| 65 | Queen Tamar of Georgia | Princess Tamar (Ross / Khazar line) | SAME NAME - two different Tamars (same_name) | #19 | 1:13:47 | **Unverified** | Queen Tamar of Georgia (12th c., Verified) and 'Princess Tamar' of the Ross/Khazar line are two different people sharing one name in the telling. No distinction is drawn on camera. See GAPS A-2. |
| 66 | Rusudan, paternal aunt of Tamar | Rusudan, daughter of Tamar | SAME NAME - two different Rusudans (same_name) | #7 | 1:16:14 | **Unverified** | Rusudan the paternal aunt (daughter of Demetrius I) and Rusudan the daughter of Tamar and David Soslan. Same name, two generations. See GAPS A-3. |
| 67 | The Khazar Kagan | Daughter of the Khazar Kagan (unnamed) | father of (descent) | #22 | 1:28:58 | **Channel claim** | King David of Taman was a grandson of the Khazar Kagan via his daughter. |
| 68 | Daughter of the Khazar Kagan (unnamed) | King David of Taman (Khazar) | mother of (descent) | #22 | 1:28:58 | **Channel claim** | Grandson of the Khazar Kagan through his mother; mother unnamed. |
| 69 | The Khazar Kagan | King David of Taman (Khazar) | grandfather of (descent) | #22 | 1:28:50 | **Channel claim** | 'King David of Taman was a grandson of the Khazar Kagan.' Also #23 1:17:34, #25 1:03:31. |
| 70 | The Khazar Kagan | King Aaron II (Khazar) | IS (possibly the same person) (identity) | #22 | 1:28:58 | **Unverified** | The host gives two versions: grandson of the Khazar Kagan OR of King Aaron II. It is not clear whether Aaron II IS the Kagan. |
| 71 | King David of Taman (Khazar) | Princess Tamar (Ross / Khazar line) | spouse of (spouse) | #19 | 1:13:47 | **Channel claim** | 'Ross princess Tamar... Khazar King David of Taman and their son.' Also #19 1:16:38. |
| 72 | King David of Taman (Khazar) | George, son of David of Taman and Tamar | father of (descent) | #25 | 1:03:15 | **Channel claim** | 'King David of Tamar and their son George... was also a king of the Kard.' ASR garbled ('George zul zenobius'). |
| 73 | Princess Tamar (Ross / Khazar line) | George, son of David of Taman and Tamar | mother of (descent) | #25 | 1:03:15 | **Channel claim** | Same garbled segment as above. |
| 74 | Clan Ross | Roose / Rus | IS (identity) | #9 | 1:27:55 | **Channel claim** | 'Roose... also is that Russia, also is the Clan Ross.' Also #10 38:53. |
| 75 | Roose / Rus | Russia | IS ('Russia gets his name') (identity) | #10 | 38:53 | **Channel claim** | 'Russia, remember Roose... Russia's named after [Clan Ross].' Also #20 17:41, #22 45:16. |
| 76 | Clan Ross | The Picts | IS (identity) | #20 | 57:51 | **Channel claim** | 'Roose, land of Roose, princes of Roose, which is Ross, Clan Ross are the Picts.' No cited source equates a Scottish clan with the Picts or with Russia (COMPARE_CONTRAST §2). |
| 77 | Clan Ross | The Druses | IS (identity) | #23 | 1:30:42 | **Channel claim** | 'The Druses and Clan Ross and Roose who lived in the wilderness.' |
| 78 | The Andrews family | Clan Ross | strongly associated with (association) | #1 | 1:42:57 | **Channel claim** | 'This family was strongly associated with Clan Ross... originally known as Clan Seol Andrea.' Also #21 1:22:44. |
| 79 | The Andrews family | St Andrew | from the race of (association) | #23 | 43:21 | **Channel claim** | 'Andrews, from the race of St Andrew and the Kindred of the kings of Jerusalem.' |
| 80 | The Andrews family | Kings of Jerusalem | kindred of (association) | #23 | 43:21 | **Channel claim** | No generational chain from the kings of Jerusalem to the Andrews family is ever given (GAPS M-4). |
| 81 | The host (Andrews) | The Andrews family | member of (association) | #1 | 1:39:51 | **Verified** | 'My last name is Andrews, as many of y'all know.' The genealogy ends at the genealogist. |
| 82 | Clan Ross | Princess Tamar (Ross / Khazar line) | ancestor of (Ross princess Tamar) (descent) | #19 | 1:13:47 | **Channel claim** | 'Ross princess Tamar... from these offspring come kings... and Princess Scotia of Egypt.' Generations between not given. |
| 83 | The Hebrew Pharaoh | Princess Scotia | father of (descent) | #40 | 31:51 | **Channel claim** | 'Princess Scotia, daughter of the Hebrew Pharaoh.' Scotia is the legendary eponym of Scotland. |
| 84 | Princess Tamar (Ross / Khazar line) | Princess Scotia | ancestor of (descent) | #19 | 1:13:47 | **Channel claim** | 'From these offspring come kings... and Princess Scotia of Egypt.' Garbled ASR; generations between not given. |

## Nodes that carry two identities (the merges, shown, not hidden)

- **David Soslan (MERGED NODE).** Alan prince, second husband of Queen
  Tamar (Verified, Wikipedia) — and, in the channel's telling, a
  Babylonian Exilarch (Channel claim, #10 43:55; Geni 'Exilarch David VI
  Soslan'). The merge is impossible: the exilarchate ended in 1040,
  Tamar married c. 1191. Kept as ONE node on purpose so the merge is
  visible instead of split across two clean-looking people.
- **Prester John (hub).** One node absorbing Rajadhiraja Chola II, Wang
  Khan, David (as a title), Solomon (as a title), Lebna Dengal, and the
  father of the Exilarchs. The identity edges are all Channel claims.
- **Tamar.** Two different people share the name: Queen Tamar of Georgia
  (Verified) and Princess Tamar of the Ross/Khazar line (Channel claim).
  Shown as two nodes joined by a 'SAME NAME' edge, not merged.
- **Rusudan.** Three roles, one name: paternal aunt of Tamar (Verified),
  daughter of Tamar (Verified), and mother of David Soslan (Channel
  claim, conflicts with the record). Shown as two nodes joined by a
  'SAME NAME' edge; the mother-of-David-Soslan claim is a separate edge.
- **Solomon.** Two people, one name: Solomon son of David (10th c. BC,
  Verified biblical) and Solomon I, son of Prester John, king of Telmas
  (12th c. AD, Channel claim). Shown as two nodes.
- **David.** One name doing the work of at least six people across 3,000
  years (King David, David Soslan, David of Taman, David X, David
  Nathan, Lebna Dengal/David II). The title node ('David' — the title)
  is drawn separately from King David so the move is visible.

## Counts

- Nodes: **77**
- Edges: **84** — Verified 26, Channel claim 53, Unverified 5, Inference 0
- Identity edges ('X IS Y'): 11
- Descent edges: 58
- Spouse / association / same-name edges: 15

## What remains open

- 134 of 169 videos are still untranscribed. The Geni-heavy later videos
  (#96-#169) will add lines this tree does not yet have.
- All 193 Geni links are truncated. Any edge resting only on a Geni link
  stays Unverified until a live browser re-resolves it.
- The host shows crests, maps, and family trees on camera; what the
  images themselves show is Unverified until watched.
