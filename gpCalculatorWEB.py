# gpCalculator – aktueller Preis für Gold, Silber, Palladium & Kupfer in nicht nur fast allen Währungen weltweit, sondern auch aktuell 🌍
# —————————- Basisinfos/Kommentar:
# Name: gpCalculator, Beschreibung: A gram-to-price-calculator-commodities, Erstellt von: Johannes Zrenner, ExtraInfo: 999,9% feine Rohstoffe, Erstelldatum: 31.10.2025
# —————————- Helfer Importieren:
import requests
# —————————- def's:
def berechne_rohstoffpreis(Rohstoff_Ticker_Gewählt, Währung_Gewählt, Gramm_Anzahl):
    uz_USD_Preis = requests.get(f"https://api.gold-api.com/price/{Rohstoff_Ticker_Gewählt}").json()["price"]
    if Währung_Gewählt.upper() == "USD":
        uz_Preis = uz_USD_Preis
    else:
        kurs = requests.get(f"https://api.frankfurter.app/latest?from=USD&to={Währung_Gewählt.upper()}").json()["rates"][Währung_Gewählt.upper()]
        uz_Preis = uz_USD_Preis * kurs
    Wert_In_Währung = round((uz_Preis / 31.1035) * Gramm_Anzahl, 2)
    print(f"Preis: {Wert_In_Währung} {Währung_Gewählt}")
# —————————- Die Schleife:
Wiederholen = 1
while Wiederholen == 1:
    try:
        print("Rohstoffe: 1=Gold 2=Silber 3=Palladium 4=Kupfer")
        Gewählt = int(input("Nummer: "))
        Währung_Gewählt = str(input("Währung z.B. EUR: ")).upper()
        Gramm_Anzahl = float(input("Gewicht in g (999,9%): "))
        Rohstoff_Ticker_Gewählt = ["XAU", "XAG", "XPD", "HG"][Gewählt-1]
        berechne_rohstoffpreis(Rohstoff_Ticker_Gewählt, Währung_Gewählt, Gramm_Anzahl)
        Wiederholen = int(input("Nochmal? 1=Ja 2=Nein: "))
    except Exception as e:
        print(f"Fehler: {e}\nScript neu gestartet!")
        Wiederholen = 1
# —————————- Schleife Beendet: