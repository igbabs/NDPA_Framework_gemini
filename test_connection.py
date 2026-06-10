import requests

# Insert your key here
API_KEY = '9b4e2e1252176a69d3e298a36697d81642381c793d4bc8bdd31046d59d57acde'

print("Pinging AlienVault with a 10-second strict timeout...")

try:
    headers = {'X-OTX-API-KEY': API_KEY}
    # We are asking for just 1 item to make it as fast as possible
    response = requests.get('https://otx.alienvault.com/api/v1/pulses/subscribed?limit=1', headers=headers, timeout=10)
    
    print(f"Connection Successful! Server returned Status Code: {response.status_code}")
    if response.status_code == 403:
        print("Error 403: Your API Key is invalid or not activated yet.")
        
except requests.exceptions.Timeout:
    print("Error: The connection timed out! Your internet or firewall is blocking the script.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")