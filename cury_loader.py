import pandas as    pd
xls = pd.ExcelFile("data/cury_2026Q3_spreadsheet.xlsx")
df = pd.read_excel(xls, sheet_name=xls.sheet_names[1], header=None)

def get_value(df, section, label, col):
    section_row = None
    for row in range(df.shape[0]):
        if str(df.iloc[row, 1]).strip() == section:
            section_row = row
            break
    if section_row is None:
        raise ValueError(f"Section {section} not found")
    for row in range(section_row + 1, df.shape[0]):
        if str(df.iloc[row, 1]).strip() == label:
            return df.iloc[row, col]
    raise ValueError(f"{label} not found under {section}")
print(get_value(df, "VENDAS E DISTRATOS", "VGV (em R$ mil)", 52))