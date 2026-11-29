# CivicPulse

**An explainable review queue for SP4N-LAPOR! complaint officers.**
STACK 2026 (GDGoC ITB) · Case 2: Stronger Communities and Everyday Services · Team MINUS

CivicPulse is a planned decision-support web application. It will turn a complaint export (CSV or XLSX) into a ranked review queue, using five rule-based indicators, and explain why each complaint is ranked where it is. It complements, and does not replace, official complaint channels or agency decisions.

## Project status (semifinal, 30 November 2026)

| Item | Status |
|---|---|
| Problem and evidence analysis, including the East Java calculation | Done |
| Interface mock-ups (3 main screens) and system flow diagram | Done |
| Indicator definitions and scoring design | Done |
| Application code (upload, data quality check, indicators, queue, review log, export) | **Not started** |
| NYC 311 sample preparation and backtest | **Not started** |

All screens in `design/` are **mock-ups with illustrative data**. They are not produced by a working scoring engine.

## Repository contents

```
design/                  Interface mock-ups and system flow diagram
analysis/east-java/      East Java SP4N-LAPOR! follow-up analysis (proposal Section 2.3)
  hitung.py              Calculation script
  hasil_per_daerah.csv   Results per regency/city
README.md
```

Application code will be added in `app/` during the core build (target: 12 December 2026).

## Planned ranking logic

Each open complaint will be scored on five indicators:

1. **Request age**: days since the complaint was created
2. **Potential recurrence**: earlier complaints of the same type and area within 90 days
3. **Complaint volume**: complaints of the same type and area in the last 90 days
4. **Volume-per-closure ratio**: new complaints ÷ (closures + 1) for the same type and area
5. **Administrative closure rate**: share of an agency's closures that are procedural (e.g. duplicate, no violation found)

Each indicator will be converted to a percentile among open complaints, and the five percentiles will be averaged with equal weights. Each queue item will show the indicators that contributed most. The list of procedural outcomes will be published here before the backtest.

Planned stack: Python, Pandas, Streamlit, SQLite. No AI is used in the ranking.

## East Java analysis

Data: *Jumlah pengaduan berdasarkan tindaklanjut penyelesaian pada Kab/Kota melalui SP4N Lapor*, Dinas Kominfo Provinsi Jawa Timur, via [Satu Data Indonesia](https://data.go.id/dataset/dataset/jumlah-pengaduan-berdasarkan-tindaklanjut-penyelesaian-pada-kab-kota-melalui-sp4n-lapor1) (retrieved 28 November 2026).

Run:

```
pip install pandas
python analysis/east-java/hitung.py <downloaded_dataset.csv> hasil_per_daerah.csv
```

Method: monthly counts are summed per regency or city (January 2023 to June 2026). Four months are excluded: February 2024 and March 2026 duplicate the previous month, and February 2025 and September 2025 have shifted columns. The share of complaints "not yet followed up" or "in process" ranges from 3.0% (Probolinggo City) to 57.4% (Sampang Regency), median 26.6%.

## Data sources

| Data | Use | Terms |
|---|---|---|
| East Java SP4N-LAPOR! follow-up data | Problem evidence, status mapping | As stated on Satu Data Indonesia |
| NYC 311 Service Requests (NYC Open Data) | Planned development and backtest | NYC Open Data Terms of Use |

## AI assistance

| Tool | Role | Human review |
|---|---|---|
| Gemini | First drafts of proposal sections from our abstract | Alif Ramzy Pasha Firdaus |
| Claude | Reviewing the proposal against the handbook, checking citations, suggesting wording, proposing indicator formulas and scoring, writing and running the East Java analysis script | Muhammad Kholid Zulfikar |
| OpenCode with FigCraft MCP | Generating the interface mock-ups and system flow diagram from our specification | Zidan Rafidin Akhmad |

Any AI coding assistant used to build the application will be added to this table.

## Team

- Muhammad Kholid Zulfikar: Team Lead / Backend (Institut Teknologi Sepuluh Nopember)
- Alif Ramzy Pasha Firdaus: Product Manager / Document Controller (Institut Teknologi Sepuluh Nopember)
- Zidan Rafidin Akhmad: Frontend / UI/UX (Politeknik Elektronika Negeri Surabaya)
