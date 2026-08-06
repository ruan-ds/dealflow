from dealflow.storage.sheets import get_sheet


sheet = get_sheet()

sheet.append_row([
    "Teste DealFlow",
    "100",
])