#!/usr/bin/env python3
"""De verzonnen gegevens van de proefklant qm-demo ("Noordkaai Surveys (demo)"), waaruit de handleidingbeelden komen (tools/beelden.mjs).

Draai: python3 tools/proefklant-vullen.py  — op de dag van de beelden: de planning staat relatief tegenover vandaag.

Naar het voorbeeld van credimatch-docs/tools/proefklant-vullen.py: rechtstreeks in de LOKALE databank (container quaymark-db), niet via de app.
- Herkenbaar en herhaalbaar: elke rij die dit script maakt, krijgt een vaste id (uuid5 van een sleutel). Opnieuw draaien verwijdert precies die
  rijen en zet ze opnieuw. Wat er al stond (de twee demodossiers uit de proeven), blijft staan.
- Alles is VERZONNEN, en deze repo is publiek: geen echte klant, geen echt schip. IMO-nummers beginnen met een 1: ze halen het controlecijfer van
  de app, maar zo'n nummer is nooit aan een schip toegekend (echte beginnen met 5 tot 9). De namen zijn verzonnen samenstellingen. NIETS van de
  oorspronkelijke klant (ADR-57, punt 10).
- De foto's zijn vrije foto's (CC0) uit tools/demofotos (bronnen: BRONNEN.md). Ze worden als bewijsstuk opgeslagen zoals de app dat doet: het
  bestand op <opslag>/bureau-<tenant>/bewijs/<dossier>/<id>_<sha256>.jpg, de SHA-256 in de rij en in de bewijstekst. Zo klopt ook het
  bewijspakket voor de demo.
- De teksten in de dossiers zijn Engels, de gangbare taal van surveyrapporten: zo passen ze bij de beelden in de vier talen.

⚠️ Dit omzeilt de app: geen historiek, geen auditregel, en de grendel "enkel toevoegen" van de DbContext speelt hier niet. Enkel voor de demo.
"""
import datetime as dt, hashlib, json, os, pathlib, shutil, subprocess, sys, uuid

KLANT_DB = 'tenant_quaymark_qm_demo'
CONTAINER = 'quaymark-db'
APP = pathlib.Path(os.environ.get('QUAYMARK_REPO', pathlib.Path.home() / 'projects' / 'adm-quaymark'))
OPSLAG = APP / 'src/Host/Quaymark.Host.Web/bin/Debug/net10.0/App_Data/files'   # Storage:LocalBase, t.o.v. de map waaruit de app draait
FOTOS = pathlib.Path(__file__).resolve().parent / 'demofotos'
NS = uuid.UUID('6b1f0c55-2d7e-4c35-9a52-6b6f6d2d0d51')
TOESTEL = 'Demo-toestel'
VANDAAG = dt.date.today()
NU = dt.datetime.now(dt.timezone.utc).replace(second=0, microsecond=0)


def vid(sleutel):
    return str(uuid.uuid5(NS, f'qm-demo/{sleutel}'))


class Tekstlijst(list):
    """Een Postgres-array van tekst (relaties.rollen), geen jsonb."""


def lit(v):
    if isinstance(v, Tekstlijst):
        return 'ARRAY[' + ', '.join(lit(x) for x in v) + ']::varchar[]'
    if v is None:
        return 'NULL'
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, (dict, list)):
        return lit(json.dumps(v, ensure_ascii=False)) + '::jsonb'
    if isinstance(v, (dt.datetime, dt.date)):
        return lit(v.isoformat())
    return "'" + str(v).replace("'", "''") + "'"


def q(sql, db=KLANT_DB):
    r = subprocess.run(['docker', 'exec', '-i', CONTAINER, 'psql', '-U', 'postgres', '-d', db, '-At', '-v', 'ON_ERROR_STOP=1'],
                       input=sql, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f'⛔ psql: {r.stderr.strip()}')
    return r.stdout.strip()


def rij(tabel, waarden):
    kol = ', '.join(waarden)
    return f'insert into {tabel} ({kol}) values ({", ".join(lit(v) for v in waarden.values())});'


# ── De grendels: enkel lokaal, enkel de proefklant. ──
tenant = q("select id, name from control.tenants where database = 'tenant_quaymark_qm_demo'", db='quaymark_control')
if not tenant or '(demo)' not in tenant:
    raise SystemExit(f'⛔ Geen bureau met "(demo)" in de naam op {KLANT_DB} (gevonden: {tenant or "niets"}). Gestopt; niets geschreven.')
TENANT_ID = tenant.split('|')[0]
TENANT_N = TENANT_ID.replace('-', '')
SURVEYOR = q("select id || '|' || coalesce(display_name, user_name) from control.\"AspNetUsers\" where user_name = 'surveyor.demo'", db='quaymark_control')
if not SURVEYOR:
    raise SystemExit('⛔ De proefsurveyor surveyor.demo bestaat niet. Gestopt; niets geschreven.')
SURVEYOR_ID, SURVEYOR_NAAM = SURVEYOR.split('|')
if not OPSLAG.is_dir():
    raise SystemExit(f'⛔ De opslagmap {OPSLAG} bestaat niet: draait de app al eens lokaal? Gestopt; niets geschreven.')

HQ = q("select id from dossiers.vestigingen where code = 'HQ'")
SOORT = dict(r.split('|') for r in q('select code, id from dossiers.survey_types').splitlines())
CHECKLIST = {c: json.loads(j) for c, j in (r.split('|', 1) for r in q('select code, checklist::text from dossiers.survey_types').splitlines())}
# (19/11/2026) Scheldemond Bevrachting NV en de NOORDKAAI PIONEER kwamen tot dan uit een eerdere demovulling van de app, en drie dossiers (HQ-2026-0002,
# 0009, 0010) uit proeven in de app. "Demogegevens laden" wiste ze, en dit script kon de proefklant dan niet meer terugzetten. Nu maakt het ze zelf
# (relatie 10 en 11, schip 7, dossier 15 tot 17), met wat de handleidingbeelden en de films ervan tonen.

sql = ['begin;']
# Een prestatie of kost op een afrekening of factuur ligt vast (de app weigert haar te wijzigen of te verwijderen): dit script laat ze dus staan, ook als het
# de rij zelf maakte. Tot 18/11/2026 wiste het alle kosten van zijn dossiers, ook een afgerekende kost uit de app: de afrekening telde dan een kost die niet
# meer bestond (SB-FF-2026-001, Parking Zeebrugge 18,50).
VAST = 'afrekening_id is null and factuur_id is null'


def brussel(dag, uur):
    # QM-89 (20/12/2026): een prestatie staat in UTC met de zone van haar vestiging. De demovestigingen staan allebei op Europe/Brussels: de kloktijd met
    # de offset van die dag (zomer- of wintertijd), zodat Postgres er het juiste moment van maakt, los van de zone van de verbinding.
    from zoneinfo import ZoneInfo
    return dt.datetime.fromisoformat(f'{dag}T{uur}:00').replace(tzinfo=ZoneInfo('Europe/Brussels')).isoformat()


def rij_tenzij_vast(tabel, waarden):
    # Bestaat de rij nog (omdat ze vastligt), dan blijft ze zoals ze is.
    return rij(tabel, waarden)[:-1] + ' on conflict (id) do nothing;'


# ── De aanvraag van de film "aanvraag-tot-planning" (19/11/2026): een open webaanvraag die de film AANVAARDT. Aanvaarden maakt een
# dossier met een NIEUWE id die dit script niet kent; dat dossier ruimen we hier eerst op, met alles wat eraan hangt: elke tabel met een
# kolom dossier_id (zo vergeet een nieuwe tabel zich niet) en de journaaltabellen (owner_type 'dossier'). Daarna de aanvraag zelf.
FILM_AANVRAAG = vid('aanvraag/film')
film_dossiers = [r for r in q(f"select dossier_id from dossiers.aanvragen where id = {lit(FILM_AANVRAAG)} and dossier_id is not null").splitlines() if r]
if film_dossiers:
    fl = ', '.join(lit(i) for i in film_dossiers)
    for t in q("select table_schema || '.' || table_name from information_schema.columns where column_name = 'dossier_id' "
               "and table_schema not in ('pg_catalog', 'information_schema') and table_name not in ('aanvragen', 'dossiers') "
               "and table_name in (select table_name from information_schema.tables where table_type = 'BASE TABLE')").splitlines():
        sql.append(f'delete from {t} where dossier_id in ({fl});')
    for t in q("select c.table_schema || '.' || c.table_name from information_schema.columns c join information_schema.columns d "
               "on d.table_schema = c.table_schema and d.table_name = c.table_name and d.column_name = 'owner_type' "
               "where c.column_name = 'owner_id'").splitlines():
        sql.append(f"delete from {t} where owner_type = 'dossier' and owner_id::text in ({fl});")
    # De journaaltabellen met entity_type/entity_id in plaats van owner_type/owner_id (de mappen van het dossier; gemeten 19/11/2026: zes per
    # aanvaard dossier). Enkel in het schema journaal: de historiek heeft dezelfde kolommen, en die ruimt film-opruimen.py op.
    for t in q("select c.table_schema || '.' || c.table_name from information_schema.columns c join information_schema.columns d "
               "on d.table_schema = c.table_schema and d.table_name = c.table_name and d.column_name = 'entity_type' "
               "where c.column_name = 'entity_id' and c.table_schema = 'journaal'").splitlines():
        sql.append(f"delete from {t} where entity_type = 'dossier' and entity_id::text in ({fl});")
# Wie de aanvraag zag (de markering voor het belletje): hangt aan de AANVRAAG, niet aan een dossier.
sql.append(f'delete from dossiers.aanvraag_lezingen where aanvraag_id = {lit(FILM_AANVRAAG)};')
sql.append(f'delete from dossiers.aanvragen where id = {lit(FILM_AANVRAAG)};')
if film_dossiers:
    sql.append(f'delete from dossiers.dossiers where id in ({fl});')

# ── De rondleidingsfilm (09/12/2026): het dossier van de ZEEKLAVER (dossier 18) krijgt zijn veldwerk ECHT, uit de veldapp in de simulator (de clip
# van hoofdstuk 3 en 4), en dus met ids die dit script niet kent. Daarom zoals hierboven: elke tabel met een dossier_id, en het journaal. Een
# uitgegeven factuur blijft (die is vast): staat er een, dan stoppen we, want dan liep er een filmronde zonder terugzetten (zie draaiboek.mjs, film
# quaymark). De portaalaanvraag van dezelfde survey en haar bijlage (de opdrachtbrief) gaan mee weg. ──
RL = vid('dossier/18')
RL_AANVRAAG = vid('aanvraag/rl')
uitgegeven = q(f"select string_agg(coalesce(nummer, '?'), ', ') from financieel.facturen where dossier_id = {lit(RL)} and status <> 'klad'")
if uitgegeven:
    raise SystemExit(f'⛔ Het dossier van de rondleiding heeft een uitgegeven factuur ({uitgegeven}): zet eerst de basisdump van de filmronde terug '
                     '(draaiboek.mjs, film quaymark). Gestopt; niets geschreven.')
for t in q("select table_schema || '.' || table_name from information_schema.columns where column_name = 'dossier_id' "
           "and table_schema not in ('pg_catalog', 'information_schema', 'financieel') and table_name not in ('aanvragen', 'dossiers') "
           "and table_name in (select table_name from information_schema.tables where table_type = 'BASE TABLE')").splitlines():
    sql.append(f'delete from {t} where dossier_id = {lit(RL)};')
sql.append(f"delete from financieel.prestaties where dossier_id = {lit(RL)} and {VAST};")
sql.append(f"delete from financieel.kosten where dossier_id = {lit(RL)} and {VAST};")
sql.append(f"delete from financieel.facturen where dossier_id = {lit(RL)} and status = 'klad';")
for t in q("select c.table_schema || '.' || c.table_name from information_schema.columns c join information_schema.columns d "
           "on d.table_schema = c.table_schema and d.table_name = c.table_name and d.column_name = 'owner_type' "
           "where c.column_name = 'owner_id'").splitlines():
    sql.append(f"delete from {t} where (owner_type = 'dossier' and owner_id::text = {lit(RL)}) or (owner_type = 'aanvraag' and owner_id::text = {lit(RL_AANVRAAG)});")
for t in q("select c.table_schema || '.' || c.table_name from information_schema.columns c join information_schema.columns d "
           "on d.table_schema = c.table_schema and d.table_name = c.table_name and d.column_name = 'entity_type' "
           "where c.column_name = 'entity_id' and c.table_schema = 'journaal'").splitlines():
    sql.append(f"delete from {t} where entity_type = 'dossier' and entity_id::text = {lit(RL)};")
sql.append(f'delete from dossiers.aanvraag_lezingen where aanvraag_id = {lit(RL_AANVRAAG)};')
sql.append(f'delete from dossiers.aanvragen where id = {lit(RL_AANVRAAG)};')

# ── QM-122 (21/12/2026): een geweigerde webaanvraag van 400 dagen geleden, voor het blok Geweigerde aanvragen op het beeld van Bewaartermijnen (de app
#    toont ze 12 maanden na de weigering). Weg met elke rij die naar haar wijst; "Definitief verwijderen" in de app wist ze, en dit script zet ze terug. ──
GEWEIGERD_AANVRAAG = vid('aanvraag/geweigerd')
for t in q("select table_schema || '.' || table_name from information_schema.columns where column_name = 'aanvraag_id' "
           "and table_schema not in ('pg_catalog', 'information_schema')").splitlines():
    sql.append(f'delete from {t} where aanvraag_id = {lit(GEWEIGERD_AANVRAAG)};')
sql.append(f'delete from dossiers.aanvragen where id = {lit(GEWEIGERD_AANVRAAG)};')

# Eerst opruimen wat dit script vroeger maakte (kinderen eerst). De ids zijn vast, dus dit raakt niets anders.
eigen_dossiers = [vid(f'dossier/{i}') for i in range(3, 19)] + [vid('dossier/zb1')]
lijst = ', '.join(lit(i) for i in eigen_dossiers)
for t in ['dossiers.handtekeningen', 'dossiers.notitie_plaatsingen', 'dossiers.spraaknotities', 'dossiers.gezamenlijke_antwoorden', 'dossiers.gezamenlijke_verzoeken', 'dossiers.gezamenlijke_vastleggingen', 'dossiers.gezamenlijke_surveys',
          'dossiers.vergelijking_oordelen', 'dossiers.bewijs_annotaties', 'dossiers.boorddocumenten', 'dossiers.scan_codes', 'dossiers.bericht_lezingen', 'dossiers.bericht_bijlagen', 'dossiers.berichten', 'dossiers.bewijs_zichtbaarheid', 'dossiers.bewijsstukken', 'dossiers.checklist_antwoorden',
          'dossiers.vaststellingen', 'dossiers.dossier_partijen', 'rapporten.rubriek_teksten', 'dossiers.blokkeringen', 'rapporten.ondertekenresultaten', 'rapporten.ondertekenverzoeken', 'rapporten.rapportversies',
          'dossiers.bevestiging_verantwoordingen',   # 19/11/2026: de film rapport-uitgeven laat er een achter (geen vreemde sleutel naar het dossier)
          'berekeningen.gebeurtenissen', 'berekeningen.bunker_peilingen', 'berekeningen.bunker_bdns', 'financieel.kosten', 'berekeningen.draft_metingen', 'berekeningen.ijk_metingen', 'rapporten.documenten',
          'berekeningen.meting_toestellen']:   # P6 stap 2 (22/11/2026)
    sql.append(f'delete from {t} where dossier_id in ({lijst})' + (f' and {VAST}' if t == 'financieel.kosten' else '') + ';')
sql.append(f'delete from dossiers.dossiers where id in ({lijst});')
# Het register van de bewaartermijnen (Q3) voor de eigen dossiers: een proef wist HQ-2018-0042, en dan zou elke run een regel bijzetten.
sql.append(f'delete from dossiers.verwijderregister where dossier_id in ({lijst});')
eigen_relaties = ', '.join(lit(vid(f'relatie/{k}')) for k in range(1, 12))
sql.append(f'delete from relaties.contactpersonen where relatie_id in ({eigen_relaties});')
sql.append(f'delete from relaties.relaties where id in ({eigen_relaties});')
sql.append(f"delete from berekeningen.ijkbrieven where schip_id in ({', '.join(lit(vid(f'schip/{k}')) for k in range(1, 9))});")   # D9
sql.append(f"delete from dossiers.schepen where id in ({', '.join(lit(vid(f'schip/{k}')) for k in range(1, 9))});")
sql.append(f"delete from rapporten.standaardteksten where id in ({', '.join(lit(vid(f'standaardtekst/{k}')) for k in range(1, 4))});")
sql.append(f"delete from rapporten.woordenlijst where id in ({', '.join(lit(vid(f'woordterm/{k}')) for k in range(1, 4))});")

# ── Een tweede vestiging. ──
ZB = vid('vestiging/zb')
sql.append(f'delete from dossiers.vestigingen where id = {lit(ZB)} and not exists (select 1 from dossiers.dossiers where vestiging_id = {lit(ZB)});')
sql.append(f"insert into dossiers.vestigingen (id, code, naam, land, tijdzone, actief) values ({lit(ZB)}, 'ZB', {lit(json.dumps(dict(nl='Zeebrugge', fr='Zeebruges', en='Zeebrugge', de='Zeebrugge')))}::jsonb, 'BE', 'Europe/Brussels', true) "
           'on conflict (id) do nothing;')

