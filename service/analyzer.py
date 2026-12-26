
import re

SKILLS = [
    # Programming
    "python",
    "javascript",
    "bash",
    "powershell",

    # Backend and databases
    "flask",
    "django",
    "fastapi",
    "sql",
    "postgresql",
    "mysql",
    "mongodb",

    # Cloud and DevOps
    "docker",
    "kubernetes",
    "aws",
    "gcp",
    "azure",
    "git",
    "github",

    # Operating systems
    "linux",
    "ubuntu",
    "windows",
    "windows server",
    "active directory",

    # Networking
    "tcp/ip",
    "dns",
    "dhcp",
    "vpn",
    "firewall",
    "network security",
    "wireshark",

    # Cybersecurity
    "cybersecurity",
    "information security",
    "siem",
    "soc",
    "incident response",
    "threat intelligence",
    "vulnerability assessment",
    "penetration testing",
    "ethical hacking",
    "digital forensics",
    "malware analysis",

    # Security tools
    "nmap",
    "nessus",
    "burp suite",
    "metasploit",
    "splunk",
    "wazuh",
    "snort",
    "suricata",

    # APIs
    "api",
    "rest api",
    "graphql",
]


def analyze_job(description):
    if not isinstance(description, str) or not description.strip():
        return []

    text = description.lower()
    found_skills = []

    for skill in SKILLS:
        pattern = rf"(?<!\w){re.escape(skill)}(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    # Avoid duplicate API detection.
    if "rest api" in found_skills and "api" in found_skills:
        found_skills.remove("api")

    # Avoid duplicate SQL detection inside PostgreSQL.
    if "postgresql" in found_skills and "sql" in found_skills:
        found_skills.remove("sql")

    # Avoid duplicate Windows detection inside Windows Server.
    if "windows server" in found_skills and "windows" in found_skills:
        found_skills.remove("windows")

    return found_skills
