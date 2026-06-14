import pandas as pd
from ticket_text_builder import build_ticket_text
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

EXCEL_FILE = BASE_DIR / "data" / "Ticket_Assignment_Hackathon_Dataset.xlsx"

print("Excel Path:", EXCEL_FILE)


def load_all_sheets():
    sheets = pd.read_excel(
        EXCEL_FILE,
        sheet_name=None
    )
    return sheets


if __name__ == "__main__":
    sheets = load_all_sheets()

    print("\nLoaded Sheets:\n")

    for name, df in sheets.items():
        print(f"{name}: {len(df)} rows")

historical = sheets["Historical_Tickets"]

sample = historical.iloc[0]

print("\nSample Ticket Text:\n")
print(build_ticket_text(sample))