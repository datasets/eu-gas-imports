# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
m={(r['supplier'],int(r['year'])):r for r in csv.DictReader(open('data/eu-main-suppliers.csv'))}
for s in ['Russia','Norway','United States','All imports from outside the EU']:
    print(s, {y:(m[(s,y)]['imports_bcm'],m[(s,y)]['share_of_extra_eu']) for y in (2015,2019,2021,2022,2023,2024)})
o=[r for r in csv.DictReader(open('data/eu-imports-by-origin.csv'))]
print(max(((float(r['imports_mcm']),r['year']) for r in o if r['partner_code']=='RU')), max(((float(r['imports_mcm']),r['year']) for r in o if r['partner_code']=='NO')))
print([r['year'] for r in o if r['partner_code']=='NSP' and float(r['imports_mcm'])>50000])
ms=[r for r in csv.DictReader(open('data/member-state-imports.csv')) if r['year']=='2024']
print(sorted(((float(r['imports_mcm']),r['importer']) for r in ms if r['partner_code']=='RU'),reverse=True))
print([(r['partner'],r['imports_mcm']) for r in ms if r['importer_code']=='AT'])
print(len(m), len(o), sum(1 for _ in open('data/member-state-imports.csv'))-1)
PY
```

Expected: Russia 153.2 bcm, 44.1% (2021) to 37.8 bcm, 13.6% (2024); 83.8 (2022), 33.4 (2023); peak 159.8 bcm in 2019 (42.6%). Norway 59.2 (2021) to 84.7 (2024, 30.5%, the series maximum). US 0.0 (2015), 20.3 (2021), 57.5 (2023), 46.3 (2024). Extra-EU total 374.8 (2019), 277.9 (2024). Not specified above 50 bcm in 2017, 2018, 2019 and 2022 (58, 54, 60, 57). Russian gas in 2024: France 7,406, Spain 6,436, Italy 5,696, Hungary 4,064, Belgium 3,445, Greece 3,340, Slovakia 3,089 million m3. Austria 2024: all 5,359 million m3 not specified. 350, 498, 4,045 rows.
