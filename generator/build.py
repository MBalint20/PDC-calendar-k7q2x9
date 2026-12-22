import datetime as dt, hashlib
D=dt.date
SPORTTV_UNC="Nem megerősített (várhatóan Sport TV – Sport1/Sport2)"
MAX4_UNC="Nem megerősített (várhatóan MAX4 / NET4+)"
NONE_UNC="Magyar közvetítő még nem ismert. A Players Championship versenyek jellemzően csak a PDCTV streamen láthatók."
EO_UNC="Nem megerősített (várható csatorna még nem ismert)"
# A leírásba kerülő részletes közvetítői szöveg (a helyszín mezőben a rövid tv-szöveg áll).
TV_DETAIL={
 SPORTTV_UNC:("Magyar közvetítő még nem ismert (2027-re nincs hivatalos megerősítés). "
  "BIZONYTALAN: a Sport TV 2024-ben többéves szerződést hosszabbított a PDC-vel a nagy tornákra, "
  "így várhatóan Sport1/Sport2 – ez nem megerősített."),
 MAX4_UNC:("Magyar közvetítő még nem ismert (2027-re nincs hivatalos megerősítés). "
  "BIZONYTALAN: 2026-ban a European Tour versenyeit a MAX4 és a NET4+ adta élőben."),
 EO_UNC:"Magyar közvetítő még nem ismert (új torna, nincs hivatalos információ).",
 "Sport1":"Sport TV – Sport1","Sport2":"Sport TV – Sport2",
 "Sport TV (Sport1 vagy Sport2)":"Sport TV – Sport1 vagy Sport2 (a pontos csatornát lásd a Sport TV műsorában)",
}
def tv_detail(t): return TV_DETAIL.get(t,t)
PDC="https://www.pdc.tv"; PDCE="https://www.pdc-europe.tv"
ev=[]
def add(name,s,e,loc,tv,url,desc,cat,tent=False):
    ev.append(dict(name=name,s=s,e=e,loc=loc,tv=tv,url=url,desc=desc,cat=cat,tent=tent))

add("PDC World Darts Championship 2026/27",D(2026,12,11),D(2027,1,3),"Alexandra Palace (Great Hall), London, Egyesült Királyság",
    "Sport TV (Sport1/Sport2)",PDC,
    "A PDC világbajnokság, 128 játékos. Játékszünet: dec. 24–26. és dec. 31. Döntő: 2027. január 3. Dátumok hivatalosan megerősítve.","Major")
add("Winmau World Masters 2027",D(2027,1,27),D(2027,1,31),"Marshall Arena, Milton Keynes, Egyesült Királyság",SPORTTV_UNC,PDC,
    "Az év első major tornája (a korábbi The Masters helyett). Dátum a PDC 2027-es naptára szerint.","Major")
add("Bahrain Darts Masters 2027 (World Series of Darts)",D(2027,1,14),D(2027,1,15),"Exhibition World Bahrain, Sakhir, Bahrein",SPORTTV_UNC,PDC,
    "A 2027-es World Series of Darts nyitóversenye, 16 játékos. Dátumot a szervezők (BIC/CBX) jelentették be.","World Series")
add("Dubai Darts Masters 2027 (World Series of Darts)",D(2027,1,22),D(2027,1,23),"Coca-Cola Arena, Dubaj, Egyesült Arab Emírségek",SPORTTV_UNC,PDC,
    "A 2027-es World Series második állomása, 16 játékos. A PDC 2026. nov. 24-én jelentette be (jan. 22–23., Coca-Cola Arena).","World Series")
pl=[(D(2027,2,4),"Glasgow","OVO Hydro"),(D(2027,2,11),"Berlin","Uber Arena"),(D(2027,2,18),"Newcastle","Utilita Arena"),
 (D(2027,2,25),"Belfast","The O2 Belfast"),(D(2027,3,4),"Cardiff","Utilita Arena"),(D(2027,3,11),"Nottingham","Motorpoint Arena"),
 (D(2027,3,18),"Dublin","3Arena"),(D(2027,3,25),"Antwerpen","AFAS Dome"),(D(2027,4,1),"Brighton","Brighton Centre"),
 (D(2027,4,8),"Manchester","AO Arena"),(D(2027,4,15),"Rotterdam","Rotterdam Ahoy"),(D(2027,4,22),"Liverpool","M&S Bank Arena"),
 (D(2027,4,29),"Birmingham","Utilita Arena"),(D(2027,5,6),"Leeds","First Direct Arena"),(D(2027,5,13),"Aberdeen","P&J Live"),
 (D(2027,5,20),"Sheffield","Utilita Arena")]
