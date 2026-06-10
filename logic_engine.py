import json

def evaluate_compliance():
    print("--- Starting NDPA Compliance Logic Engine ---\n")
    
    try:
        # 1. Load the live threat data from Phase 1
        with open('sample_pulse.json', 'r') as threat_file:
            pulse_data = json.load(threat_file)
            
        # 2. Load the NDPA-specific legal rulebook
        with open('ndpa_rules.json', 'r') as rules_file:
            ndpa_rules = json.load(rules_file)
            
        threat_name = pulse_data.get('name', 'Unknown Threat')
        threat_tags = pulse_data.get('tags', [])
        
        print(f"Analyzing Threat: {threat_name}")
        print(f"Tags Found: {threat_tags}\n")
        
        violation_found = False
        
        # 3. The Logic Loop: Check if any tag matches our NDPA rules
        for tag in threat_tags:
            tag_lower = tag.lower() 
            
            if tag_lower in ndpa_rules:
                violation_found = True
                rule = ndpa_rules[tag_lower]
                
                print("⚠️  CRITICAL NDPA COMPLIANCE ALERT TRIGGERED ⚠️")
                print(f"Threat Indicator      : '{tag_lower}' ({rule['threat_type']})")
                print(f"NDPA 2023 Violation   : {rule['ndpa_violation']}")
                print(f"Required Remediation  : {rule['required_control']}")
                print("-" * 55)
                
        if not violation_found:
            print("✅ No immediate NDPA compliance violations detected for these tags.")

    except FileNotFoundError as e:
        print(f"Error: Could not find the necessary file. {e}")
        print("Make sure you have run data_layer.py first to generate sample_pulse.json!")

if __name__ == '__main__':
    evaluate_compliance()