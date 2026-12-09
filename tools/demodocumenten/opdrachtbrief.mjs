// De VERZONNEN opdrachtbrief voor de rondleidingsfilm (09/12/2026): een on-hire conditiesurvey op de ZEEKLAVER, van Scheldester Chartering BV
// (relatie 8 en schip 8 in proefklant-vullen.py). Dient twee keer: als bijlage bij de portaalaanvraag (hoofdstuk 1) en als het document dat
// "Document lezen" laat lezen. Opgemaakt in HTML en als PDF geprint met de Chromium van Playwright (Quaymark draagt geen PDF-bibliotheek in Python).
//
//   node tools/demodocumenten/opdrachtbrief.mjs <uit.pdf> <datum van de survey, JJJJ-MM-DD>
//
// proefklant-vullen.py roept dit op bij elke run, met de dag van de survey: zo staat er nooit een verouderde datum in de brief.
// ⚠️ Alles verzonnen: Scheldester, Eva de Vries en de ZEEKLAVER bestaan niet; het IMO-nummer begint met een 1 (nooit aan een schip toegekend)
// en .example is geen domein. Niets van de oorspronkelijke klant (ADR-57, punt 10).
import { PAKKET } from '../app.mjs';

const [uit, dag] = process.argv.slice(2);
if (!uit || !/^\d{4}-\d{2}-\d{2}$/.test(dag ?? '')) {
  console.error('gebruik: node tools/demodocumenten/opdrachtbrief.mjs <uit.pdf> <JJJJ-MM-DD>');
  process.exit(2);
}
const survey = new Date(`${dag}T12:00:00Z`);
const brief = new Date(survey.getTime() - 2 * 86400000);   // de brief vertrekt twee dagen vóór de survey
const lang = d => d.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });

const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
  @page { size: A4; margin: 22mm 22mm 20mm; }
  body { font-family: Helvetica, Arial, sans-serif; font-size: 10.5pt; color: #1b1b1b; line-height: 1.45; }
  .kop { display: flex; justify-content: space-between; border-bottom: 2px solid #1f4e79; padding-bottom: 10px; margin-bottom: 26px; }
  .kop .naam { font-size: 16pt; font-weight: bold; color: #1f4e79; }
  .kop .adres { font-size: 9pt; color: #555; text-align: right; }
  .aan { margin-bottom: 22px; }
  .meta td { padding: 1px 14px 1px 0; }
  h1 { font-size: 13pt; margin: 22px 0 12px; }
  table.schip { border-collapse: collapse; margin: 8px 0 14px; }
  table.schip td { border: 1px solid #c8d0d8; padding: 4px 10px; }
  table.schip td:first-child { background: #f2f5f8; width: 150px; }
  ul { margin: 6px 0 12px; padding-left: 20px; }
  .groet { margin-top: 26px; }
  .voet { position: fixed; bottom: 0; font-size: 8pt; color: #888; }
</style></head><body>
<div class="kop">
  <div class="naam">Scheldester Chartering BV</div>
  <div class="adres">Wilhelminakade 50<br>3072 Rotterdam, The Netherlands<br>chartering@scheldester.example</div>
</div>
<div class="aan">Noordkaai Surveys<br>Noordkaai 12<br>2000 Antwerpen<br>Belgium</div>
<table class="meta">
  <tr><td>Date</td><td>${lang(brief)}</td></tr>
  <tr><td>Our reference</td><td>TC-207</td></tr>
</table>
<h1>Letter of instruction — on-hire condition survey, m.v. ZEEKLAVER</h1>
<p>Dear Sirs,</p>
<p>We hereby instruct you to carry out an on-hire condition survey on behalf of Scheldester Chartering BV, as time charterers, on delivery of the
vessel below into time charter.</p>
<table class="schip">
  <tr><td>Vessel</td><td>m.v. ZEEKLAVER</td></tr>
  <tr><td>IMO number</td><td>1090806</td></tr>
  <tr><td>Type</td><td>Bulk carrier, 58,200 dwt, built 2014</td></tr>
  <tr><td>Port</td><td>Antwerp, Kaai 1333</td></tr>
  <tr><td>Attendance</td><td>${lang(survey)}, from 08:00</td></tr>
</table>
<p>The survey should cover in particular:</p>
<ul>
  <li>the condition of the cargo holds, hatch covers and coamings;</li>
  <li>the condition of the main deck, cranes and accommodation;</li>
  <li>bunkers remaining on board at the time of delivery;</li>
  <li>photographs of any damage or deficiency found.</li>
</ul>
<p>Please send your report in English to the undersigned, with a copy of the master's acknowledgement. Your invoice may be addressed to
Scheldester Chartering BV, quoting our reference TC-207.</p>
<p class="groet">Kind regards,<br><br><strong>Eva de Vries</strong><br>Chartering manager<br>eva@scheldester.example</p>
<div class="voet">Demo document — invented for the Quaymark demo environment. Scheldester Chartering BV does not exist.</div>
</body></html>`;

const { chromium } = await import(PAKKET.playwright);
const b = await chromium.launch();
try {
  const p = await b.newPage();
  await p.setContent(html, { waitUntil: 'load' });
  await p.pdf({ path: uit, format: 'A4', printBackground: true });
} finally { await b.close(); }
console.log(`📄 opdrachtbrief ${uit} (survey ${dag})`);
