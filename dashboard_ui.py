import streamlit as st
import json

# 1. Setup the Web Page Layout
st.set_page_config(page_title="NDPA RegTech Dashboard", layout="wide")
st.title("🛡️ NDPA Automated Compliance Framework")
st.markdown("### Real-time Threat-to-Compliance Mapping Engine")
st.divider()

# 2. Load the data and rules
try:
    with open('sample_pulse.json', 'r') as f:
        pulse_data = json.load(f)
    with open('ndpa_rules.json', 'r') as f:
        ndpa_rules = json.load(f)

    # 3. Create two columns for the dashboard
    col1, col2 = st.columns(2)
    
    # Left Column: The Technical Data
    with col1:
        st.subheader("📡 Active Cyber Threat Feed")
        st.info(f"**Detected Threat:** {pulse_data.get('name')}")
        st.write("**Raw Tags Captured:**")
        st.write(pulse_data.get('tags'))

    # Right Column: The Legal Logic
    with col2:
        st.subheader("⚖️ Legal Compliance Engine")
        threat_tags = pulse_data.get('tags', [])
        violation_found = False
        
        # Run the same logic loop we built earlier
        for tag in threat_tags:
            tag_lower = tag.lower()
            if tag_lower in ndpa_rules:
                violation_found = True
                rule = ndpa_rules[tag_lower]
                
                # Use Streamlit's built-in colored alert boxes
                st.error("⚠️ CRITICAL NDPA VIOLATION RISK DETECTED")
                st.write(f"**MITRE Behavior:** {tag.upper()} - {rule['threat_type']}")
                st.write(f"**Regulatory Mandate:** {rule['ndpa_violation']}")
                st.warning(f"**Required Technical Action:** {rule['required_control']}")
                
        if not violation_found:
            st.success("✅ System Secure. No NDPA compliance gaps detected in current feed.")

except FileNotFoundError:
    st.warning("System Awaiting Data... Please run your data ingestion script first.")