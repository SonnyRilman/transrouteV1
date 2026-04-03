
import os, json
from utils.kml_parser import parse_kml

rute_kml = os.path.join("data", "Jalur Rute.kml")
nodes, edges = parse_kml(rute_kml)
print(f"Found {len(edges)} routes/edges in {rute_kml}")

koridor_path = os.path.join("data", "koridor.json")
if os.path.exists(koridor_path):
    with open(koridor_path, "r", encoding="utf-8") as f:
        koridor_data = json.load(f)
else:
    koridor_data = []

current_kodes = [k['kode'] for k in koridor_data]
print(f"Current koridor.json has {len(koridor_data)} koridors")

# Update koridor_data with missing koridors from Jalur Rute.kml
new_count = 0
colors = ["#3b82f6", "#10b981", "#a78bfa", "#f59e0b", "#ef4444", "#ec4899", "#8b5cf6", "#6366f1"]

for i, edge in enumerate(edges):
    name = edge['name']
    if name not in current_kodes:
        new_koridor = {
            "kode": name,
            "nama": f"Koridor {name}",
            "rute": "Informasi Rute Otomatis",
            "halte": ["Menentukan halte terdekat..."],
            "jam_operasi": "05:00 – 21:00",
            "tarif": "Rp 3.500",
            "interval": "20–30 menit",
            "warna": colors[i % len(colors)]
        }
        koridor_data.append(new_koridor)
        current_kodes.append(name)
        new_count += 1

if new_count > 0:
    with open(koridor_path, "w", encoding="utf-8") as f:
        json.dump(koridor_data, f, indent=2)
    print(f"Added {new_count} new koridors to koridor.json")
else:
    print("No new koridors added.")