for i,(d,c,v) in enumerate(pl,1):
    add(f"Premier League Darts 2027 – {i}. forduló ({c})",d,d,f"{v}, {c}",SPORTTV_UNC,PDC,
        "BetMGM Premier League, csütörtöki játéknap. 2027-től 10 játékos: mindenki kihagy 3 fordulót az első 15-ből, a 15. forduló után a 9–10. helyezett kiesik.","Premier League")
add("Premier League Darts 2027 – Döntő (Finals Night)",D(2027,5,27),D(2027,5,27),"The O2, London, Egyesült Királyság",SPORTTV_UNC,PDC,
    "A Premier League rájátszása, a legjobb négy játékossal.","Premier League")
add("UK Open 2027",D(2027,3,5),D(2027,3,7),"Butlin's Minehead Resort, Minehead, Egyesült Királyság",SPORTTV_UNC,PDC,
    "Az „FA-kupa a dartsban”: nyílt sorsolású major torna.","Major")
et=[("Baltic Sea Darts Open",D(2027,2,12),D(2027,2,14),"Wunderino Arena, Kiel, Németország"),
 ("Poland Darts Open",D(2027,2,19),D(2027,2,21),"EXPO Kraków, Krakkó, Lengyelország"),
 ("International Darts Open",D(2027,2,26),D(2027,2,28),"Riesa, Németország"),
 ("Darts Grand Prix de France",D(2027,3,19),D(2027,3,21),"Liévin, Franciaország"),
 ("German Darts Grand Prix",D(2027,3,27),D(2027,3,29),"München, Németország"),
 ("European Darts Grand Prix",D(2027,4,2),D(2027,4,4),"Glaspalast, Sindelfingen, Németország"),
 ("European Darts Trophy",D(2027,4,16),D(2027,4,18),"Lokhalle, Göttingen, Németország"),
 ("Austrian Darts Open",D(2027,5,7),D(2027,5,9),"Stadthalle Graz, Graz, Ausztria"),
 ("Czech Darts Open",D(2027,5,21),D(2027,5,23),"Prága, Csehország"),
 ("German Darts Open",D(2027,7,9),D(2027,7,11),"Leverkusen, Németország"),
 ("Slovak Darts Open",D(2027,8,27),D(2027,8,29),"Pozsony (Bratislava), Szlovákia"),
 ("Belgian Darts Open",D(2027,9,3),D(2027,9,5),"Gent, Belgium"),
 ("Swiss Darts Trophy",D(2027,9,10),D(2027,9,12),"Bázel, Svájc"),
 ("Hungarian Darts Trophy",D(2027,10,8),D(2027,10,10),"MVM Dome, Budapest, Magyarország"),
 ("Dutch Darts Championship",D(2027,10,15),D(2027,10,17),"Maastricht, Hollandia")]
for i,(n,s,e,l) in enumerate(et,1):
    extra=" A magyar állomás – a 2026-os kiadás rekord, közel 6000 fős European Tour nézőszámot hozott az MVM Dome-ban." if "Hungarian" in n else ""
    if "France" in n: extra=" Az első PDC-verseny Franciaországban."
    if "Belgian" in n: extra=" Gent először rendez European Tour versenyt."
    add(f"European Tour {i}/15 – {n} 2027",s,e,l,MAX4_UNC,PDCE,
        f"PDC European Tour, 48 fős mezőny, rangsorpontos verseny.{extra}","European Tour")
