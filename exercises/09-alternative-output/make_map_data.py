"""Exercise 9: prepares map-data.js for the animated map of the web article.

Same data, projection (Robinson) and groups as map 1 (notebooks/07_map1_labels_v5.ipynb).
Dots that fall on the same half unit of the drawing (map width = 1,000 units) are kept once,
because on the page they cover each other. The counts shown on the page are those of all meteorites.

The country check uses the 82 records of map 2 that do not agree (notebooks/04_maps_python_v3.ipynb).

Land outline: https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson
Needs the library pyproj.

Usage: python make_map_data.py metbull_v10_climate.csv ne_110m_land.geojson metbull_v9_countries.csv
"""
import csv
import json
import sys

from pyproj import Transformer

to_robinson = Transformer.from_crs("EPSG:4326", "ESRI:54030", always_xy=True).transform
csv_path, land_path, countries_path = sys.argv[1:4]

# land outline: every ring of every polygon, projected
rings = []
for feature in json.load(open(land_path))["features"]:
    geometry = feature["geometry"]
    polygons = [geometry["coordinates"]] if geometry["type"] == "Polygon" else geometry["coordinates"]
    rings += [[to_robinson(*point[:2]) for point in ring] for polygon in polygons for ring in polygon]
xs = [x for ring in rings for x, _ in ring]
ys = [y for ring in rings for _, y in ring]
left, top, scale = min(xs), max(ys), 1000 / (max(xs) - min(xs))


def place(lon, lat, step=0.5):
    x, y = to_robinson(lon, lat)
    return round((x - left) * scale / step) * step, round((top - y) * scale / step) * step


land = "".join("M" + "L".join(f"{(x - left) * scale:.1f} {(top - y) * scale:.1f}" for x, y in ring) + "Z" for ring in rings)

groups, totals = {"Fell": set(), "Found": set()}, {"Fell": 0, "Found": 0}
with open(csv_path, encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        groups[row["fall_clean"]].add(place(float(row["Long"]), float(row["Lat"])))
        totals[row["fall_clean"]] += 1
print(totals, {name: len(dots) for name, dots in groups.items()})

# country check: the records whose written country and coordinates do not agree
check = {"different country": [], "no country (sea or coast)": []}
with open(countries_path, encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        if row["q3_class"] in check:
            check[row["q3_class"]] += place(float(row["Long"]), float(row["Lat"]))
print({name: len(values) // 2 for name, values in check.items()})

# labels of map 1, version 5: name, point the line reaches, position of the text (longitude, latitude)
labels = [("Sahara", (-8, 25), (-38, 18)), ("Antarctica", (9, -70), (0, -58)), ("Europe", (-1, 47), (-28, 48)),
          ("India", (77, 12), (72, -6)), ("North\nAmerica", (-123, 41), (-160, 41)),
          ("South\nAmerica", (-40, -19), (-18, -26)), ("Australia", (132, -32.5), (118, -47))]
data = {
    "height": round((top - min(ys)) * scale, 1),
    "land": land,
    "seen": [v for dot in sorted(groups["Fell"]) for v in dot],
    "found": [v for dot in sorted(groups["Found"]) for v in dot],
    "otherCountry": check["different country"],
    "sea": check["no country (sea or coast)"],
    "labels": [[name, *place(*target), *place(*text)] for name, target, text in labels],
}
with open("map-data.js", "w") as f:
    f.write("const MAP = " + json.dumps(data, separators=(",", ":")).replace(".0,", ",").replace(".0]", "]") + ";\n")
