import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

EXCEL_FILE = (
    BASE_DIR /
    "data" /
    "Ticket_Assignment_Hackathon_Dataset.xlsx"
)

df = pd.read_excel(
    EXCEL_FILE,
    sheet_name="Team_Roster"
)

print(df.columns.tolist())
print(df.head())