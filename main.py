import pandas as pd

def main():

    # Das ist der Trick: den Umlaut in HTML konvertieren.
    # Die Tabelle(n) läßt (lassen) si h ohne Probleme lesen.
    # Das ist im Grunde lächerlich...
    url = "https://de.wikipedia.org/wiki/Liste_der_P%C3%A4pste"

    tabellen = pd.read_html(url, storage_options={'User-Agent': 'Mozilla/5.0'})

    print(f"Anzahl der Tabellen: {len(tabellen)}")

    df = tabellen[0]
    print(f"{df.head(10)}")

    # df.to_csv("list_of_popes.csv")

if __name__ == "__main__":
    main()
