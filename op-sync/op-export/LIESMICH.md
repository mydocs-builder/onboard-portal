# op-export: Ablage Kandidatenportal außerhalb des Projektwissens

Stand 15.12.2026. Gegenstück zu `og-export` der Website (siehe Projektdokument
`claude/ablage-ausserhalb.md`). Das Projektwissen ist voll; was dort keinen Platz hat,
liegt hier. Entscheidungen bleiben im Projekt (`portal/stand-2026-12-01.md`).

## prototyp\
Erzeugt den aktuellen Prototyp Entwurf F.
- `bauen_f.py`: Hauptskript, baut `entwurf-f-portal-stufe0-coaching.html` aus
  `entwurf-e-cockpit-fahrplan.html` (liegt in `entwuerfe\`).
- Bausteine: `library_views.py`, `feedback_teil.py`, `departure_teil.py`
  (Checkliste Before you leave, 15.12.2026, nur hier, nicht im Projekt).
- Netto-Rechner: `netpay.css`, `netpay.js`, `netpay_view.txt`, `patch_netpay.py`.
- Auslandsvertretungen: `auslandsvertretungen_parsen.py`, `missions_view.txt`.
- `oktober\`: Konverter `bauen.py` und Quelle `Main.dc.html` des Oktober-Prototyps.

Achtung: `bauen_f.py` nutzt feste Pfade der Claude-Sitzung (`/home/claude/build/...`).
In einer neuen Sitzung: `prototyp\` nach `/home/claude/build/f/`, `entwuerfe\` nach
`/home/claude/build/`, `daten\*` nach `/home/claude/build/f/` holen, dann
`python3 bauen_f.py`.

## daten\
- `auslandsvertretungen_roh.txt` (Rohliste von Patrick), `auslandsvertretungen.json`
  (Ergebnis des Parsers).

## entwuerfe\
Alle Layout-Entwürfe A bis F als HTML und der Oktober-Prototyp
(`kandidatenportal-prototyp.html`). Aktuell: Entwurf F.

## Regel
Neue Portal-Bausteine und Prototyp-Stände kommen hierher. Ins Projekt nur noch
Entscheidungen und Übergaben (kleine .md), solange Platz ist.

## entscheidungen\
Kopien der Entscheidungen und Ideen aus dem Claude-Projekt (seit 17.12.2026), Einstieg über
`entscheidungen\LIESMICH.md`. Gültig bleibt die Fassung im Projekt.
