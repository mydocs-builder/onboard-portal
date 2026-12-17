# -*- coding: utf-8 -*-
"""Liest die Liste der deutschen Auslandsvertretungen ein und erzeugt JSON fuer das Portal.

Eingabe (Textdatei, wie von Patrick geliefert):
    Laendername (deutsch)
    [Deutsche Botschaft Stadt](https://...)
    [Deutsches Generalkonsulat Stadt](https://...)
    Naechster Laendername
    ...

Ausgabe: Liste von Laendern mit englischem und deutschem Namen und den Vertretungen
(Art, Stadt DE/EN, Link). Sortiert nach englischem Laendernamen, weil das Portal
englisch ist. Gesucht wird spaeter in beiden Sprachen.

Was nicht zugeordnet werden kann (Laender- oder Stadtname ohne englische Entsprechung,
unbekannte Art der Vertretung, verdaechtige Links), wird als Hinweis ausgegeben und
bleibt mit dem deutschen Namen in der Liste.

Aufruf: python3 auslandsvertretungen_parsen.py roh.txt ausgabe.json
"""
import json, re, sys, unicodedata

# Laendernamen DE -> EN (erweiterbar)
LAND = {
    "Afghanistan": "Afghanistan", "Ägypten": "Egypt", "Albanien": "Albania", "Algerien": "Algeria",
    "Andorra": "Andorra", "Angola": "Angola", "Argentinien": "Argentina", "Armenien": "Armenia",
    "Aserbaidschan": "Azerbaijan", "Äthiopien": "Ethiopia", "Australien": "Australia",
    "Bahrain": "Bahrain", "Bangladesch": "Bangladesh", "Belarus": "Belarus", "Belgien": "Belgium",
    "Benin": "Benin", "Bolivien": "Bolivia", "Bosnien und Herzegowina": "Bosnia and Herzegovina",
    "Botsuana": "Botswana", "Brasilien": "Brazil", "Brunei Darussalam": "Brunei Darussalam",
    "Bulgarien": "Bulgaria", "Burkina Faso": "Burkina Faso", "Burundi": "Burundi",
    "Chile": "Chile", "China": "China", "Costa Rica": "Costa Rica", "Côte d'Ivoire": "Côte d'Ivoire",
    "Dänemark": "Denmark", "Dominikanische Republik": "Dominican Republic", "Dschibuti": "Djibouti",
    "Ecuador": "Ecuador", "El Salvador": "El Salvador", "Eritrea": "Eritrea", "Estland": "Estonia",
    "Fidschi": "Fiji", "Finnland": "Finland", "Frankreich": "France", "Gabun": "Gabon",
    "Georgien": "Georgia", "Ghana": "Ghana", "Griechenland": "Greece", "Guatemala": "Guatemala",
    "Guinea": "Guinea", "Haiti": "Haiti", "Honduras": "Honduras", "Indien": "India",
    "Indonesien": "Indonesia", "Irak": "Iraq", "Iran": "Iran", "Irland": "Ireland", "Island": "Iceland",
    "Israel": "Israel", "Italien": "Italy", "Jamaika": "Jamaica", "Japan": "Japan", "Jemen": "Yemen",
    "Jordanien": "Jordan", "Kambodscha": "Cambodia", "Kamerun": "Cameroon", "Kanada": "Canada",
    "Kasachstan": "Kazakhstan", "Katar": "Qatar", "Kenia": "Kenya", "Kirgisistan": "Kyrgyzstan",
    "Kolumbien": "Colombia", "Kongo": "Congo", "Demokratische Republik Kongo": "Democratic Republic of the Congo",
    "Kosovo": "Kosovo", "Kroatien": "Croatia", "Kuba": "Cuba", "Kuwait": "Kuwait", "Laos": "Laos",
    "Lettland": "Latvia", "Libanon": "Lebanon", "Libyen": "Libya", "Litauen": "Lithuania",
    "Luxemburg": "Luxembourg", "Madagaskar": "Madagascar", "Malawi": "Malawi", "Malaysia": "Malaysia",
    "Mali": "Mali", "Malta": "Malta", "Marokko": "Morocco", "Mauretanien": "Mauritania",
    "Mexiko": "Mexico", "Moldau": "Moldova", "Republik Moldau": "Moldova", "Monaco": "Monaco",
    "Mongolei": "Mongolia", "Montenegro": "Montenegro", "Mosambik": "Mozambique", "Myanmar": "Myanmar",
    "Namibia": "Namibia", "Nepal": "Nepal", "Neuseeland": "New Zealand", "Nicaragua": "Nicaragua",
    "Niederlande": "Netherlands", "Niger": "Niger", "Nigeria": "Nigeria", "Nordmazedonien": "North Macedonia",
    "Norwegen": "Norway", "Oman": "Oman", "Österreich": "Austria", "Pakistan": "Pakistan",
    "Palästinensische Gebiete": "Palestinian Territories", "Panama": "Panama",
    "Papua-Neuguinea": "Papua New Guinea", "Paraguay": "Paraguay", "Peru": "Peru",
    "Philippinen": "Philippines", "Polen": "Poland", "Portugal": "Portugal", "Ruanda": "Rwanda",
    "Rumänien": "Romania", "Russland": "Russia", "Russische Föderation": "Russia", "Sambia": "Zambia",
    "Saudi-Arabien": "Saudi Arabia", "Schweden": "Sweden", "Schweiz": "Switzerland", "Senegal": "Senegal",
    "Serbien": "Serbia", "Sierra Leone": "Sierra Leone", "Simbabwe": "Zimbabwe", "Singapur": "Singapore",
    "Slowakei": "Slovakia", "Slowenien": "Slovenia", "Somalia": "Somalia", "Spanien": "Spain",
    "Sri Lanka": "Sri Lanka", "Südafrika": "South Africa", "Sudan": "Sudan", "Südsudan": "South Sudan",
    "Syrien": "Syria", "Tadschikistan": "Tajikistan", "Taiwan": "Taiwan", "Tansania": "Tanzania",
    "Thailand": "Thailand", "Togo": "Togo", "Trinidad und Tobago": "Trinidad and Tobago",
    "Tschad": "Chad", "Tschechien": "Czechia", "Tunesien": "Tunisia", "Türkei": "Türkiye",
    "Turkmenistan": "Turkmenistan", "Uganda": "Uganda", "Ukraine": "Ukraine", "Ungarn": "Hungary",
    "Uruguay": "Uruguay", "Usbekistan": "Uzbekistan", "Vatikanstadt": "Holy See", "Heiliger Stuhl": "Holy See",
    "Venezuela": "Venezuela", "Vereinigte Arabische Emirate": "United Arab Emirates",
    "Vereinigte Staaten": "United States", "Vereinigte Staaten von Amerika": "United States",
    "Vereinigtes Königreich": "United Kingdom", "Vietnam": "Vietnam", "Zypern": "Cyprus",
    "Korea": "South Korea", "Republik Korea": "South Korea", "Demokratische Volksrepublik Korea": "North Korea",
}

