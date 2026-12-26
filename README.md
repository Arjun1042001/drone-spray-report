# Drone Spraying Report Tool

A Python tool that turns daily spraying work records into a clean business report: total jobs, acres sprayed, chemical used, total work value, cost per acre, and summaries by crop, by spraying method and by chemical. It also creates an Excel report and a chart.

Built from real agricultural drone spraying field work experience (drone spraying service records: farmer, village, crop, chemical, acres, cost).

## Result (sample records, 16 jobs)

| Item | Value |
|---|---|
| Total spraying jobs | 16 |
| Total acres sprayed | 68.0 |
| Total chemical used | 22.4 litres |
| Total work value | $732 |
| Cost per acre | $10.76 |

Drone was the most used method, and Cotton + Paddy were the top crops by acres.

## Files
- `spraying_records.csv` - sample spraying work records (16 jobs)
- `spray_report.py` - the report tool (pandas)
- `spraying_report.xlsx` - generated Excel report (Summary, By Crop, By Method, By Chemical, All Records)
- `chart_acres_by_crop.png` - generated chart of acres sprayed by crop

## How to run
```bash
pip install pandas openpyxl matplotlib
python3 spray_report.py
```

## Interview line
"I built a Python report tool for drone spraying work. It reads the daily job records and gives total acres, chemical use and cost per acre, with an Excel report - the same records a spraying service needs for billing and planning."
