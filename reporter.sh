#!/bin/bash
#!/bin/bash

# Exportera miljövariabler
export GOOGLE_APPLICATION_CREDENTIALS="<path-to-folder>/service_account.json"

# Aktivera Python virtual environment
source <path-to-folder>/speedtest/bin/activate

# Kör Python-skriptet och logga output
python <path-to-folder>/visualize_data.py >> <path-to-folder>/cron_log.txt 2>&1
python <path-to-folder>/analyze_trends.py >> <path-to-folder>/cron_log.txt 2>&1
python <path-to-folder>/google_drive.py >> <path-to-folder>/cron_log.txt 2>&1