# ── Relaties: verzonnen bedrijven. (sleutel, naam, rollen, land, gemeente, contactpersonen) ──
RELATIES = [
    (1, 'Kaaimeeuw Rederij NV', ['reder'], 'BE', '8400', 'Oostende', 'Zeedijk 12', 'nl', [('An Verhaegen', 'Technical superintendent'), ('Pieter Claeys', 'Fleet manager')]),
    (2, 'Polderwacht Verzekeringen NV', ['verzekeraar', 'opdrachtgever'], 'BE', '9000', 'Gent', 'Kouter 4', 'nl', [('Sofie De Wilde', 'Claims handler')]),
    (3, 'Hanzekring P&I (demo)', ['pi_club'], 'NL', '3011', 'Rotterdam', 'Boompjes 40', 'en', [('Mark Jansen', 'Claims executive')]),
    (4, 'Brakwater Terminals NV', ['terminal'], 'BE', '2030', 'Antwerpen', 'Kaai 730', 'nl', [('Koen Mertens', 'Operations')]),
    (5, 'Duinroos Agencies BV', ['agent'], 'NL', '4381', 'Vlissingen', 'Boulevard 9', 'nl', []),
    (6, 'Estuaire Expertises SARL', ['tegenexpert'], 'FR', '76600', 'Le Havre', 'Quai de Southampton 3', 'fr', [('Claire Morel', 'Expert maritime')]),
    (7, 'Nordlicht Schiffsmakler GmbH', ['makelaar'], 'DE', '20457', 'Hamburg', 'Am Sandtorkai 7', 'de', []),
    (8, 'Scheldester Chartering BV', ['bevrachter', 'opdrachtgever'], 'NL', '3072', 'Rotterdam', 'Wilhelminakade 50', 'en', [('Eva de Vries', 'Chartering manager')]),
    (9, 'Ankerpunt Scheepsherstel NV', ['hersteller'], 'BE', '2030', 'Antwerpen', 'Droogdokkenweg 3', 'nl', [('Bart Willems', 'Estimator')]),
    (10, 'Scheldemond Bevrachting NV', ['bevrachter', 'opdrachtgever'], 'BE', '9000', 'Gent', 'Voorhavenlaan 21', 'nl', [('Pieter Claes', 'Chartering manager')]),
    (11, 'Peeters Shipping BV', ['opdrachtgever'], 'BE', '2030', 'Antwerpen', 'Kattendijkdok-Oostkaai 5', 'nl', [('Lies Peeters', 'Operations')]),
]
REL = {}
# De opkuis bovenaan wist relatie 1 tot 9: groeit deze lijst, dan moet die grens mee (anders botst een tweede run op de primaire sleutel).
assert len(RELATIES) <= 11, 'Vergroot de opkuis van de relaties (range bovenaan).'
for k, naam, rollen, land, pc, gem, straat, taal, contacten in RELATIES:
    REL[k] = vid(f'relatie/{k}')
    dom = naam.split()[0].lower()
    sql.append(rij('relaties.relaties', dict(id=REL[k], soort='bedrijf', naam=naam, ondernemingsnummer=None, land=land, straat=straat, postcode=pc,
               gemeente=gem, email=f'info@{dom}.example', telefoon=None, taal=taal, rollen=Tekstlijst(rollen), opmerking=None, actief=True,
               created_at=NU - dt.timedelta(days=60 - k), archived_on_utc=None)))
    for i, (cn, functie) in enumerate(contacten):
        sql.append(rij('relaties.contactpersonen', dict(id=vid(f'contact/{k}/{i}'), relatie_id=REL[k], naam=cn, functie=functie,
                   email=f"{cn.split()[0].lower()}@{dom}.example", telefoon=None, taal=taal)))
REL['scheldemond'] = REL[10]
REL['peeters'] = REL[11]

# ── Raamafspraken met een termijn tot het rapport (K6; 19/11/2026: tot dan uit de demovulling van de app). Zo staan HQ-2026-0002 (twee werkdagen vanaf
#    de opdracht) en de dossiers van Polderwacht (drie werkdagen, schade twee) onder Termijnen op het dashboard: de film aan-de-slag zoekt er HQ-2026-0002.
#    Termijnen in camelCase, zoals de app jsonb bewaart. ──
RAAM = [(1, REL[2], 3, [('damage', 2)], 'Demo: framework agreement with report deadline'), (2, REL[10], 2, [], 'Demo: report within two working days')]
sql.append(f"delete from financieel.raamafspraken where id in ({', '.join(lit(vid(f'raamafspraak/{k}')) for k, *_ in RAAM)});")
for k, rel, termijn, per_soort, opm in RAAM:
    sql.append(rij('financieel.raamafspraken', dict(id=vid(f'raamafspraak/{k}'), relatie_id=rel, van=None, tot=None, soorten=[], opmerking=opm,
               created_at=NU - dt.timedelta(days=30), termijn_werkdagen=termijn,
               termijnen=[{'surveyTypeId': SOORT[c], 'werkdagen': w} for c, w in per_soort if c in SOORT])))

# ── Schepen. IMO met een 1 vooraan (zie boven). ──
SCHEPEN = [
    (1, 'zeevaart', 'KAAIMEEUW', '1020306', None, 'BE', 'Bulk carrier', 2011, 32400, 56800, 'BV', 5, None),
    (2, 'zeevaart', 'SCHELDESTER', '1040502', None, 'NL', 'General cargo', 2016, 8900, 12500, 'DNV', 3, None),
    (3, 'zeevaart', 'POLDERWIND', '1060708', None, 'MT', 'Bulk carrier', 2009, 43000, 81500, 'LR', 7, None),
    (4, 'zeevaart', 'BRAKWATER TRADER', '1080904', None, 'CY', 'Multipurpose', 2013, 11200, 14900, 'BV', 2, None),
    (5, 'zeevaart', 'DUINROOS', '1112135', None, 'PT', 'Product tanker', 2018, 29700, 49900, 'ABS', None, 12),
    (6, 'binnenvaart', 'JOHANNA-W', None, '06099991', 'BE', 'Motorvrachtschip', 2004, None, 3200, None, 2, None),
    (7, 'zeevaart', 'NOORDKAAI PIONEER', '1001178', None, 'MT', 'General cargo', 2016, 9800, 12650, 'BV', 3, None),
    # De rondleidingsfilm (09/12/2026): het bulkschip van de on-hire survey. Dezelfde gegevens als in de opdrachtbrief (demodocumenten/opdrachtbrief.mjs).
    (8, 'zeevaart', 'ZEEKLAVER', '1090806', None, 'MT', 'Bulk carrier', 2014, 33100, 58200, 'BV', 5, None),
]
SCHIP = {}
for k, soort, naam, imo, eni, vlag, typ, bj, gt, dwt, klasse, ruimen, tanks in SCHEPEN:
    SCHIP[k] = vid(f'schip/{k}')
    sql.append(rij('dossiers.schepen', dict(id=SCHIP[k], soort=soort, naam=naam, imo=imo, eni=eni, vlag=vlag, type=typ, bouwjaar=bj, gt=gt, dwt=dwt,
               klasse=klasse, actief=True, archived_on_utc=None, aantal_ruimen=ruimen, aantal_tanks=tanks)))
SCHIP['pioneer'] = SCHIP[7]


def om(dagen, uur=8, minuut=0):
    """Een moment t.o.v. vandaag, in Brusselse tijd (UTC+1 in november), als UTC."""
    d = VANDAAG + dt.timedelta(days=dagen)
    return dt.datetime(d.year, d.month, d.day, uur - 1, minuut, tzinfo=dt.timezone.utc)


# ── Dossiers. (sleutel, vestiging, nummer, soort, schip, opdrachtgever, haven, terminal, status, dagen t.o.v. vandaag, velden, omschrijving) ──
# 18/11/2026: elk dossier hier krijgt een surveyor en een tijdstip; dan is de status minstens 'gepland' (dezelfde regel als de app: Planregels.StatusNaPlanning).
DOSSIERS = [
    ('3', HQ, 'HQ-2026-0003', 'damage', 1, 2, 'BEANR', 'Kaai 730', 'in_uitvoering', -1,
     {'datum_schade': (VANDAAG - dt.timedelta(days=3)).isoformat(), 'oorzaak': 'Contact with grab during discharge', 'geraamde_kost': '18500', 'lading': 'Steel coils'},
     'Damage to tank top and hatch coaming in hold 3 after discharge'),
    ('4', ZB, 'ZB-2026-0001', 'on_hire', 2, 8, 'BEZEE', 'Albert II-dok', 'afgesloten', -41,
     {'bunker_hfo': '312.5', 'bunker_mgo': '48.2', 'weer': 'Overcast, wind SW 4'}, 'Delivery into time charter'),
    ('5', ZB, 'ZB-2026-0002', 'off_hire', 2, 8, 'BEZEE', 'Albert II-dok', 'rapportage', -2,
     {'bunker_hfo': '187.0', 'bunker_mgo': '31.6', 'weer': 'Clear, wind W 3'}, 'Redelivery from time charter'),
    ('6', HQ, 'HQ-2026-0004', 'draft', 3, 'scheldemond', 'NLRTM', 'EMO terminal', 'gepland', 1,
     {'lading': 'Coal', 'soort_meting': 'initieel', 'densiteit': '1.025'}, None),
    ('7', HQ, 'HQ-2026-0005', 'hatch_cover', 4, 1, 'BEGNE', 'Kluizendok', 'gepland', 3, {'methode': 'ultrasoon', 'aantal_luiken': '4'}, None),
    # 14/11/2026: vandaag in uitvoering (was gepland over twee dagen), zodat de checklist met een staat per punt en de aanbevelingen ingevuld kunnen zijn.
    ('8', HQ, 'HQ-2026-0006', 'condition', 5, 3, 'FRDKK', None, 'in_uitvoering', 0, {'doel': 'P&I', 'weer': None}, 'P&I condition survey before entry'),
    ('9', HQ, 'HQ-2026-0007', 'bunker', 'pioneer', 'scheldemond', 'BEANR', 'Kaai 526', 'afgesloten', -12,
     {'product': 'VLSFO', 'hoeveelheid': '640', 'temperatuur': '41'}, None),
    ('10', ZB, 'ZB-2026-0003', 'sampling', 6, 2, 'BEGNE', 'Rodenhuizedok', 'in_uitvoering', 0,
     {'lading': 'Wheat', 'aantal_stalen': '6', 'labo': 'Demo Lab Gent'}, None),
    # Q3: drie OUDE afgesloten dossiers. 0042 en 0117 zijn hun bewaartermijn (BE: 7 jaar) voorbij; 2017-0008 ook, maar is juridisch geblokkeerd en
    # mag dus nooit op de lijst "Termijn verstreken" komen. De afsluitdatum zet een update verder (de lus kent die kolom niet).
    ('11', HQ, 'HQ-2018-0042', 'damage', 3, 2, 'BEANR', 'Kaai 869', 'afgesloten', -3165,
     {'oorzaak': 'Heavy weather during sea passage', 'lading': 'Bagged rice'}, 'Heavy weather damage to cargo in hold 2'),
    ('12', HQ, 'HQ-2019-0117', 'condition', 4, 3, 'BEGNE', 'Kluizendok', 'afgesloten', -2700, {'doel': 'P&I', 'weer': None}, 'P&I condition survey'),
    ('13', HQ, 'HQ-2017-0008', 'damage', 1, 2, 'BEANR', 'Kaai 730', 'afgesloten', -3400, {'oorzaak': 'Collision with quay'}, 'Quay contact, claim in court'),
    # 19/11/2026: tot dan uit proeven in de app (zie boven). 15 = nog niet ingepland, 16 = van de freelancer (morgen 08:00), 17 = zonder surveyor, het
    # voorbeeld van een belangenconflict bij HQ-2026-0003 (zelfde schip, Kaaimeeuw Rederij is daar partij). Tijd en surveyor zet een update hieronder.
    ('15', HQ, 'HQ-2026-0002', 'draft', 'pioneer', 'scheldemond', 'BEANR', 'Kaai 1333', 'nieuw', -6,
     {'lading': 'Steel products', 'soort_meting': 'initieel', 'densiteit': '1.012'}, 'Initial and final draft survey, loading of steel products'),
    ('16', HQ, 'HQ-2026-0009', 'draft', 'pioneer', 'peeters', 'BEANR', 'Kaai 1333', 'nieuw', 1,
     {'lading': 'Steel coils', 'soort_meting': 'initieel', 'densiteit': '1.015'}, 'Draft survey before loading'),
    ('17', HQ, 'HQ-2026-0010', 'condition', 1, 1, None, None, 'nieuw', 0, {'doel': 'P&I', 'weer': None}, 'Condition survey for P&I entry'),
    # De rondleidingsfilm (09/12/2026): de on-hire conditiesurvey op de ZEEKLAVER voor Scheldester Chartering, vandaag om 08:00 bij de proefsurveyor.
    # Zo staat hij in de veldapp onder Vandaag voor de clip. Het veldwerk komt ECHT uit die clip (opgeruimd bovenaan); de film zet het dossier
    # daarna zelf terug op Nieuw zonder tijdstip, om het in hoofdstuk 2 in te plannen (draaiboek.mjs, film quaymark).
    ('18', HQ, 'HQ-2026-0011', 'condition', 8, 8, 'BEANR', 'Kaai 1333', 'gepland', 0, {'doel': 'charter', 'weer': None},
     'On-hire condition survey on delivery into time charter'),
]
# D9 (15/11/2026): een meting op ijkschalen op het binnenschip JOHANNA-W. Enkel als het bureau de binnenvaarttypes heeft (de knop in Instellingen,
# Soorten survey): de catalogus van de app is de enige bron van die soorten, dit script maakt ze niet zelf.
if 'ijkmeting' in SOORT:
    DOSSIERS.append(('14', HQ, 'HQ-2026-0008', 'ijkmeting', 6, 2, 'BEANR', 'Kaai 116', 'in_uitvoering', 0,
                     {'lading': 'Sand', 'handeling': 'laden', 'hoeveelheid_vrachtbrief': '1550'}, 'Loading of sand, gauging before and after'))
else:
    print('ℹ️  Geen soort "ijkmeting" in dit bureau: HQ-2026-0008 (meting op ijkschalen) wordt overgeslagen. Klik eerst op "Binnenvaarttypes toevoegen".')
# ⚠️ Een ongeldige code geeft in de app GEEN fout, enkel een leeg keuzevak (gezien op het eerste beeld, 13/11/2026: "Calm" in plaats van
# "kalm"). Daarom de codes uit de app zelf (Omstandigheden in Dossiers.cs, de keuzes per veld in de databank) en weigeren wat er niet in staat.
import re
_bron = (APP / 'src/Core/Quaymark.Core.Contracts/Dossiers/Dossiers.cs').read_text()
CODES = {n: re.findall(r'"([a-z_]+)"', re.search(rf'{n}Codes = \[([^\]]*)\]', _bron).group(1)) for n in ('Weer', 'Zee', 'Zicht')}
KEUZES = {}
for r in q("select code || '|' || (e->>'sleutel') || '|' || (e->'keuzes')::text from dossiers.survey_types, jsonb_array_elements(velden) e "
           "where e->>'soort' = 'keuze'").splitlines():
    c, k, j = r.split('|', 2)
    KEUZES[(c, k)] = json.loads(j)


def toets(k, soort, velden, omst):
    for veld, codes in (('weer', CODES['Weer']), ('zee', CODES['Zee']), ('zicht', CODES['Zicht'])):
        if omst.get(veld) is not None and omst[veld] not in codes:
            raise SystemExit(f'⛔ dossier {k}: {veld} = "{omst[veld]}" is geen code van de app ({", ".join(codes)}). Gestopt; niets geschreven.')
    for veld, waarde in velden.items():
        if (soort, veld) in KEUZES and waarde not in KEUZES[(soort, veld)]:
            raise SystemExit(f'⛔ dossier {k}: {veld} = "{waarde}" staat niet in de keuzes van {soort} ({KEUZES[(soort, veld)]}). Gestopt; niets geschreven.')


DOS = {}
for k, vest, nr, soort, schip, opdr, haven, terminal, status, dagen, velden, omschr in DOSSIERS:
    DOS[k] = vid(f'dossier/{k}')
    velden = {a: b for a, b in velden.items() if b is not None}
    omst = ({'zee': 'kalm', 'weer': 'bewolkt', 'zicht': 'goed', 'ligplaats': f'{terminal}, port side alongside'} if k in ('3', '5')
            else {'zee': None, 'weer': None, 'zicht': None, 'ligplaats': None})
    toets(k, soort, velden, omst)   # dezelfde waarden als die hieronder geschreven worden
    sql.append(rij('dossiers.dossiers', dict(
        id=DOS[k], nummer=nr, vestiging_id=vest, survey_type_id=SOORT[soort], schip_id=SCHIP[schip], opdrachtgever_id=REL[opdr],
        referentie_opdrachtgever=f'CL-{2026}-{400 + int(k)}', haven_locode=haven, terminal=terminal,
        datum_opdracht=VANDAAG + dt.timedelta(days=min(dagen, 0) - 2), gepland_op=om(dagen, 9 if int(k) % 2 else 14),
        status=status, taal='en', munt='EUR', omschrijving=omschr, velden=velden, created_at=NU - dt.timedelta(days=max(2 - dagen, 1)),
        archived_on_utc=None, surveyor_id=SURVEYOR_ID,
        afgesloten_op=(VANDAAG + dt.timedelta(days=dagen)) if status == 'afgesloten' else None,
        aanwezigen=[{'naam': 'Capt. R. Lindqvist', 'functie': 'Master', 'partij': None}, {'naam': 'K. Mertens', 'functie': 'Terminal operations', 'partij': None}]
        if k in ('3', '5') else [],
        gekoppeld_dossier_id=DOS.get('4') if k == '5' else None,
        omstandigheden=omst)))

