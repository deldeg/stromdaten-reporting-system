import pandas as pd

df = pd.read_csv("stromdaten.csv")

df["Datum"] = pd.to_datetime(df["Datum"], dayfirst=True)

durchschnitt_verbrauch = df["Verbrauch_kWh"].mean()
max_verbrauch = df["Verbrauch_kWh"].max()
durchschnitt_auslastung = df["Auslastung_Prozent"].mean()
warnungen = (df["Status"] == "WARNUNG").sum()

print("Analyse Stromdaten März 2026")
print("----------------------------")
print(f"Durchschnittlicher Verbrauch: {durchschnitt_verbrauch:.2f} kWh")
print(f"Maximaler Verbrauch: {max_verbrauch} kWh")
print(f"Durchschnittliche Auslastung: {durchschnitt_auslastung:.2f} %")
print(f"Anzahl Warnungen: {warnungen}")

df["Trend_3_Tage"] = df["Verbrauch_kWh"].rolling(window=3).mean()

df.to_csv("stromdaten_bereinigt.csv", index=False)

print("\nDatei gespeichert als: stromdaten_bereinigt.csv")