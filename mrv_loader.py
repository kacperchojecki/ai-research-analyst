import pandas as pd
from loader_utils import get_value, find_column
xls = pd.ExcelFile("data/mrv_2026Q3_spreadsheet.xlsx")
print(xls.sheet_names)
df = pd.read_excel(xls, sheet_name=xls.sheet_names[4], header=None)

kpis = [
    {"kpi_id": "launches_vgv", "section": "Lançamentos %MRV", "label": "VGV Lançamentos (em R$ milhões)", "factor": 1, "subsection":"MRV Incorporação"},
    {"kpi_id": "gross_sales_vgv", "section": "Vendas Brutas %MRV", "label": "Vendas Brutas (em R$ milhões)", "factor": 1, "subsection":"MRV Incorporação"},
    {"kpi_id": "cancellations_vgv", "section": "Distratos %MRV", "label": "Distratos (em R$ milhões)", "factor": 1, "subsection":"MRV Incorporação"},
    {"kpi_id": "net_sales_vgv", "section": "Vendas Líquidas %MRV", "label": "Vendas Líquidas (em R$ milhões)", "factor": 1, "subsection":"MRV Incorporação"},
    {"kpi_id": "avg_sales_price", "section": "Vendas Brutas %MRV", "label": "Preço médio por unidade (em R$ mil)", "factor": 1, "subsection":"MRV Incorporação"},
    {"kpi_id": "vso_net", "section": "Vendas Líquidas %MRV", "label": "VSO Líquida, lançamento por módulo (%)", "factor": 1, "subsection":"MRV Incorporação"},
    {"kpi_id": "landbank_vgv", "section": "Land Bank %MRV", "label": "VGV Land bank (em R$ bilhões)", "factor": 1, "subsection":"MRV Incorporação"},

]

key = pd.read_excel("kpi_dictionary.xlsx", sheet_name="Ground_Truth")
key = key[key["company"] == "MRV"]          # keep only MRV rows

pd.set_option("display.width", 200)
print(df.shape)
label_col = find_column(df, "Dados Operacionais")
col_3t26 = find_column(df, "3T26")
matches = 0                                  # tally starts at zero
results = []
for kpi in kpis:
    value=get_value(df,kpi["section"],kpi["label"],label_col,col_3t26,"MRV Incorporação") * kpi["factor"]
    
    results.append({"company": "MRV", "kpi_id": kpi["kpi_id"], "value": value})
    expected = key[key["kpi_id"] == kpi["kpi_id"]]["value"].iloc[0]
    ok = abs(value - expected) <= abs(expected) * 0.0001      # close enough?
    if ok:
        matches = matches +1
    print(kpi["kpi_id"], value, expected, ok)
print(len(results))
print(results[0])    
print(matches, "of", len(kpis), "match")