# 15 en 17 zonder tijdstip, 17 ook zonder surveyor; 16 morgen om 08:00 (de freelancer krijgt hem verderop).
sql.append(f"update dossiers.dossiers set gepland_op = null where id in ({lit(DOS['15'])}, {lit(DOS['17'])});")
sql.append(f"update dossiers.dossiers set surveyor_id = null where id = {lit(DOS['17'])};")
sql.append(f"update dossiers.dossiers set gepland_op = {lit(om(1, 8))} where id = {lit(DOS['16'])};")
# 18: vandaag 08:00, met de referentie uit de opdrachtbrief.
sql.append(f"update dossiers.dossiers set gepland_op = {lit(om(0, 8))}, referentie_opdrachtgever = 'TC-207' where id = {lit(DOS['18'])};")

# Partijen bij het hoofddossier en de off-hire.
for k, rel, rol, ref in [('3', 1, 'reder', 'KM-OPS-2211'), ('3', 4, 'terminal', None), ('3', 3, 'pi_club', 'HK/26/0912'), ('3', 6, 'tegenexpert', None),
                         ('5', 8, 'bevrachter', 'TC-118'), ('5', 1, 'reder', None), ('4', 8, 'bevrachter', 'TC-118'), ('4', 1, 'reder', None)]:
    sql.append(rij('dossiers.dossier_partijen', dict(id=vid(f'partij/{k}/{rel}'), dossier_id=DOS[k], relatie_id=REL[rel], rol=rol, referentie=ref)))

# ── Vaststellingen met een foto. (dossier, sleutel, plaats, nummer, categorie, ernst, omschrijving, foto, uren t.o.v. de dag, lat, lon) ──
VASTSTELLINGEN = [
    ('3', 'a', 'ruim', '3', 'deuk', 'matig', 'Tank top plating indented over approx. 1.2 x 0.8 m, forward part of hold 3.', 'laadruim.jpg', 9.2, 51.2723, 4.3389),
    ('3', 'b', 'ruim', '3', 'corrosie', 'gering', 'Coating damage and light corrosion on the hold side plating, port side.', 'roestige-plaat.jpg', 9.5, 51.2723, 4.3390),
    ('3', 'c', 'luik', '3', 'deuk', 'ernstig', 'Hatch coaming top plate bent; rubber packing torn over approx. 2 m.', 'dek-met-luiken.jpg', 10.1, 51.2724, 4.3391),
    ('3', 'd', 'dek', None, 'vervuiling', 'geen', 'Cargo residues in the passage alongside the holds, removed during attendance.', 'gang-langs-ruimen.jpg', 10.6, 51.2724, 4.3392),
    ('4', 'a', 'luik', '2', 'deuk', 'gering', 'Minor indent on hatch cover 2, starboard side.', 'dek-met-luiken.jpg', 8.4, 51.3330, 3.2050),
    ('4', 'b', 'dek', None, 'corrosie', 'gering', 'Light corrosion on main deck around the forward mooring area.', 'dek-op-zee.jpg', 8.9, 51.3331, 3.2052),
    ('5', 'a', 'luik', '2', 'deuk', 'gering', 'Indent on hatch cover 2, starboard side, as before.', 'dek-met-luiken.jpg', 8.3, 51.3330, 3.2051),
    ('5', 'b', 'ruim', '1', 'scheur', 'matig', 'Crack in the hold ladder lower platform, hold 1.', 'gang-langs-ruimen.jpg', 8.8, 51.3332, 3.2049),
    ('5', 'c', 'dek', None, 'corrosie', 'matig', 'Corrosion on main deck around the forward mooring area, increased.', 'dek-op-zee.jpg', 9.2, 51.3331, 3.2052),
    ('5', 'd', 'ruim', '2', 'corrosie', 'gering', 'Coating breakdown on the hold side plating, hold 2.', 'roestige-plaat.jpg', 9.6, 51.3333, 3.2050),
    ('11', 'a', 'ruim', '2', 'vervuiling', 'matig', 'Wet and mouldy bags in the top tiers of hold 2.', 'laadruim.jpg', 10.0, 51.2801, 4.3205),
]
DAG = {'3': -1, '4': -41, '5': -2, '11': -3166}
VS = {}
for k, s, plaats, nummer, cat, ernst, omschr, foto, uur, lat, lon in VASTSTELLINGEN:
    vs = VS[(k, s)] = vid(f'vaststelling/{k}/{s}')
    op = om(DAG[k], int(uur), int(uur % 1 * 60))
    sql.append(rij('dossiers.vaststellingen', dict(id=vs, klant_id=vid(f'klant/vaststelling/{k}/{s}'), dossier_id=DOS[k], plaats=plaats,
               plaats_nummer=nummer, categorie=cat, ernst=ernst, omschrijving=omschr, checklist_sleutel=None, vervangt_id=None, vervang_reden=None,
               gebruiker_id=SURVEYOR_ID, gebruiker_naam=SURVEYOR_NAAM, opgenomen_op=op, ontvangen_op=op + dt.timedelta(minutes=2), toestel=TOESTEL)))
    data = (FOTOS / foto).read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    bid = vid(f'bewijs/{k}/{s}')
    sleutel = f"bureau-{TENANT_N}/bewijs/{DOS[k].replace('-', '')}/{bid.replace('-', '')}_{sha}.jpg"
    doel = OPSLAG / sleutel
    doel.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(FOTOS / foto, doel)
    late, lone = round(lat * 1e7), round(lon * 1e7)
    sql.append(rij('dossiers.bewijsstukken', dict(id=bid, klant_id=vid(f'klant/bewijs/{k}/{s}'), dossier_id=DOS[k], vaststelling_id=vs,
               checklist_antwoord_id=None, sha256=sha, bewijstekst=f"qm1|{sha}|{op.strftime('%Y-%m-%dT%H:%M:%SZ')}|{late}|{lone}|450",
               opgenomen_op=op, lat_e7=late, lon_e7=lone, nauwkeurigheid_cm=450, storage_key=sleutel, bestandsnaam=f'IMG_{4100 + len(VS)}.jpg',
               content_type='image/jpeg', grootte=len(data), gebruiker_id=SURVEYOR_ID, gebruiker_naam=SURVEYOR_NAAM,
               ontvangen_op=op + dt.timedelta(minutes=3), toestel=TOESTEL)))

# De vergelijking off-hire ↔ on-hire: twee oordelen, de andere twee open (zo toont het beeld beide standen).
for s, bestond in [('a', True), ('c', False)]:
    sql.append(rij('dossiers.vergelijking_oordelen', dict(id=vid(f'oordeel/5/{s}'), dossier_id=DOS['5'], vaststelling_id=VS[('5', s)], bestond_al=bestond,
               gebruiker_id=SURVEYOR_ID, gebruiker_naam=SURVEYOR_NAAM, op=om(-1, 15))))

# ── Checklist: het hoofddossier volledig, de off-hire gedeeltelijk. ──
UITSLAG = {'3': ['in_orde', 'in_orde', 'in_orde', 'niet_in_orde', 'nvt', 'in_orde'], '5': ['in_orde', 'in_orde', 'niet_in_orde']}
SOORT_VAN = {k: s for k, _, _, s, *_ in DOSSIERS}
for k, uitslagen in UITSLAG.items():
    for i, (punt, uitslag) in enumerate(zip(CHECKLIST[SOORT_VAN[k]], uitslagen)):
        op = om(DAG[k], 11, 5 * i)
        sql.append(rij('dossiers.checklist_antwoorden', dict(id=vid(f'antwoord/{k}/{punt["sleutel"]}'), klant_id=vid(f'klant/antwoord/{k}/{punt["sleutel"]}'),
                   dossier_id=DOS[k], sleutel=punt['sleutel'], label=punt['label'], verplicht=punt.get('verplicht', False),
                   foto_verplicht=punt.get('fotoVerplicht', False), uitslag=uitslag,
                   opmerking='Packing torn, see findings' if uitslag == 'niet_in_orde' else None,
                   gebruiker_id=SURVEYOR_ID, gebruiker_naam=SURVEYOR_NAAM, opgenomen_op=op, ontvangen_op=op + dt.timedelta(minutes=1), toestel=TOESTEL)))

# ── Conditiesurvey (14/11/2026): de soort krijgt de staat in vier stappen en standaardbevindingen per punt (dezelfde als de startcatalogus van de app), en
#    HQ-2026-0006 een ingevulde checklist met drie gebreken. Verzonnen, algemeen geformuleerd. ──
def SB(prio, bev, aanb):
    return {'bevinding': dict(zip(['nl', 'fr', 'en', 'de'], bev)), 'aanbeveling': dict(zip(['nl', 'fr', 'en', 'de'], aanb)), 'prioriteit': prio}
BEVINDINGEN = {
    'romp': [SB('drie_maanden', ['Plaatselijke corrosie en verfschade op de romp.', 'Corrosion locale et dégâts de peinture sur la coque.', 'Local corrosion and paint damage on the hull.', 'Örtliche Korrosion und Farbschäden am Rumpf.'],
                ['Ontroesten en opnieuw in de verf zetten.', 'Décaper et repeindre.', 'Derust and repaint.', 'Entrosten und neu streichen.']),
             SB('onmiddellijk', ['Deuk met scheur in de huidbeplating.', 'Enfoncement avec fissure dans le bordé.', 'Indent with crack in the shell plating.', 'Beule mit Riss in der Außenhaut.'],
                ['Herstellen vóór vertrek en laten keuren door het klassebureau.', 'Réparer avant le départ et faire contrôler par la société de classification.', 'Repair before departure and have it surveyed by class.', 'Vor dem Auslaufen instand setzen und von der Klasse prüfen lassen.'])],
    'machinekamer': [SB('onderhoud', ['Lichte olielekkage aan de hoofdmotor.', 'Légère fuite d\'huile au moteur principal.', 'Minor oil leakage at the main engine.', 'Leichte Ölleckage am Hauptmotor.'],
                        ['Lek opsporen en dichtingen vervangen bij het volgende onderhoud.', 'Localiser la fuite et remplacer les joints au prochain entretien.', 'Trace the leak and renew the seals at the next maintenance.', 'Leck suchen und Dichtungen bei der nächsten Wartung erneuern.']),
                     SB('drie_maanden', ['Bilge vervuild met olie.', 'Cale polluée par des hydrocarbures.', 'Bilge contaminated with oil.', 'Bilge mit Öl verschmutzt.'],
                        ['Bilge reinigen en de oorzaak wegnemen.', 'Nettoyer la cale et éliminer la cause.', 'Clean the bilge and remove the cause.', 'Bilge reinigen und die Ursache beseitigen.'])],
    'brug': [SB('drie_maanden', ['Kaarten en publicaties niet bijgewerkt.', 'Cartes et publications non tenues à jour.', 'Charts and publications not up to date.', 'Seekarten und Veröffentlichungen nicht aktuell.'],
                ['Bijwerken met de laatste berichten aan zeevarenden.', 'Mettre à jour avec les derniers avis aux navigateurs.', 'Update with the latest notices to mariners.', 'Mit den neuesten Nachrichten für Seefahrer aktualisieren.'])],
    'veiligheid': [SB('onmiddellijk', ['Brandblusser met verlopen keuring.', 'Extincteur dont le contrôle est périmé.', 'Fire extinguisher with expired service.', 'Feuerlöscher mit abgelaufener Prüfung.'],
                      ['Vervangen of laten keuren vóór vertrek.', 'Remplacer ou faire contrôler avant le départ.', 'Replace or have serviced before departure.', 'Vor dem Auslaufen ersetzen oder prüfen lassen.']),
                   SB('info', ['Reddingsvest zonder licht.', 'Gilet de sauvetage sans feu.', 'Lifejacket without light.', 'Rettungsweste ohne Licht.'],
                      ['Licht aanbrengen.', 'Équiper d\'un feu.', 'Fit a light.', 'Licht anbringen.'])],
}
conditie = [dict(p, bevindingen=BEVINDINGEN[p['sleutel']]) if p['sleutel'] in BEVINDINGEN else p for p in CHECKLIST['condition']]
sql.append(f"update dossiers.survey_types set schaal = 'staat', checklist = {lit(conditie)} where code = 'condition';")
# Antwoorden voor HQ-2026-0006 (vandaag): sleutel → (staat, bevinding, aanbeveling, prioriteit), in het Engels (de taal van het dossier).
STAAT = {'aanmelding': ('goed', None, None, None), 'documenten': ('redelijk', None, None, None),
         'romp': ('matig', 'Local corrosion and paint damage on the hull, port side forward.', 'Derust and repaint.', 'drie_maanden'),
         'machinekamer': ('goed', None, None, None),
         'brug': ('matig', 'Charts and publications not up to date.', 'Update with the latest notices to mariners.', 'drie_maanden'),
         'veiligheid': ('slecht', 'Fire extinguisher in the engine room with expired service.', 'Replace or have serviced before departure.', 'onmiddellijk')}
for i, punt in enumerate(conditie):
    if punt['sleutel'] not in STAAT: continue
    staat, bev, aanb, prio = STAAT[punt['sleutel']]
    op = om(0, 9, 5 * i)
    sql.append(rij('dossiers.checklist_antwoorden', dict(id=vid(f'antwoord/8/{punt["sleutel"]}'), klant_id=vid(f'klant/antwoord/8/{punt["sleutel"]}'),
               dossier_id=DOS['8'], sleutel=punt['sleutel'], label=punt['label'], verplicht=punt.get('verplicht', False),
               foto_verplicht=punt.get('fotoVerplicht', False), uitslag=staat, opmerking=bev, prioriteit=prio, aanbeveling=aanb,
               gebruiker_id=SURVEYOR_ID, gebruiker_naam=SURVEYOR_NAAM, opgenomen_op=op, ontvangen_op=op + dt.timedelta(minutes=1), toestel=TOESTEL)))

# ── Rubriekteksten van het hoofddossier (tabblad Rapport) en standaardteksten van het bureau. ──
for sleutel, html in [
    ('inleiding', '<p>At the request of <strong>Polderwacht Verzekeringen NV</strong>, the undersigned surveyor attended on board the '
                  'm.v. KAAIMEEUW at Antwerp, Kaai 730, to ascertain the nature and extent of damage reported in hold 3.</p>'),
    ('werkwijze', '<p>The hold was inspected after completion of discharge, in the presence of the master and the terminal representative.</p>'
                  '<ul><li>Visual inspection of tank top, hold sides and hatch coaming</li><li>Measurements of the indentations</li>'
                  '<li>Photographs taken with the Quaymark field app</li></ul>')]:
    sql.append(rij('rapporten.rubriek_teksten', dict(id=vid(f'rubriek/3/{sleutel}'), dossier_id=DOS['3'], sleutel=sleutel, taal='en', html=html,
               gewijzigd_op=om(-1, 16), gewijzigd_door=SURVEYOR_NAAM)))
for i, (naam, rubriek, html) in enumerate([
    ('Attendance on board', 'inleiding', '<p>The undersigned surveyor attended on board in the presence of the master.</p>'),
    ('Method — visual inspection', 'werkwijze', '<p>The areas concerned were visually inspected and photographed.</p>'),
    ('Conclusion — further survey', 'conclusie', '<p>A further survey is recommended once the repairs have been completed.</p>')], 1):
    sql.append(rij('rapporten.standaardteksten', dict(id=vid(f'standaardtekst/{i}'), naam=naam, taal='en', rubriek=rubriek, html=html, actief=True)))

# ── De woordenlijst van het bureau (R3, 14/11/2026): gangbare vaktermen, geen gegevens van een klant. ──
for i, (nl, fr, en, de) in enumerate([
    ('luikhoofd', 'hiloire', 'hatch coaming', 'Süllrand'),
    ('tanktop', 'plafond de ballast', 'tank top', 'Tankdecke'),
    ('stuwplan', 'plan de chargement', 'stowage plan', 'Stauplan')], 1):
    sql.append(rij('rapporten.woordenlijst', dict(id=vid(f'woordterm/{i}'), nl=nl, fr=fr, en=en, de=de, actief=True)))

# ── Een afwezigheid voor de planning (P1, 13/11/2026): een opleidingsdag op de maandag van deze week, zodat de werkweek op het beeld ze toont. ──
maandag = VANDAAG - dt.timedelta(days=VANDAAG.weekday())
sql.append(f"delete from planning.afwezigheden where id = {lit(vid('afwezigheid/1'))};")
sql.append(rij('planning.afwezigheden', dict(id=vid('afwezigheid/1'), gebruiker_id=SURVEYOR_ID, van=maandag, tot=maandag, soort='opleiding',
           opmerking='IIMS refresher', created_at=om(-7), archived_on_utc=None)))

