# Übergabe Brutto-Netto-Rechner (Kandidatenportal)

Stand: 1.12.2026. Für den Start eines neuen Chats, in dem der Rechner gebaut wird.
Ergänzt `portal/stand-2026-12-01.md` (Gesamtstand Portal).

## Ziel und Einordnung

- Brutto-Netto-Schätzer (Stufe A) für das Kandidatenportal my.onboard-germany.de.
- Nur im Portal, nicht auf der Website (Suchbegriff stark besetzt).
- Seite „Salary and net pay“ in der Rubrik Job search, verknüpft mit dem geplanten Gehalts-Guide.
- Portal und Rechner nur auf **Englisch**.
- Prototyp: `entwurf-f-portal-stufe0-coaching.html` (Ansicht netpay). Er rechnet vereinfacht mit
  Werten 2025 als Platzhalter und enthält noch Steuerklasse V und „Children yes/no“. Beides wird
  im Bau nach den Entscheidungen unten ersetzt.

## Entscheidungen Patrick (1.12.2026)

| Punkt | Entscheidung |
|---|---|
| Kinder | **Genaue Anzahl** abfragen (nicht ja/nein). Wirkt auf den Pflegebeitrag (Zuschlag Kinderlose, Abschläge ab dem zweiten Kind) und ggf. auf Solidaritätszuschlag und Kirchensteuer über Kinderfreibeträge (im PAP prüfen). |
| Kirchensteuer | **Bundesland aufnehmen** (8 % Bayern und Baden-Württemberg, sonst 9 %). Weil viele Kandidaten ihr Bundesland noch nicht kennen, gibt es zusätzlich eine Option „Not sure yet“. |
| Zusatzbeitrag Krankenkasse | **Durchschnittlicher Zusatzbeitrag**, kein eigenes Eingabefeld. |
| Steuerklassen | **I, III, IV**. Steuerklasse V entfällt. |
| Sprache | **Nur Englisch**. |
| Krankenversicherung | Gesetzlich versichert (keine private Krankenversicherung in Stufe A). |

**Entschieden (Claude):** Bei „Not sure yet“ rechnet der Rechner mit 9 %, weil das für 14 der
16 Bundesländer gilt. Unter dem Ergebnis steht, dass in Bayern und Baden-Württemberg 8 % gelten.

**Folgefrage für den Bau:** Das Bundesland wird nur gebraucht, wenn Kirchensteuer „Yes“ ist.
Vorschlag: Feld erst nach „Church tax: Yes“ einblenden.

## Eingaben und Ausgabe

- Eingaben: Gross salary per year (EUR), Tax class (I, III, IV), Number of children, Church tax (No/Yes),
  Federal state (nur bei Church tax Yes, mit „Not sure yet“).
- Ausgabe: Net per month, Net per year, Aufschlüsselung Lohnsteuer, Solidaritätszuschlag,
  Kirchensteuer, Krankenversicherung, Pflegeversicherung, Rentenversicherung,
  Arbeitslosenversicherung, je Jahr und Monat.

## Benötigte Daten und Dokumente

Von Patrick hochzuladen (aus der Arbeitsumgebung lassen sich keine Dateien von Behördenseiten laden):

1. **Programmablaufplan Lohnsteuer 2027, Anlage 1, endgültige Fassung, als XML und PDF** (BMF).
   Bisher liegt nur der Entwurf vor. Bau erst mit der endgültigen Fassung.
2. **Allgemeine Prüftabelle zum PAP 2027** (BMF), als Testfälle.

Von Claude nachzulesen und mit Quelle festzuhalten:

3. Beitragsbemessungsgrenzen 2027 (Sozialversicherungs-Rechengrößenverordnung 2027).
4. Beitragssätze 2027 und durchschnittlicher Zusatzbeitrag der Krankenversicherung (Bekanntmachung BMG).
5. Pflegeversicherung 2027: Beitragssatz, Zuschlag für Kinderlose, Abschläge ab dem zweiten Kind,
   Altersgrenze der berücksichtigten Kinder.
6. Kirchensteuersätze je Bundesland.

Zur Qualitätssicherung:

7. Externe Prüfschnittstelle des BMF-Lohn- und Einkommensteuerrechners (nur zum Testen,
   nicht für den Betrieb).
8. Optional: zwei oder drei anonymisierte Gehaltsabrechnungen 2027 zum Abgleich.

## Umsetzung

- Rechenlogik aus dem PAP-XML (Lohnsteuer, Solidaritätszuschlag, Bemessungsgrundlage Kirchensteuer).
- Alle Jahreswerte in einem gemeinsamen Modul mit Quellenangabe je Wert, Aktualisierung zum 1.1.
- Tests: Prüftabelle, BMF-Schnittstelle, Grenzfälle an Tarifzonen und Beitragsbemessungsgrenzen,
  Kinderzahlen 0, 1, 2, 5, Bundesländer mit 8 % und 9 %.
- Ablage im Portal-Repository (Claude Code), später gesammelte Übergabe.

## Texte und Durchsicht

- Ergebnis als Schätzung und allgemeine Information kennzeichnen, keine Steuerberatung.
- Keine Empfehlung zur Steuerklassenwahl.
- Hinweis, dass die Abrechnung abweichen kann (Zusatzbeitrag der eigenen Kasse, Freibeträge).
- Durchsicht der Texte durch Patricks Steuerberaterin vor dem Livegang.

## Aufwand (Annahme)

Bau etwa 1 bis 2 Tage samt Tests, Pflege etwa ein halber Tag pro Jahr.
