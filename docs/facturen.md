---
description: "Facturen en creditnota's: een factuur voorstellen uit een dossier, het klad aanpassen, uitgeven met nummer en betaal-QR, en corrigeren met een creditnota."
---

# Facturen

Alle facturen en creditnota's van het bureau. Een factuur maakt u meestal vanuit het dossier, uit de tijd en de kosten die erop geboekt zijn.

## Het scherm openen

Klik in het menu links op **Facturen**. De lijst toont de nieuwste bovenaan. De status staat als gekleurd label:

- **Klad**: nog geen nummer, vrij aan te passen;
- **Open**: uitgegeven en nog niet volledig betaald;
- **Vervallen**: de vervaldatum is voorbij en er staat nog iets open;
- **Betaald**: volledig betaald (zie [Betalingen](betalingen.md));
- **Gecrediteerd**: rechtgezet met een creditnota.

Een creditnota zelf staat op **Uitgegeven**, met een minteken voor het bedrag: zo telt een export op tot wat er werkelijk gefactureerd is. De kolom **Openstaand** toont wat er van een factuur nog betaald moet worden. Kies bij **Status** voor **Nog te betalen** om enkel de open en vervallen facturen te zien. Kies bij **Jaar** één jaar om enkel de facturen van dat jaar te zien: boven de lijst staat dan de omzet van dat jaar, zonder btw. Het is hetzelfde bedrag als op de kaart met de omzet op het dashboard, en een klik op die kaart opent de lijst met dat jaar. Dezelfde status staat op de factuur zelf en op het tabblad **Tijd en kosten** van het dossier.

Facturen bekijken vraagt het recht **Facturen bekijken**; de rol **Kantoor** geeft het. Opmaken, uitgeven en versturen vraagt het recht **Facturen en creditnota's opmaken en uitgeven**. De beheerder regelt die rechten onder **Platformbeheer**, **Rollen**.

![Facturen met Nieuwe factuur en een Klad voor HQ-2026-0007](images/facturen.png "De facturen")

## Een factuur voorstellen uit een dossier

1. Open het dossier en kies het tabblad **Tijd en kosten**.
2. Klik op **Factuur voorstellen**.

Quaymark maakt een klad voor de opdrachtgever van het dossier:

- heeft de soort survey een **forfait**, dan komt er één regel met dat bedrag;
- anders komt er per surveyor een regel met zijn uren maal zijn uurtarief, en een aparte regel voor de toeslag (weekend, feestdag of nacht) waar die geldt, de nachttoeslag enkel voor de uren in de nacht;
- daarna de kosten die u op **Doorrekenen** zette.

De eerste regel noemt het schip en de haven. Ze staan ook bovenaan de factuur, onder **Ons dossier**, zodat uw klant meteen ziet waarover ze gaat.

Wat al op een andere factuur staat, telt niet mee. De tarieven komen uit [Tarieven](tarieven.md). Ontbreekt er een uurtarief, dan staat de regel op 0,00 en zegt Quaymark het.

Zegt Quaymark **Er is niets te factureren**, dan heeft de soort survey geen forfait, staan er geen open prestaties op het dossier en staat er geen kost op **Doorrekenen**. Vul het forfait in bij [Tarieven](tarieven.md), geef de prestaties in, of zet een kost op **Doorrekenen**, en stel de factuur opnieuw voor.

## Het klad aanpassen

Een klad heeft nog geen nummer en kunt u vrij aanpassen: klant, vestiging, datum, datum van de dienst, taal, referentie en de regels. Met **Regel toevoegen** zet u er een regel bij. De **munt** kiest u uit dezelfde lijst als op het dossier. Een klad dat u niet nodig hebt, gooit u weg met **Verwijderen**, rechts in het rood.

Klik na een wijziging eerst op **Bewaren**: daarna staan **Voorbeeld (PDF)**, **Uitgeven** en **Verwijderen** er weer. Een regel waaraan u nog bezig bent, gaat mee.

Haalt u een regel weg die uit het dossier kwam, dan vraagt Quaymark bij het bewaren wat ermee moet, in het venster **Niet meer op deze factuur**:

