import pandas as pd
from loader_utils import get_value, find_column
xls = pd.ExcelFile("data/mrv_2026Q3_spreadsheet.xlsx")
print(xls.sheet_names)
df = pd.read_excel(xls, sheet_name=xls.sheet_names[4], header=None)
pd.set_option("display.width", 200)
print(df.shape)
label_col = find_column(df, "Dados Operacionais")
col_3t26 = find_column(df, "3T26")
value=get_value(df,"Vendas Líquidas %MRV","Vendas Líquidas (em R$ milhões)",label_col,col_3t26,"MRV Incorporação")
print(value)