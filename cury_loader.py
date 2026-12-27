import pandas as    pd
xls = pd.ExcelFile("data/cury_2026Q3_spreadsheet.xlsx")
df = pd.read_excel(xls, sheet_name=xls.sheet_names[1], header=None)

def get_value(df, section, label, label_col, col):
    section_row = None
    for row in range(df.shape[0]):
        if str(df.iloc[row, label_col]).strip() == section:
            section_row = row
            break
    if section_row is None:
        raise ValueError(f"Section {section} not found")
    for row in range(section_row + 1, df.shape[0]):
        if str(df.iloc[row, label_col]).strip() == label:
            return df.iloc[row, col]
    raise ValueError(f"{label} not found under {section}")
def find_column(df, text):
    for row in range(df.shape[0]):
        for col in range(df.shape[1]):
            if text in str(df.iloc[row, col]):
                return col
    raise ValueError(f"{text} not found") 
kpis = [
    {"kpi_id": "launches_vgv", "section": "Lançamentos", "label": "VGV (em R$ mil) - Parte Cury", "factor": 1},
    {"kpi_id": "gross_sales_vgv", "section": "VENDAS E DISTRATOS", "label": "VGV (em R$ mil)", "factor": 1},
    {"kpi_id": "cancellations_vgv", "section": "VENDAS E DISTRATOS", "label": "Distratos", "factor": 1},
    {"kpi_id": "net_sales_vgv", "section": "VENDAS E DISTRATOS", "label": "Vendas Líquidas parte Cury", "factor": 1},
    {"kpi_id": "avg_sales_price", "section": "VENDAS E DISTRATOS", "label": "Preço médio por unidade (em R$)", "factor": 0.001},
    {"kpi_id": "vso_net", "section": "VENDAS E DISTRATOS", "label": "VSO Líquido", "factor": 1},
    {"kpi_id": "landbank_vgv", "section": "Banco de Terrenos", "label": "Banco de Terrenos (VGV, R$ milhões)*", "factor": 1},

]

key = pd.read_excel("kpi_dictionary.xlsx", sheet_name="Ground_Truth")
key = key[key["company"] == "Cury"]          # keep only Cury rows

col_3t26 = find_column(df, "3T26")
print("3T26 is in column", col_3t26)
matches = 0                                  # tally starts at zero
label_col= find_column(df, "VENDAS E DISTRATOS")
for kpi in kpis:
    value = get_value(df, kpi["section"], kpi["label"], label_col, col_3t26) * kpi["factor"]
   
    expected = key[key["kpi_id"] == kpi["kpi_id"]]["value"].iloc[0]
    ok = abs(value - expected) < 0.01        # close enough?
    if ok:
        matches = matches +1
    print(kpi["kpi_id"], value, expected, ok)

print(matches, "of", len(kpis), "match")