- **Later factureren**: het werk komt opnieuw bij [Te factureren](#te-factureren) en in een volgend voorstel van dit dossier;
- **Niet doorrekenen**: het werk komt niet meer bij Te factureren. Een kost komt op Niet doorrekenen te staan; prestaties blijven bij deze factuur horen.

De **datum van de dienst** is de dag waarop het werk geleverd werd. Een factuur uit **Factuur voorstellen** krijgt de laatste dag van de prestaties die erop staan; zonder prestaties blijft het veld leeg. De datum staat op de factuur en gaat mee via Peppol. Is het veld leeg, dan waarschuwt Quaymark op het klad en voor het uitgeven en het versturen. Vul de datum in vóór u de factuur uitgeeft; daarna kan het niet meer. Bij een voorschot laat u het veld leeg.

![Een Klad met Klant, Vestiging, Regels en Regel toevoegen](images/factuur.png "Een klad-factuur")

De **btw** is voorgesteld volgens de klant:

- hetzelfde land als het bureau: het gewone tarief;
- een ander land van de EU, met btw-nummer: **verlegd** (de klant betaalt de btw);
- een ander land van de EU, zonder btw-nummer: het gewone tarief;
- een land buiten de EU: **buiten toepassingsgebied**.

Moet het anders, pas het dan per regel aan. Op de factuur komt de wettelijke vermelding die bij verlegd of buiten toepassingsgebied hoort.

**Voorbeeld (PDF)** toont de factuur zoals ze zal vertrekken, met VOORBEELD erop. Er wordt niets bewaard.

## Uitgeven

Daarvoor zijn de [bureaugegevens](bureaugegevens.md) nodig (naam, adres, btw-nummer en IBAN) en het land van de klant op zijn [relatiefiche](relaties.md). Is de btw verlegd, dan hoort ook zijn btw-nummer op die fiche.

Klik op **Uitgeven** en bevestig. De factuur krijgt dan:

- haar **nummer**, per vestiging en per jaar (F-HQ-2026-0001);
- de **vervaldatum** volgens de betaaltermijn van de opdrachtgever (op zijn relatiefiche), anders die van het bureau;
- een **gestructureerde mededeling** en een **betaal-QR** die een bankapp kan scannen.

De PDF wordt vastgelegd met haar vingerafdruk (SHA-256). Daarna kan de factuur niet meer gewijzigd of verwijderd worden. Een factuur mag niet in de toekomst liggen, en niet vroeger dan de laatst uitgegeven factuur van dezelfde vestiging. Wijzigde een collega het klad intussen, dan geeft Quaymark niets uit en toont het de nieuwe stand: kijk die na en klik opnieuw.

## Versturen per mail

Een uitgegeven factuur of creditnota mailt u met **Per mail versturen** in het blok **Per mail**. Bij **Naar** staat al een adres; u kunt het wijzigen. Quaymark neemt het adres waar deze factuur het laatst heen ging, anders **E-mail voor facturen** op de relatiefiche van de klant, anders zijn gewone adres. Kwam de laatste mail aan een adres terug, dan stelt Quaymark een ander bekend adres voor.

De PDF gaat als bijlage mee, met een korte tekst in de taal van de factuur: het nummer en de datum, en bij een factuur wat er **nog te betalen** is, de vervaldag en de mededeling. Is ze betaald of gecrediteerd, dan zegt de mail dat er niets meer te betalen is. Het venster toont die zin vóór u verstuurt.

Elke mail blijft in het blok staan, met het adres en de stand bij de ontvanger: bijvoorbeeld **Verstuurd**, **Afgeleverd** of **Teruggekaatst**. Bij teruggekaatst kwam de mail niet aan: kijk het adres na en verstuur opnieuw.

Is het **niet zeker** of een mail vertrok, omdat ADM One niet antwoordde of Quaymark herstartte tijdens het versturen, dan waarschuwt het blok. Verstuur opnieuw naar hetzelfde adres: was de mail al vertrokken, dan krijgt de klant geen tweede. Naar een ander adres is het een nieuwe mail. Hoeft u het niet meer te weten, bijvoorbeeld omdat het adres fout was, klik dan op **Waarschuwing afsluiten**. De mail blijft in de lijst staan als **Niet zeker verstuurd**.

Een proefversie mailt niet naar buiten; het venster zegt het dan.

## Versturen via Peppol

Een uitgegeven factuur of creditnota kunt u elektronisch naar de boekhouding van de klant sturen met **Via Peppol versturen**. Quaymark kijkt eerst na of de klant op het Peppol-netwerk staat. Daarvoor is zijn btw-nummer nodig: vul het in op zijn [relatiefiche](relaties.md).

Elke poging staat in het blok **Peppol** van de factuur:

- **Aanvaard**: de factuur is vertrokken. Met **Status opvragen** ziet u of ze afgeleverd is.
- **Geweigerd**: de reden staat erbij. Zet ze recht en verstuur opnieuw.
- **Onbekend**: er kwam geen duidelijk antwoord. De factuur kan vertrokken zijn. Vraag de status op, of verstuur gerust opnieuw: dezelfde factuur vertrekt geen twee keer.
- **Niet zeker of ze vertrok**: er kwam geen antwoord van ADM One, of Quaymark herstartte tijdens het versturen. Klik opnieuw op **Via Peppol versturen** en kies **Opnieuw aanbieden**. Was de factuur al vertrokken, dan vertrekt ze geen tweede keer en ziet u dat in het blok.

Staat de klant niet op Peppol, verstuur de factuur dan [per mail](#versturen-per-mail).

## Vreemde munten

Een factuur krijgt de munt van het [dossier](dossiers.md). Is dat geen euro, dan:

- rekent het **voorstel** de [tarieven](tarieven.md), die in euro staan, om naar de munt van het dossier, met de referentiekoers van de Europese Centrale Bank (ECB). Quaymark meldt welke koers het gebruikte. Kosten tikt u in de munt van het dossier: die worden niet omgerekend;
- legt Quaymark bij het **uitgeven** de koers van de factuurdatum vast: de laatste die de ECB op of vóór die dag publiceerde. Op de factuur staat de **tegenwaarde in euro**: zonder btw, de btw en met btw, met de koers en haar datum. Koers en tegenwaarde staan ook op de factuur in Quaymark;
- telt de **omzet** op de startpagina in euro, met de koers van elke factuur;
- gaat de factuur ook via **Peppol**: de btw gaat dan ook in euro mee, tegen de koers die op de factuur staat. Dat is hetzelfde bedrag als de tegenwaarde op de factuur.

Is er geen koers (de ECB-koers is even niet beschikbaar), dan geeft Quaymark de factuur niet uit en zegt het. Probeer het later opnieuw: Quaymark rekent nooit met een geschatte of oude koers. Een factuur in euro merkt hier niets van.

## Corrigeren met een creditnota

Een fout op een uitgegeven factuur zet u recht met **Creditnota maken**. Er komt een klad-creditnota voor het volledige bedrag. Pas na het uitgeven van de creditnota is de factuur gecrediteerd, en komen haar prestaties en kosten weer vrij voor een nieuwe factuur.

De creditnota krijgt de datum van vandaag. U kunt die wijzigen, maar niet naar een dag vóór de datum van de factuur. Dezelfde dag mag.

## Een losse factuur

Met **Nieuwe factuur** in de lijst maakt u een factuur zonder tijd of kosten, bijvoorbeeld voor een voorschot.

## Te factureren

Het werk van elk dossier dat nog op geen factuur staat: de open prestaties, de door te rekenen kosten en het forfait van afgewerkte dossiers, als raming zonder btw, in de munt van het dossier. De raming rekent zoals het factuurvoorstel, met de toeslagen voor weekend, nacht en de feestdagen van het land van de vestiging. Bij een dossier in een andere munt dan de euro rekent de raming de tarieven om met de koers van vandaag, zoals het voorstel. Is er vandaag geen koers, dan blijft de raming leeg en zegt de lijst het; op het dashboard staat dan **geen koers** bij die munt. Open de lijst met **Te factureren** op deze pagina, of met de kaart **Te factureren** op het dashboard.

- De grootste raming staat bovenaan.
- Een klik op een rij opent het tabblad **Tijd en kosten** van het dossier: daar stelt u de factuur voor. → [Een factuur voorstellen uit een dossier](#een-factuur-voorstellen-uit-een-dossier)

## Zie ook

- [Bureaugegevens](bureaugegevens.md)
- [Tarieven](tarieven.md)
- [Sjablonen](sjablonen.md)