# ── Algemene voorwaarden (D5; 18/11/2026, visuele ronde rij 59): versie 1, kort en VERZONNEN, in de vier talen. Zonder versie bleef het scherm leeg en
#    kon een opdrachtbevestiging geen voorwaarden meesturen. Een versie wordt nooit gewijzigd: enkel toevoegen als er nog GEEN enkele is (een versie uit de
#    app blijft staan). De vingerafdruk zoals de app ze rekent (Voorwaardenregels.Sha256: regeleinden gelijk, randen weg, elke taal met haar code). ──
VOORWAARDEN = {
    'nl': "Algemene voorwaarden van Noordkaai Surveys (demo)\n\n1. Opdracht. Elke opdracht wordt uitgevoerd volgens deze voorwaarden, tenzij schriftelijk anders overeengekomen.\n2. Uitvoering. De surveyor voert de opdracht naar best vermogen uit; de vaststellingen gelden op het moment van de survey.\n3. Facturatie. Facturen zijn betaalbaar binnen 30 dagen na de factuurdatum.\n4. Aansprakelijkheid. De aansprakelijkheid is beperkt tot het bedrag van de factuur van de betrokken opdracht.\n5. Bevoegde rechtbank. Op elke opdracht is het Belgisch recht van toepassing.",
    'fr': "Conditions générales de Noordkaai Surveys (démo)\n\n1. Mission. Chaque mission est exécutée selon les présentes conditions, sauf accord écrit contraire.\n2. Exécution. L'expert exécute la mission au mieux de ses capacités ; les constatations valent au moment de l'expertise.\n3. Facturation. Les factures sont payables dans les 30 jours suivant la date de facture.\n4. Responsabilité. La responsabilité est limitée au montant de la facture de la mission concernée.\n5. Tribunal compétent. Le droit belge s'applique à chaque mission.",
    'en': "General terms and conditions of Noordkaai Surveys (demo)\n\n1. Assignment. Every assignment is carried out under these terms, unless otherwise agreed in writing.\n2. Performance. The surveyor carries out the assignment to the best of their ability; the findings apply at the time of the survey.\n3. Invoicing. Invoices are payable within 30 days of the invoice date.\n4. Liability. Liability is limited to the amount invoiced for the assignment concerned.\n5. Jurisdiction. Belgian law applies to every assignment.",
    'de': "Allgemeine Geschäftsbedingungen von Noordkaai Surveys (Demo)\n\n1. Auftrag. Jeder Auftrag wird nach diesen Bedingungen ausgeführt, sofern nicht schriftlich anders vereinbart.\n2. Ausführung. Der Sachverständige führt den Auftrag nach bestem Vermögen aus; die Feststellungen gelten zum Zeitpunkt der Besichtigung.\n3. Rechnungsstellung. Rechnungen sind innerhalb von 30 Tagen nach Rechnungsdatum zahlbar.\n4. Haftung. Die Haftung ist auf den Rechnungsbetrag des betreffenden Auftrags begrenzt.\n5. Gerichtsstand. Für jeden Auftrag gilt belgisches Recht.",
}
def voorwaarden_sha(t):
    norm = lambda x: (x or '').replace('\r\n', '\n').strip()
    bron = f"nl\n{norm(t['nl'])}\x1efr\n{norm(t['fr'])}\x1een\n{norm(t['en'])}\x1ede\n{norm(t['de'])}"
    return hashlib.sha256(bron.encode('utf-8')).hexdigest()
sql.append(f"""insert into dossiers.voorwaarden (id, nummer, nl, fr, en, de, sha256, op, door)
select {lit(vid('voorwaarden/1'))}, 1, {lit(VOORWAARDEN['nl'])}, {lit(VOORWAARDEN['fr'])}, {lit(VOORWAARDEN['en'])}, {lit(VOORWAARDEN['de'])},
  {lit(voorwaarden_sha(VOORWAARDEN))}, {lit(om(-30))}, {lit(SURVEYOR_NAAM)}
where not exists (select 1 from dossiers.voorwaarden);""")

# ── Facturatie (8a tot 8c, 13/11/2026): de gegevens van het bureau, de tarieven, tijd en kosten op ZB-2026-0003 (nog niet gefactureerd: zo kan
#    "Factuur voorstellen" op het beeld), en een KLAD-factuur voor HQ-2026-0007. Een uitgegeven factuur maakt dit script NIET: die heeft een PDF met
#    haar SHA-256 nodig, en die komt enkel uit de app. ──
sql.append("""insert into financieel.bureaugegevens (id, naam, btwnummer, straat, postcode, gemeente, land, email, telefoon, iban, bic, betaaltermijn, factuurvoet)
values (1, NULL, 'BE 0123.456.749', 'Noordkaai 12', '2000', 'Antwerpen', 'BE', 'facturatie@noordkaai.example', NULL, 'BE68 5390 0754 7034', NULL, 30, NULL)
on conflict (id) do update set btwnummer = excluded.btwnummer, straat = excluded.straat, postcode = excluded.postcode, gemeente = excluded.gemeente,
  land = excluded.land, email = excluded.email, iban = excluded.iban, betaaltermijn = excluded.betaaltermijn;""")
# Per soort survey een forfait OF een uurtarief (verzonnen bedragen, zonder btw).
TARIEVEN = {'damage': (None, 110), 'condition': (None, 110), 'sampling': (None, 95), 'lashing': (None, 95), 'draft': (650, None),
            'bunker': (450, None), 'hatch_cover': (850, None), 'on_hire': (520, None), 'off_hire': (520, None), 'pre_loading': (480, None)}
# QM-69 (17/12/2026): tarieven en toeslagen hangen aan een tarievenlijst. Het script vult de BEGINLIJST (geldig van bij het begin; TarieflijstRij.BeginId,
# de migratie maakte ze). Tot 21/12/2026 schreef het hier nog zonder lijst, en stopte het hele script op "no unique or exclusion constraint".
BEGINLIJST = '0e690000-0000-4000-8000-000000000069'
if not q(f"select id from financieel.tarieflijsten where id = {lit(BEGINLIJST)}"):
    raise SystemExit('⛔ De beginlijst van de tarieven bestaat niet: is de migratie van QM-69 gedraaid? Gestopt; niets geschreven.')
for code, (forfait, uur) in TARIEVEN.items():
    if code not in SOORT:
        raise SystemExit(f'⛔ De soort survey {code} bestaat niet in de app. Gestopt; niets geschreven.')
    sql.append(f"insert into financieel.tarieven_soort (lijst_id, survey_type_id, forfait, uurtarief) values ({lit(BEGINLIJST)}, {lit(SOORT[code])}, {lit(forfait)}, {lit(uur)}) "
               "on conflict (lijst_id, survey_type_id) do update set forfait = excluded.forfait, uurtarief = excluded.uurtarief;")
sql.append(f"insert into financieel.tarieven_surveyor (lijst_id, gebruiker_id, uurtarief) values ({lit(BEGINLIJST)}, {lit(SURVEYOR_ID)}, 125) "
           "on conflict (lijst_id, gebruiker_id) do update set uurtarief = 125;")
sql.append(f"insert into financieel.toeslagen (lijst_id, weekend, feestdag, nacht, nacht_van, nacht_tot) values ({lit(BEGINLIJST)}, 50, 100, 25, '20:00', '06:00') "
           "on conflict (lijst_id) do update set weekend = 50, feestdag = 100, nacht = 25, nacht_van = '20:00', nacht_tot = '06:00';")
STAALNAME = vid('dossier/10')
gisteren, vandaag = VANDAAG - dt.timedelta(days=1), VANDAAG
PRESTATIES = [(1, gisteren, '08:00', '12:30', 'Sampling during loading, holds 1 to 3'), (2, vandaag, '07:00', '10:15', 'Sampling holds 4 to 6, sealing of samples')]
KOSTEN = [(1, 'reis', 'Mileage Antwerp to Ghent return, 112 km', 47.04, True), (2, 'labo', 'Laboratory analysis, 6 samples', 390.00, True),
          (3, 'andere', 'Parking at the terminal', 12.00, False)]
sql.append(f"delete from financieel.prestaties where id in ({', '.join(lit(vid(f'prestatie/{k}')) for k, *_ in PRESTATIES)}) and {VAST};")
sql.append(f"delete from financieel.kosten where id in ({', '.join(lit(vid(f'kost/{k}')) for k, *_ in KOSTEN)}) and {VAST};")
for k, dag, van, tot, oms in PRESTATIES:
    sql.append(rij_tenzij_vast('financieel.prestaties', dict(id=vid(f'prestatie/{k}'), dossier_id=STAALNAME, gebruiker_id=SURVEYOR_ID, van=brussel(dag, van),
               tot=brussel(dag, tot), tijdzone='Europe/Brussels', omschrijving=oms, factuur_id=None, created_at=om(-1))))
for k, soort, oms, bedrag, door in KOSTEN:
    sql.append(rij_tenzij_vast('financieel.kosten', dict(id=vid(f'kost/{k}'), dossier_id=STAALNAME, datum=VANDAAG, soort=soort, omschrijving=oms, bedrag=bedrag,
               doorrekenen=door, bijlage_id=None, factuur_id=None, created_at=om(-1))))
SCHELDEMOND = REL['scheldemond']   # sinds 19/11/2026 door dit script gemaakt (relatie 10)
KLAD = vid('factuur/klad-1')
# De regels zoals de app ze bewaart (JSON, camelCase). Forfait bunker survey + een kost; 21 %: 488,50 + 102,59 = 591,09 (één afronding per tarief).
REGELS = [dict(omschrijving='Fixed fee: Bunker survey', aantal=1, eenheid='C62', eenheidsprijs=450.00, btwCategorie='S', btwProcent=21),
          dict(omschrijving='Travel: Mileage Antwerp port, 26 km', aantal=1, eenheid='C62', eenheidsprijs=38.50, btwCategorie='S', btwProcent=21)]
sql.append(f"delete from financieel.facturen where id = {lit(KLAD)} and status = 'klad';")
# Is het klad intussen in de app uitgegeven (zoals vóór een filmronde, 09/12/2026), dan ligt het vast en blijft het: tot dan faalde een tweede run hier
# op de sleutel ("duplicate key pk_facturen"), en kon het script de betalingen op die factuur nooit zaaien.
sql.append(rij_tenzij_vast('financieel.facturen', dict(id=KLAD, soort='factuur', status='klad', nummer=None, vestiging_id=HQ, dossier_id=vid('dossier/9'),
           klant_id=SCHELDEMOND, datum=VANDAAG, vervaldatum=None, taal='en', munt='EUR', referentie='SB-2026-118', opmerking=None,
           gecorrigeerde_factuur_id=None, forfait=True, regels=REGELS, totaal_excl=488.50, btw=102.59, totaal_incl=591.09, mededeling=None, verkoper=None, koper=None,
           iban=None, bic=None, pdf_storage_key=None, pdf_sha256=None, pdf_grootte=None, momentopname=None, momentopname_sha256=None,
           uitgegeven_op=None, uitgegeven_door=None, created_at=om(0))))
# Uitgegeven facturen en hun betalingen (24/12/2026, QM-270): tot dan kwamen die enkel uit de app en verdwenen ze bij het opnieuw laden van de demo. De lijst
# Facturen toonde dan één klad, en Betalingen niets. Nu drie verzonnen facturen van HQ zonder dossier: deels betaald, volledig betaald, en vervallen (daar mag een
# herinnering vertrekken). De pdf is een verzonnen blad (zoals bij de offertes), met haar echte vingerafdruk; er is geen momentopname.
def ogm(n):
    return f"{n:010d}{(n % 97) or 97:02d}"


FACTUREN = [
    # (sleutel, volgnummer, relatie, taal, dag, termijn, referentie, regel, bedrag excl., (dag en bedrag van de betaling; None = alles))
    (1, 1, 10, 'nl', -45, 30, 'SB-2026-101', 'Forfait: draft survey', 650.00, None),
    (2, 2, 1, 'nl', -24, 30, 'KM-OPS-2198', 'Forfait: luikdekseltest met ultrasoon', 1450.00, (-3, None, 'Bank transfer, full amount')),
    (3, 3, 2, 'nl', -9, 30, 'POL-2026-7741', 'Schadesurvey, 9 uren', 1125.00, (-1, 500.00, 'Bank transfer, first instalment')),
]
VERKOPER = dict(naam='Noordkaai Surveys (demo)', btwnummer='BE 0123.456.749', straat='Noordkaai 12', postcode='2000', gemeente='Antwerpen', land='BE', email='facturatie@noordkaai.example')
sql.append(f"delete from financieel.betalingen where id in ({', '.join(lit(vid(f'betaling/{k}')) for k, *_ in FACTUREN)});")
sql.append(f"delete from financieel.facturen where id in ({', '.join(lit(vid(f'factuur/uit-{k}')) for k, *_ in FACTUREN)});")
UITGEGEVEN = []   # de pdf's komen verderop, waar bestand() en een_blad_pdf() bestaan
for k, volg, rel, taal, dag, termijn, ref, oms, excl, betaald in FACTUREN:
    datum, btw = VANDAAG + dt.timedelta(days=dag), round(excl * .21, 2)
    nummer = f'F-HQ-{datum.year}-{volg:04d}'
    naam, land, pc, gem, straat = next((n, l, p, g, st) for r, n, _, l, p, g, st, *_ in RELATIES if r == rel)
    UITGEGEVEN.append((dict(id=vid(f'factuur/uit-{k}'), soort='factuur', status='uitgegeven', nummer=nummer, vestiging_id=HQ, dossier_id=None, klant_id=REL[rel], datum=datum,
               vervaldatum=datum + dt.timedelta(days=termijn), taal=taal, munt='EUR', referentie=ref, opmerking=None, gecorrigeerde_factuur_id=None, forfait=True,
               regels=[dict(omschrijving=oms, aantal=1, eenheid='C62', eenheidsprijs=excl, btwCategorie='S', btwProcent=21)], totaal_excl=excl, btw=btw, totaal_incl=round(excl + btw, 2),
               mededeling=ogm(9026000000 + volg), verkoper=VERKOPER, koper=dict(naam=naam, straat=straat, postcode=pc, gemeente=gem, land=land), iban='BE68 5390 0754 7034', bic=None,
               momentopname=None, momentopname_sha256=None, uitgegeven_op=om(dag, 11), uitgegeven_door=SURVEYOR_NAAM, created_at=om(dag, 10)), k, betaald))

# ── Ruimen en tanks (B5) van de KAAIMEEUW, en een tijdlijn (B3) voor ZB-2026-0003, de staalname tijdens het laden. Vaste id's. ──
KAAIMEEUW = vid('schip/1')
RUIMEN = [(1, 'Hold 1', 'ruim', 9850.0, 'Grain capacity'), (2, 'Hold 2', 'ruim', 12400.0, None), (3, 'Hold 3', 'ruim', 12400.0, None),
          (4, 'Hold 4', 'ruim', 12400.0, None), (5, 'Hold 5', 'ruim', 10900.0, 'Aft hold, smaller hatch')]
sql.append(f"delete from berekeningen.compartimenten where id in ({', '.join(lit(vid(f'compartiment/{k}')) for k, *_ in RUIMEN)});")
for k, naam, soort, cap, opm in RUIMEN:
    sql.append(rij('berekeningen.compartimenten', dict(id=vid(f'compartiment/{k}'), schip_id=KAAIMEEUW, naam=naam, soort=soort, volgorde=k, capaciteit=cap,
               eenheid='m³', peiltabel_id=None, opmerking=opm, created_at=om(-30))))
# Tijden t.o.v. vandaag, in Brusselse tijd (om() rekent naar UTC). Gisteren aangekomen, vandaag nog aan het laden.
GEBEURTENISSEN = [(1, -1, 5, 40, 'aankomst', 'Anchored at Ghent roads'), (2, -1, 6, 10, 'nor_ingediend', 'NOR tendered by e-mail'),
                  (3, -1, 9, 0, 'nor_aanvaard', None), (4, -1, 11, 30, 'aangemeerd', 'Rodenhuizedok, port side alongside'),
                  (5, -1, 12, 15, 'luiken_open', None), (6, -1, 13, 0, 'start_laden', 'Shore conveyor'), (7, -1, 18, 20, 'onderbreking', 'Rain'),
                  (8, -1, 20, 5, 'hervatting', None), (9, 0, 7, 0, 'onderbreking', 'Conveyor breakdown'), (10, 0, 8, 30, 'hervatting', None)]
sql.append(f"delete from berekeningen.gebeurtenissen where id in ({', '.join(lit(vid(f'gebeurtenis/{k}')) for k, *_ in GEBEURTENISSEN)});")
for k, dag, uur, minuut, soort, opm in GEBEURTENISSEN:
    sql.append(rij('berekeningen.gebeurtenissen', dict(id=vid(f'gebeurtenis/{k}'), dossier_id=vid('dossier/10'), op=om(dag, uur, minuut), soort=soort,
               omschrijving=opm, bron='kantoor', created_at=om(dag, uur, minuut))))