# Staedte mit eigenem deutschen Namen DE -> EN (alle anderen bleiben gleich)
STADT = {
    "Kairo": "Cairo", "Algier": "Algiers", "Eriwan": "Yerevan", "Addis Abeba": "Addis Ababa",
    "Brüssel": "Brussels", "Sarajewo": "Sarajevo", "Sao Paulo": "São Paulo", "Brasilia": "Brasília",
    "Moskau": "Moscow", "Peking": "Beijing", "Neu-Delhi": "New Delhi", "Kiew": "Kyiv",
    "Warschau": "Warsaw", "Rom": "Rome", "Mailand": "Milan", "Neapel": "Naples", "Lissabon": "Lisbon",
    "Kopenhagen": "Copenhagen", "Prag": "Prague", "Belgrad": "Belgrade", "Bukarest": "Bucharest",
    "Athen": "Athens", "Den Haag": "The Hague", "Wien": "Vienna", "Genf": "Geneva", "Zürich": "Zurich",
    "Teheran": "Tehran", "Taschkent": "Tashkent", "Duschanbe": "Dushanbe", "Aschgabat": "Ashgabat",
    "Tiflis": "Tbilisi", "Damaskus": "Damascus", "Riad": "Riyadh", "Dschidda": "Jeddah",
    "Maskat": "Muscat", "Sanaa": "Sana'a", "Mexiko-Stadt": "Mexico City", "Washington": "Washington, D.C.",
    "Jerusalem": "Jerusalem", "Ramallah": "Ramallah", "Islamabad": "Islamabad", "Daressalam": "Dar es Salaam",
    "Kapstadt": "Cape Town", "Hanoi": "Hanoi", "Ho-Chi-Minh-Stadt": "Ho Chi Minh City",
    "Schanghai": "Shanghai", "Kanton": "Guangzhou", "Chengdu": "Chengdu", "Shenyang": "Shenyang",
    "Kalkutta": "Kolkata", "Bombay": "Mumbai", "Mumbai": "Mumbai", "Chennai": "Chennai",
    "Bangalore": "Bengaluru", "Bengaluru": "Bengaluru", "Sankt Petersburg": "Saint Petersburg",
    "Jekaterinburg": "Yekaterinburg", "Nowosibirsk": "Novosibirsk", "Kaliningrad": "Kaliningrad",
    "Manila": "Manila", "Rabat": "Rabat", "Tunis": "Tunis", "Tripolis": "Tripoli", "Khartum": "Khartoum",
}

