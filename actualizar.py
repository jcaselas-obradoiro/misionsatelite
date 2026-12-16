import json, urllib.request
BASE = "https://celestrak.org/NORAD/elements/gp.php?FORMAT=json&"
def leer(q):
    with urllib.request.urlopen(BASE + q, timeout=60) as r:
        return json.load(r)
datos = []
for n in (25544, 48274, 20580, 43013, 43689):
    datos += leer(f"CATNR={n}")
datos += leer("GROUP=gps-ops")[:4]
with open("datos.json", "w") as f:
    json.dump(datos, f)
