# Kandidatenportal: Ideen aus Nutzer-Feedback und Zielbild

Stand: 25. November 2026. Vorgemerkt für später, nicht freigegeben. Ergänzt `uebergabe-kandidatenportal.md` und das Claude Doc „Kandidatenportal: Umfang Phase 1“.

## Zielbild (Patrick, 25.11.2026)

Das Portal soll später Anlaufstelle und Informationsquelle für Fachkräfte in jedem Status sein, nicht nur für die Jobsuche:

1. **Jobsuchende:** Listen, Vorlagen, Guides (Phase 1, siehe unten)
2. **Umziehende:** Hilfestellung bei Visum und z. B. Wohnungssuche
3. **Kandidaten mit Unternehmens-Support:** Fachkräfte, für die ein Unternehmen den 6-monatigen Support bucht. Für sie u. a. Videos zu allen Alltagsthemen, die auch Deutsche erledigen müssen, z. B.:
   - Unterschied private und gesetzliche Krankenversicherung
   - Rundfunkbeitrag
   - Strom anmelden
   - weitere Themen des täglichen Lebens

### Hinweise für die spätere Ausarbeitung

- Die B2B-Seiten führen die „Betreuung nach der Ankunft“ für 6 oder 12 Monate (`b2b/build_un_betreuung.py`). Beim Zugang für Gruppe 3 klären, ob beide Laufzeiten gemeint sind und wie der Zugang vergeben wird (z. B. Freischaltung durch den Admin für die Dauer der Betreuung, ohne Pass).
- Gruppe 2 und 3 knüpfen an die bereits vorgemerkte Spiegelung von Website-Inhalten an (Familiennachzug, Hub Leben in Deutschland, Städteguide, Guide für die Zeit nach dem Jobfund). Inhalte nur einmal pflegen und im Portal verweisen oder spiegeln, nicht doppelt schreiben.
- Die Videos könnten aus der YouTube-Produktion kommen (KI-Avatar, englisch). Im Portal eingebettet, nach Lebensphase sortiert.
- Folge für das Stufenmodell: Free, Starter und Plus sind heute auf die Jobsuche zugeschnitten. Für Umziehende und für betreute Kandidaten ist vermutlich eine eigene Zugangsart nötig. Annahme, beim Gesamtblick auf Preise und Pakete entscheiden.
- Bei den Themen gelten die Regeln der Website: Krankenversicherung ohne Versichererempfehlung, Steuern nur als allgemeine Information.

## Feedback (Kandidat, sinngemäß)

1. Kuratierte Liste von Firmen, die tatsächlich englischsprachige Fachkräfte einstellen
2. Branchenbezogene Hinweise zu Fachkräftemangel und Chancen nach Region
3. Zugang zu Recruitern und Hiring Managern, die mit Internationalen arbeiten
4. Deutscher Lebenslauf, Gehaltserwartungen, übliche Abläufe im Recruiting

Kernaussage: Lücke zwischen „Qualifikation und Arbeitserlaubnis vorhanden“ und „passende Stelle gefunden“.

## Abgleich mit dem Planungsstand

| Punkt | Bereits geplant | Ergänzung |
|---|---|---|
| 1 Firmenliste | ~1.000 Unternehmen in Plus, Signale: englische Anzeigen, Relocation, keine Deutschkenntnisse; Jobs for internationals mit Melde-Button | Merkmal „Englisch als Arbeitssprache“ getrennt von „englische Anzeigen“; Feld „zuletzt geprüft“; Beleglink je Merkmal; Bundesland/Stadt als Filter |
| 2 Branche und Region | Branchenfilter, Pflege-Spezialisierung, Website-Seiten Engpassberufe und Mangelberufe | Branchenseiten im Portal (IT, Pflege, Ingenieurwesen, Handwerk): Bedarf nach Region, Anerkennung, übliches Deutschniveau, Fach-Jobbörsen, Link auf gefilterte Firmenliste. Annahme: BA-Engpassanalyse gibt es nach Bundesländern, prüfen |
| 3 Recruiter | ~500 Personaldienstleister, filterbar, mit Guide; später Talentpool und Stellenanzeigen von Unternehmen nach rechtlicher Klärung | Merkmal „vermittelt nachweislich internationale Kandidaten“; Format „Ask a Recruiter“ (Live-Session oder Interview, reine Information), ggf. über LinkedIn-Gruppe/WhatsApp-Kanal |
| 4 Bewerbung | CV-/Anschreiben-Vorlagen, LinkedIn/XING, Bewerbungstipps, Interview-Videos, Mustermails, Vertragsklauseln, Deutsch für den Job, Tracker; später KI-CV-Check und Interviewtraining | Neu: Gehalts-Guide (Jahresbrutto angeben, Brutto/Netto als allgemeine Information, Region, Tarifverträge, Entgeltatlas der BA, Blue-Card-Schwellen als Orientierung). Neu: Guide zum Ablauf in Deutschland (Dauer bis Zusage, ATS, Probezeit, Kündigungsfrist, Arbeitszeugnis, Nachfassen) |

## Rechtlicher Rahmen (aus `claude/fahrplan-livegang.md`)

- Listen, Vorlagen, Tipps sind keine Arbeitsvermittlung. Weitergabe von Profilen an Arbeitgeber fällt unter § 296 SGB III (nur Erfolgshonorar, höchstens 2.000 €, kein Vorschuss). Pflege aus Staaten der Anlage zur BeschV: Vermittlung nur durch die BA (§ 38 BeschV). Gesetzestexte liegen nicht im Projekt.
- Zusätzlich für die anwaltliche Durchsicht: Trennung zwischen Portalnutzern und Unternehmen, für die Onboard Germany Rollen gegen Retainer besetzt.
- Formulierung bis dahin: Wir nennen Unternehmen, die Bewerbung schicken Kandidaten selbst.

## Vorgeschlagene Reihenfolge

- **Phase 1, ohne neue Technik:** Gehalts-Guide, Ablauf-Guide, neue Felder in der Firmenliste und im CSV-Import (vor der Recherche der 1.000 Einträge), Merkmal in der Recruiter-Liste
- **Phase 2:** Branchenseiten mit regionaler Sicht, verknüpft mit /engpassberufe/; „Ask a Recruiter“
- **Später:** Bereiche für Umziehende und für betreute Kandidaten (Zielbild oben), Alltagsvideos
- **Nach rechtlicher Klärung:** Talentpool, Stellenanzeigen von Unternehmen

## Sonstiges

Der Satz zur Lücke eignet sich als Aufhänger für die Erklärseite „Kandidatenportal“. Als Zitat mit Namen nur mit Zustimmung (Styleguide, og-zitat).
