import csv, os
P = []
def add(region, a, b, scope=""):
    P.append([region, a, b, scope])
# batch 1 is the pilot
add("United States", 1890, 1899, "outside Texas")
for a, b in [(1830,1849),(1850,1860),(1866,1869),(1870,1879),(1880,1889),(1900,1909),(1910,1919),(1920,1929),(1930,1939),(1940,1949),(1950,1969),(1970,2026)]:
    add("United States", a, b, "outside Texas")
add("American Civil War: Union states", 1861, 1865, "outside Texas")
add("American Civil War: Confederate states", 1861, 1865, "includes Texas in these years")
add("Texas", 1836, 1889, "except 1861-1865")
add("Texas", 1890, 1919)
add("Texas", 1920, 2026)
for a, b in [(1830,1849),(1850,1869),(1870,1889),(1890,1913),(1914,1947),(1948,2026)]:
    add("Britain", a, b)
for r, spans in [
    ("Ireland", [(1834,1899),(1900,2026)]),
    ("France", [(1830,1869),(1870,1913),(1914,2026)]),
    ("Germany", [(1835,1870),(1871,1913),(1914,2026)]),
    ("Italy", [(1839,1905),(1906,2026)]),
    ("Spain", [(1848,2026)]),
    ("Austria (Austria-Hungary to 1918)", [(1837,1918),(1919,2026)]),
    ("Netherlands", [(1839,2026)]),
    ("Japan", [(1872,1919),(1920,2026)]),
    ("China", [(1876,1936),(1937,2026)]),
    ("India", [(1853,1899),(1900,1947),(1948,2026)]),
    ("Australia", [(1854,1899),(1900,1949),(1950,2026)]),
    ("New Zealand", [(1863,2026)]),
    ("Canada", [(1836,1899),(1900,2026)]),
    ("Mexico", [(1850,1910),(1911,2026)]),
    ("Russia and Soviet Union", [(1837,2026)]),
    ("Belgium, Switzerland and the Nordic countries", [(1835,2026)]),
    ("Argentina", [(1857,2026)]),
    ("Brazil and the rest of Latin America (not Mexico or Argentina)", [(1837,2026)]),
    ("South Africa", [(1860,2026)]),
    ("Africa outside South Africa", [(1854,2026)]),
    ("Rest of Asia (Ceylon, Southeast and West Asia, Korea)", [(1856,2026)]),
]:
    for a, b in spans:
        add(r, a, b)