pc=[(1,(2,8),"Milton Keynes"),(2,(2,9),"Milton Keynes"),(3,(2,16),"Wigan"),(4,(2,17),"Wigan"),(5,(2,23),"Wigan"),(6,(2,24),"Wigan"),
 (7,(3,15),"Leicester"),(8,(3,16),"Leicester"),(9,(4,12),"Wigan"),(10,(4,13),"Wigan"),(11,(4,20),"Leicester"),(12,(4,21),"Leicester"),
 (13,(5,3),"Hildesheim, Németország"),(14,(5,4),"Hildesheim, Németország"),(15,(5,17),"Hildesheim, Németország"),(16,(5,18),"Hildesheim, Németország"),
 (17,(5,31),"Wigan"),(18,(6,1),"Wigan"),(19,(6,15),"Hildesheim, Németország"),(20,(6,16),"Hildesheim, Németország"),
 (21,(7,5),"Leicester"),(22,(7,6),"Leicester"),(23,(7,27),"Hildesheim, Németország"),(24,(7,28),"Hildesheim, Németország"),
 (25,(8,24),"Leicester"),(26,(8,25),"Leicester"),(27,(9,7),"Leicester"),(28,(9,8),"Leicester"),
 (29,(9,21),"'s-Hertogenbosch (Den Bosch), Hollandia"),(30,(9,22),"'s-Hertogenbosch (Den Bosch), Hollandia"),
 (31,(10,5),"Wigan"),(32,(10,6),"Wigan"),(33,(10,19),"Maastricht, Hollandia"),(34,(10,20),"Maastricht, Hollandia")]
for n,(m,d),c in pc:
    loc=c if "," in c else f"{c}, Egyesült Királyság"
    add(f"Players Championship {n} – 2027",D(2027,m,d),D(2027,m,d),loc,NONE_UNC,PDC,
        "PDC ProTour egynapos rangsorverseny Tour Card-tulajdonosoknak (34 esemény 2027-ben).","Players Championship")
add("PDC World Cup of Darts 2027",D(2027,6,10),D(2027,6,13),"Eissporthalle, Frankfurt am Main, Németország",SPORTTV_UNC,PDC,
    "Nemzetek közötti páros világkupa – Magyarország is rendszeres résztvevő.","Major")
add("European Open 2027",D(2027,6,18),D(2027,6,20),"Salzburgarena, Salzburg, Ausztria",EO_UNC,PDCE,
    "Új major torna: minden Tour Card-tulajdonos indul, 750 000 GBP összdíjazás. Első kiadás.","Major")
add("World Matchplay 2027",D(2027,7,17),D(2027,7,25),"Winter Gardens, Blackpool, Egyesült Királyság",SPORTTV_UNC,PDC,
    "Kilencnapos klasszikus nyári major. A Women's World Matchplay július 25-én.","Major")
add("World Series of Darts Finals 2027",D(2027,9,16),D(2027,9,19),"AFAS Live, Amszterdam, Hollandia",SPORTTV_UNC,PDC,
    "A World Series döntője. BIZONYTALAN: a PDC-naptár szept. 16–19-et ír, egyes források 16–20-at; a helyszín az előző évek alapján várható.","World Series",tent=True)
add("World Grand Prix 2027",D(2027,9,27),D(2027,10,3),"Mattioli Arena, Leicester, Egyesült Királyság",SPORTTV_UNC,PDC,
    "Double-in, double-out formátumú major.","Major")
add("European Championship 2027",D(2027,10,26),D(2027,10,31),"Westfalenhallen, Dortmund, Németország",SPORTTV_UNC,PDC,
    "Európa-bajnokság – 2027-től 48 játékos, hat nap, 1 millió GBP díjazás.","Major")
add("Grand Slam of Darts 2027",D(2027,11,6),D(2027,11,14),"Wolverhampton, Egyesült Királyság",SPORTTV_UNC,PDC,
    "Csoportkörös major, meghívásos és kvalifikált mezőnnyel.","Major")
add("Players Championship Finals 2027",D(2027,11,26),D(2027,11,28),"Butlin's Minehead Resort, Minehead, Egyesült Királyság",SPORTTV_UNC,PDC,
    "A ProTour-szezon legjobb 64 játékosának döntője.","Major")

# ---------------------------------------------------------------------------
# CSAK MAGYAR TV-BEN KÖZVETÍTETT VERSENYEK
# A naptárba csak azok kerülnek, amelyeket valamelyik magyar csatorna közvetít
# (vagy várhatóan közvetít). Ami biztosan nem megy magyar tévében, az kimarad.
# EXCLUDE_CATS: teljes kategóriák, amelyeket nem közvetít magyar TV.
# NO_HU_TV: egyes tornák pontos nevei (az add()-ban), amelyekről kiderült,
#           hogy egyik magyar csatorna sem közvetíti.
# ---------------------------------------------------------------------------
EXCLUDE_CATS={"Players Championship"}   # csak PDCTV streamen látható
NO_HU_TV=set()
ev=[e for e in ev if e["cat"] not in EXCLUDE_CATS and e["name"] not in NO_HU_TV]

