# ScamWatch — FTC fraud awareness dashboard

## Run
`pip install streamlit pandas`
`streamlit run app.py`

## Data
`ftc_age_2024_transcribed.csv` is manually transcribed from FTC Consumer Sentinel Network Data Book 2024 page 13: https://www.ftc.gov/reports/consumer-sentinel-network-data-book-2024

Other tabs accept user-uploaded verified CSV files with documented column names. No fabricated trend or category data are included. For the assignment, download the official FTC ZIP, inspect it in the Colab notebook, transform relevant tables to the required columns, and document that processing.

## Caveats
Reports are not independently verified; underreporting and missing age information limit conclusions. Percentage of filers reporting loss is not a population fraud rate.

## AI disclosure (edit to match actual work)
AI assisted with initial dashboard code and notebook scaffolding; the team is responsible for verifying data, reviewing code, and interpreting findings.
