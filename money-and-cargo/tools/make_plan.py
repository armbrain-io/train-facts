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
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "..", "plan.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["batch","country_or_region","from_year","to_year","scope","run_order"])
    for i, row in enumerate(P, 1):
        w.writerow([f"{i:03d}"] + row + [rank[i]])