# ── Bunker survey (B2, 14/11/2026) voor HQ-2026-0007 (VLSFO op de NOORDKAAI PIONEER): vier brandstoftanks op het schip, een leveringsbon voor VLSFO
#    (de MGO-tank heeft zijn eigen densiteit) en peilingen vóór en na. Verzonnen cijfers; geleverd ≈ 639 t tegenover 640 t op de bon. ──
PIONEER_ID = SCHIP['pioneer']
TANKS = [('fo1', 'FO 1 P', 1), ('fo2', 'FO 2 S', 2), ('fo3', 'FO 3 C', 3), ('do1', 'DO 1', 4)]
sql.append(f"delete from berekeningen.compartimenten where id in ({', '.join(lit(vid(f'compartiment/{k}')) for k, *_ in TANKS)});")
for k, naam, volgorde in TANKS:
    sql.append(rij('berekeningen.compartimenten', dict(id=vid(f'compartiment/{k}'), schip_id=PIONEER_ID, naam=naam, soort='brandstoftank', volgorde=100 + volgorde,
               capaciteit=None, eenheid=None, peiltabel_id=None, opmerking=None, created_at=om(-30))))
D9 = DOS['9']
sql.append(rij('berekeningen.bunker_bdns', dict(id=vid('bdn/vlsfo'), dossier_id=D9, product='vlsfo', nummer='BDN-26-0458', bunkerboot='Verzonnen Bunkerboot 7',
           hoeveelheid=640.0, densiteit=991.2, opmerking=None, created_at=om(-12, 7))))
PEILINGEN = [('voor', 'fo1', 'vlsfo', 112.0, -1.5, 85.420, 38.0, None, 8, 10), ('voor', 'fo2', 'vlsfo', 118.5, -1.5, 92.110, 38.0, None, 8, 20),
             ('voor', 'fo3', 'vlsfo', 21.0, -0.5, 12.300, 35.0, None, 8, 30), ('voor', 'do1', 'mgo', 96.0, 0.0, 48.600, 28.0, 851.5, 8, 40),
             ('na', 'fo1', 'vlsfo', 395.0, -1.5, 312.880, 44.0, None, 15, 10), ('na', 'fo2', 'vlsfo', 401.0, -1.5, 318.450, 44.0, None, 15, 20),
             ('na', 'fo3', 'vlsfo', 287.0, -0.5, 218.000, 42.0, None, 15, 30), ('na', 'do1', 'mgo', 96.0, 0.0, 48.600, 29.0, 851.5, 15, 40)]
for n, (moment, tank, product, waarde, corr, volume, temp, rho, uur, minuut) in enumerate(PEILINGEN):
    op = om(-12, uur, minuut)
    naam = next(t[1] for t in TANKS if t[0] == tank)
    sql.append(rij('berekeningen.bunker_peilingen', dict(id=vid(f'peiling/{n}'), klant_id=vid(f'klant/peiling/{n}'), dossier_id=D9, moment=moment,
               tank_id=vid(f'compartiment/{tank}'), tank_naam=naam, product=product, methode='peiling', waarde=waarde, correctie=corr, volume=volume,
               temperatuur=temp, densiteit=rho, vcf=None, vcf_reden=None, opmerking=None, gebruiker_id=SURVEYOR_ID, gebruiker_naam=SURVEYOR_NAAM,
               opgenomen_op=op, ontvangen_op=op + dt.timedelta(minutes=3), toestel=TOESTEL)))

# ── Schade (D8, D10) voor HQ-2026-0003, de schade aan ruim 3 van de KAAIMEEUW: twee claims (één met een stap in het verloop) en een begroting
#    zonder akkoord. Eerst alles van dat dossier weg (ook wat een proef in de browser er zette); dan vaste id's. ──
D3 = vid('dossier/3')
sql.append(f"delete from dossiers.claim_stappen where claim_id in (select id from dossiers.claims where dossier_id = {lit(D3)});")
for t in ['claims', 'begroting_akkoorden', 'begroting_posten', 'begrotingen']:
    sql.append(f"delete from dossiers.{t} where dossier_id = {lit(D3)};")
CLAIMS = [(1, 'Damage to tank top and hatch coaming, hold 3', REL[2], None, 'HM-2026-4471', 'PV-26-0193', 48500, None, 'in_behandeling', -1),
          (2, 'Cargo claim from receivers, wetted cargo in hold 3', None, REL[3], 'PI-2026-118', None, 12800, None, 'aangemeld', 0)]
for k, oms, verz, pi, polis, claimnr, geclaimd, erkend, status, dag in CLAIMS:
    sql.append(rij('dossiers.claims', dict(id=vid(f'claim/{k}'), dossier_id=D3, omschrijving=oms, verzekeraar_id=verz, pi_club_id=pi, polisnummer=polis,
               claimnummer=claimnr, geclaimd=geclaimd, erkend=erkend, uitgekeerd=None, status=status, aangemeld=(VANDAAG + dt.timedelta(days=dag)).isoformat(),
               afgewikkeld=None, opmerking=None, created_at=om(dag, 10))))
sql.append(rij('dossiers.claim_stappen', dict(id=vid('claimstap/1'), claim_id=vid('claim/1'), status='in_behandeling', datum=VANDAAG.isoformat(),
           opmerking='Survey report requested by the insurer', door=SURVEYOR_NAAM, op=om(0, 9))))
POSTEN = [(1, 'Tank top plating renewal, hold 3, frames 112 to 118', 'vervanging', REL[9], 'Q-2611-07', 22400, 21000, 0),
          (2, 'Hatch coaming fairing and welding', 'herstel', REL[9], 'Q-2611-07', 9600, None, 0),
          (3, 'Gas freeing and cleaning of hold 3', 'derden', None, None, 3150, None, 0),
          (4, 'Hatch cover rubber packing', 'vervanging', REL[9], 'Q-2611-08', 4800, None, 30)]
for k, oms, cat, herst, offerte, ger, aanv, afs in POSTEN:
    sql.append(rij('dossiers.begroting_posten', dict(id=vid(f'begrotingpost/{k}'), dossier_id=D3, volgorde=k, omschrijving=oms, categorie=cat,
               hersteller_id=herst, offertenummer=offerte, offerte_bijlage_id=None, geraamd=ger, aanvaard=aanv, afschrijving=afs, opmerking=None,
               created_at=om(0, 11, k))))

# ── Gezamenlijke survey (D6, 14/11/2026) op HQ-2026-0003: de surveyor, de reder, de tegenexpert en de P&I-club samen aan boord, drie vaststellingen
#    gedeeld. NIET vastgelegd: een vastlegging is een uitgegeven document met PDF en SHA-256, en dat komt enkel uit de app (zoals een factuur).
#    Deelnemers en vaststellingen als JSON zoals de app ze bewaart (camelCase); partijId = de id van de partij in het dossier. ──
deelnemers = [dict(naam=SURVEYOR_NAAM, functie='Surveyor', partijId=None, aanwezig=True),
              dict(naam='Capt. P. Olsen', functie='Master', partijId=None, aanwezig=True),
              dict(naam='Marc Dewinter', functie='Superintendent', partijId=vid('partij/3/1'), aanwezig=True),
              dict(naam='Claire Fontaine', functie='Surveyor', partijId=vid('partij/3/6'), aanwezig=True),
              dict(naam='Erik Janssens', functie="Club correspondent", partijId=vid('partij/3/3'), aanwezig=True)]
sql.append(rij('dossiers.gezamenlijke_surveys', dict(id=vid('gezamenlijk/1'), dossier_id=D3, op=om(-1, 9), plaats='Hold 3 and hatch cover 3',
           opmerking='Joint inspection with all interested parties before the start of repairs.', deelnemers=deelnemers,
           vaststellingen=[VS[('3', 'a')], VS[('3', 'b')], VS[('3', 'c')]], created_at=om(-1, 12), archived_on_utc=None)))

# ── Spraaknotities (V4, 14/11/2026) op HQ-2026-0003: één in het Engels met een rubriek gekozen op het toestel, één in het Nederlands zonder rubriek (zo
#    toont het beeld beide standen: klaar om toe te voegen, en "andere taal"). Verzonnen tekst, met tijd en positie zoals het toestel ze zou sturen. ──
for k, taal, rubriek, tekst, uur, minuut in [
        (1, 'en', 'bevindingen', 'Hatch cover 3 rubber packing torn over approx. 2 m on the port side; water ingress marks on the tank top below.', 10, 20),
        (2, 'nl', None, 'De kraanman bevestigt dat de grijper tijdens het lossen tegen het luikhoofd van ruim 3 sloeg.', 10, 45)]:
    op = om(-1, uur, minuut)
    sql.append(rij('dossiers.spraaknotities', dict(id=vid(f'spraaknotitie/{k}'), klant_id=vid(f'klant/spraaknotitie/{k}'), dossier_id=D3, tekst=tekst,
               taal=taal, rubriek=rubriek, lat_e7=512723500, lon_e7=43390100, nauwkeurigheid_cm=600, gebruiker_id=SURVEYOR_ID, gebruiker_naam=SURVEYOR_NAAM,
               opgenomen_op=op, ontvangen_op=op + dt.timedelta(minutes=4), toestel=TOESTEL)))

# ── Handtekeningen (V5, 14/11/2026) op HQ-2026-0003: de kapitein tekende op het toestel "voor ontvangst", de terminal weigerde. Verzonnen namen; het
#    beeld is een getekende krabbel (PIL), bewaard zoals de app het doet (bureau-<tenant>/handtekeningen/<dossier>/<id>_<sha>.png). De momentopname
#    heeft de vorm van de veldapp (compact JSON) met de vier vaststellingen van het dossier, de plaatsen in het Engels (de taal van het dossier). ──
from PIL import Image, ImageDraw
import io, math
def krabbel():
    beeld = Image.new('RGB', (600, 200), 'white'); d = ImageDraw.Draw(beeld)
    punten = [(40 + i * 4.2, 110 - 38 * math.sin(i / 9) * math.exp(-i / 160) - (18 if i % 37 < 6 else 0)) for i in range(120)]
    d.line(punten, fill='black', width=4, joint='curve')
    d.line([(80, 150), (420, 140)], fill='black', width=3)
    uit = io.BytesIO(); beeld.save(uit, 'PNG'); return uit.getvalue()
PLAATS_EN = {'ruim': 'Hold', 'luik': 'Hatch cover', 'dek': 'Deck'}
VERKLARING = 'The undersigned acknowledges receipt of the findings below, for receipt only and without admission of liability.'
for k, naam, functie, reden, uur, minuut in [(1, 'Capt. R. Lindqvist', 'kapitein', None, 11, 5),
                                             (2, 'L. Verbeke', 'terminal', 'Will only sign after consulting the terminal manager.', 11, 20)]:
    moment = json.dumps({'v': 1, 'dossier': 'HQ-2026-0003', 'clausule': 'voor_ontvangst', 'verklaring': VERKLARING, 'naam': naam, 'functie': functie,
                         'vaststellingen': [{'id': VS[('3', s_)], 'plaats': PLAATS_EN[pl], 'plaatsNummer': nr, 'ernst': er, 'omschrijving': om_}
                                            for (k_, s_, pl, nr, _c, er, om_, *_r) in VASTSTELLINGEN if k_ == '3']},
                        ensure_ascii=False, separators=(',', ':'))
    hid = vid(f'handtekening/{k}')
    op = om(-1, uur, minuut)
    beeld_sha = sleutel = tekst = None
    if reden is None:
        png = krabbel()
        beeld_sha = hashlib.sha256(png).hexdigest()
        sleutel = f"bureau-{TENANT_N}/handtekeningen/{D3.replace('-', '')}/{hid.replace('-', '')}_{beeld_sha}.png"
        (OPSLAG / sleutel).parent.mkdir(parents=True, exist_ok=True)
        (OPSLAG / sleutel).write_bytes(png)
        tekst = f"qm1|{beeld_sha}|{op.strftime('%Y-%m-%dT%H:%M:%SZ')}|512723500|43390100|500"
    sql.append(rij('dossiers.handtekeningen', dict(id=hid, klant_id=vid(f'klant/handtekening/{k}'), dossier_id=D3, naam=naam, functie=functie,
               partij_id=None, clausule='voor_ontvangst', verklaring=VERKLARING, geweigerd=reden is not None, reden=reden, momentopname=moment,
               momentopname_sha256=hashlib.sha256(moment.encode()).hexdigest(), beeld_sha256=beeld_sha, storage_key=sleutel, bewijstekst=tekst,
               lat_e7=512723500, lon_e7=43390100, nauwkeurigheid_cm=500, kanaal='toestel', gebruiker_id=SURVEYOR_ID, gebruiker_naam=SURVEYOR_NAAM,
               opgenomen_op=op, ontvangen_op=op + dt.timedelta(minutes=3), toestel=TOESTEL)))

# ── Berichten (K3, 15/11/2026) op HQ-2026-0003: een vraag van de opdrachtgever (Polderwacht, Sofie De Wilde), het antwoord van de surveyor en een
#    bedankje. Alles GELEZEN (vaste lezingen): zo toont elk beeld in elke taal hetzelfde, en het belletje blijft stil. Geen bijlagen (geen bestanden nodig). ──
KLANT_LEZER = vid('portaal/sofie')
GESPREK = [
    ('1', 'opdrachtgever', None, 'Sofie De Wilde', -1, 15, 10,
     'Could you confirm whether the dent in hold 3 also affects the weld seam? Our underwriter is asking before approving the repair estimate.'),
    ('2', 'bureau', SURVEYOR_ID, SURVEYOR_NAAM, -1, 16, 25,
     'Yes: the weld seam on the starboard side is deformed over about 40 cm. It is in the findings under Hold 3, with photos 1 and 2. The next version of the report will show the annotated photos.'),
    ('3', 'opdrachtgever', None, 'Sofie De Wilde', 0, 9, 5, 'Thank you. May we expect the updated report by Friday?'),
]
for k, kant, afzender, naam, dag, uur, minuut, tekst in GESPREK:
    bid = vid(f'bericht/{k}')
    op = om(dag, uur, minuut)
    sql.append(rij('dossiers.berichten', dict(id=bid, dossier_id=D3, kant=kant, tekst=tekst, afzender_id=afzender, afzender_naam=naam, op=op)))
    lezer, lezerkant = (SURVEYOR_ID, 'bureau') if kant == 'opdrachtgever' else (KLANT_LEZER, 'opdrachtgever')
    sql.append(rij('dossiers.bericht_lezingen', dict(id=vid(f'lezing/{k}'), bericht_id=bid, dossier_id=D3, lezer_id=lezer, kant=lezerkant,
               op=op + dt.timedelta(minutes=12))))

# ── Documenten van boord (V8, 15/11/2026) op HQ-2026-0003: een stuwplan (een getekende pagina) en een cargo manifest (een pdf), verzonnen. Bewijs zoals
#    een foto: bewijstekst met tijd en positie, SHA-256, in de map van het bureau. Geen video (dat zou ffmpeg vragen op elke machine die vult). ──
def stuwplan_png():
    beeld = Image.new('RGB', (1200, 800), 'white'); d = ImageDraw.Draw(beeld)
    d.text((40, 30), 'KAAIMEEUW  -  STOWAGE PLAN  -  DEPARTURE CONDITION', fill='black')
    d.rectangle((60, 120, 1140, 620), outline='black', width=4)
    for i, (lading, ton) in enumerate([('Steel coils', 610), ('Steel coils', 585), ('Steel coils', 540), ('Steel coils', 595), ('Steel coils', 520)]):
        x0 = 60 + i * 216
        d.rectangle((x0, 120, x0 + 216, 620), outline='black', width=2)
        d.text((x0 + 20, 140), f'HOLD {5 - i}', fill='black')
        d.text((x0 + 20, 360), lading, fill='black'); d.text((x0 + 20, 390), f'{ton} t', fill='black')
    d.text((40, 680), 'Total 2,850 t   Draft fwd 8.42 m   aft 8.96 m   Prepared by Chief Officer', fill='black')
    uit = io.BytesIO(); beeld.save(uit, 'PNG'); return uit.getvalue()

def manifest_pdf():
    tekst = b"BT /F1 14 Tf 60 780 Td (CARGO MANIFEST - KAAIMEEUW) Tj 0 -24 Td (Steel coils, 2,850 t, 312 pieces) Tj 0 -24 Td (Port of loading: Ghent) Tj ET"
    inhoud = (b"%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n"
              b"3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 595 842]/Contents 4 0 R/Resources<</Font<</F1<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>>>>>>>endobj\n")
    inhoud += b"4 0 obj<</Length %d>>stream\n" % len(tekst) + tekst + b"\nendstream endobj\ntrailer<</Root 1 0 R>>\n%%EOF\n"
    return inhoud

