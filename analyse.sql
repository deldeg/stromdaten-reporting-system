-- Durchschnitt und Maximum
SELECT 
    AVG(Verbrauch_kWh) AS durchschnitt,
    MAX(Verbrauch_kWh) AS maximum
FROM stromdaten;

-- Status-Verteilung
SELECT 
    Status,
    COUNT(*) AS anzahl
FROM stromdaten
GROUP BY Status;

-- Kritische Tage
SELECT 
    Datum,
    Verbrauch_kWh,
    Auslastung_Prozent
FROM stromdaten
WHERE Auslastung_Prozent >= 90;