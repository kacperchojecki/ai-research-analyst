import pandas as pd
from cury_loader import results as cury_results
from mrv_loader import results as mrv_results
from tenda_loader import results as tenda_results

all_results = cury_results + mrv_results + tenda_results

table = pd.DataFrame(all_results)
comparison = table.pivot(index="kpi_id", columns="company", values="value")
print(comparison.round(3))