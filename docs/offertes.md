---
description: "Offertes aan opdrachtgevers: opstellen, versturen, aanvaarden in het portaal of door het bureau, en het dossier dat eruit volgt."
---

# Offertes

Een offerte aan een opdrachtgever, in de taal van de opdrachtgever. Aanvaard wordt ze een dossier, en haar regels worden het forfait van dat dossier.

## Het scherm openen

Klik in het menu links op **Offertes**. U ziet de offertes met hun nummer, datum, opdrachtgever, soort survey, schip, referentie, geldigheid, totaal en status, en bij een aanvaarde offerte het dossier dat eruit ontstond. De status is klad, verstuurd, aanvaard, geweigerd of verlopen. De status staat als gekleurd label, zoals op de offerte zelf en in het opdrachtgeversportaal: groen aanvaard, rood geweigerd, blauw verstuurd, grijs klad of verlopen.

Bekijken vraagt het recht **Facturen bekijken**; opstellen, versturen en beslissen het recht **Facturen en creditnota's opmaken en uitgeven**. De beheerder regelt die rechten onder **Platformbeheer**, **Rollen**.

![Offertes met de kolommen Geldig tot en Status en een offerte per rij](images/offertes.png "De offertes")

## Offerte

- **Nieuwe offerte** maakt een klad. Vul de opdrachtgever, de vestiging, de soort survey, de datum en **Geldig tot** in (standaard dertig dagen), en eventueel het schip, de haven, de referentie en een omschrijving. De taal volgt de opdrachtgever. De munt kiest u uit EUR, USD of GBP, zoals op het dossier.
- **Schip**: kies een schip dat Quaymark al kent, of **Nieuw schip…**. Bij een nieuw schip vult u de **Naam van het schip**, de **Soort** (zeevaart of binnenvaart) en het **IMO-nummer** of **ENI-nummer** in. Het veld zegt meteen of het nummer klopt, en of het al bij een schip hoort: dan neemt Quaymark dat schip. Is het schip nog niet bekend, laat het dan leeg.
- **Regel uit de tarieven** zet een regel klaar met het forfait van de soort survey, of één uur aan het uurtarief: vul dan het aantal geraamde uren in. Een [raamafspraak](relaties.md#raamafspraken) van de opdrachtgever telt mee. Is de munt van de offerte geen euro, dan rekent Quaymark het tarief (in euro) om met de referentiekoers van de Europese Centrale Bank (ECB) van vandaag, en meldt het welke koers het gebruikte. Is er geen koers, dan komt er geen regel: probeer het later opnieuw, of vul de regel met de hand in. Kiest u daarna een andere munt, dan rekent Quaymark de regels die er al staan niet opnieuw om. Regels toevoegen, wijzigen en verwijderen kan vrij zolang de offerte een klad is.
- Klik na een wijziging eerst op **Bewaren**: daarna staan **Voorbeeld (PDF)** en **Versturen** er weer. Een regel waaraan u nog bezig bent, gaat mee.
- **Voorbeeld (PDF)** toont de offerte zoals ze vertrekt. De opmaak komt uit het sjabloon "Offerte". → [Sjablonen](sjablonen.md)

## Versturen

**Versturen** geeft de offerte haar nummer (bijvoorbeeld O-HQ-2026-0001), maakt de PDF met haar vingerafdruk en meldt de offerte aan de portaalgebruikers van de opdrachtgever. Bij **PDF ook mailen naar** staat het e-mailadres van de opdrachtgever; maak het leeg als u enkel het portaal wilt. De mail zegt dat uw offerte in bijlage zit, tot wanneer en hoe de opdrachtgever ze aanvaardt, en van welk bureau ze komt.

Daarna liggen de regels vast. De offerte toont wanneer ze verstuurd werd, naar welk adres de mail vertrok en de stand bij de ontvanger, bijvoorbeeld **Afgeleverd** of **Teruggekaatst**. De mail staat ook op de relatie, onder **Journaal**, tabblad **Mails**.

Een nieuw schip zonder IMO- of ENI-nummer houdt de offerte tegen: de opdrachtgever kan ze in het portaal aanvaarden, en dan geeft niemand er nog een nummer aan. Vul het nummer in, kies een gekend schip, of laat het schip leeg.

## Opnieuw mailen

Vertrekt de mail niet, dan zegt Quaymark waarom, bijvoorbeeld een fout e-mailadres. Kaatst hij terug, dan ziet u dat op de offerte. De offerte ligt dan wel vast, met haar nummer en haar PDF. Bij een verstuurde offerte die nog geldig is, staat de knop **Opnieuw mailen**. Gebruik hem ook als de opdrachtgever de mail kwijt is. Is het niet zeker of de mail vertrok, mail dan opnieuw naar hetzelfde adres: was hij al vertrokken, dan krijgt de opdrachtgever geen tweede.

1. Klik op **Opnieuw mailen**.
2. Kijk het adres bij **Aan** na en verbeter het zo nodig. Quaymark vult het e-mailadres van de opdrachtgever in.
3. Klik op **Opnieuw mailen**.

De mail vertrekt met hetzelfde nummer en dezelfde PDF. De offerte zelf en haar geldigheid veranderen niet, en de portaalgebruikers krijgen geen tweede melding. Het adres geldt enkel voor deze mail: is het adres van de opdrachtgever fout, verbeter het dan ook op zijn relatie. → [Relaties](relaties.md)

## Aanvaarden of weigeren

- De opdrachtgever kan de offerte aanvaarden of weigeren in het **opdrachtgeversportaal**, zolang ze geldig is. → [Opdrachtgeversportaal](relaties.md#opdrachtgeversportaal)
- Antwoordt de opdrachtgever in het portaal, dan staat dat bij het **belletje** van wie facturen mag bekijken, bij een weigering met de reden. Een klik opent het dossier van de aanvaarde offerte, of de geweigerde offerte.
- Heeft het bureau algemene voorwaarden, dan aanvaardt de opdrachtgever die in het portaal samen met de offerte. → [Voorwaarden in het portaal](opdrachtbevestiging.md#voorwaarden-in-het-portaal)
- Kreeg u het antwoord per mail of telefoon, dan klikt u zelf op **Aanvaarden** of **Weigeren**. Bij Weigeren kunt u een reden opgeven; die staat daarna op de offerte.
- Aanvaarden maakt een **dossier** met status Nieuw, met de opdrachtgever, de soort survey, het schip, de haven en de referentie. Een gekend schip neemt Quaymark over (op het nummer, of op een naam die maar één schip draagt); een nieuw schip krijgt een fiche met het nummer van de offerte. Een oudere offerte met enkel een naam die Quaymark niet kent, wordt een dossier zonder schip; de naam staat dan in een notitie in het **Journaal** van het dossier, en u kiest of maakt het schip op het dossier. De surveyor en de planning kiest u daarna in het dossier.
- De regels van de offerte zijn het **forfait** van het dossier: het factuurvoorstel zet ze op de factuur, en dat zegt het voorstel ook.
- Over een offerte wordt maar één keer beslist. Na **Geldig tot** staat ze op verlopen en kan ze niet meer aanvaard worden.

## Zie ook

- [Facturen](facturen.md)
- [Relaties](relaties.md#raamafspraken)