# ---------------------------------------------------------------------------
# JÁTÉKREND (ülések) – MAGYAR IDŐ SZERINT (Europe/Budapest)
# Ha egy tornához itt ülések szerepelnek, a naptárban az egész napos esemény
# helyett külön időpontos események jelennek meg (délutáni / esti ülés stb.).
# Formátum: (dátum, "kezdés", "várható vége", "megnevezés", tv vagy None)
# A tv None esetén a torna általános közvetítői szövege érvényes.
# Csak a PDC hivatalos játékrendjéből vegyél fel időpontot (UK idő + 1 óra télen,
# nyári időszámításban is +1 óra, mert az Egyesült Királyság is vált).
# ---------------------------------------------------------------------------
SESSIONS={}
def _wc():
    WC_TV="Sport TV (Sport1 vagy Sport2)"
    out=[]
    days=[(D(2026,12,11),None,"20:00","1. kör"),(D(2026,12,12),"13:30","20:00","1. kör"),(D(2026,12,13),"13:30","20:00","1. kör"),
          (D(2026,12,14),None,"20:00","1. kör"),(D(2026,12,15),"13:30","20:00","1. kör"),(D(2026,12,16),"13:30","20:00","1. kör"),
          (D(2026,12,17),"13:30","20:00","1. kör"),(D(2026,12,18),"13:30","20:00","1. kör"),(D(2026,12,19),"13:30","20:00","1. kör"),
          (D(2026,12,20),"13:30","20:00","2. kör"),(D(2026,12,21),"13:30","20:00","2. kör"),(D(2026,12,22),"13:30","20:00","2. kör"),
          (D(2026,12,23),"13:30","20:00","2. kör"),(D(2026,12,27),"13:30","20:00","3. kör"),(D(2026,12,28),"13:30","20:00","3. kör"),
          (D(2026,12,29),"13:30","20:00",("3. kör","3. kör / nyolcaddöntő")),(D(2026,12,30),"13:30","20:00","nyolcaddöntő"),
          (D(2027,1,1),"13:30","20:00","negyeddöntők")]
    for d,aft,eve,rnd in days:
        ra,re=rnd if isinstance(rnd,tuple) else (rnd,rnd)  # (délutáni, esti) forduló
        if aft: out.append((d,aft,"17:30",f"délutáni ülés ({ra})",WC_TV))
        out.append((d,eve,"00:00",f"esti ülés ({re})",WC_TV))
    out.append((D(2027,1,2),"20:30","00:00","elődöntők",WC_TV))
    out.append((D(2027,1,3),"21:00","00:30","DÖNTŐ","Sport1"))  # a DÖNTŐ a Sport1-en (megerősítve)
    return out
SESSIONS["PDC World Darts Championship 2026/27"]=_wc()

def esc(t): return t.replace("\\","\\\\").replace(";","\\;").replace(",","\\,").replace("\n","\\n")
def fold(line):
    b=line.encode("utf-8"); out=[]; cur=b""; lim=75
    for ch in line:
        cb=ch.encode("utf-8")
        if len(cur)+len(cb)>lim:
            out.append(cur); cur=b" "; lim=75
        cur+=cb
    out.append(cur)
    return b"\r\n".join(out).decode("utf-8")
stamp=dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
L=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//PDC Darts 2027 HU//Claude//HU","CALSCALE:GREGORIAN","METHOD:PUBLISH",
 "X-WR-CALNAME:PDC Darts 2027","X-WR-TIMEZONE:Europe/Budapest","X-WR-CALDESC:PDC 2027 versenynaptár magyar közvetítői információkkal",
 "REFRESH-INTERVAL;VALUE=DURATION:PT1H","X-PUBLISHED-TTL:PT1H",
 "BEGIN:VTIMEZONE","TZID:Europe/Budapest","X-LIC-LOCATION:Europe/Budapest",
 "BEGIN:DAYLIGHT","TZOFFSETFROM:+0100","TZOFFSETTO:+0200","TZNAME:CEST","DTSTART:19700329T020000","RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU","END:DAYLIGHT",
 "BEGIN:STANDARD","TZOFFSETFROM:+0200","TZOFFSETTO:+0100","TZNAME:CET","DTSTART:19701025T030000","RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU","END:STANDARD",
 "END:VTIMEZONE"]
