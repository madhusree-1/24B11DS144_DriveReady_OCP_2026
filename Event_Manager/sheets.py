
import gspread

gc = gspread.service_account(
    filename="credentials.json"
)

# Replace with your Google Sheet ID
sheet = gc.open_by_key("GOOGLE_SHEET_ID")

worksheet = sheet.sheet1

def save_event(event, guests, budget, date):
    worksheet.append_row([
        event,
        guests,
        budget,
        date,
        "Planned"
    ])

    print("Event saved successfully!")

save_event(
    "Birthday Party",
    20,
    10000,
    "2026-12-10"
)
