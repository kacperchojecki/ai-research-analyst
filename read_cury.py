import pandas as pd
xls = pd.ExcelFile("data/cury_2026Q3_spreadsheet.xlsx")
print(xls.sheet_names)
df = pd.read_excel(xls, sheet_name=xls.sheet_names[1], header=None)
print(df.shape)
print(df[1].head(40))