for k, soort, omschr, naam, type_, maak, uur, minuut in [
        ('1', 'stuwplan', 'Departure condition', 'stowage-plan.png', 'image/png', stuwplan_png, 9, 40),
        ('2', 'cargo_manifest', 'Steel coils, 2,850 t', 'cargo-manifest.pdf', 'application/pdf', manifest_pdf, 9, 45)]:
    did = vid(f'boorddocument/{k}')
    op = om(-1, uur, minuut)
    sql.append(rij('dossiers.boorddocumenten', dict(id=did, klant_id=vid(f'klant/boorddocument/{k}'), dossier_id=D3, soort=soort, omschrijving=omschr,
               gebruiker_id=SURVEYOR_ID, gebruiker_naam=SURVEYOR_NAAM, opgenomen_op=op, ontvangen_op=op + dt.timedelta(minutes=2), toestel=TOESTEL)))
    data = maak(); sha = hashlib.sha256(data).hexdigest(); bid = vid(f'bewijs/boord/{k}')
    sleutel = f"bureau-{TENANT_N}/bewijs/{D3.replace('-', '')}/{bid.replace('-', '')}_{sha}{os.path.splitext(naam)[1]}"
    (OPSLAG / sleutel).parent.mkdir(parents=True, exist_ok=True); (OPSLAG / sleutel).write_bytes(data)
    sql.append(rij('dossiers.bewijsstukken', dict(id=bid, klant_id=vid(f'klant/bewijs/boord/{k}'), dossier_id=D3, vaststelling_id=None,
               checklist_antwoord_id=None, boorddocument_id=did, sha256=sha, bewijstekst=f"qm1|{sha}|{op.strftime('%Y-%m-%dT%H:%M:%SZ')}|512723500|43390100|500",
               opgenomen_op=op, lat_e7=512723500, lon_e7=43390100, nauwkeurigheid_cm=500, storage_key=sleutel, bestandsnaam=naam,
               content_type=type_, grootte=len(data), gebruiker_id=SURVEYOR_ID, gebruiker_naam=SURVEYOR_NAAM,
               ontvangen_op=op + dt.timedelta(minutes=3), toestel=TOESTEL)))

# ── V7 (15/11/2026): gescande codes op HQ-2026-0003 (verzonnen): een container bij de deuk in ruim 3 (controlecijfer klopt, het bekende voorbeeld
#    CSQU3054383), een zegel los aan het dossier, en een met de hand getikte container waarvan het controlecijfer niet klopt (het merkteken). ──
for nr, soort, code, bron, formaat, vs, klopt, minuut in [(1, 'container', 'CSQU3054383', 'scan', 'qrCode', VS[('3', 'a')], True, 15),
                                                          (2, 'zegel', 'SL-008812', 'scan', 'code128', None, None, 18),
                                                          (3, 'container', 'TGHU1234560', 'hand', None, None, False, 22)]:
    op = om(DAG['3'], 9, minuut)
    sql.append(rij('dossiers.scan_codes', dict(id=vid(f'code/3/{nr}'), klant_id=vid(f'klant/code/3/{nr}'), dossier_id=DOS['3'], vaststelling_id=vs, soort=soort,
               code=code, bron=bron, formaat=formaat, controlecijfer_klopt=klopt, lat_e7=512723000, lon_e7=43389000, nauwkeurigheid_cm=600,
               gebruiker_id=SURVEYOR_ID, gebruiker_naam=SURVEYOR_NAAM, opgenomen_op=op, ontvangen_op=op + dt.timedelta(minutes=1), toestel=TOESTEL)))

# ── Vier-ogen (Q4): de off-hire vraagt een tweede surveyor, en voor ZB-2026-0002 (in rapportage) is een review gevraagd. De vingerafdruk van een
#    VRAAG beslist niets (enkel een goedkeuring moet de huidige inhoud dragen), dus een vaste hash volstaat. ──
D5 = vid('dossier/5')
sql.append("update dossiers.survey_types set vier_ogen = true where code = 'off_hire';")
sql.append(f"delete from rapporten.rapport_reviews where dossier_id = {lit(D5)};")
sql.append(rij('rapporten.rapport_reviews', dict(id=vid('review/1'), dossier_id=D5, stap='gevraagd', vingerafdruk=hashlib.sha256(b'qm-demo/review/1').hexdigest(), door_id=SURVEYOR_ID,
           door_naam=SURVEYOR_NAAM, op=om(0, 9, 30), opmerking='Off-hire report ready, new damage in hold 2 added.')))

# ── Bevoegdheden (P5): drie soorten, drie bevoegdheden van de proefsurveyor (geldig, vervalt binnenkort, vervallen), en vereisten bij twee soorten
#    survey. De staalname van vandaag (ZB-2026-0003) vraagt "gasvrij", dat vervallen is: de planning en het dossier tonen de waarschuwing. ──
SOORTEN_BEV = [(1, 'iims', ('IIMS-lidmaatschap', 'Membre IIMS', 'IIMS membership', 'IIMS-Mitgliedschaft')),
               (2, 'adr', ('ADR-veiligheidsadviseur', 'Conseiller sécurité ADR', 'ADR safety adviser', 'ADR-Gefahrgutbeauftragter')),
               (3, 'gasvrij', ('Gasvrij verklaren', 'Certificat de dégazage', 'Gas-free certification', 'Gasfreiheitsbescheinigung'))]
sql.append(f"delete from planning.certificaten where gebruiker_id = {lit(SURVEYOR_ID)};")
sql.append(f"delete from planning.certificaatsoorten where id in ({', '.join(lit(vid(f'certificaatsoort/{k}')) for k, *_ in SOORTEN_BEV)});")
for k, code, (nl, fr, en, de) in SOORTEN_BEV:
    sql.append(rij('planning.certificaatsoorten', dict(id=vid(f'certificaatsoort/{k}'), code=code, naam={'nl': nl, 'fr': fr, 'en': en, 'de': de},
               actief=True, volgorde=k * 10)))
BEVOEGDHEDEN = [(1, 'iims', 'IIMS-2022-0417', VANDAAG - dt.timedelta(days=1400), None, None),
                (2, 'adr', 'ADR-BE-58213', VANDAAG - dt.timedelta(days=1795), VANDAAG + dt.timedelta(days=31), 'Herhalingsexamen ingepland'),
                (3, 'gasvrij', 'GF-2023-112', VANDAAG - dt.timedelta(days=1100), VANDAAG - dt.timedelta(days=44), None)]
for k, soort, nummer, uit, vervalt, opm in BEVOEGDHEDEN:
    sql.append(rij('planning.certificaten', dict(id=vid(f'certificaat/{k}'), gebruiker_id=SURVEYOR_ID, soort=soort, nummer=nummer,
               uitgereikt=uit.isoformat(), vervalt=vervalt.isoformat() if vervalt else None, opmerking=opm, created_at=om(-30), archived_on_utc=None)))
sql.append("""update dossiers.survey_types set vereiste_certificaten = '["iims"]' where code = 'damage';""")
sql.append("""update dossiers.survey_types set vereiste_certificaten = '["gasvrij"]' where code = 'sampling';""")

# ── Q3: de oude dossiers. Afsluitdatum, en voor HQ-2018-0042 van elke module iets (een uitgegeven rapport met PDF, een notitie, een bijlage, een
#    kost met haar bonnetje, een gebeurtenis, een claim): zo toont een proef dat het wissen overal iets wist, en dat het bonnetje van de kost blijft. ──
for k, af in [('11', dt.date(2018, 3, 15)), ('12', dt.date(2019, 6, 20)), ('13', dt.date(2017, 1, 10))]:
    sql.append(f"update dossiers.dossiers set afgesloten_op = {lit(af)} where id = {lit(vid(f'dossier/{k}'))};")
sql.append(rij('dossiers.blokkeringen', dict(id=vid('blokkering/13'), dossier_id=vid('dossier/13'), geblokkeerd=True, reden='Claim before the commercial court',
           gebruiker_id=SURVEYOR_ID, gebruiker_naam=SURVEYOR_NAAM, op=om(-400))))
D11 = vid('dossier/11')
def bestand(sleutel, inhoud):
    doel = OPSLAG / sleutel
    doel.parent.mkdir(parents=True, exist_ok=True)
    doel.write_bytes(inhoud)
    return hashlib.sha256(inhoud).hexdigest(), len(inhoud)
pdf = b'%PDF-1.4\n% Quaymark demo: rapport HQ-2018-0042 versie 1 (verzonnen)\n%%EOF\n'
# R2: de momentopname zoals de uitgifte ze schrijft (het deel dat het ontwerpverslag leest: taal en rubrieken), zodat de demo eigen historiek heeft.
MOMENT11 = json.dumps(dict(soort='quaymark-rapport', formaat=1, dossier=dict(id=D11, nummer='HQ-2018-0042'), versie=1, taal='en', rubrieken=dict(
    inleiding='<p>At the request of the receivers\' underwriters, the undersigned surveyor attended the discharge at Antwerp to ascertain the nature and '
              'extent of damage to a consignment of bagged cargo.</p>',
    werkwijze='<p>The cargo was inspected in the hold before discharge and on the quay after discharge. Damaged bags were counted, separated and photographed.</p>',
    bevindingen='<p>Wet-damaged bags were found in the square of hold 2, below the hatch cover joint.</p>'
                '<ul><li>Water traces on the underside of the hatch cover</li><li>Caked contents in the affected bags</li></ul>',
    conclusie='<p>In our opinion the damage was caused by sea water entering through the hatch cover joint during the voyage.</p>')),
    ensure_ascii=False, separators=(',', ':'))
sha, grootte = bestand(f"bureau-{TENANT_N}/rapporten/{D11.replace('-', '')}/HQ-2018-0042 - Report version 1.pdf", pdf)
sql.append(rij('rapporten.rapportversies', dict(id=vid('rapportversie/11'), dossier_id=D11, nummer=1, taal='en',
           pdf_storage_key=f"bureau-{TENANT_N}/rapporten/{D11.replace('-', '')}/HQ-2018-0042 - Report version 1.pdf", pdf_sha256=sha, pdf_grootte=grootte,
           momentopname=MOMENT11, momentopname_sha256=hashlib.sha256(MOMENT11.encode()).hexdigest(), sjabloon_versie_id=None, reden=None, vorige_id=None,
           door_id=SURVEYOR_ID, door_naam=SURVEYOR_NAAM, uitgegeven_op=dt.datetime(2018, 3, 14, 15, 0, tzinfo=dt.timezone.utc))))
# 24/12/2026: het beeld rapport-ondertekening leunde op een dossier dat enkel in één proefdatabank stond en verdween. Nu hier: HQ-2026-0007 met twee
# uitgegeven versies, waarvan de tweede ondertekend. De bestanden zijn plaatshouders; niets gaat naar OKSign.
D9 = vid('dossier/9')
for nr, reden, dag in [(1, None, -11), (2, 'Berth corrected', -10)]:
    sleutel = f"bureau-{TENANT_N}/rapporten/{D9.replace('-', '')}/HQ-2026-0007 - Report version {nr}.pdf"
    sha9, g9 = bestand(sleutel, f'%PDF-1.4\n% Quaymark demo: rapport HQ-2026-0007 versie {nr} (verzonnen)\n%%EOF\n'.encode())
    m9 = json.dumps(dict(soort='quaymark-rapport', formaat=1, dossier=dict(id=D9, nummer='HQ-2026-0007'), versie=nr, taal='en', rubrieken={}), separators=(',', ':'))
    sql.append(rij('rapporten.rapportversies', dict(id=vid(f'rapportversie/9/{nr}'), dossier_id=D9, nummer=nr, taal='en', pdf_storage_key=sleutel, pdf_sha256=sha9,
               pdf_grootte=g9, momentopname=m9, momentopname_sha256=hashlib.sha256(m9.encode()).hexdigest(), sjabloon_versie_id=None, reden=reden,
               vorige_id=vid('rapportversie/9/1') if nr == 2 else None, door_id=SURVEYOR_ID, door_naam=SURVEYOR_NAAM, uitgegeven_op=om(dag))))
teken9 = f"bureau-{TENANT_N}/rapporten/{D9.replace('-', '')}/HQ-2026-0007 - Report version 2 - signed.pdf"
sha_t, g_t = bestand(teken9, b'%PDF-1.4\n% Quaymark demo: ondertekend rapport (verzonnen)\n%%EOF\n')
sql.append(rij('rapporten.ondertekenverzoeken', dict(id=vid('ondertekenverzoek/9'), dossier_id=D9, versie_id=vid('rapportversie/9/2'), versie_nummer=2, versie_sha256=sha9,
           request_id=vid('ondertekenrequest/9'), ondertekenaars=json.dumps([dict(gebruikerId=SURVEYOR_ID, naam=SURVEYOR_NAAM, email='surveyor@noordkaai.example',
           gsm='', taal='nl', rol='surveyor', url=None)]), te_tekenen_storage_key=teken9, te_tekenen_sha256=sha_t, op=om(-10), door_id=SURVEYOR_ID, door_naam=SURVEYOR_NAAM)))
sql.append(rij('rapporten.ondertekenresultaten', dict(id=vid('ondertekenresultaat/9'), verzoek_id=vid('ondertekenverzoek/9'), dossier_id=D9, uitkomst='getekend',
           pdf_storage_key=teken9, pdf_sha256=sha_t, pdf_grootte=g_t, op=om(-9), door_naam=SURVEYOR_NAAM)))
sql.append(f"delete from journaal.adm_log_entries where owner_id = {lit(D11)}; delete from journaal.adm_attachments where owner_id = {lit(D11)};")
sql.append(rij('journaal.adm_log_entries', dict(id=vid('notitie/11'), herkomst=None, kind='Notitie', owner_type='dossier', owner_id=D11, owner_ref=None,
           owner_label='HQ-2018-0042', subject='Telephone call', body='Receivers confirm the bags were sold as damaged cargo.', type_code=None,
           occurred_at_utc=dt.datetime(2018, 2, 20, 10, 0, tzinfo=dt.timezone.utc), alleen_datum=False, legacy_source=None, legacy_id=None, archived_on_utc=None,
           created_at_utc=dt.datetime(2018, 2, 20, 10, 0, tzinfo=dt.timezone.utc), created_by_user_id=SURVEYOR_ID, created_by_ref=None, modified_at_utc=None,
           modified_by_user_id=None)))
for nr, naam, inhoud in [(1, 'stowage-plan.txt', b'Stowage plan (demo, invented).'), (2, 'taxi-receipt.txt', b'Taxi receipt 2018-02-12, EUR 46.00 (demo, invented).')]:
    sleutel = f"bureau-{TENANT_N}/bijlagen/{vid(f'bijlage/11/{nr}').replace('-', '')}_{naam}"
    _, g = bestand(sleutel, inhoud)
    sql.append(rij('journaal.adm_attachments', dict(id=vid(f'bijlage/11/{nr}'), owner_type='dossier', owner_id=D11, owner_ref=None, file_name=naam,
               content_type='text/plain', size_bytes=g, storage_key=sleutel, description=None, category=None, folder_id=None, visible_to_customer=False,
               legacy_source=None, legacy_id=None, archived_on_utc=None, created_at_utc=dt.datetime(2018, 2, 12, 12, 0, tzinfo=dt.timezone.utc),
               created_by_user_id=SURVEYOR_ID, created_by_name=SURVEYOR_NAAM)))
sql.append(rij_tenzij_vast('financieel.kosten', dict(id=vid('kost/11'), dossier_id=D11, datum=dt.date(2018, 2, 12), soort='reis', omschrijving='Taxi to Kaai 869',
           bedrag=46, doorrekenen=True, bijlage_id=vid('bijlage/11/2'), factuur_id=None, created_at=dt.datetime(2018, 2, 12, 12, 0, tzinfo=dt.timezone.utc))))
sql.append(rij('berekeningen.gebeurtenissen', dict(id=vid('gebeurtenis/11'), dossier_id=D11, op=dt.datetime(2018, 2, 11, 6, 0, tzinfo=dt.timezone.utc),
           soort='aangemeerd', omschrijving='Kaai 869', bron='kantoor', created_at=dt.datetime(2018, 2, 11, 6, 0, tzinfo=dt.timezone.utc))))
sql.append(f"delete from dossiers.claim_stappen where claim_id = {lit(vid('claim/11'))}; delete from dossiers.claims where dossier_id = {lit(D11)};")
sql.append(rij('dossiers.claims', dict(id=vid('claim/11'), dossier_id=D11, omschrijving='Cargo claim, wet bags', verzekeraar_id=REL[2], pi_club_id=None,
           polisnummer='CG-2017-88', claimnummer=None, geclaimd=21400, erkend=15800, uitgekeerd=15800, status='afgewikkeld', aangemeld='2018-02-14',
           afgewikkeld='2018-09-30', opmerking=None, created_at=dt.datetime(2018, 2, 14, 9, 0, tzinfo=dt.timezone.utc))))
# De status van een claim is die van haar laatste stap: de app zet ze nooit zonder stap (18/11/2026, visuele ronde, rij 48: hier stond 'afgewikkeld'
# zonder verloop, en de fiche toonde het label Afgewikkeld boven een verloop dat bij Aangemeld ophield).
for k, (status, datum, opmerking) in enumerate([('erkend', dt.date(2018, 6, 12), 'Insurer agreed EUR 15,800.00 after the joint survey'),
                                                 ('afgewikkeld', dt.date(2018, 9, 30), 'Paid by the insurer')], 1):
    sql.append(rij('dossiers.claim_stappen', dict(id=vid(f'claimstap/11/{k}'), claim_id=vid('claim/11'), status=status, datum=datum.isoformat(),
               opmerking=opmerking, door=SURVEYOR_NAAM, op=dt.datetime(datum.year, datum.month, datum.day, 10, 0, tzinfo=dt.timezone.utc))))