ART = {
    "Deutsche Botschaft": "German Embassy",
    "Deutsches Generalkonsulat": "German Consulate General",
    "Deutsches Konsulat": "German Consulate",
    "Deutsche Vertretung": "German Representation",
    "Deutsches Vertretungsbüro": "German Representative Office",
    "Ständige Vertretung": "Permanent Representation",
}

LINK = re.compile(r"^\[(.+?)\]\((https?://[^)\s]+)\)\s*$")


def schluessel(t):
    """Sortierschluessel ohne Akzente, damit Ä und É richtig einsortiert werden."""
    return unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()


def lesen(text):
    laender, aktuell, hinweise = [], None, []
    for nr, zeile in enumerate(text.splitlines(), 1):
        z = zeile.strip()
        if not z:
            continue
        m = LINK.match(z)
        if not m:
            aktuell = {"de": z, "en": LAND.get(z), "missions": []}
            if not aktuell["en"]:
                hinweise.append(f"Zeile {nr}: Land ohne englischen Namen: {z}")
                aktuell["en"] = z
            laender.append(aktuell)
            continue
        if aktuell is None:
            hinweise.append(f"Zeile {nr}: Link ohne Land davor: {z}")
            continue
        name, url = m.group(1).strip(), m.group(2)
        art_de = next((a for a in sorted(ART, key=len, reverse=True) if name.startswith(a)), None)
        if art_de:
            stadt_de = name[len(art_de):].strip()
            art_en = ART[art_de]
        else:
            hinweise.append(f"Zeile {nr}: unbekannte Art der Vertretung: {name}")
            stadt_de, art_de, art_en = name, "", "German Mission"
        stadt_en = STADT.get(stadt_de, stadt_de)
        if not re.search(r"\.diplo\.de(/|$)", url):
            hinweise.append(f"Zeile {nr}: Link nicht auf diplo.de: {url}")
        if re.search(r"-[a-z]{3,5}$", url) and not re.search(r"/[a-z]{2}-de$", url):
            # Endet auf einem abgeschnittenen Wort, z. B. .../generalkonsulat-sydn
            if url.rstrip("/").split("/")[-1].count("-") and len(url.rstrip("/").split("/")[-1].split("-")[-1]) <= 4:
                hinweise.append(f"Zeile {nr}: Link wirkt abgeschnitten, bitte prüfen: {url}")
        aktuell["missions"].append({"type": art_en, "type_de": art_de, "city": stadt_en,
                                    "city_de": stadt_de, "url": url})
    for l in laender:
        if not l["missions"]:
            hinweise.append(f"Land ohne Vertretung in der Liste: {l['de']}")
        l["missions"].sort(key=lambda m: (m["type"] != "German Embassy", schluessel(m["city"])))
    laender.sort(key=lambda l: schluessel(l["en"]))
    return laender, hinweise


if __name__ == "__main__":
    roh = open(sys.argv[1], encoding="utf-8").read()
    daten, hinweise = lesen(roh)
    json.dump(daten, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(daten)} Länder, {sum(len(l['missions']) for l in daten)} Vertretungen")
    for h in hinweise:
        print("HINWEIS:", h)
