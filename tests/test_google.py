from dealflow.storage.sheets import get_sheet


def test_google_sheet_append():
    sheet = get_sheet()

    sheet.append_row([
        "Teste DealFlow",
        "100",
    ])