assert len(P) == 60, len(P)
# run order: pilot first, then a spread of countries with published statistics
# done first, then countries with no batch yet (decided Dec 22 so every required country is covered early)
order = [1,19,39,46,44,28,51,15,42,30,7,54,2,3,4,5,6,8,9,10,25,33,35,36,38,52,49,16,41,43,56,57,58,59,60,55,14,20,31,27,50,40]
order += [n for n in range(1,61) if n not in order]
rank = {n: i+1 for i, n in enumerate(order)}
# Batches 61 on (decided Dec 23): best leads and thinnest countries first. They may share years with
# earlier batches; the rule against repeating a railway, year and item still applies.
EXTRA = [
    ("Russian Empire", 1837, 1917, "leads from batch 054"),
    ("Austria-Hungary", 1837, 1918, "leads from batch 036"),
    ("Portugal", 1856, 2026, ""),
    ("Poland, Czechoslovakia and Hungary", 1919, 1989, ""),
    ("Turkey, Persia and the Middle East", 1856, 2026, "leads from batch 060"),
    ("Romania, Bulgaria, Yugoslavia and Greece", 1860, 1989, ""),
    ("Switzerland, Denmark and Finland", 1845, 1990, "leads from batch 055"),
    ("Spain", 1848, 1935, "thin before 1910"),
    ("Soviet Union", 1917, 1991, "leads from batch 054"),
    ("Taiwan, Pakistan and Bangladesh", 1890, 2026, ""),
    ("Brazil and the rest of Latin America (not Mexico or Argentina)", 1880, 1980, "thin countries"),
    ("Canada", 1900, 1969, "thin decades"),
    ("United States", 1900, 1939, "missing wages and fares"),
    ("Unusual cargo worldwide", 1830, 2026, ""),
    ("Australia", 1900, 1989, "Bureau of Statistics yearbooks, after the site returns on 3 January 2027"),
    ("United States", 2000, 2026, "thin decades"),
    ("Britain", 1990, 2026, "thin decades"),
    ("France", 1950, 2001, "thin decades"),
    ("Japan", 1872, 1919, "leads from batches 038 and 039"),
    ("Italy", 1950, 2020, "thin decades"),
    ("Netherlands", 1900, 1990, "thin decades"),
    ("Korea, Siam, Indochina, Dutch East Indies and Philippines", 1890, 1980, "thin countries"),
    ("India and China", 1900, 1980, "missing wages"),
    ("Algeria, Tunisia and Morocco", 1855, 1980, "countries with no rows yet"),
    ("Ghana, the Congo, Angola and French West Africa", 1890, 1980, "countries with no or few rows"),
    ("Peru, Bolivia, Ecuador and Venezuela", 1850, 1980, "thin countries"),
    ("Uruguay, Paraguay, Central America and Jamaica", 1855, 1980, "thin countries"),
    ("Ceylon, Burma, Malaya and Hong Kong", 1865, 1980, "thin countries"),
    ("East Africa, Sudan, Rhodesia, Mozambique, Madagascar and Ethiopia", 1896, 1980, "thin countries"),
    ("Syria, Lebanon, Iraq, Iran, Jordan and Arabia", 1890, 1990, "thin countries"),
    ("Newfoundland, Trinidad and other islands", 1850, 1990, "countries with no rows yet"),
    ("Europe and the Americas, earliest railway years", 1830, 1859, "missing wages and everyday prices"),
    ("Hungary, Romania, Bulgaria and Serbia before 1919", 1850, 1918, "thin countries and decades"),
    ("Unusual cargo worldwide, second pass", 1830, 2026, "animals, ice, mail, newspapers and other odd loads"),
    ("Railway pay worldwide since 1970", 1970, 2019, "wages are thinnest from the 1970s to the 2010s"),
    ("Worldwide, the 1980s", 1980, 1989, "thinnest recent decade"),
    ("United States", 1840, 2000, "best unused leads"),
    ("Britain", 1830, 1990, "best unused leads"),
    ("India", 1853, 2026, "best unused leads"),
    ("France", 1830, 1950, "best unused leads"),
    ("Japan", 1872, 2026, "best unused leads"),
    ("Italy", 1860, 1960, "best unused leads"),
    ("China", 1900, 2026, "best unused leads"),
    ("Mexico", 1870, 2026, "best unused leads"),
    ("Germany and the Netherlands", 1840, 2026, "best unused leads"),
    ("Spain and Portugal", 1855, 1997, "best unused leads"),
    ("Ireland", 1834, 2026, "best unused leads"),
    ("Canada", 1850, 2026, "best unused leads"),
    ("Texas", 1854, 2026, "best unused leads"),
    ("Japan", 1930, 2009, "thin decades: 1930s to 1945 and 1990 to 2009"),
    ("Argentina", 1880, 1999, "thin decades: 1880s, 1930s to 1950s, 1970s to 1990s"),
    ("Egypt and Sudan", 1890, 2026, "thin decades since 1890"),
    ("South Africa", 1930, 1979, "thin decades"),
    ("Russia and other former Soviet states", 1992, 2026, "thin countries and decades"),
    ("Estonia, Latvia, Lithuania and Luxembourg", 1860, 2026, "countries with no rows yet"),
    ("South-West Africa (Namibia), Cameroon, Togo and other colonial African lines", 1890, 1970, "countries with no rows yet"),
    ("British Guiana, Puerto Rico, the Dominican Republic, Haiti and Fiji", 1850, 1980, "countries with no rows yet"),
    ("Germany", 1950, 2019, "thin decades"),
    ("China", 1911, 1949, "thin decades, the 1930s above all"),
    ("Brazil", 1889, 2019, "thin decades: 1890s, 1900s, 1970s and 1990s to 2010s"),
    ("Italy", 1870, 1959, "thin decades: 1870s, 1880s and 1950s"),
    ("Mexico", 1860, 1969, "thin decades: 1860s, 1950s and 1960s"),
    ("Vietnam, Cambodia, Thailand and South Korea", 1950, 2026, "thin countries and decades"),
    ("Central Asia, Mongolia, Libya and Eritrea", 1890, 2026, "countries with no rows yet"),
    ("Latvia and Lithuania", 1860, 2026, "countries with no rows yet"),
    ('United States', 1830, 2000, 'unused leads, railway pay and everyday prices'),
    ('Britain', 1830, 2000, 'second round of unused leads'),
    ('France', 1830, 2000, 'second round of unused leads'),
    ('Japan', 1872, 2026, 'second round of unused leads'),
    ('India', 1853, 2026, 'second round of unused leads'),
    ('Worldwide, the First World War', 1914, 1918, 'wartime rates, pay, prices and cargo'),
    ('Worldwide, the Second World War', 1939, 1945, 'wartime rates, pay, prices and cargo'),
    ('Brazil and Argentina', 1857, 2000, 'railway pay and everyday prices'),
    ('Austria-Hungary, Austria and Hungary', 1850, 1980, 'railway pay and everyday prices'),
    ('Italy', 1900, 1969, 'unused leads, the 1950s above all'),
    ('Canada', 1836, 2000, 'second round of unused leads'),
    ('China', 1911, 1937, 'lines outside Manchuria'),
    ('Worldwide, panics and depressions', 1873, 1934, '1873 to 1879, 1893 to 1897 and 1930 to 1934'),
    ('Soviet Union and Poland', 1918, 1991, 'railway pay and fares'),
    ('Pakistan and Bangladesh', 1947, 2026, 'thin decades, pay and fares'),
    ('Portugal, the Netherlands and West Germany', 1850, 2000, 'railway pay and everyday prices'),
    ('Albania, Nepal, Afghanistan, Laos, Suriname, Reunion, Guinea, Liberia and Djibouti', 1860, 2026, 'countries with no rows yet'),
    ('Dominican Republic, Haiti, Barbados and Martinique', 1845, 1980, 'countries with no rows yet'),
    ('Algeria, Tunisia and Morocco', 1860, 1980, 'railway pay and everyday prices'),
    ('Mexico', 1870, 2026, 'second round of unused leads'),
    ('Korea and Taiwan', 1900, 2026, 'thin decades'),
    ('Worldwide since 2010', 2010, 2026, 'railway pay, fares and freight rates'),
    ('Sweden, Norway, Denmark and Finland', 1854, 2026, 'thin decades'),
    ('Switzerland and Belgium', 1835, 2026, 'thin decades'),
    ('Australia and New Zealand', 1850, 1899, 'everyday prices and railway pay before 1900'),
    ('United States', 1840, 1890, 'railway pay by job and everyday prices before 1890'),
    ('West and East Germany', 1945, 1995, 'railway pay, fares and prices'),
    ('Spain', 1850, 2000, 'thin decades: 1860s, 1890s to 1910s, after 1950'),
    ('Canada', 1980, 2026, 'thin decades'),
    ('Argentina and Uruguay', 1857, 2000, 'thin decades'),
    ('Brazil', 1854, 1919, 'thin decades'),
    ('China', 1876, 1911, 'thin decades before the Republic'),
    ('Russia and the Soviet Union', 1851, 2026, 'thin decades'),
    ('South Africa', 1860, 2026, 'thin decades'),
    ('New Zealand', 1863, 1990, 'thin decades and pay by job'),
    ('Ireland', 1920, 1980, 'thin decades'),
    ('Netherlands', 1839, 2000, 'thin decades and pay by job'),
    ('Worldwide, unusual cargo', 1830, 2026, 'milk, fish, fruit, ice, mail, parcels, animals and other uncommon goods'),
    ('Worldwide, earliest railways', 1830, 1855, 'fares, rates, pay and running costs'),
    ('Worldwide, fuel and water', 1830, 1914, 'running costs: coal, wood, water, oil'),
    ('Turkey, Iran and Iraq', 1856, 2000, 'pay, fares and rates'),
    ('Chile, Peru, Colombia and Venezuela', 1850, 2000, 'thin decades'),
    ('Egypt and Sudan', 1854, 2000, 'thin decades'),
    ('Japan and India', 1854, 2026, 'thin decades'),
    ('Rechecks', 1830, 2026, 'recheck of older records, batches 011 onward'),
    ('German country reports', 1960, 1995, 'unused leads: Egypt, Sudan, Chile and other country reports with rail traffic, pay and prices'),
    ('New Zealand', 1896, 1915, 'railway pay by job from the 1896, 1907 and 1912 Acts'),
    ('Morocco and Tunisia', 1959, 1996, 'unused World Bank railway reports'),
    ('Norway', 1959, 1976, 'more railway jobs from 1959, 1969 and 1976 state pay books'),
    ('Belgium', 1846, 1895, 'state railway reports for 1849, 1850 and 1892'),
    ('Argentina', 1885, 1972, 'unused World Bank tables and the rest of the 1892 River Plate handbook'),
    ('Brazil', 1908, 1912, 'cargo and Rio prices from the statistical yearbook'),
    ('Canada', 1919, 1995, 'express statistics and Rail in Canada yearly books'),
    ('Soviet Union', 1913, 1958, 'transport chapter of the 1958 yearbook'),
    ('India', 2015, 2026, 'earnings and traffic by class and cargo, actual columns only'),
    ('South Korea', 1964, 1987, 'unused World Bank railway reports'),
    ('West Germany', 1955, 1968, 'pay by job and Bundesbahn costs from parliament papers'),
    ('Spain', 1954, 1963, 'railway and trade pay from the statistics yearbooks'),
    ('Mexico', 1890, 1970, 'tariffs, wholesale prices and pay leads'),
    ('South Africa', 1970, 1985, 'railway debates'),
    ('United States and Britain', 1855, 1886, 'rest of the 1860 Massachusetts returns and British engine costs'),
    ('Ireland', 1920, 1945, 'railway company accounts papers'),
    ('Netherlands and Belgium', 1870, 1912, 'guidebook fares and prices'),
    ('Tasmania and New South Wales', 1884, 1896, 'more parliament paper pages'),
    ('China', 1895, 1912, 'unused travel and engineering books'),
    ('New Zealand', 1920, 1959, 'thin decades: railway statements, pay and fares from official yearbooks'),
    ('Japan', 1906, 1920, 'thin decade after nationalisation: traffic, fares, pay and prices'),
    ('Germany', 1870, 1895, 'thin decades: statistical yearbook traffic, rates, pay and prices'),
    ('Argentina', 1900, 1950, 'thin decades: railway statistics and pay'),
    ('Canada', 2010, 2026, 'thin decades: fares, freight revenue by commodity and company accounts'),
    ('China', 1955, 1985, 'thin decades: traffic, fares, rates and pay'),
    ('Austria', 1870, 1913, 'thin decades: statistical handbooks'),
    ('Brazil', 1855, 1890, 'thin decades: early railway reports, rates and pay'),
    ('South Africa', 1880, 1919, 'thin decades: colonial railway returns'),
    ('Spain', 1865, 1935, 'thin decades: statistics yearbooks'),
    ('Italy', 1900, 1914, 'thin decade: statistics yearbooks'),
    ('Netherlands', 1900, 1950, 'thin decades: statistics yearbooks and journals'),
    ('Egypt', 1870, 1925, 'thin decades: official yearbooks and handbooks'),
    ('New Zealand', 1970, 2010, 'thin decades: annual reports and official statistics'),
    ('Australia', 2000, 2025, 'thin decades: transport bureau reports and fares'),
    ('Worldwide', 1850, 1960, 'unusual cargo rates: ice, milk, fish, bees, circus, coffins, bullion'),
    ('Poland, Hungary and Czechoslovakia', 1920, 1989, 'thin decades: national statistical yearbooks'),
    ('Portugal', 1856, 1990, 'thin decades: national statistical yearbooks'),
    ('United States', 1861, 1940, 'missing pay by job from labor bureau and company reports'),
    ('Older batches', 1830, 2026, 'recheck of records from an early batch against its sources'),
]
for r, a, b, sc in EXTRA:
    add(r, a, b, sc)
    order.append(len(P))
# Australia waits for the Bureau of Statistics site, so it runs last of these
later = [i + 1 for i, row in enumerate(P) if "3 January" in row[3]]
order = [n for n in order if n not in later] + later
rank = {n: i+1 for i, n in enumerate(order)}
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "..", "plan.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["batch","country_or_region","from_year","to_year","scope","run_order"])
    for i, row in enumerate(P, 1):
        w.writerow([f"{i:03d}"] + row + [rank[i]])
