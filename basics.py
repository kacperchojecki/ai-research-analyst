cury_net_revenue_k = 1837697
cury_net_income_k = 313913
cury_gross_margin = 0.3948

mrv_net_revenue_k = 3410513.623
mrv_net_income_k = 242588.372
mrv_gross_margin = 0.321

tenda_net_revenue_mn = 1162.72173
tenda_net_income_mn = 85
tenda_gross_margin = 0.3309

cury_net_revenue_mn = cury_net_revenue_k / 1000
cury_net_income_mn = cury_net_income_k / 1000

mrv_net_revenue_mn = mrv_net_revenue_k / 1000
mrv_net_income_mn = mrv_net_income_k / 1000

cury = {"company": "Cury", "net_revenue_mn": cury_net_revenue_mn, "net_income_mn": cury_net_income_mn, "gross_margin": cury_gross_margin, "net_margin": cury_net_income_mn/cury_net_revenue_mn}
mrv = {"company": "MRV", "net_revenue_mn": mrv_net_revenue_mn, "net_income_mn": mrv_net_income_mn, "gross_margin": mrv_gross_margin, "net_margin": mrv_net_income_mn/mrv_net_revenue_mn}
tenda = {"company": "Tenda", "net_revenue_mn": tenda_net_revenue_mn, "net_income_mn": tenda_net_revenue_mn, "gross_margin": tenda_gross_margin, "net_margin": tenda_net_income_mn/tenda_net_revenue_mn}

companies=[cury,mrv,tenda]

for company in companies:
    print(company["company"],company["net_revenue_mn"],company["gross_margin"], company["net_margin"])
    print(f"net_revenue_mn:{company['net_revenue_mn']:,.0f} R$ mn")
    print(f"gross_margin:{company['gross_margin']:,.1%}")
    print(f"net_margin:{company['net_margin']:,.1%}")


