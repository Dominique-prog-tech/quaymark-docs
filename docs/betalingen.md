---
description: "De ontvangsten uit de bankfeed afgepunt op de facturen, automatisch waar mededeling en bedrag kloppen, en herinneringen in drie stappen."
---

# Betalingen

Op dit scherm ziet u welke facturen betaald zijn en wat nog openstaat. De verrichtingen op de bankrekening van het bureau komen uit de bankfeed van ADM One.

## Het scherm openen

Klik in het menu op **Betalingen**. Bekijken vraagt het recht **Facturen bekijken**; de bank ophalen, koppelen, registreren en herinneren het recht **Facturen en creditnota's opmaken en uitgeven**. De beheerder regelt die rechten onder **Platformbeheer**, **Rollen**.

![Betalingen met wat nog openstaat en de Herinnering per factuur](images/betalingen.png "De betalingen")

## De bank koppelen

De beheerder koppelt de bankrekening van het bureau in het portaal van ADM One (Bank). Quaymark hoeft daarvoor niets te doen. Bovenaan het scherm staat de gekoppelde rekening, voor wie de bank mag ophalen. Vraagt de bank om opnieuw te koppelen (na ongeveer 180 dagen), dan staat dat er ook; tot dan komt er niets nieuws binnen.

Quaymark haalt de verrichtingen op bij het openen van het scherm, hoogstens om de vijf minuten. **Nu ophalen** doet het meteen. Was ADM One niet bereikbaar, dan zegt het scherm het en probeert Quaymark het opnieuw zodra u het scherm weer opent.

## Automatisch afpunten

Staat de gestructureerde mededeling van een factuur in de verrichting, en is het bedrag precies wat er van die factuur openstaat, dan is de factuur meteen betaald. Op de factuur staat dan **Volledig betaald**, met de betaling eronder. Boekte u hetzelfde bedrag al met de hand op die factuur, dan punt Quaymark niet vanzelf af: de verrichting staat dan onder **Te verwerken**.

## Te verwerken

De ontvangsten die nog niet volledig afgepunt zijn. Punt u maar een deel af, dan blijft de ontvangst hier staan met de rest als **Bedrag**. Waar het kan, doet Quaymark een **Voorstel**:

- de mededeling klopt, maar het bedrag niet (een deelbetaling, of te veel betaald);
- het factuurnummer staat in de tekst van de overschrijving;
- het bedrag is precies het saldo van één factuur van een klant met die naam;
- hetzelfde bedrag is al met de hand geboekt op die factuur. Is het dezelfde betaling, kies dan **Opzij zetten**. Is het een tweede betaling, kies dan **Koppelen**; het venster herinnert u er nog eens aan;
- de mededeling wijst een factuur in een andere munt aan. Koppelen kan dan niet: registreer de betaling op die factuur met **Betaling registreren**, in de munt van de factuur, en zet de verrichting daarna opzij.

**Koppelen** punt de verrichting af op de gekozen factuur. U kunt ook een deel van het bedrag afpunten en de rest op een andere factuur. Koppelen kan enkel met een factuur in dezelfde munt als de verrichting; de kolom **Munt** toont ze. **Opzij zetten** haalt een verrichting weg die geen betaling van een klant is, bijvoorbeeld een terugbetaling of een overboeking tussen eigen rekeningen. Quaymark vraagt eerst. Met **Ook opzijgezette tonen** ziet u ze terug, en **Terugzetten** brengt ze terug onder Te verwerken.

## Openstaand

De uitgegeven facturen met een saldo, de oudste vervaldag eerst, met de status (**Open** of **Vervallen**, zoals in de lijst [Facturen](facturen.md)) en de dagen te laat bij een vervallen factuur. Een creditnota op een factuur telt mee in het saldo.

**Betaling registreren** is voor een betaling die niet in de bankfeed staat: contant, op een andere rekening of verrekend. Zeg bij **Opmerking** hoe er betaald werd.

Boekte een collega intussen iets op dezelfde factuur, dan bewaart Quaymark niets en toont het venster het nieuwe saldo. Wat u typte, blijft staan. Kijk na of het dezelfde betaling is: zo ja, kies **Annuleren**; zo nee, bewaar opnieuw. Bij **Koppelen** werkt het net zo.

## Herinneringen

Na het aantal dagen dat in [Bureaugegevens](bureaugegevens.md) staat (standaard 7, 21 en 35 na de vervaldag) verschijnt bij de factuur **Herinnering versturen**, daarna **Tweede herinnering versturen** en **Aanmaning versturen**. Tussen twee stappen zit minstens het verschil tussen hun termijnen (standaard 14 dagen), ook als u laat begint met herinneren. Een herinnering vertrekt nooit vanzelf: enkel met een klik en daarna **Verzenden** in het venster. Mag uw bureau nog niet extern mailen, dan zegt Quaymark dat de herinnering tegengehouden is.

Het venster toont bij **Naar** het adres; u kunt het wijzigen. Quaymark neemt het adres waar de factuur of haar herinnering het laatst heen ging, anders **E-mail voor facturen** op de [relatiefiche](relaties.md), anders het gewone adres. Kwam de laatste mail aan een adres terug, dan stelt Quaymark een ander bekend adres voor.

De mail gaat via ADM One, in de taal van de factuur, met de factuur als PDF, het openstaande bedrag, de rekening en de gestructureerde mededeling. Elke stap kan één keer per factuur.

In de kolom **Herinnering** staat de laatste stap, met de datum, het adres en de stand bij de ontvanger, bijvoorbeeld **Afgeleverd** of **Teruggekaatst**. De mail staat ook op de relatie, onder **Journaal**, tabblad **Mails**.

Antwoordt ADM One niet, dan is het niet zeker of de herinnering vertrok en blijft de knop staan. Open het venster later opnieuw: het noemt de vorige poging en stelt hetzelfde adres voor. Klik op **Verzenden**: Quaymark kijkt eerst bij ADM One na of de herinnering al vertrok. Is dat zo, dan bewaart het enkel de stap en krijgt de klant geen tweede mail. Kan ADM One dat niet zeggen, dan vertrekt er niets en probeert u het later opnieuw. Zegt het venster dat de herinnering al vertrok, dan bewaart **Verzenden** enkel de stap.

## Verwerkt

De afgepunte betalingen, met de klant, de munt, de opmerking en wie ze afpuntte. Een dubbelklik opent de factuur. Zijn er meer dan 200, dan toont de lijst de laatste 200 en zegt de titel dat. **Ongedaan maken** zet een verkeerde koppeling terug: de betaling telt niet meer mee en de verrichting komt terug onder Te verwerken. De betaling blijft bewaard, met wie ze ongedaan maakte.

Staat dezelfde betaling twee keer op een factuur? Zoek dan het factuurnummer onder **Verwerkt** en kies **Ongedaan maken** bij de betaling met de hand. Wat van de bank komt, laat u staan.

## Zie ook

- [Facturen](facturen.md)
- [Bureaugegevens](bureaugegevens.md)
- [Relaties](relaties.md)
