# Speedtest Reporter

Ett enkelt Python-projekt för att mäta internetprestanda, spara resultat i en CSV-fil, skapa grafer och ladda upp data till Google Drive.

## Vad projektet gör

- Kör hastighetstest med `speedtest-cli` och loggar resultat i `speed_log.csv`
- Skapar visualiseringar av ping, nedladdning och uppladdning i `graf.png`
- Analyserar trender över tid i `trend.png`
- Kan ladda upp datafiler till en Google Drive-mapp med service account

## Filstruktur

- `perform_speedtest.py` - mäter hastighet och loggar till `speed_log.csv`
- `visualize_data.py` - skapar graf över historisk hastighetsdata
- `analyze_trends.py` - analyserar trender per timme och veckodag
- `google_drive.py` - laddar upp/uppdaterar filer på Google Drive
- `reporter.sh` - exempel på körskript för att aktivera miljö och köra skripten i följd
- `speed_log.csv` - sparade testresultat
- `graf.png` - graf över hastighet över tid
- `trend.png` - trender per timme/veckodag
- `errors.txt` - loggar fel vid körning

## Förutsättningar

- Python 3
- `speedtest-cli`
- `pandas`
- `matplotlib`
- `google-api-python-client`
- `google-auth`
- `google-auth-httplib2`

## Installation

1. Skapa och aktivera en virtuell miljö:

```bash
python3 -m venv speedtest
source speedtest/bin/activate
```

2. Installera beroenden:

```bash
pip install speedtest-cli pandas matplotlib google-api-python-client google-auth google-auth-httplib2
```

3. Lägg till din Google service account-fil i projektmappen som `service_account.json`.

4. Uppdatera `google_drive.py`, `visualize_data.py`, `analyze_trends.py`, `perform_speedtest.py` och `reporter.sh` så att `<path-to-folder>` pekar på projektets sökväg om du inte kör från projektroten.

5. Sätt miljövariabeln innan du kör `reporter.sh`:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/sökväg/till/service_account.json"
```

## Användning

Kör hastighetstest och logga data:

```bash
python perform_speedtest.py
```

Skapa grafer:

```bash
python visualize_data.py
```

Analysera trender:

```bash
python analyze_trends.py
```

Ladda upp filer till Google Drive:

```bash
python google_drive.py
```

## Grafer

### Hastighet över tid (graf.png)

![Hastighet över tid](graf.png)

### Trender per timme och veckodag (trend.png)

![Trender](trend.png)

## Cron / schemaläggning

`reporter.sh` visar ett exempel på hur du kan köra skripten sekventiellt och logga utdata till `cron_log.txt`.

## Tips

- Använd en separat Google Drive-mapp och ange dess folder-ID i `google_drive.py`
- Kontrollera att `service_account.json` har rätt åtkomst till Drive
- Kör `perform_speedtest.py` i bakgrunden eller som cron-jobb för kontinuerlig loggning
