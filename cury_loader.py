import pandas as    pd
from loader_utils import get_value, find_column
xls = pd.ExcelFile("data/cury_2026Q3_spreadsheet.xlsx")
df = pd.read_excel(xls, sheet_name=xls.sheet_names[1], header=None)

kpis = [
    {"kpi_id": "launches_vgv", "section": "Lançamentos", "label": "VGV (em R$ mil) - Parte Cury", "factor": 0.001},
    {"kpi_id": "gross_sales_vgv", "section": "VENDAS E DISTRATOS", "label": "VGV (em R$ mil)", "factor": 0.001},
    {"kpi_id": "cancellations_vgv", "section": "VENDAS E DISTRATOS", "label": "Distratos", "factor": 0.001},
    {"kpi_id": "net_sales_vgv", "section": "VENDAS E DISTRATOS", "label": "Vendas Líquidas parte Cury", "factor": 0.001},
    {"kpi_id": "avg_sales_price", "section": "VENDAS E DISTRATOS", "label": "Preço médio por unidade (em R$)", "factor": 0.001},
    {"kpi_id": "vso_net", "section": "VENDAS E DISTRATOS", "label": "VSO Líquido", "factor": 1},
    {"kpi_id": "landbank_vgv", "section": "Banco de Terrenos", "label": "Banco de Terrenos (VGV, R$ milhões)*", "factor": 0.001},

]

key = pd.read_excel("kpi_dictionary.xlsx", sheet_name="Ground_Truth")
key = key[key["company"] == "Cury"]          # keep only Cury rows

col_3t26 = find_column(df, "3T26")
print("3T26 is in column", col_3t26)
matches = 0                                  # tally starts at zero
results = []
label_col= find_column(df, "VENDAS E DISTRATOS")
for kpi in kpis:
    value = get_value(df, kpi["section"], kpi["label"], label_col, col_3t26) * kpi["factor"]
    
    results.append({"company": "Cury", "kpi_id": kpi["kpi_id"], "value": value})
    expected = key[key["kpi_id"] == kpi["kpi_id"]]["value"].iloc[0]
    ok = abs(value - expected) <= abs(expected) * 0.0001       # close enough?
    if ok:
        matches = matches +1
    print(kpi["kpi_id"], value, expected, ok)
print(len(results))
print(results[0])
print(matches, "of", len(kpis), "match")