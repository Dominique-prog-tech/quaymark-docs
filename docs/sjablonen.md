---
description: "De Word-documenten waarmee Quaymark de rapporten van het bureau opmaakt, met een document per taal (Nederlands, Frans, Engels, Duits)."
---

# Sjablonen

De Word-documenten waarmee Quaymark de rapporten van het bureau opmaakt, met een document per taal (Nederlands, Frans, Engels, Duits).

## Het scherm openen

Klik onderaan het menu op **Platformbeheer** en dan op de tegel **Sjablonen**.

## De lijst

- Elk bureau start met een **algemeen** sjabloon in de vier talen. Het geldt voor elke soort survey. Zet er uw huisstijl in; uw logo voegt u in als veld.
- Moet het rapport van één soort survey er anders uitzien? Maak met **Nieuw documentsjabloon** een sjabloon en kies de soort survey. Dat sjabloon gaat voor het algemene, per taal: zonder Frans document neemt een Frans rapport het algemene Franse.
- De kolom **Documenten** toont per taal de huidige versie. Een ontbrekende taal valt zo op.
- De drie **standaardbrieven** (protest, voorbehoud, uitnodiging tot gezamenlijke survey) en de vijf **certificaten** (hoeveelheid, gewicht, on-hire/off-hire, ruimkeuring, kwaliteit) hebben elk één sjabloon, los van de soort survey. De tekst van een brief schrijft de surveyor per brief; de verklaring van een certificaat staat in het sjabloon. Een soort survey kiezen kan enkel bij het rapport: bij een brief, certificaat, factuur of offerte weigert Quaymark het, want die gebruiken altijd hun algemene sjabloon.

![De lijst Sjablonen met de kolom Voor soort survey](images/sjablonen.png "De sjablonen")

## Rapportsjabloon

Eén rapportsjabloon: de versies per taal en het Word-document zelf.

