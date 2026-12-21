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
kpis = [
    {"kpi_id": "launches_vgv", "section": "Lançamentos", "label": "VGV (em R$ mil) - Parte Cury"},
    {"kpi_id": "gross_sales_vgv", "section": "VENDAS E DISTRATOS", "label": "VGV (em R$ mil)"},
    {"kpi_id": "cancellations_vgv", "section": "VENDAS E DISTRATOS", "label": "Distratos"},
    {"kpi_id": "net_sales_vgv", "section": "VENDAS E DISTRATOS", "label": "Vendas Líquidas parte Cury"},
    {"kpi_id": "avg_sales_price", "section": "VENDAS E DISTRATOS", "label": "Preço médio por unidade (em R$)"},
    {"kpi_id": "vso_net", "section": "VENDAS E DISTRATOS", "label": "VSO Líquido"},
    {"kpi_id": "landbank_vgv", "section": "Banco de Terrenos", "label": "Banco de Terrenos (VGV, R$ milhões)*"},

]

for kpi in kpis:
    value = get_value(df, kpi["section"], kpi["label"], 52)
    print(kpi["kpi_id"], value)