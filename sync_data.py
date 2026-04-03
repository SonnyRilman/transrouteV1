
import os, json
from utils.kml_parser import parse_kml

halte_kml = os.path.join("data", "Halte.kml")
nodes, edges = parse_kml(halte_kml)
print(f"Found {len(nodes)} nodes (haltes) in {halte_kml}")

halte_info_path = os.path.join("data", "halte_info.json")
if os.path.exists(halte_info_path):
    with open(halte_info_path, "r", encoding="utf-8") as f:
        halte_info = json.load(f)
else:
    halte_info = {}

print(f"Current halte_info.json has {len(halte_info)} haltes")

# Update halte_info with missing haltes
new_count = 0
for name in nodes:
    if name not in halte_info:
        halte_info[name] = {
            "alamat": "Lokasi Terdeteksi via GPS",
            "fasilitas": ["Shelter Standar"],
            "koridor": ["Harap Cek Peta Koridor"],
            "jam_operasi": "05:00 - 21:00",
            "status": "Aktif"
        }
        new_count += 1

if new_count > 0:
    with open(halte_info_path, "w", encoding="utf-8") as f:
        json.dump(halte_info, f, indent=2)
    print(f"Added {new_count} new haltes to halte_info.json")
else:
    print("No new haltes added.")
