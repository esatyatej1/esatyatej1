<p align="center">
  <img src="assets/banner.svg" alt="Satya Tej Enumula: Head of SOC and Cybersecurity Architect" width="100%">
</p>

<p align="center">
  <a href="https://esatyatej1.github.io/SatyaEnumula_Portfolio/"><img src="https://img.shields.io/badge/Portfolio-0a1830?style=for-the-badge&logo=githubpages&logoColor=00e5ff" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/satya-tej-enumula/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="https://github.com/esatyatej1/socpilot-mcp"><img src="https://img.shields.io/badge/Featured-SOCPilot%20MCP-8A2BE2?style=for-the-badge&logo=shield&logoColor=white" alt="Featured: SOCPilot MCP"></a>
  <a href="https://github.com/esatyatej1/SysPulse-Taskbar-Monitor"><img src="https://img.shields.io/badge/New-SysPulse%20for%20Windows%2011-0078D4?style=for-the-badge" alt="New: SysPulse for Windows 11"></a>
</p>

## 👋 About me

I run security operations for a living: 24/7 monitoring, detection engineering, incident response and the metrics that prove a SOC is working. Before security I spent years in IT infrastructure, so I tend to look at an alert and also see the servers, networks and people behind it.

On GitHub I build the tools I wish my analysts had: **AI agents that do Tier-2 triage, automation that kills repetitive work, and dashboards that turn SOC data into decisions.** I have also built connectors for [240+ security tools](#-243-security-connectors-and-counting), from QRadar and Splunk to CrowdStrike, Palo Alto and Wiz. Off the clock I ship apps, sites and the odd experiment.

```yaml
whoami:
  role:        Head of SOC · Cybersecurity Architect
  based_in:    Hyderabad, India
  experience:  6+ years IT infrastructure · 3+ years leading security operations
  siem:        [IBM QRadar, Splunk, Microsoft Sentinel, ArcSight]
  soar:        [Cortex XSOAR, custom Python playbooks]
  vuln_mgmt:   [Nessus, Qualys, Rapid7]
  frameworks:  [MITRE ATT&CK, NIST 800-53, CIS, ISO 27001]
  integrations: 240+ security tool connectors built and tested (SIEM, SOAR, EDR, cloud, AppSec...)
  right_now:   making AI assistants genuinely useful to SOC analysts (MCP, agents, LLM triage)
  languages:   [English, Telugu, Hindi]
```

---

## ⭐ Featured: SOCPilot MCP

<table>
<tr>
<td width="62%" valign="top">

### [🛰️ socpilot-mcp](https://github.com/esatyatej1/socpilot-mcp)

**Turns Claude, Cursor, VS Code Copilot or any MCP client into a Tier-2 SOC analyst.**

Paste an alert, a phishing email or a scanner export into your AI chat. SOCPilot extracts every indicator, checks them against **16 intelligence sources in parallel**, maps the behaviour to **MITRE ATT&CK**, ranks CVEs by real-world risk (**CISA KEV + EPSS**) and tells you what to do next, with the evidence for every claim.

- 🔎 9 tools: IOC investigation, CVE prioritisation, ATT&CK lookup, domain recon and more
- 🧠 4 built-in analyst workflows: alert triage, phishing analysis, patch planning, threat hunting (SPL, KQL, Elastic)
- 🔑 **Works with zero API keys**; free VirusTotal, AbuseIPDB and abuse.ch keys make it sharper

</td>
<td width="38%" valign="top">

**Try it in Claude Code**

```bash
claude mcp add socpilot -- uvx \
  --from git+https://github.com/esatyatej1/socpilot-mcp \
  socpilot-mcp
```

<p>
<img src="https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/MCP-server-8A2BE2" alt="MCP">
<img src="https://img.shields.io/badge/license-MIT-green" alt="MIT">
</p>

</td>
</tr>
</table>

---

## 📊 New: SysPulse for Windows 11

<a href="https://github.com/esatyatej1/SysPulse-Taskbar-Monitor"><img src="https://raw.githubusercontent.com/esatyatej1/SysPulse-Taskbar-Monitor/main/docs/demo.webp" alt="SysPulse showing network speed, CPU, GPU and RAM in the Windows 11 taskbar" width="100%"></a>

**[SysPulse](https://github.com/esatyatej1/SysPulse-Taskbar-Monitor) puts live CPU, GPU, RAM, network speed and GPU temperature right in the Windows 11 taskbar.** Free and open source, built the way I'd want any tool on my own network to be built:

- 🔒 **No admin rights, no driver, no telemetry.** It makes no network connections at all
- ✅ **Releases you can verify:** built in public by GitHub Actions, with checksums and build attestations
- 🪶 **84 KB**, installed in two clicks

**[⬇️ Download for Windows 11](https://github.com/esatyatej1/SysPulse-Taskbar-Monitor/releases/latest/download/SysPulseSetup.exe)** · [Website](https://esatyatej1.github.io/SysPulse-Taskbar-Monitor/) · [Source code](https://github.com/esatyatej1/SysPulse-Taskbar-Monitor)

---

## 🛡️ Security projects

| | Project | What it does | Built with |
|:-:|---|---|---|
| ✅ | **[Security-Checklist-Pro](https://github.com/esatyatej1/Security-Checklist-Pro)** | Interactive hardening tracker for **CIS, NIST and ISO** controls. Gamified audits, live security score, saves locally, no backend. | JavaScript |
| 📈 | **[SOC-Incident-KPI-Dashboard-Generator](https://github.com/esatyatej1/SOC-Incident-KPI-Dashboard-Generator)** | Computes the numbers SOC leadership gets asked for: **MTTD, MTTR, SLA compliance** and analyst performance. | JavaScript |
| 🌐 | **[Live-Website-Security-Uptime-Monitoring-Engine](https://github.com/esatyatej1/Live-Website-Security-Uptime-Monitoring-Engine)** | Watches uptime, response time, **SSL certificate expiry** and **security headers**, with alerts and dashboard-ready output. | JavaScript |
| 📚 | **[SOC-Knowledge-Hub](https://github.com/esatyatej1/SOC-Knowledge-Hub-The-Modern-Living-Knowledge-Base-for-Security-Operations)** | A living knowledge base for **detection engineering, threat intel, incident response** and analyst learning paths. | Markdown |
| 🖥️ | **[X-A.R.V.I.S](https://github.com/esatyatej1/X-A.R.V.i.S-Website)** | Product site for a unified security-operations platform: 11 modules and 12 engines in one place, with an interactive tour and feature explorer. | HTML · CSS · JS |

## 🚀 Other builds

| | Project | What it does | Built with |
|:-:|---|---|---|
| 💳 | **[FinDuo](https://github.com/esatyatej1/FinDuo)** | Personal and couples finance platform: accounts, cards, EMIs, budgets, deduplicated bulk imports and an **AI finance assistant**. | Flutter · FastAPI · PostgreSQL |
| 💹 | **[Finance-Pro](https://github.com/esatyatej1/Finance-Pro)** | AI wealth mentor that adapts its advice to each stage of life. | React · TypeScript · FastAPI · Groq |
| 🩺 | **[Skin-AI-Lab](https://github.com/esatyatej1/Skin-AI-Lab)** | **DCGAN** that generates synthetic skin-lesion images, then measures how they change a cancer classifier's accuracy. Flask dashboard included. | Python · TensorFlow · Flask |
| 🤖 | **[LinkedIn-Free-Auto-Poster](https://github.com/esatyatej1/LinkedIn-Free-Auto-Poster)** | Hands-off LinkedIn posting: Gemini makes the visuals, Cerebras writes the copy. | Python |
| 🧪 | **[Overdose](https://github.com/esatyatej1/Overdose)** | Ordering system for a drink lab: storefront, live kitchen ticket board and admin console with revenue KPIs. | JavaScript · Firebase |
| ⚡ | **[Smart-File-Renamer](https://github.com/esatyatej1/Smart-File-Renamer)** | Portable Windows tool for mass-renaming files, with type filters and recursive scanning. No install. | Batch |
| 🦅 | **[Garuda-360](https://github.com/esatyatej1/Garuda-360)** | Home of Garuda 360, an educational channel: cinematic visuals, fact-checked stories, zero hype. | HTML · CSS |

---

## 🧰 Tech I work with

<p>
  <img src="https://skillicons.dev/icons?i=python,js,ts,dart,flutter,react,fastapi,flask,html,css&theme=dark" alt="Languages and frameworks"><br>
  <img src="https://skillicons.dev/icons?i=postgres,mysql,firebase,azure,aws,linux,git,github,tensorflow&theme=dark" alt="Platforms and tools">
</p>

**Security stack:**
![QRadar](https://img.shields.io/badge/IBM%20QRadar-052FAD?style=flat-square)
![Splunk](https://img.shields.io/badge/Splunk-000000?style=flat-square&logo=splunk&logoColor=white)
![Sentinel](https://img.shields.io/badge/Microsoft%20Sentinel-0078D4?style=flat-square)
![XSOAR](https://img.shields.io/badge/Cortex%20XSOAR-FA582D?style=flat-square&logo=paloaltonetworks&logoColor=white)
![MITRE ATT&CK](https://img.shields.io/badge/MITRE%20ATT%26CK-C8102E?style=flat-square)
![Nessus](https://img.shields.io/badge/Nessus-00C176?style=flat-square)
![Qualys](https://img.shields.io/badge/Qualys-ED2E26?style=flat-square&logo=qualys&logoColor=white)
![VirusTotal](https://img.shields.io/badge/VirusTotal-394EFF?style=flat-square&logo=virustotal&logoColor=white)
![Fortinet](https://img.shields.io/badge/Fortinet-EE3124?style=flat-square&logo=fortinet&logoColor=white)

**AI tooling:**
![Claude](https://img.shields.io/badge/Claude-D97757?style=flat-square&logo=anthropic&logoColor=white)
![MCP](https://img.shields.io/badge/Model%20Context%20Protocol-8A2BE2?style=flat-square)
![Gemini](https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036?style=flat-square)
![Cerebras](https://img.shields.io/badge/Cerebras-FF6B00?style=flat-square)

---

<!-- CONNECTORS:START (generated by tools/build_connectors.py, edit the list there) -->
## 🔌 243 security connectors and counting

A big part of my work is **integrations**: building, testing and validating connectors that pull data out of security tools and push actions back into them, mapped against NIST 800-53 along the way. These are the platforms I have built or worked on connectors for.

<p align="center">
  <img src="assets/connectors.svg" alt="243 security tool connectors across 17 categories" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Splunk-000000?style=for-the-badge&logo=splunk&logoColor=white" alt="Splunk">
  <img src="https://img.shields.io/badge/IBM%20QRadar-052FAD?style=for-the-badge" alt="IBM QRadar">
  <img src="https://img.shields.io/badge/Microsoft%20Sentinel-0078D4?style=for-the-badge" alt="Microsoft Sentinel">
  <img src="https://img.shields.io/badge/CrowdStrike-E01F3D?style=for-the-badge" alt="CrowdStrike">
  <img src="https://img.shields.io/badge/Palo%20Alto%20Networks-FA582D?style=for-the-badge&logo=paloaltonetworks&logoColor=white" alt="Palo Alto Networks">
  <img src="https://img.shields.io/badge/Fortinet-EE3124?style=for-the-badge&logo=fortinet&logoColor=white" alt="Fortinet">
  <img src="https://img.shields.io/badge/Cisco-1BA0D7?style=for-the-badge&logo=cisco&logoColor=white" alt="Cisco">
  <img src="https://img.shields.io/badge/Cloudflare-F38020?style=for-the-badge&logo=cloudflare&logoColor=white" alt="Cloudflare">
  <img src="https://img.shields.io/badge/Elastic-005571?style=for-the-badge&logo=elastic&logoColor=white" alt="Elastic">
  <img src="https://img.shields.io/badge/SentinelOne-6B2FBA?style=for-the-badge" alt="SentinelOne">
  <img src="https://img.shields.io/badge/Zscaler-236BF5?style=for-the-badge" alt="Zscaler">
  <img src="https://img.shields.io/badge/Qualys-ED2E26?style=for-the-badge&logo=qualys&logoColor=white" alt="Qualys">
  <img src="https://img.shields.io/badge/Tenable-00A1E0?style=for-the-badge" alt="Tenable">
  <img src="https://img.shields.io/badge/Snyk-4C4A73?style=for-the-badge&logo=snyk&logoColor=white" alt="Snyk">
  <img src="https://img.shields.io/badge/Burp%20Suite-FF6633?style=for-the-badge&logo=burpsuite&logoColor=white" alt="Burp Suite">
  <img src="https://img.shields.io/badge/VirusTotal-394EFF?style=for-the-badge&logo=virustotal&logoColor=white" alt="VirusTotal">
  <img src="https://img.shields.io/badge/Trend%20Micro-D71921?style=for-the-badge&logo=trendmicro&logoColor=white" alt="Trend Micro">
  <img src="https://img.shields.io/badge/Akamai-0096D6?style=for-the-badge&logo=akamai&logoColor=white" alt="Akamai">
  <img src="https://img.shields.io/badge/F5-E4002B?style=for-the-badge&logo=f5&logoColor=white" alt="F5">
  <img src="https://img.shields.io/badge/Google%20Cloud-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white" alt="Google Cloud">
  <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge" alt="AWS">
  <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white" alt="Kubernetes">
  <img src="https://img.shields.io/badge/Datadog-632CA6?style=for-the-badge&logo=datadog&logoColor=white" alt="Datadog">
  <img src="https://img.shields.io/badge/ServiceNow-62D84E?style=for-the-badge" alt="ServiceNow">
  <img src="https://img.shields.io/badge/Veeam-00B336?style=for-the-badge&logo=veeam&logoColor=white" alt="Veeam">
  <img src="https://img.shields.io/badge/Wireshark-1679A7?style=for-the-badge&logo=wireshark&logoColor=white" alt="Wireshark">
</p>

<details>
<summary><b>See all 243 connectors by category</b></summary>
<br>

| Category | Connectors |
|---|---|
| **SIEM &amp; log analytics** (19) | IBM QRadar · Splunk SIEM (on-prem) · Splunk (SaaS) · Microsoft Sentinel · ArcSight · Micro Focus · Elastic · LogRhythm · Rapid7 InsightIDR · SentinelOne AI SIEM · Sumo Logic · Graylog · Gravwell · Logsign · Logz.io · Stellar Cyber · Trellix Helix · Wazuh (cloud & on-prem) · GoAccess |
| **SOAR, ITSM &amp; case management** (11) | Cortex XSOAR · Splunk SOAR · IBM SOAR · FortiSOAR · Shuffle · TheHive · ServiceNow · BMC Helix Remedyforce · Zendesk · IT Glue · All Quiet |
| **EDR, XDR &amp; antivirus** (26) | CrowdStrike Falcon EDR · Microsoft Defender for Endpoint · SentinelOne · Sophos EDR · Symantec EDR · Trellix EDR · Trellix XDR · Trellix ePO · Trellix Insights · Trend Micro Apex One · Trend Micro Deep Security · Trend Micro XDR · Taegis XDR · Check Point EDR · Huntress EDR · WatchGuard EDR · ESET PROTECT Advanced · Bitdefender · Kaspersky · Malwarebytes · OpenText Core Endpoint Protection · FireEye · FireEye HX · LimaCharlie · Tanium · ClamAV |
| **Firewalls, NAC &amp; network security** (27) | Palo Alto Networks · Check Point Firewall · Check Point Management Server · Cisco ASA · Cisco ASE · Cisco Firepower (FMC) · Cisco Firepower (FW) · Cisco Firewall · Cisco ISE · Cisco Meraki · Cisco Meraki Dashboard · Cisco Meraki SD-WAN · Meraki Security · FortiGate · Fortinet Firewall · FortiMonitor · FortiNAC · Sophos Firewall · WatchGuard · WatchGuard Cloud · Forcepoint · Forescout · Aruba ClearPass · Radware · Tufin · F5 · Citrix NetScaler (LB + WAF) |
| **Network detection &amp; analysis** (7) | Snort · Suricata · Zeek · Wireshark · WireX Systems · Nmap · runZero |
| **Zero trust, SASE &amp; identity** (13) | Zscaler ZIA · Netskope · Cisco SSE / SASE · Cisco Umbrella · Cloudflare ZTNA · CloudConnexa · StrongDM · LayerX Security · Microsoft Active Directory · Microsoft MFA · HashiCorp · Securden · Gemalto |
| **WAF &amp; API security** (12) | Akamai WAF · Akamai Noname · Cloudflare WAF · Cloudflare API Shield · Azure WAF · Imperva WAF · Imperva SaaS WAF · FortiWeb · Traceable · AWS / Oracle API Gateway · MuleSoft · Postman |
| **Application security &amp; DevSecOps** (25) | Burp Suite · Acunetix · Veracode (SAST / binary) · HCL AppScan · Rapid7 InsightAppSec · Contrast Security · Snyk · Snyk Code · Kiuwan · Klocwork · Bearer · Bandit · Safety · MobSF · AppSweep · StackHawk · Detectify · Intruder · Wapiti · Rapid Scan · Terrascan · Metasploit · Jenkins · JFrog · Microsoft DevOps |
| **Vulnerability, patch &amp; attack surface** (19) | Nessus · Tenable.io · Qualys VMDR · Qualys Patch Management · Rapid7 Nexpose (on-prem) · Rapid7 InsightVM (cloud) · Tripwire IP360 · Microsoft VM · Tanium Patch Management · SAP Patch Management · Ivanti · CyCognito · FireCompass · BinaryEdge · Coalition Control · RiskXchange · ThreatMate · EnginSight · Lynis |
| **Threat intelligence &amp; enrichment** (11) | VirusTotal · AlienVault OTX · MISP · SOCRadar · MalwareBazaar · Criminal IP · IPQualityScore · APIVoid · IPVoid · Trellix IVX Cloud · YARA |
| **Email security &amp; awareness** (8) | Abnormal Security · Proofpoint · Mimecast · Sublime Security · PowerDMARC · KnowBe4 · PhishRod · ThreatCop |
| **Cloud, infrastructure &amp; observability** (16) | AWS · Microsoft Azure · Google Cloud · Oracle Cloud (OCI, ERP, HRMS) · Microsoft Defender for Cloud · Wiz · Google Workspace · Kubernetes · Docker Swarm · VMware · Nutanix · Chef Automate · Datadog · Grafana · SolarWinds Observability (on-prem) · SolarWinds Observability (SaaS) |
| **Data security, DLP, FIM &amp; GRC** (18) | Microsoft Purview · Symantec DLP · Trellix DLP · Varonis · IBM Guardium · Imperva Data Security · Entrust DB Encryption · Thales DB Encryption · Symmetry DataGuard · CrowdStrike FIM · Qualys FIM · CimTrak · Netwrix Change Tracker · OneTrust · RSA Archer · Workiva · Informatica · FileCloud |
| **Backup &amp; recovery** (5) | Veeam · Rubrik · Commvault · Veritas · Veritas NetBackup |
| **Endpoint &amp; device management** (3) | Microsoft Intune · Kandji · AirWatch |
| **ManageEngine suite** (22) | AD360 · ADManager Plus · Applications Manager · CloudDNS · Endpoint Central (cloud) · Endpoint Central (on-prem) · EventLog Analyzer · Firewall Analyzer · Key Manager Plus · Log360 · Log360 Cloud · MDM · Network Configuration Manager · OpManager · OpManager (on-prem) · Password Manager Pro · Patch Manager · Patch Manager Plus (on-prem) · SCCM (on-prem & SaaS) · ServiceDesk Plus · Site24x7 · Vulnerability Manager Plus |
| **Forensics** (1) | Autopsy |

</details>
<!-- CONNECTORS:END -->

---

## 🤝 Let's talk

I'm happy to talk about **SOC automation, detection engineering, AI in security operations** or anything I've built here. Issues and PRs on any repo are welcome; if SOCPilot saves you time, a ⭐ helps others find it.

<p align="center">
  <a href="https://www.linkedin.com/in/satya-tej-enumula/">LinkedIn</a> ·
  <a href="https://esatyatej1.github.io/SatyaEnumula_Portfolio/">Portfolio</a> ·
  <a href="https://github.com/esatyatej1?tab=repositories">All repositories</a>
</p>
