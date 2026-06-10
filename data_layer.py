from OTXv2 import OTXv2
import json
from datetime import datetime, timedelta

# Insert your actual AlienVault API key inside the quotes below
API_KEY = '9b4e2e1252176a69d3e298a36697d81642381c793d4bc8bdd31046d59d57acde'
OTX_SERVER = 'https://otx.alienvault.com/'

def fetch_threat_pulses():
    print("Connecting to AlienVault OTX...")
    otx = OTXv2(API_KEY, server=OTX_SERVER)

    try:
        # THE FIX: Calculate the date from exactly 7 days ago
        seven_days_ago = (datetime.now() - timedelta(days=7)).isoformat()
        
        print(f"Fetching recent threats since {seven_days_ago[:10]}...")
        
        # Now it will only search the last week of data, which is lightning fast
        pulses = otx.getsince(seven_days_ago, limit=5)
        
        if not pulses:
            print("No new threats found in the last 7 days.")
            return

        print(f"Successfully retrieved {len(pulses)} threat pulses!\n")

        # Extract the very first pulse to examine it
        first_pulse = pulses[0]
        
        print("--- Sample Threat Pulse Details ---")
        print(f"Threat Name: {first_pulse.get('name')}")
        print(f"Reported By: {first_pulse.get('author_name')}")
        print(f"Tags (MITRE IDs): {first_pulse.get('tags')}")

        # Save this raw data to a local JSON file
        with open("sample_pulse.json", "w") as outfile:
            json.dump(first_pulse, outfile, indent=4)
            
        print("\nSuccess! The full raw data has been saved to 'sample_pulse.json'.")

    except Exception as e:
        print(f"Connection Failed. Error details: {e}")

if __name__ == '__main__':
    fetch_threat_pulses()