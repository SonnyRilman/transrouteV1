
import os, json, re
import xml.etree.ElementTree as ET
from haversine import haversine, Unit

DATA_DIR = "data"
HALTE_KML = os.path.join(DATA_DIR, "Halte.kml")
JALUR_KML  = os.path.join(DATA_DIR, "Jalur Rute.kml")

OUTPUT_HALTE_JSON = os.path.join(DATA_DIR, "halte_info.json")
OUTPUT_KORIDOR_JSON = os.path.join(DATA_DIR, "koridor.json")
OUTPUT_FULL_KML = os.path.join(DATA_DIR, "full_route.kml")

NS = {'kml': 'http://www.opengis.net/kml/2.2'}

def normalize_name(name):
    # Remove "Halte " prefix, leading/trailing spaces, and handle common variations
    name = re.sub(r'^Halte\s+', '', name, flags=re.IGNORECASE)
    name = name.strip()
    return name

def parse_halte_kml():
    tree = ET.parse(HALTE_KML)
    root = tree.getroot()
    haltes = {}
    for placemark in root.findall('.//kml:Placemark', NS):
        name_elem = placemark.find('kml:name', NS)
        name = name_elem.text.strip() if name_elem is not None else "Unnamed"
        point = placemark.find('.//kml:Point/kml:coordinates', NS)
        if point is not None:
            coords = point.text.strip().split(',')
            # format: lon,lat,alt
            lon, lat = float(coords[0]), float(coords[1])
            haltes[name] = {"lat": lat, "lon": lon, "norm": normalize_name(name)}
    return haltes

def parse_jalur_kml(haltes_dict):
    tree = ET.parse(JALUR_KML)
    root = tree.getroot()
    koridors = []
    edges = []
    
    # Map normalized names to original Halte names for lookup
    norm_to_orig = {v['norm']: k for k, v in haltes_dict.items()}

    for placemark in root.findall('.//kml:Placemark', NS):
        name_elem = placemark.find('kml:name', NS)
        koridor_name = name_elem.text.strip() if name_elem is not None else "Unknown"
        
        desc_elem = placemark.find('kml:description', NS)
        desc_text = desc_elem.text if desc_elem is not None else ""
        
        # Extract sequence from description (e.g., "001 => Bandara Adisujtipto")
        # Description is often CDATA with <br> tags
        sequence = []
        if desc_text:
            matches = re.findall(r'\d{3}\s*=>\s*([^<]+)', desc_text)
            for m in matches:
                h_name = m.strip()
                norm_h = normalize_name(h_name)
                # Find matching Halte in our dictionary
                matched_orig = None
                if h_name in haltes_dict:
                    matched_orig = h_name
                elif norm_h in norm_to_orig:
                    matched_orig = norm_to_orig[norm_h]
                else:
                    # Fallback: fuzzy matching or just use the name from description as a placeholder node
                    # But we want to stay within the 494 haltes if possible.
                    # Let's try to find the closest name
                    for orig, info in haltes_dict.items():
                        if norm_h in info['norm'] or info['norm'] in norm_h:
                            matched_orig = orig
                            break
                
                if matched_orig:
                    sequence.append(matched_orig)
                else:
                    # If no match, we skip or add as virtual node?
                    # For now, let's keep the name as is if it's important
                    pass

        # Get coordinates for the LineString (visual only)
        coords_elem = placemark.find('.//kml:LineString/kml:coordinates', NS)
        line_coords = []
        if coords_elem is not None:
            c_text = coords_elem.text.strip().split()
            for ct in c_text:
                if ct.strip():
                    parts = ct.split(',')
                    line_coords.append((float(parts[1]), float(parts[0])))

        koridors.append({
            "kode": koridor_name.split('_')[0].strip(),
            "nama": koridor_name,
            "halte": sequence,
            "coordinates": line_coords
        })
        
        # Build edges between consecutive haltes in sequence
        for i in range(len(sequence) - 1):
            h1, h2 = sequence[i], sequence[i+1]
            if h1 in haltes_dict and h2 in haltes_dict:
                dist = haversine((haltes_dict[h1]['lat'], haltes_dict[h1]['lon']), 
                                 (haltes_dict[h2]['lat'], haltes_dict[h2]['lon']), unit=Unit.KILOMETERS)
                edges.append((h1, h2, dist))

    return koridors, edges

