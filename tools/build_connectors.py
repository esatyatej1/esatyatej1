"""Generates assets/connectors.svg and the connectors section of README.md.

Edit CATEGORIES below, then run:  python tools/build_connectors.py
The README section between the CONNECTORS:START / CONNECTORS:END markers is replaced.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent

CATEGORIES = [
    ("SIEM & log analytics", "#00e5ff", [
        "IBM QRadar", "Splunk SIEM (on-prem)", "Splunk (SaaS)", "Microsoft Sentinel", "ArcSight", "Micro Focus",
        "Elastic", "LogRhythm", "Rapid7 InsightIDR", "SentinelOne AI SIEM", "Sumo Logic", "Graylog",
        "Gravwell", "Logsign", "Logz.io", "Stellar Cyber", "Trellix Helix", "Wazuh (cloud & on-prem)", "GoAccess",
    ]),
    ("SOAR, ITSM & case management", "#4f8cff", [
        "Cortex XSOAR", "Splunk SOAR", "IBM SOAR", "FortiSOAR", "Shuffle", "TheHive", "ServiceNow",
        "BMC Helix Remedyforce", "Zendesk", "IT Glue", "All Quiet",
    ]),
    ("EDR, XDR & antivirus", "#ff4d6d", [
        "CrowdStrike Falcon EDR", "Microsoft Defender for Endpoint", "SentinelOne", "Sophos EDR", "Symantec EDR",
        "Trellix EDR", "Trellix XDR", "Trellix ePO", "Trellix Insights", "Trend Micro Apex One",
        "Trend Micro Deep Security", "Trend Micro XDR", "Taegis XDR", "Check Point EDR", "Huntress EDR",
        "WatchGuard EDR", "ESET PROTECT Advanced", "Bitdefender", "Kaspersky", "Malwarebytes",
        "OpenText Core Endpoint Protection", "FireEye", "FireEye HX", "LimaCharlie", "Tanium", "ClamAV",
    ]),
    ("Firewalls, NAC & network security", "#ffb547", [
        "Palo Alto Networks", "Check Point Firewall", "Check Point Management Server", "Cisco ASA", "Cisco ASE",
        "Cisco Firepower (FMC)", "Cisco Firepower (FW)", "Cisco Firewall", "Cisco ISE", "Cisco Meraki",
        "Cisco Meraki Dashboard", "Cisco Meraki SD-WAN", "Meraki Security", "FortiGate", "Fortinet Firewall",
        "FortiMonitor", "FortiNAC", "Sophos Firewall", "WatchGuard", "WatchGuard Cloud", "Forcepoint",
        "Forescout", "Aruba ClearPass", "Radware", "Tufin", "F5", "Citrix NetScaler (LB + WAF)",
    ]),
    ("Network detection & analysis", "#3ddc97", [
        "Snort", "Suricata", "Zeek", "Wireshark", "WireX Systems", "Nmap", "runZero",
    ]),
    ("Zero trust, SASE & identity", "#b388ff", [
        "Zscaler ZIA", "Netskope", "Cisco SSE / SASE", "Cisco Umbrella", "Cloudflare ZTNA", "CloudConnexa",
        "StrongDM", "LayerX Security", "Microsoft Active Directory", "Microsoft MFA", "HashiCorp",
        "Securden", "Gemalto",
    ]),
    ("WAF & API security", "#00bfa5", [
        "Akamai WAF", "Akamai Noname", "Cloudflare WAF", "Cloudflare API Shield", "Azure WAF", "Imperva WAF",
        "Imperva SaaS WAF", "FortiWeb", "Traceable", "AWS / Oracle API Gateway", "MuleSoft", "Postman",
    ]),
    ("Application security & DevSecOps", "#f06292", [
        "Burp Suite", "Acunetix", "Veracode (SAST / binary)", "HCL AppScan", "Rapid7 InsightAppSec",
        "Contrast Security", "Snyk", "Snyk Code", "Kiuwan", "Klocwork", "Bearer", "Bandit", "Safety", "MobSF",
        "AppSweep", "StackHawk", "Detectify", "Intruder", "Wapiti", "Rapid Scan", "Terrascan", "Metasploit",
        "Jenkins", "JFrog", "Microsoft DevOps",
    ]),
    ("Vulnerability, patch & attack surface", "#ff8a65", [
        "Nessus", "Tenable.io", "Qualys VMDR", "Qualys Patch Management", "Rapid7 Nexpose (on-prem)",
        "Rapid7 InsightVM (cloud)", "Tripwire IP360", "Microsoft VM", "Tanium Patch Management",
        "SAP Patch Management", "Ivanti", "CyCognito", "FireCompass", "BinaryEdge", "Coalition Control",
        "RiskXchange", "ThreatMate", "EnginSight", "Lynis",
    ]),
    ("Threat intelligence & enrichment", "#64b5f6", [
        "VirusTotal", "AlienVault OTX", "MISP", "SOCRadar", "MalwareBazaar", "Criminal IP", "IPQualityScore",
        "APIVoid", "IPVoid", "Trellix IVX Cloud", "YARA",
    ]),
    ("Email security & awareness", "#ffd54f", [
        "Abnormal Security", "Proofpoint", "Mimecast", "Sublime Security", "PowerDMARC", "KnowBe4",
        "PhishRod", "ThreatCop",
    ]),
    ("Cloud, infrastructure & observability", "#4dd0e1", [
        "AWS", "Microsoft Azure", "Google Cloud", "Oracle Cloud (OCI, ERP, HRMS)", "Microsoft Defender for Cloud",
        "Wiz", "Google Workspace", "Kubernetes", "Docker Swarm", "VMware", "Nutanix", "Chef Automate",
        "Datadog", "Grafana", "SolarWinds Observability (on-prem)", "SolarWinds Observability (SaaS)",
    ]),
    ("Data security, DLP, FIM & GRC", "#aed581", [
        "Microsoft Purview", "Symantec DLP", "Trellix DLP", "Varonis", "IBM Guardium", "Imperva Data Security",
        "Entrust DB Encryption", "Thales DB Encryption", "Symmetry DataGuard", "CrowdStrike FIM", "Qualys FIM",
        "CimTrak", "Netwrix Change Tracker", "OneTrust", "RSA Archer", "Workiva", "Informatica", "FileCloud",
    ]),
    ("Backup & recovery", "#90a4ae", [
        "Veeam", "Rubrik", "Commvault", "Veritas", "Veritas NetBackup",
    ]),
    ("Endpoint & device management", "#ce93d8", [
        "Microsoft Intune", "Kandji", "AirWatch",
    ]),
    ("ManageEngine suite", "#ef5350", [
        "AD360", "ADManager Plus", "Applications Manager", "CloudDNS", "Endpoint Central (cloud)",
        "Endpoint Central (on-prem)", "EventLog Analyzer", "Firewall Analyzer", "Key Manager Plus", "Log360",
        "Log360 Cloud", "MDM", "Network Configuration Manager", "OpManager", "OpManager (on-prem)",
        "Password Manager Pro", "Patch Manager", "Patch Manager Plus (on-prem)", "SCCM (on-prem & SaaS)",
        "ServiceDesk Plus", "Site24x7", "Vulnerability Manager Plus",
    ]),
    ("Forensics", "#bcaaa4", [
        "Autopsy",
    ]),
]

# Featured row: (label, simple-icons slug or "", hex colour). Slugs checked to render on shields.io.
FEATURED = [
    ("Splunk", "splunk", "000000"), ("IBM QRadar", "", "052FAD"), ("Microsoft Sentinel", "", "0078D4"),
    ("CrowdStrike", "", "E01F3D"), ("Palo Alto Networks", "paloaltonetworks", "FA582D"),
    ("Fortinet", "fortinet", "EE3124"), ("Cisco", "cisco", "1BA0D7"), ("Cloudflare", "cloudflare", "F38020"),
    ("Elastic", "elastic", "005571"), ("SentinelOne", "", "6B2FBA"), ("Zscaler", "", "236BF5"),
    ("Qualys", "qualys", "ED2E26"), ("Tenable", "", "00A1E0"), ("Snyk", "snyk", "4C4A73"),
    ("Burp Suite", "burpsuite", "FF6633"), ("VirusTotal", "virustotal", "394EFF"),
    ("Trend Micro", "trendmicro", "D71921"), ("Akamai", "akamai", "0096D6"), ("F5", "f5", "E4002B"),
    ("Google Cloud", "googlecloud", "4285F4"), ("AWS", "", "232F3E"), ("Kubernetes", "kubernetes", "326CE5"),
    ("Datadog", "datadog", "632CA6"), ("ServiceNow", "", "62D84E"), ("Veeam", "veeam", "00B336"),
    ("Wireshark", "wireshark", "1679A7"),
]


def badge(label, slug, color):
    text = label.replace("-", "--").replace("_", "__").replace(" ", "%20")
    logo = f"&logo={slug}&logoColor=white" if slug else ""
    return f'<img src="https://img.shields.io/badge/{text}-{color}?style=for-the-badge{logo}" alt="{escape(label)}">'


def build_svg(total):
    cats = sorted(CATEGORIES, key=lambda c: -len(c[2]))
    w, row_h, top = 1200, 30, 150
    h = top + row_h * ((len(cats) + 1) // 2) + 40
    biggest = max(len(c[2]) for c in cats)
    col_w, bar_max = 560, 210
    parts = []
    for i, (name, colour, items) in enumerate(cats):
        col, row = i % 2, i // 2
        x = 40 + col * (col_w + 40)
        y = top + row * row_h
        bw = max(6, round(bar_max * len(items) / biggest))
        delay = f"{0.08 * i:.2f}s"
        parts.append(
            f'<text x="{x}" y="{y + 15}" class="cat">{escape(name)}</text>'
            f'<rect x="{x + 290}" y="{y + 3}" width="{bar_max}" height="14" rx="7" fill="#12243d"/>'
            f'<rect class="bar" style="animation-delay:{delay}" x="{x + 290}" y="{y + 3}" width="{bw}" height="14" rx="7" fill="{colour}"/>'
            f'<text x="{x + 290 + bar_max + 14}" y="{y + 15}" class="num">{len(items)}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{total} security tool connectors built across {len(CATEGORIES)} categories">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#050b16"/><stop offset="1" stop-color="#0a1830"/></linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#00e5ff"/><stop offset="1" stop-color="#4f8cff"/></linearGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#1d3a5c" stroke-width="0.6" opacity="0.5"/></pattern>
    <style>
      .big {{ font: 800 64px 'Segoe UI', Inter, Arial, sans-serif; fill: url(#accent); }}
      .head {{ font: 700 26px 'Segoe UI', Inter, Arial, sans-serif; fill: #ffffff; }}
      .sub {{ font: 400 16px 'Segoe UI', Inter, Arial, sans-serif; fill: #9fb3c8; }}
      .cat {{ font: 500 15px 'Segoe UI', Inter, Arial, sans-serif; fill: #d6e2ef; }}
      .num {{ font: 700 15px 'Cascadia Code', Consolas, monospace; fill: #ffffff; }}
      .bar {{ transform-box: fill-box; transform-origin: left; animation: grow 1.4s cubic-bezier(.2,.8,.2,1) both; }}
      @keyframes grow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
    </style>
    <clipPath id="frame"><rect width="{w}" height="{h}" rx="18"/></clipPath>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
    <rect width="{w}" height="{h}" fill="url(#grid)"/>
    <text x="40" y="96" class="big">{total}</text>
    <text x="{40 + 40 * len(str(total)) + 24}" y="70" class="head">security tool connectors built &amp; tested</text>
    <text x="{40 + 40 * len(str(total)) + 24}" y="98" class="sub">SIEM · SOAR · EDR/XDR · firewalls · cloud · AppSec · vulnerability · threat intel · identity · data security</text>
    <line x1="40" y1="124" x2="{w - 40}" y2="124" stroke="#1d3a5c" stroke-width="1.5"/>
    {"".join(parts)}
    <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="17" fill="none" stroke="#1d3a5c" stroke-width="2"/>
  </g>
</svg>
'''


def build_markdown(total):
    rows = "\n".join(
        f"| **{escape(name)}** ({len(items)}) | {' · '.join(items)} |" for name, _, items in CATEGORIES
    )
    featured = "\n".join("  " + badge(*f) for f in FEATURED)
    return f'''<!-- CONNECTORS:START (generated by tools/build_connectors.py, edit the list there) -->
## 🔌 {total} security connectors and counting

A big part of my work is **integrations**: building, testing and validating connectors that pull data out of security tools and push actions back into them, mapped against NIST 800-53 along the way. These are the platforms I have built or worked on connectors for.

<p align="center">
  <img src="assets/connectors.svg" alt="{total} security tool connectors across {len(CATEGORIES)} categories" width="100%">
</p>

<p align="center">
{featured}
</p>

<details>
<summary><b>See all {total} connectors by category</b></summary>
<br>

| Category | Connectors |
|---|---|
{rows}

</details>
<!-- CONNECTORS:END -->'''


def main():
    names = [n for _, _, items in CATEGORIES for n in items]
    dupes = {n for n in names if names.count(n) > 1}
    assert not dupes, f"duplicates: {dupes}"
    total = len(names)
    (ROOT / "assets" / "connectors.svg").write_text(build_svg(total), encoding="utf-8")
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    section = build_markdown(total)
    start, end = "<!-- CONNECTORS:START", "<!-- CONNECTORS:END -->"
    if start in text:
        a = text.index(start)
        b = text.index(end) + len(end)
        text = text[:a] + section + text[b:]
    else:
        anchor = "## 🤝 Let's talk"
        text = text.replace(anchor, section + "\n\n---\n\n" + anchor)
    readme.write_text(text, encoding="utf-8")
    print(f"{total} connectors in {len(CATEGORIES)} categories")


if __name__ == "__main__":
    main()
