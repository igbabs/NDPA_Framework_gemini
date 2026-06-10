from flask import Flask, jsonify

app = Flask(__name__)

# --- THE VIRTUAL ENTERPRISE STATE ---
# This dictionary represents the active security controls on your company's network.
# We intentionally leave some 'False' to simulate vulnerabilities!
network_controls = {
    "mfa_enforced": True,               # T1078
    "edr_active": True,                 # T1059
    "immutable_backups": False,         # T1486 (VULNERABILITY)
    "dlp_active": False,                # T1048 (VULNERABILITY)
    "email_filtering": True,            # T1566
    "waf_deployed": True,               # T1190
    "tamper_protection": True,          # T1562
    "credential_guard": False,          # T1003 (VULNERABILITY)
    "cloud_casb_active": True,          # T1567
    "air_gapped_storage": False,        # T1490 (VULNERABILITY)
    "nids_dns_filtering": True,         # T1071 
    "pam_ad_monitoring": False          # T1098 (VULNERABILITY)
}

@app.route('/api/audit/controls', methods=['GET'])
def get_all_controls():
    return jsonify({
        "status": "success",
        "enterprise_name": "Igbabs Corp",
        "active_controls": network_controls
    })

@app.route('/api/audit/control/<control_name>', methods=['GET'])
def check_specific_control(control_name):
    if control_name in network_controls:
        is_active = network_controls[control_name]
        return jsonify({"control": control_name, "is_active": is_active})
    else:
        return jsonify({"error": "Control not found"}), 404

if __name__ == '__main__':
    print("🏢 Booting up Virtual Enterprise Network on Port 5000...")
    print("📡 Ready to receive automated compliance audits...")
    app.run(port=5000, debug=True)