# ── Draft survey (B1) voor HQ-2026-0004 (de draft survey van de POLDERWIND): begin in ballast, eind geladen. Dezelfde verzonnen cijfers als de
#    tests in de app (DraftsurveyTests), dus het beeld toont 49.706,221 t. ──
D6 = vid('dossier/6')
SCHIP_DRAFT = dict(lbp=215.0, afstandVoor=3.10, afstandMidden=1.20, afstandAchter=6.40, densiteit=1.012, tabelDensiteit=1.025)
DRAFTS = [('begin', dict(voorBb=5.40, voorSb=5.44, middenBb=6.02, middenSb=6.08, achterBb=6.78, achterSb=6.82, waterverplaatsing=38650.0, tpc=61.20, lcf=-2.85,
                        mtcPlus=870.5, mtcMin=852.3, opmerking='Swell 0.3 m, drafts read from launch',
                        aftrek=[dict(soort='ballast', omschrijving=None, ton=9820.0), dict(soort='zoetwater', omschrijving=None, ton=210.5),
                                dict(soort='brandstof', omschrijving='HFO + MGO', ton=1045.3)])),
          ('eind', dict(voorBb=11.82, voorSb=11.86, middenBb=11.95, middenSb=11.99, achterBb=12.08, achterSb=12.12, waterverplaatsing=79310.0, tpc=69.85, lcf=1.10,
                       mtcPlus=1012.4, mtcMin=1001.9, opmerking=None,
                       aftrek=[dict(soort='ballast', omschrijving=None, ton=620.0), dict(soort='zoetwater', omschrijving=None, ton=198.0),
                               dict(soort='brandstof', omschrijving='HFO + MGO', ton=812.6)]))]
for soort, m in DRAFTS:
    meting = {**SCHIP_DRAFT, **m, 'lichtschip': None}
    sql.append(rij('berekeningen.draft_metingen', dict(id=vid(f'draft/6/{soort}'), dossier_id=D6, soort=soort, meting=meting,
               gewijzigd_op=om(1 if soort == 'begin' else 2, 9), gewijzigd_door=SURVEYOR_NAAM, created_at=om(1, 9))))

# ── D9: de ijkbrief van de JOHANNA-W (verzonnen: 60 tot 360 cm, het laadvermogen per cm loopt op van 10,8 tot 11,9 t) en de metingen vóór en na
#    het laden van HQ-2026-0008. ──
IJKTABEL, ton = [dict(inzinking=60, tonnage=560.0)], 560.0
for cm in range(70, 361, 10):
    ton = round(ton + (10.8 + (cm - 70) / 290 * 1.1) * 10, 1)
    IJKTABEL.append(dict(inzinking=cm, tonnage=ton))
sql.append(rij('berekeningen.ijkbrieven', dict(id=vid('ijkbrief/6'), schip_id=SCHIP[6], nummer='IJK-BE-04471', geldig_tot=dt.date(2031, 6, 30).isoformat(),
           rijen=IJKTABEL, gewijzigd_op=om(-30, 10), gewijzigd_door=SURVEYOR_NAAM, created_at=om(-30, 10))))
if 'ijkmeting' in SOORT:
    D14 = vid('dossier/14')
    IJK = [('begin', dict(voorBb=78, voorSb=80, middenBb=None, middenSb=None, achterBb=79, achterSb=81, densiteit=1.000, opmerking='Empty, before loading',
                          aftrek=[dict(soort='ballast', omschrijving=None, ton=0), dict(soort='zoetwater', omschrijving=None, ton=6.0),
                                  dict(soort='brandstof', omschrijving=None, ton=18.5)])),
           ('eind', dict(voorBb=214, voorSb=216, middenBb=215, middenSb=216, achterBb=215, achterSb=217, densiteit=1.000, opmerking=None,
                         aftrek=[dict(soort='ballast', omschrijving=None, ton=0), dict(soort='zoetwater', omschrijving=None, ton=5.5),
                                 dict(soort='brandstof', omschrijving=None, ton=17.0)]))]
    for soort, m in IJK:
        # 18/11/2026: elke meting bewaart een kopie van de ijkbrief van het moment van bewaren (zonder kopie: "geen gewicht"). Namen zoals de app ze schrijft.
        sql.append(rij('berekeningen.ijk_metingen', dict(id=vid(f'ijk/14/{soort}'), dossier_id=D14, soort=soort, meting=m,
                   ijkbrief=dict(nummer='IJK-BE-04471', geldigTot=dt.date(2031, 6, 30).isoformat(), rijen=IJKTABEL),
                   gewijzigd_op=om(0, 8 if soort == 'begin' else 15), gewijzigd_door=SURVEYOR_NAAM, created_at=om(0, 8))))

# ── P7 (15/11/2026): een freelance surveyor, verzonnen. De gebruiker freelancer.demo bestaat lokaal al (in de app gemaakt) of wordt hier gemaakt als kopie
#    van de proefsurveyor (zelfde testwachtwoord, dus geen nieuw geheim). Enkel de rol Freelancer. Zijn fiche, en in de VORIGE MAAND twee prestaties en een
#    kost die nog op geen afrekening staan: zo toont het tabblad Afrekeningen een voorstel. Een uitgegeven afrekening maakt dit script NIET (PDF + SHA-256). ──
FREELANCER = q("select id from control.\"AspNetUsers\" where user_name = 'freelancer.demo'", db='quaymark_control')
if not FREELANCER:
    FREELANCER = vid('gebruiker/freelancer')
    q(f"""insert into control."AspNetUsers" (id, display_name, tenant_id, gebruiker_id, pref_lang, pref_theme, user_name, normalized_user_name, email, normalized_email,
      email_confirmed, password_hash, security_stamp, concurrency_stamp, phone_number, phone_number_confirmed, two_factor_enabled, lockout_end, lockout_enabled,
      access_failed_count, pref_accent, pref_size, avatar_content_type, avatar_image)
    select {lit(FREELANCER)}, 'Fien Freelance (demo)', tenant_id, null, pref_lang, pref_theme, 'freelancer.demo', 'FREELANCER.DEMO', 'freelancer@noordkaai-demo.invalid',
      'FREELANCER@NOORDKAAI-DEMO.INVALID', true, password_hash, gen_random_uuid()::text, gen_random_uuid()::text, null, false, false, null, true, 0, pref_accent, pref_size, null, null
    from control."AspNetUsers" where user_name = 'surveyor.demo';""", db='quaymark_control')
q(f"""delete from control."AspNetUserRoles" where user_id = {lit(FREELANCER)};
insert into control."AspNetUserRoles" (user_id, role_id) select {lit(FREELANCER)}, id from control."AspNetRoles" where name = 'Freelancer';""", db='quaymark_control')
if 'Freelancer' not in q(f"select string_agg(r.name, ',') from control.\"AspNetUserRoles\" ur join control.\"AspNetRoles\" r on r.id = ur.role_id where ur.user_id = {lit(FREELANCER)}", db='quaymark_control'):
    raise SystemExit('⛔ De rol Freelancer bestaat niet in het register: draait de app (0.28.0 of later) al eens lokaal? Gestopt.')
sql.append(f"""insert into financieel.freelancers (gebruiker_id, code, bedrijfsnaam, ondernemingsnummer, straat, postcode, gemeente, land, iban, uurtarief, btw_regeling,
  raamakkoord_op, actief, created_at) values ({lit(FREELANCER)}, 'FF', 'Fien Freelance BV', 'BE 0987.654.394', 'Dokweg 12', '8380', 'Zeebrugge', 'BE',
  'BE71 0961 2345 6769', 55, 'normaal', {lit(dt.date(VANDAAG.year, 1, 2))}, true, {lit(om(-30))})
on conflict (gebruiker_id) do update set code = excluded.code, bedrijfsnaam = excluded.bedrijfsnaam, ondernemingsnummer = excluded.ondernemingsnummer,
  straat = excluded.straat, postcode = excluded.postcode, gemeente = excluded.gemeente, land = excluded.land, iban = excluded.iban, uurtarief = excluded.uurtarief,
  btw_regeling = excluded.btw_regeling, raamakkoord_op = excluded.raamakkoord_op, actief = true;""")
eerste_vorige = (VANDAAG.replace(day=1) - dt.timedelta(days=1)).replace(day=1)
FL_DOSSIER = DOS['4']   # ZB-2026-0001, door dit script gemaakt
# Zijn eigen dossiers (18/11/2026, visuele ronde rij 55): zonder toonde Mijn werk geen dossier en bleef Kost toevoegen uit, terwijl zijn tijd en kost op
# ZB-2026-0001 stonden (met surveyor.demo als surveyor). Nu is hij surveyor van ZB-2026-0001 (afgesloten, met zijn werk) en van HQ-2026-0009 (nieuw, komt eraan).
FL_EIGEN = [DOS['4'], DOS['16']]   # ZB-2026-0001 en HQ-2026-0009, sinds 19/11/2026 allebei door dit script gemaakt
sql.append(f"update dossiers.dossiers set surveyor_id = {lit(FREELANCER)} where id in ({', '.join(lit(i) for i in FL_EIGEN)});")
FL_PRESTATIES = [(1, eerste_vorige + dt.timedelta(days=6), '07:30', '11:00', 'On board · Draft survey, initial'), (2, eerste_vorige + dt.timedelta(days=6), '15:00', '17:15', 'On board · Draft survey, final')]
FL_KOST = vid('freelance/kost/1')
sql.append(f"delete from financieel.prestaties where id in ({', '.join(lit(vid(f'freelance/prestatie/{k}')) for k, *_ in FL_PRESTATIES)}) and {VAST};")
sql.append(f"delete from financieel.kosten where id = {lit(FL_KOST)} and {VAST};")
for k, dag, van, tot, oms in FL_PRESTATIES:
    sql.append(rij_tenzij_vast('financieel.prestaties', dict(id=vid(f'freelance/prestatie/{k}'), dossier_id=FL_DOSSIER, gebruiker_id=FREELANCER, van=brussel(dag, van),
               tot=brussel(dag, tot), tijdzone='Europe/Brussels', omschrijving=oms, factuur_id=None, afrekening_id=None, created_at=om(-30))))
sql.append(rij_tenzij_vast('financieel.kosten', dict(id=FL_KOST, dossier_id=FL_DOSSIER, datum=eerste_vorige + dt.timedelta(days=6), soort='reis',
           omschrijving='Mileage Bruges to Zeebrugge return, 34 km', bedrag=14.28, doorrekenen=True, bijlage_id=None, factuur_id=None, created_at=om(-30),
           gebruiker_id=FREELANCER, afrekening_id=None)))

# ── Offertes (F7; 18/11/2026, visuele ronde, rij 49): één per toestand, zodat de lijst, de fiche en het portaal iets te tonen hebben. Tot dan had de
#    proefklant er geen (de enige, van 13/11, verdween toen de demogegevens gewist werden). De aanvaarde hoort bij HQ-2026-0006 (zelfde opdrachtgever,
#    soort, schip, haven en referentie, zoals Aanvaarden het dossier maakt). Een verstuurde offerte heeft een pdf met haar vingerafdruk; die van de app
#    komt uit het sjabloon, deze is een verzonnen blad van één pagina (de opmaak meet u op het voorbeeld van een klad). ──
def een_blad_pdf(regels):
    def ontsnap(t):
        return t.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)')
    tekst = ('BT /F1 14 Tf 60 780 Td ' + ' 0 -24 Td '.join(f'({ontsnap(r)}) Tj' for r in regels) + ' ET').encode('latin-1')
    inhoud = (b"%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n"
              b"3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 595 842]/Contents 4 0 R/Resources<</Font<</F1<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>>>>>>>endobj\n")
    return inhoud + b"4 0 obj<</Length %d>>stream\n" % len(tekst) + tekst + b"\nendstream endobj\ntrailer<</Root 1 0 R>>\n%%EOF\n"


OFFERTES = [
    # (sleutel, nummer, status, vestiging, relatie, soort, taal, munt, dag, geldig (dagen na de datum), schip, haven, referentie, regels, dossier, beslist, reden)
    (1, None, 'klad', HQ, 2, 'damage', 'nl', 'EUR', 0, 30, 'BRAKWATER TRADER', 'BEANR', None,
     [('Schadesurvey, geraamde uren', 3, 'HUR', 125.00), ('Reiskosten', 1, 'C62', 35.00)], None, None, None),
    (2, 'O-HQ-2026-0003', 'verstuurd', HQ, 1, 'hatch_cover', 'nl', 'EUR', -3, 30, 'KAAIMEEUW', 'BEGNE', 'KM-OPS-2240',
     [('Luikdekseltest met ultrasoon, forfait', 1, 'C62', 1450.00)], None, None, None),
    (3, 'O-HQ-2026-0002', 'aanvaard', HQ, 3, 'condition', 'en', 'EUR', -5, 30, 'DUINROOS', 'FRDKK', 'CL-2026-408',
     [('Condition survey, fixed fee', 1, 'C62', 980.00)], DOS['8'], ('Mark Jansen', NU - dt.timedelta(days=2)), None),
    (4, 'O-ZB-2026-0001', 'geweigerd', ZB, 8, 'on_hire', 'en', 'EUR', -20, 30, 'SCHELDESTER', 'BEZEE', 'TC-121',
     [('On-hire condition survey, fixed fee', 1, 'C62', 1150.00)], None, ('Eva de Vries', om(-15, 11)), 'Price above budget for this charter'),
    # Verstuurd maar niet meer geldig: de lijst toont Verlopen. In USD (F4: de munt van de offerte).
    (5, 'O-HQ-2026-0001', 'verstuurd', HQ, 3, 'bunker', 'en', 'USD', -45, 30, 'POLDERWIND', 'BEANR', 'HK/26/0388',
     [('Bunker survey, estimated hours', 4, 'HUR', 140.00), ('Travel', 1, 'C62', 60.00)], None, None, None),
]
sql.append(f"delete from financieel.offertes where id in ({', '.join(lit(vid(f'offerte/{k}')) for k, *_ in OFFERTES)});")
for k, nummer, status, vest, rel, soort, taal, munt, dag, geldig, schip, haven, ref, regels, dossier, beslist, reden in OFFERTES:
    datum = VANDAAG + dt.timedelta(days=dag)
    sleutel = sha = verstuurd = None
    if nummer:
        verstuurd = om(dag, 15)
        totaal = sum(round(a * p, 2) for _, a, _, p in regels)
        data = een_blad_pdf([f'{"Offerte" if taal == "nl" else "Quotation"} {nummer}', f'{schip}, {haven}', f'Totaal {totaal:,.2f} {munt}'.translate(str.maketrans(',.', '.,')) if taal == 'nl' else f'Total {totaal:,.2f} {munt}',
                             '(demo, verzonnen)' if taal == 'nl' else '(demo, invented)'])
        sleutel = f"bureau-{TENANT_N}/offertes/{datum.year}/{vid(f'offerte/{k}').replace('-', '')}_{'Offerte' if taal == 'nl' else 'Quotation'} {nummer}.pdf"
        sha, _ = bestand(sleutel, data)
    sql.append(rij('financieel.offertes', dict(id=vid(f'offerte/{k}'), nummer=nummer, relatie_id=REL[rel], vestiging_id=vest, survey_type_id=SOORT[soort],
               taal=taal, munt=munt, datum=datum, geldig_tot=datum + dt.timedelta(days=geldig), schip_naam=schip, haven_locode=haven, referentie=ref,
               omschrijving=None, regels=[dict(omschrijving=o, aantal=a, eenheid=e, eenheidsprijs=p) for o, a, e, p in regels], status=status,
               pdf_storage_key=sleutel, pdf_sha256=sha, verstuurd_op=verstuurd, beslist_op=beslist[1] if beslist else None,
               beslist_door=beslist[0] if beslist else None, reden=reden, dossier_id=dossier, created_at=om(dag, 10))))
# De pdf's en de rijen van de uitgegeven facturen (hierboven opgebouwd), en hun betalingen.
for w, k, betaald in UITGEGEVEN:
    sleutel = f"bureau-{TENANT_N}/facturen/{w['datum'].year}/{w['id'].replace('-', '')}_{w['nummer']}.pdf"
    sha, grootte = bestand(sleutel, een_blad_pdf([f"Factuur {w['nummer']}", w['koper']['naam'], f"Totaal {w['totaal_incl']:,.2f} EUR".translate(str.maketrans(',.', '.,')), '(demo, verzonnen)']))
    sql.append(rij('financieel.facturen', dict(w, pdf_storage_key=sleutel, pdf_sha256=sha, pdf_grootte=grootte)))
    if betaald:
        dag, bedrag, opm = betaald
        sql.append(rij('financieel.betalingen', dict(id=vid(f'betaling/{k}'), factuur_id=w['id'], verrichting_id=None, bedrag=bedrag or w['totaal_incl'],
                   datum=VANDAAG + dt.timedelta(days=dag), soort='handmatig', opmerking=opm, door=SURVEYOR_NAAM, op=om(dag, 10), ongedaan_op=None, ongedaan_door=None)))
sql.append(f"insert into financieel.adm_nummer_tellers (id, reeks, jaar, laatste_nummer) select {lit(vid('teller/factuur-hq'))}, {lit('factuur:' + HQ.replace('-', ''))}, {VANDAAG.year}, 3 "
           f"where not exists (select 1 from financieel.adm_nummer_tellers where reeks = {lit('factuur:' + HQ.replace('-', ''))} and jaar = {VANDAAG.year});")
