# Entscheidungen und Ideen zum Kandidatenportal

Kopien aus dem Claude-Projekt „Onboard Germany - Website & Content“, Stand 17.12.2026.
**Gültig ist immer die Fassung im Projekt.** Hier nicht bearbeiten, sondern bei Bedarf
neu kopieren.

Für Claude Code: Diese Dateien sind Hintergrund und noch **kein Auftrag zum Bauen**. Die
gesammelte Übergabe kommt später von Patrick. `docs/` und `CLAUDE.md` im Repository geben
den Stand vom Oktober 2026 wieder. Bei Widersprüchen Patrick fragen.

| Datei | Inhalt |
|---|---|
| `stand-2026-12-01.md` | Wichtigste Datei: Struktur und Entscheidungen, ergänzt bis 15.12.2026. Layout, Stufe 0, Job-Coaching, Library, Feedback, „Before you leave“, neue Guides, offene Frage Videos, vorgemerkte Ideen. Enthält die **Pflichtpunkte für den Bau** (Freischaltungen als Daten, feste IDs, Migrationen, Backups) |
| `ideen-feedback-2026-11-25.md` | Ideen aus Nutzer-Feedback und Zielbild, vorgemerkt, nicht freigegeben |
| `uebergabe-brutto-netto-rechner.md` | Bauplan für den Rechner „Salary and net pay“ |
| `uebergabe-kandidatenportal-2026-10-04.md` | Übergabe vom Oktober, in Teilen überholt (Anrechnung 29 €, siehe unten) |

## Pfade in diesen Dateien

Die Dateien nennen Pfade des Projekts. Es gilt:

| Steht dort | Liegt in |
|---|---|
| `portal/*.py` | `../prototyp/` |
| `entwurf-*.html` | `../entwuerfe/` |
| `visum/vc_check.py`, `chancenkarte/ck_check.py` (Regeln für Visum-Check und Punkterechner) | nur im Claude-Projekt, kommen mit der Übergabe |
| `leben/`, `claude/`, `b2b/` | nur im Claude-Projekt |

## Seither geändert

- 02.12.2026: Germany Immigration Call und Digital Guide sind eingestellt.
- Die Anrechnung von 29 € auf die Job Search Consultation ist ersetzt: Job Search
  Consultation enthält einen Plus-Pass für 1 Monat, Komplett-Begleitung einen für
  3 Monate, beides erst mit dem Portal.
- 07.12.2026: Erst geht die Website live, danach wird das Portal fertiggestellt.
- 17.12.2026: Zahlung (Stripe oder Paddle) und Kalender für die Beratungstermine werden
  zusammen mit dem Portal eingerichtet.