- Per taal een tabblad met de versies. **Document bewerken** opent het document in de editor; **Terugzetten** maakt een nieuwe versie met de inhoud van een oude, er wordt niets gewist. **Verwijderen** staat enkel bij een sjabloon voor één soort survey: daarna neemt het algemene het over. Een algemeen sjabloon blijft, want zonder kan Quaymark dat document niet meer maken.
- In de editor zet u de vaste gegevens (schip, dossiernummer, opdrachtgever …) met het paneel **Velden** naast het document: zoek een veld en klik om het in te voegen. Het tabblad **Mailingen** toont dezelfde velden met hun code. Een tabel met rijen (aanwezigen, vaststellingen, checklist) voegt u in met de knop **Tabel … invoegen**.
- Van het schip kunt u ook **klasse, bouwjaar, GT en DWT** invoegen, in rapporten, brieven en certificaten. Het algemene rapportsjabloon van een nieuw bureau toont ze al; in een sjabloon dat u al had, zet u ze zelf. De vlag komt als naam van het land, in de taal van het document.
- **Uw logo** laadt u één keer op bij [Bureaugegevens](bureaugegevens.md#logo). In een sjabloon is het het veld **Logo van het bureau**, ook in de kop van een bladzijde. Het rapportsjabloon van een nieuw bureau en elk ander sjabloon dat u nooit wijzigde, tonen het vanzelf; in een rapportsjabloon dat u al had en in elk sjabloon dat u zelf aanpaste, voegt u het veld zelf in.
- **Een afbeelding hoort in het document zelf**: voeg ze in de editor of in Word gewoon in. Een afbeelding die enkel naar een webadres of een bestand op uw computer verwijst (in Word: *Koppelen naar bestand*), weigert Quaymark bij het bewaren, met de reden.
- Het veld **RapportSoort** geeft de soort van een uitgegeven versie (voorlopig rapport, tussentijds rapport of eindrapport), in de taal van het rapport; in een voorbeeld blijft het leeg. Het algemene sjabloon van een nieuw bureau heeft het al; in een bestaand sjabloon zet u het zelf. Het veld **RapportVersie** geeft het nummer van de versie en, bij een herziening, welke versie ze vervangt en waarom.
- De **inhoudsopgave**: de markering `{{inhoudstafel}}` zet ze in het rapport. Wilt u ze zelf opmaken, haal die markering dan weg en kies in de editor **Verwijzingen**, dan **Inhoudsopgave**. Bij het maken van een rapport werkt Quaymark de titels en de paginanummers bij.
- Wat per soort survey verschilt, zet u als **markering**: tekst tussen dubbele accolades, letterlijk getypt, zoals `{{velden}}` of `{{rubriek:conclusie}}`. Het paneel **Markeringen** (onderaan, klik om het open te klappen) toont welke dit sjabloon mag gebruiken. Het staat enkel bij het rapport: brieven, certificaten, de factuur en de offerte vullen geen markeringen in. Een eigen veld (`{{veld:…}}`) kan enkel in een sjabloon voor één soort survey.
- Een getalveld kan in een andere eenheid in het rapport komen: `{{veld:hoeveelheid:LT}}` toont het veld hoeveelheid in long ton. De eenheden zijn `t`, `kg`, `LT`, `ST`, `m3`, `L` en `bbl`. Tussen gewicht en volume kan dat niet zonder dichtheid: zo'n markering weigert Quaymark bij het bewaren.
- `{{tijdlijn}}` zet de statement of facts in het rapport: de samenvatting en de gebeurtenissen. Zonder gebeurtenissen blijft er niets staan.
- `{{schadebegroting}}` zet de schadebegroting in het rapport: de posten met hun geraamde en aanvaarde bedrag, de afschrijving en het netto bedrag, de totalen, de voorgestelde reserve en het akkoord als dat er is. Zonder posten blijft er niets staan.
- `{{draftsurvey}}` zet de draft survey in het rapport: het resultaat en de tabel met begin- en eindmeting. Zonder meting blijft er niets staan.
- `{{ijkmeting}}` zet de meting op ijkschalen in het rapport: het resultaat en de tabel met de ijkbrief en de metingen vóór en na. Zonder meting blijft er niets staan.
- `{{laytime}}` zet de laytime in het rapport: de voorwaarden, de uitkomst en de tabel per periode. Zonder voorwaarden blijft er niets staan; staat de markering nog niet in uw rapportsjabloon, voeg ze dan toe.
- `{{fotobijlage}}` zet de foto's van het dossier in het rapport, vier per blad; `{{fotobijlage:2}}` zet er twee per blad, groter.
- `{{vergelijking}}` zet de vergelijking met het gekoppelde dossier in het rapport, bijvoorbeeld een off-hire naast zijn on-hire, per plaats aan boord. Zonder gekoppeld dossier blijft er niets staan. Zie [Dossiers](dossiers.md).
- `{{codes}}` zet de gescande codes in het rapport: soort, code, het nummer van de vaststelling, tijd, bron en controlecijfer. Zonder codes blijft er niets staan.
- `{{bunker}}` zet de bunker survey in het rapport: per product vóór, na, geleverd en het verschil met de leveringsbon, en de tabel per tank. Zonder peiling blijft er niets staan.
- `{{aanbevelingen}}` zet de punten van de checklist met een gebrek in het rapport, met de prioriteit voorop: punt, uitslag, bevinding en aanbeveling. Zonder gebrek blijft er niets staan. De checklisttabel zelf heeft ook een kolom met de aanbeveling.
- `{{handtekeningen}}` zet de handtekeningen ter plaatse in het rapport: per handtekening de clausule, de verklaring, het beeld (of de weigering met de reden), wie en wanneer, en de vingerafdruk van de momentopname. Zonder handtekening blijft er niets staan.
- `{{gezamenlijk}}` zet de gezamenlijke surveys in het rapport: per vastgelegde survey de datum, de plaats en de versie, het standpunt van elke partij (met wie, wanneer en de toelichting), en de deelnemers. Zonder vastgelegde gezamenlijke survey blijft er niets staan. Een bureau dat al een sjabloon had, voegt de markering zelf toe.
- Het sjabloon **Statement of facts** bepaalt het uitzicht van dat document, in de vier talen.
- Het sjabloon **Draft survey report** bepaalt het uitzicht van dat document, in de vier talen.
- Het sjabloon **Factuur** bepaalt het uitzicht van de facturen en creditnota's, in de vier talen. De betaal-QR komt op de plaats van het veld BetaalQr. De velden **Schip** en **Haven** tonen waar de factuur over gaat; in een eigen sjabloon van vóór 0.66.0 zet u ze zelf. Zie [Facturen](facturen.md).
- Een factuur, een brief, een certificaat, de statement of facts, het draft survey report of een gezamenlijke vaststelling waarvan u het sjabloon **nooit wijzigde**, volgt Quaymark: komt er een verbeterd sjabloon mee, dan staat het er vanzelf als nieuwe versie bij, en de oude blijft in de lijst. Wat u zelf bewaarde, blijft staan. Het rapport en de offerte veranderen nooit vanzelf.
- **Bewaren als nieuwe versie** controleert het document en de markeringen. Een onbekende markering wordt geweigerd met de reden erbij. **Controleren** kijkt enkel naar de velden, niet naar de markeringen.
- Onderaan zegt het paneel **Markeringen** hoeveel onderdelen de bewaarde versie nog niet gebruikt, met hun markering: bijvoorbeeld een onderdeel dat Quaymark later toevoegde (een nieuw onderdeel komt enkel vanzelf in het sjabloon van een nieuw bureau). Een markering zonder gegevens laat niets achter in het rapport: toevoegen is veilig.

## Zie ook

- [Standaardteksten](standaardteksten.md)
- [Soorten survey](soorten-survey.md)
