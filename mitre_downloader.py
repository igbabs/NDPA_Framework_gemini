import requests
import json

# The official MITRE ATT&CK STIX 2.1 Enterprise Data URL
MITRE_STIX_URL = "https://raw.githubusercontent.com/mitre/cti/master/enterprise-attack/enterprise-attack.json"

def download_and_parse_mitre():
    print("📡 Connecting to MITRE ATT&CK Official Database...")
    
    try:
        # Download the raw data (this is a large file, so we give it a 15-second timeout)
        response = requests.get(MITRE_STIX_URL, timeout=15)
        response.raise_for_status()
        stix_data = response.json()
        
        mitre_dictionary = {}
        
        print("🧠 Parsing STIX data for Techniques and Sub-techniques...")
        # Loop through the massive database to find only the Attack Patterns
        for obj in stix_data.get('objects', []):
            if obj.get('type') == 'attack-pattern':
                
                # Dig into the references to find the T-Code
                mitre_id = None
                for ref in obj.get('external_references', []):
                    if ref.get('source_name') == 'mitre-attack':
                        mitre_id = ref.get('external_id')
                        break
                
                # If we found a T-Code, save its name and a short description
                if mitre_id:
                    # We grab just the first sentence of the description so it isn't too bulky
                    full_desc = obj.get('description', 'No description available.')
                    short_desc = full_desc.split('.')[0] + "."
                    
                    # Store it in our dictionary
                    mitre_dictionary[mitre_id.lower()] = {
                        "name": obj.get('name'),
                        "description": short_desc
                    }
                    
        # Save our parsed, clean dictionary to a local JSON file
        with open("mitre_master_list.json", "w", encoding="utf-8") as outfile:
            json.dump(mitre_dictionary, outfile, indent=4)
            
        print(f"✅ Success! Extracted {len(mitre_dictionary)} techniques into 'mitre_master_list.json'.")

    except Exception as e:
        print(f"❌ Failed to download or parse MITRE data. Error: {e}")

if __name__ == '__main__':
    download_and_parse_mitre()