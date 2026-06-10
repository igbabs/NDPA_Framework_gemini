import streamlit as st
import json
import requests
from OTXv2 import OTXv2
from datetime import datetime, timedelta

# --- CONFIGURATION ---
st.set_page_config(page_title="NDPA Complaince Dashboard", layout="wide", page_icon="🛡️")

# Insert your actual AlienVault API key here!
API_KEY = '9b4e2e1252176a69d3e298a36697d81642381c793d4bc8bdd31046d59d57acde'  
OTX_SERVER = 'https://otx.alienvault.com/'

ENTERPRISE_API_URL = "http://127.0.0.1:5000/api/audit/control/"

# --- DICTIONARIES ---
fallback_mapping = {
    "ransomware": "t1486", "wiper": "t1485", "phishing": "t1566",
    "credential theft": "t1078", "data theft": "t1048", "exfiltration": "t1048",
    "rat": "t1071", "backdoor": "t1071", "c2": "t1071", "botnet": "t1071"
}

enterprise_control_map = {
    "t1566": "email_filtering", "t1078": "mfa_enforced", "t1190": "waf_deployed",
    "t1059": "edr_active", "t1562": "tamper_protection", "t1003": "credential_guard",
    "t1048": "dlp_active", "t1567": "cloud_casb_active", "t1486": "immutable_backups",
    "t1490": "air_gapped_storage", "t1071": "nids_dns_filtering", "t1098": "pam_ad_monitoring"
}

# --- OPTIMIZED DATA INGESTION FUNCTION ---
@st.cache_data(ttl=10) 
def fetch_latest_threat():
    try:
        otx = OTXv2(API_KEY, server=OTX_SERVER)
        # Reduced from 7 days to 1 day for a lightning-fast API response
        one_day_ago = (datetime.now() - timedelta(days=1)).isoformat()
        pulses = otx.getsince(one_day_ago, limit=1)
        return pulses[0] if pulses else "NO_DATA"
    except Exception as e:
        return f"ERROR: {str(e)}"

# --- UI LAYOUT & LOGIC ---
st.title("🛡️ NDPA Automated Compliance Framework")
st.markdown("### Real-time Threat-to-Compliance Mapping Engine")
st.divider()

try:
    with open('ndpa_rules.json', 'r') as f:
        ndpa_rules = json.load(f)
except FileNotFoundError:
    st.error("Error: 'ndpa_rules.json' not found.")
    st.stop()

if 'current_threat' not in st.session_state:
    st.session_state.current_threat = None

# 1. The Interactive Trigger
if st.button("🔄 Fetch Live Cyber Threat Feed", type="primary", use_container_width=True):
    with st.spinner("Loading Simulated Threat Scenario for Audit..."):
        
        # TEMPORARILY DISABLED LIVE FETCH
        # st.session_state.current_threat = fetch_latest_threat()
        
        # LOAD THE MOCK DATA INSTEAD
        with open('mock_scenario.json', 'r') as f:
            st.session_state.current_threat = json.load(f)

# 2. Render the Dashboard
if st.session_state.current_threat:
    
    # Handle Live Connection Errors
    if isinstance(st.session_state.current_threat, str):
        if st.session_state.current_threat == "NO_DATA":
            st.warning("No new cyber threats reported to AlienVault in the last 24 hours.")
        else:
            st.error(f"AlienVault Connection Failed: {st.session_state.current_threat}")
    
    # Handle Successful Live Data
    else:
        pulse_data = st.session_state.current_threat
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📡 Active Cyber Threat")
            st.info(f"**Detected Threat:** {pulse_data.get('name')}")
            raw_tags = pulse_data.get('tags', [])
            st.write("**Raw Tags Captured:**")
            st.write(raw_tags)

        with col2:
            st.subheader("⚖️ Legal Compliance Engine")
            violation_found = False
            
            for tag in raw_tags:
                tag_lower = tag.lower()
                
                if tag_lower in fallback_mapping:
                    tag_lower = fallback_mapping[tag_lower]
                
                if tag_lower in ndpa_rules:
                    violation_found = True
                    rule = ndpa_rules[tag_lower]
                    
                    st.error(f"⚠️ CRITICAL RISK: {rule['ndpa_violation']}")
                    st.write(f"**MITRE Behavior:** {tag_lower.upper()} - {rule['threat_type']}")
                    st.warning(f"**Required Control:** {rule['required_control']}")
                    
                    st.markdown("#### 🏢 Automated Enterprise Audit")
                    control_to_check = enterprise_control_map.get(tag_lower)
                    
                    with st.spinner(f"Querying Virtual Enterprise API for '{control_to_check}'..."):
                        is_active = check_enterprise_control(control_to_check)
                    
                    if is_active is None:
                        st.error("❌ CRITICAL ERROR: Could not connect to Virtual Enterprise API. Is `enterprise_sim.py` running?")
                    elif is_active:
                        st.success(f"✅ Audit Passed: '{control_to_check}' is active. Organization remains compliant.")
                    else:
                        st.error(f"❌ Audit Failed: '{control_to_check}' is MISSING. Organization is in breach of NDPA.")
                    
                    st.divider()
                    
            if not violation_found:
                st.success("✅ System Secure. No NDPA compliance gaps detected in the current live threat feed.")