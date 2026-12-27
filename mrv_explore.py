import pandas as pd

from cury_loader import find_column
xls = pd.ExcelFile("data/mrv_2026Q3_spreadsheet.xlsx")
print(xls.sheet_names)
df = pd.read_excel(xls, sheet_name=xls.sheet_names[4], header=None)
pd.set_option("display.width", 200)
print(df.shape)
label_col = find_column(df, "Dados Operacionais")
print(df[[0, label_col]].head(60).to_string())