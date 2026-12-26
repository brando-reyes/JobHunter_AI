
from flask import Flask, render_template, request

from service.analyzer import analyze_job
from service.scraper import get_jobs
from service.stats import count_skills
from db.database import init_db

app = Flask(__name__)

init_db()

CYBERSECURITY_SKILLS = {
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
    "active directory",
    "network security",
    "nmap",
    "nessus",
    "burp suite",
    "metasploit",
    "splunk",
    "wazuh",
    "snort",
    "suricata",
    "wireshark",
    "firewall",
    "tcp/ip",
}


@app.route("/", methods=["GET", "POST"])
def index():
    skills = []
    cybersecurity_skills = []
    general_skills = []

    if request.method == "POST":
        description = request.form.get("description", "").strip()

        skills = analyze_job(description)

        cybersecurity_skills = [
            skill for skill in skills
            if skill in CYBERSECURITY_SKILLS
        ]

        general_skills = [
            skill for skill in skills
            if skill not in CYBERSECURITY_SKILLS
        ]

    jobs = get_jobs()
    top_skills = count_skills(jobs)

    return render_template(
        "index.html",
        skills=skills,
        cybersecurity_skills=cybersecurity_skills,
        general_skills=general_skills,
        jobs=jobs,
        top_skills=top_skills
    )


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