def generate_full_kml(haltes, koridors, edges):
    kml_content = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<kml xmlns="http://www.opengis.net/kml/2.2">',
        '  <Document>',
        '    <name>TransJogja Full Route Graph</name>'
    ]
    
    # Add Nodes
    for name, info in haltes.items():
        kml_content.append('    <Placemark>')
        kml_content.append(f'      <name>{name}</name>')
        kml_content.append('      <Point>')
        kml_content.append(f'        <coordinates>{info["lon"]},{info["lat"]},0</coordinates>')
        kml_content.append('      </Point>')
        kml_content.append('    </Placemark>')
        
    # Add Edges (as individual LineStrings for Dijkstra)
    # We use segments to ensure Dijkstra calculates correctly
    seen_edges = set()
    for h1, h2, dist in edges:
        edge_key = tuple(sorted([h1, h2]))
        if edge_key not in seen_edges:
            kml_content.append('    <Placemark>')
            kml_content.append(f'      <name>Segment: {h1} - {h2}</name>')
            kml_content.append('      <LineString>')
            kml_content.append('        <coordinates>')
            kml_content.append(f'          {haltes[h1]["lon"]},{haltes[h1]["lat"]},0')
            kml_content.append(f'          {haltes[h2]["lon"]},{haltes[h2]["lat"]},0')
            kml_content.append('        </coordinates>')
            kml_content.append('      </LineString>')
            kml_content.append('    </Placemark>')
            seen_edges.add(edge_key)
            
    kml_content.append('  </Document>')
    kml_content.append('</kml>')
    
    with open(OUTPUT_FULL_KML, "w", encoding="utf-8") as f:
        f.write("\n".join(kml_content))

def main():
    print("Starting data generation...")
    haltes = parse_halte_kml()
    print(f"Loaded {len(haltes)} haltes from Halte.kml")
    
    koridors, edges = parse_jalur_kml(haltes)
    print(f"Loaded {len(koridors)} corridors and {len(edges)} edge segments")
    
    # Generate JSONs
    h_info = {}
    for name, info in haltes.items():
        # Find which corridors serve this halte
        serving_koridors = []
        for k in koridors:
            if name in k['halte']:
                serving_koridors.append(k['kode'])
        
        h_info[name] = {
            "alamat": "Yogyakarta",
            "fasilitas": ["Shelter Standar"],
            "koridor": list(set(serving_koridors)),
            "jam_operasi": "05:00 - 21:00",
            "status": "Aktif"
        }
    
    with open(OUTPUT_HALTE_JSON, "w", encoding="utf-8") as f:
        json.dump(h_info, f, indent=2)
        
    k_info = []
    colors = ["#3b82f6", "#10b981", "#a78bfa", "#f59e0b", "#ef4444", "#ec4899", "#8b5cf6", "#6366f1"]
    for i, k in enumerate(koridors):
        k_info.append({
            "kode": k['kode'],
            "nama": k['nama'],
            "rute": f"{k['halte'][0]} to {k['halte'][-1]}" if k['halte'] else "Unknown",
            "halte": k['halte'],
            "jam_operasi": "05:00 - 21:00",
            "tarif": "Rp 3.500",
            "interval": "15-20 menit",
            "warna": colors[i % len(colors)]
        })
        
    with open(OUTPUT_KORIDOR_JSON, "w", encoding="utf-8") as f:
        json.dump(k_info, f, indent=2)
        
    generate_full_kml(haltes, koridors, edges)
    print(f"Data generation complete! {OUTPUT_FULL_KML} generated.")

if __name__ == "__main__":
    main()