# De nummerteller van de offertes (Offerteregels.Reeks): de volgende offerte die de app verstuurt, mag niet botsen met deze nummers.
for vest, laatste in [(HQ, 3), (ZB, 1)]:
    reeks = f"offerte:{vest.replace('-', '')}"
    sql.append(f"update financieel.adm_nummer_tellers set laatste_nummer = greatest(laatste_nummer, {laatste}) where reeks = {lit(reeks)} and jaar = {VANDAAG.year};")
    sql.append(f"insert into financieel.adm_nummer_tellers (id, reeks, jaar, laatste_nummer) select {lit(vid('teller/' + reeks))}, {lit(reeks)}, {VANDAAG.year}, {laatste} "
               f"where not exists (select 1 from financieel.adm_nummer_tellers where reeks = {lit(reeks)} and jaar = {VANDAAG.year});")

# De gewenste dag: de eerstvolgende WERKDAG, want de planning toont die dag en een zondag zonder werk oogt fout (19/11/2026: om(3) viel op zondag).
FILM_DAG = 1
while (VANDAAG + dt.timedelta(days=FILM_DAG)).weekday() >= 5:
    FILM_DAG += 1
# ── Een open webaanvraag, voor de film aanvraag-tot-planning (19/11/2026). VERZONNEN: Lotte Janssens bestaat niet, .example is geen domein.
# De film aanvaardt ze; hierboven ruimt dit script het dossier op dat daaruit ontstond. Op het dashboard staat ze onder "Aanvragen te beslissen".
sql.append(rij('dossiers.aanvragen', dict(
    id=FILM_AANVRAAG, relatie_id=None, ingediend_door_id=None, ingediend_door_naam='Lotte Janssens', ingediend_door_email='lotte@scheldemond.example',
    ingediend_op=NU - dt.timedelta(hours=3), survey_type_id=SOORT['draft'], schip_naam='POLDERWIND', schip_imo=None, schip_eni=None,
    haven_locode='BEANR', terminal='Kaai 869', gewenst_op=om(FILM_DAG, 9), referentie='SB-2026-118',
    omschrijving='Draft survey before and after loading, please. Vessel expected at Kaai 869.', status='ingediend', beslist_op=None,
    beslist_door=None, reden=None, dossier_id=None, bron='website', formulier='aanvraagformulier hoofdsite', indiener_bedrijf='Scheldemond Bevrachting NV',
    indiener_telefoon=None, lead_id=None, taal='nl', voorstel_relatie_id=REL['scheldemond'])))

# ── Meetapparatuur (P6, 22/11/2026): vier toestellen, elk in een andere stand (geldig, vervalt binnenkort, vervallen met een rechtzetting, nooit
#    gekalibreerd), zoals de demovulling van de app (DemoZaaier.MeetapparatuurAsync). De soorten zaait de app zelf bij de migratie: het script
#    weigert een soort die er niet is (een onbekende code geeft in de app geen fout, enkel een leeg vak). De certificaten zijn verzonnen. ──
SOORT_TOESTEL = set(q("select code from berekeningen.toestelsoorten").splitlines())
TOESTELLEN = [(1, 'hydrometer', 'H-03', 'DH-300', 'DH3-10427', HQ), (2, 'ultrasoon', 'UT-01', 'UTG-45', 'UT45-2291', HQ),
              (3, 'thermometer', 'T-02', 'DT-10', 'DT10-0588', ZB), (4, 'peillint', 'P-01', 'ST-30', 'ST30-7710', ZB)]
ontbreekt = sorted({s for _, s, *_ in TOESTELLEN} - SOORT_TOESTEL)
if ontbreekt:
    raise SystemExit(f'⛔ Soorten toestel {ontbreekt} bestaan niet in {KLANT_DB}: draait de app met de migratie P6Meetapparatuur? Gestopt; niets geschreven.')
KALIBRATIES = [  # (k, toestel, dagen geleden, geldig tot (dagen t.o.v. vandaag), nummer, uitslag, vervangt, reden, certificaat)
    (1, 1, 200, 165, 'KL-2026-0311', 'Within tolerance (±0.0002 g/ml)', None, None, True),
    (2, 2, 715, -350, 'KL-2024-1102', 'Within tolerance (±0.05 mm)', None, None, True),
    (3, 2, 350, 15, 'KL-2025-1187', 'Within tolerance (±0.05 mm)', None, None, True),
    (4, 3, 400, 330, 'KL-2025-0954', 'Deviation +0.1 °C at 50 °C', None, None, True),
    (5, 3, 400, -35, 'KL-2025-0954', 'Deviation +0.1 °C at 50 °C', 4, 'Typo in the valid-until date; the certificate says one year.', False),
]
sql.append(f"delete from berekeningen.kalibraties where id in ({', '.join(lit(vid(f'kalibratie/{k}')) for k, *_ in KALIBRATIES)});")
sql.append(f"delete from berekeningen.toestellen where id in ({', '.join(lit(vid(f'toestel/{k}')) for k, *_ in TOESTELLEN)});")
for k, soort, naam, model, serie, vest in TOESTELLEN:
    sql.append(rij('berekeningen.toestellen', dict(id=vid(f'toestel/{k}'), soort=soort, naam=naam, merk='Demo Instruments', model=model, serienummer=serie,
               vestiging_id=vest, actief=True, opmerking=None, created_at=om(-30), archived_on_utc=None)))
CERT = {}
for k, t, geleden, tot, nummer, uitslag, vervangt, reden, cert in KALIBRATIES:
    datum = VANDAAG - dt.timedelta(days=geleden)
    if cert:
        tid = vid(f'toestel/{t}').replace('-', '')
        sleutel = f"bureau-{TENANT_N}/meetapparatuur/{tid}/kalibratie-{vid(f'kalibratie/{k}').replace('-', '')}.pdf"
        inhoud = f'%PDF-1.4\n% Quaymark demo: kalibratiecertificaat {nummer} (verzonnen)\n%%EOF\n'.encode()
        CERT[k] = (sleutel, f'{nummer}.pdf', *bestand(sleutel, inhoud))
    # Een rechtzetting zonder eigen certificaat houdt dat van de vervangen kalibratie (zoals de app).
    c = CERT.get(k) or (CERT.get(vervangt) if vervangt else None) or (None, None, None, None)
    sql.append(rij('berekeningen.kalibraties', dict(id=vid(f'kalibratie/{k}'), toestel_id=vid(f'toestel/{t}'), datum=datum.isoformat(),
               geldig_tot=(VANDAAG + dt.timedelta(days=tot)).isoformat(), labo='Noordkaai Calibration Lab (demo)', certificaatnummer=nummer, uitslag=uitslag,
               certificaat_storage_key=c[0], certificaat_naam=c[1], certificaat_sha256=c[2], certificaat_grootte=c[3],
               vervangt_id=vid(f'kalibratie/{vervangt}') if vervangt else None, vervang_reden=reden,
               vastgelegd_op=NU - dt.timedelta(days=geleden) + dt.timedelta(minutes=5 if vervangt else 0), vastgelegd_door=SURVEYOR_NAAM)))

# P6 stap 2: het toestel bij een meting, met een KOPIE zoals de app ze bewaart (EfMeetapparatuurService.KiesAsync, JSON in camelCase). De draft survey van
# HQ-2026-0004 met de hydrometer H-03 (geldig op de geplande dag), de peilingen vóór van HQ-2026-0007 met thermometer T-02: op de dag van die peilingen
# (12 dagen geleden) was haar kalibratie vervallen, zodat het blok en het rapport de waarschuwing tonen.
SOORTNAAM = {c: json.loads(n) for c, n in (r.split('|', 1) for r in q("select code || '|' || naam::text from berekeningen.toestelsoorten").splitlines())}
def toestelkopie(t, k, dag):
    _, soort, naam, model, serie, _vest = next(x for x in TOESTELLEN if x[0] == t)
    kal = None
    if k is not None:
        _, _, geleden, tot, nummer, uitslag, vervangt, _r, _c = next(x for x in KALIBRATIES if x[0] == k)
        c = CERT.get(k) or (CERT.get(vervangt) if vervangt else None) or (None, None, None, None)
        kal = dict(id=vid(f'kalibratie/{k}'), datum=(VANDAAG - dt.timedelta(days=geleden)).isoformat(), geldigTot=(VANDAAG + dt.timedelta(days=tot)).isoformat(),
                   labo='Noordkaai Calibration Lab (demo)', certificaatnummer=nummer, uitslag=uitslag, certificaatNaam=c[1], certificaatSha256=c[2])
    return dict(toestelId=vid(f'toestel/{t}'), soort=soort, soortNaam=SOORTNAAM[soort], naam=naam, merk='Demo Instruments', model=model, serienummer=serie,
                kalibratie=kal)
METING_TOESTELLEN = [  # (k, moment, dossier, toestel, geldende kalibratie, dag van de meting)
    (1, 'draft_begin', D6, 1, 1, VANDAAG + dt.timedelta(days=1)),   # de geplande dag van HQ-2026-0004
    (2, 'draft_eind', D6, 1, 1, VANDAAG + dt.timedelta(days=1)),
    (3, 'bunker_voor', D9, 3, 5, VANDAAG - dt.timedelta(days=12)),  # de dag van de peilingen vóór (om(-12))
]
for k, moment, dossier, t, kal, dag in METING_TOESTELLEN:
    sql.append(rij('berekeningen.meting_toestellen', dict(id=vid(f'metingtoestel/{k}'), dossier_id=dossier, moment=moment, toestel_id=vid(f'toestel/{t}'),
               dag=dag.isoformat(), kopie=toestelkopie(t, kal, dag), gewijzigd_op=om(-1, 10, k), gewijzigd_door=SURVEYOR_NAAM, created_at=om(-1, 10, k))))

# ── De rondleidingsfilm (09/12/2026, content-hub/merken/quaymark/rondleiding-film.md): wat dossier 18 (de ZEEKLAVER) nodig heeft buiten het veldwerk.
#    1. De opdrachtbrief (verzonnen PDF, demodocumenten/opdrachtbrief.mjs) met de datum van vandaag: als bijlage bij de portaalaanvraag, en als bestand
#       voor "Document lezen" in tools/.films-uit/rondleiding/ (niet in git).
#    2. Een portaalaanvraag van Scheldester voor dezelfde survey, nog te beslissen: hoofdstuk 1 opent ze, hoofdstuk 8 telt ze bij "Aanvragen te beslissen".
#    3. Een inleiding met een FOUT IMO-nummer (1090807 in plaats van 1090806): de controle van het rapport vindt precies wat de stem zegt.
#    4. Een kost op Doorrekenen; de prestatie komt van de klok in de veldapp. ──
BRIEF_NAAM = 'Letter of instruction ZEEKLAVER.pdf'
BRIEF_MAP = pathlib.Path(__file__).resolve().parent / '.films-uit' / 'rondleiding'
BRIEF_MAP.mkdir(parents=True, exist_ok=True)
r = subprocess.run(['node', str(pathlib.Path(__file__).resolve().parent / 'demodocumenten' / 'opdrachtbrief.mjs'), str(BRIEF_MAP / BRIEF_NAAM),
                    VANDAAG.isoformat()], capture_output=True, text=True)
if r.returncode:
    raise SystemExit(f'⛔ De opdrachtbrief kon niet gemaakt worden: {r.stderr.strip()}. Gestopt; niets geschreven.')
brief = (BRIEF_MAP / BRIEF_NAAM).read_bytes()
BRIEF_BIJLAGE = vid('bijlage/aanvraag/rl')
brief_sleutel = f"bureau-{TENANT_N}/bijlagen/{BRIEF_BIJLAGE.replace('-', '')}_{BRIEF_NAAM}"
_, brief_grootte = bestand(brief_sleutel, brief)
sql.append(rij('dossiers.aanvragen', dict(
    id=RL_AANVRAAG, relatie_id=REL[8], ingediend_door_id=None, ingediend_door_naam='Eva de Vries', ingediend_door_email='eva@scheldester.example',
    ingediend_op=om(-2, 10, 40), survey_type_id=SOORT['condition'], schip_naam='ZEEKLAVER', schip_imo='1090806', schip_eni=None,
    haven_locode='BEANR', terminal='Kaai 1333', gewenst_op=om(0, 8), referentie='TC-207',
    omschrijving='On-hire condition survey on delivery into time charter: holds, hatch covers, deck and bunkers on board. Letter of instruction attached.',
    status='ingediend', beslist_op=None, beslist_door=None, reden=None, dossier_id=None, bron='portaal', formulier=None, indiener_bedrijf=None,
    indiener_telefoon=None, lead_id=None, taal='en', voorstel_relatie_id=None)))
# QM-122: de geweigerde webaanvraag (zie bovenaan). VERZONNEN: Pieter Claes bestaat niet, .example is geen domein.
sql.append(rij('dossiers.aanvragen', dict(
    id=GEWEIGERD_AANVRAAG, relatie_id=None, ingediend_door_id=None, ingediend_door_naam='Pieter Claes', ingediend_door_email='pieter@hoekhaven.example',
    ingediend_op=NU - dt.timedelta(days=404), survey_type_id=SOORT['draft'], schip_naam='MEEUWENDIJK', schip_imo=None, schip_eni=None,
    haven_locode='BEANR', terminal=None, gewenst_op=NU - dt.timedelta(days=400), referentie=None,
    omschrijving='Draft survey at discharge, please.', status='geweigerd', beslist_op=NU - dt.timedelta(days=400), beslist_door=SURVEYOR_NAAM,
    reden='No surveyor available on the requested date.', dossier_id=None, bron='website', formulier='aanvraagformulier hoofdsite',
    indiener_bedrijf='Hoekhaven Logistics BV', indiener_telefoon=None, lead_id=None, taal='en', voorstel_relatie_id=None)))
sql.append(rij('journaal.adm_attachments', dict(id=BRIEF_BIJLAGE, owner_type='aanvraag', owner_id=RL_AANVRAAG, owner_ref=None, file_name=BRIEF_NAAM,
           content_type='application/pdf', size_bytes=brief_grootte, storage_key=brief_sleutel, description=None, category=None, folder_id=None,
           visible_to_customer=False, legacy_source=None, legacy_id=None, archived_on_utc=None, created_at_utc=om(-2, 10, 40), created_by_user_id=None,
           created_by_name='Eva de Vries')))
sql.append(rij('rapporten.rubriek_teksten', dict(id=vid('rubriek/18/inleiding'), dossier_id=DOS['18'], sleutel='inleiding', taal='en',
           html='<p>At the request of <strong>Scheldester Chartering BV</strong>, as time charterers, the undersigned surveyor attended on board the '
                'm.v. ZEEKLAVER (IMO 1090807) at Antwerp, Kaai 1333, to ascertain her condition on delivery into time charter.</p>',
           gewijzigd_op=om(0, 7, 30), gewijzigd_door=SURVEYOR_NAAM)))
sql.append(rij('financieel.kosten', dict(id=vid('kost/rl'), dossier_id=DOS['18'], datum=VANDAAG, soort='reis',
           omschrijving='Mileage office to Antwerp, Kaai 1333 and return, 28 km', bedrag=11.76, doorrekenen=True, bijlage_id=None, factuur_id=None,
           created_at=om(0, 7, 30))))

# ── De nummerteller: het volgende dossier dat de app maakt, mag niet botsen met deze nummers. ──
for vest, laatste in [(HQ, 8 if 'ijkmeting' in SOORT else 7), (ZB, 3)]:
    reeks = f"dossier:{vest.replace('-', '')}"
    # Het HOOGSTE BESTAANDE nummer (19/11/2026), niet "nooit lager": het dossier van de film aanvraag-tot-planning wordt hierboven gewist, en anders
    # kreeg elke ronde een nummer hoger (in elke taal een ander dossiernummer). Botsen kan niet: het telt wat er na het wissen nog staat.
    sql.append(f"update dossiers.adm_nummer_tellers set laatste_nummer = greatest({laatste}, (select coalesce(max(substring(nummer from '[0-9]+$')::int), 0) "
               f"from dossiers.dossiers where vestiging_id = {lit(vest)} and nummer like {lit(f'%-{VANDAAG.year}-%')})) where reeks = {lit(reeks)} and jaar = {VANDAAG.year};")
    sql.append(f"insert into dossiers.adm_nummer_tellers (id, reeks, jaar, laatste_nummer) select {lit(vid('teller/' + reeks))}, {lit(reeks)}, {VANDAAG.year}, {laatste} "
               f"where not exists (select 1 from dossiers.adm_nummer_tellers where reeks = {lit(reeks)} and jaar = {VANDAAG.year});")

sql.append('commit;')
q('\n'.join(sql))
tel = q("select (select count(*) from dossiers.dossiers) || ' dossiers, ' || (select count(*) from relaties.relaties) || ' relaties, ' || "
        "(select count(*) from dossiers.schepen) || ' schepen, ' || (select count(*) from dossiers.vaststellingen) || ' vaststellingen, ' || "
        "(select count(*) from dossiers.bewijsstukken) || ' bewijsstukken, ' || (select count(*) from financieel.facturen) || ' facturen, ' || "
        "(select count(*) from financieel.offertes) || ' offertes, ' || (select count(*) from financieel.betalingen) || ' betalingen'")
print(f'✅ qm-demo gevuld ({VANDAAG}): {tel}.')