seen=set()
for e in sorted(ev,key=lambda x:(x["s"],x["name"])):
    key=(e["name"],e["s"]); assert key not in seen; seen.add(key)
    if e["name"] in SESSIONS:
        # Meghirdetett játéknapok: egész napos esemény helyett időpontos ülések (magyar idő)
        for (d,st,en,label,tv) in SESSIONS[e["name"]]:
            sh,sm=map(int,st.split(":")); eh,em=map(int,en.split(":"))
            s_dt=dt.datetime(d.year,d.month,d.day,sh,sm)
            e_dt=dt.datetime(d.year,d.month,d.day,eh,em)
            if e_dt<=s_dt: e_dt+=dt.timedelta(days=1)
            suid=hashlib.sha1(f"{e['name']}|{d}|{st}".encode()).hexdigest()[:20]+"@pdc-darts-2027.hu"
            stv=tv or e['tv']
            sdesc=(f"{e['name']} – {label}\nKezdés (magyar idő): {d:%Y.%m.%d.} {st}\n"
                   f"Várható befejezés: kb. {e_dt:%H:%M} (becslés, a meccsek hosszától függ)\n"
                   f"Helyszín: {e['loc']}\n\nMagyar közvetítő: {tv_detail(stv)}\n\n{e['desc']}\n\n"
                   f"A kezdési időpont a hivatalos játékrend szerint.\nHivatalos oldal: {e['url']}")
            L+=["BEGIN:VEVENT",f"UID:{suid}",f"DTSTAMP:{stamp}",
                f"DTSTART;TZID=Europe/Budapest:{s_dt:%Y%m%dT%H%M%S}",f"DTEND;TZID=Europe/Budapest:{e_dt:%Y%m%dT%H%M%S}",
                f"SUMMARY:{esc('🎯 '+e['name']+' – '+label)}",f"LOCATION:{esc(stv)}",
                f"DESCRIPTION:{esc(sdesc)}",f"URL:{e['url']}",f"CATEGORIES:{esc('Darts,'+e['cat']).replace(chr(92)+',',',',1)}",
                "STATUS:CONFIRMED","TRANSP:OPAQUE","END:VEVENT"]
        continue
    uid=hashlib.sha1(f"{e['name']}|{e['s']}".encode()).hexdigest()[:20]+"@pdc-darts-2027.hu"
    dur=f"{e['s']:%Y.%m.%d.}" + ("" if e["s"]==e["e"] else f" – {e['e']:%Y.%m.%d.}")
    status=("Dátum státusza: BIZONYTALAN / nem hivatalosan megerősített." if e["tent"]
            else "Dátum státusza: a PDC hivatalos naptára / szervezői bejelentés szerint.")
    desc=(f"{e['name']}\nIdőtartam: {dur}\nHelyszín: {e['loc']}\n\n"
          f"Magyar közvetítő: {tv_detail(e['tv'])}\n\n{e['desc']}\n\n{status}\nHivatalos oldal: {e['url']}\n"
          "A pontos kezdési időpontokat (magyar idő) a torna előtt érdemes ellenőrizni.")
    L+=["BEGIN:VEVENT",f"UID:{uid}",f"DTSTAMP:{stamp}",
        f"DTSTART;VALUE=DATE:{e['s']:%Y%m%d}",f"DTEND;VALUE=DATE:{(e['e']+dt.timedelta(days=1)):%Y%m%d}",
        f"SUMMARY:{esc(('[?] ' if e['tent'] else '')+'🎯 '+e['name'])}",f"LOCATION:{esc(e['tv'])}",
        f"DESCRIPTION:{esc(desc)}",f"URL:{e['url']}",f"CATEGORIES:{esc('Darts,'+e['cat']).replace(chr(92)+',',',',1)}",
        f"STATUS:{'TENTATIVE' if e['tent'] else 'CONFIRMED'}","TRANSP:TRANSPARENT","END:VEVENT"]
L.append("END:VCALENDAR")
data="\r\n".join(fold(x) for x in L)+"\r\n"
open("PDC_Darts_2027.ics","w",encoding="utf-8",newline="").write(data)
print(len(ev),"events")
