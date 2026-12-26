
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

    # Obtener ofertas una sola vez por petición.
    jobs = get_jobs(limit=100)

    # Estadísticas generales, sin aplicar filtros.
    top_skills = count_skills(jobs)

    # Leer filtros seleccionados.
    valid_categories = {"Todas", "Ciberseguridad", "General"}

    valid_experiences = {
        "Todas",
        "Junior",
        "Senior",
        "Sin experiencia",
        "Pasantía",
        "No especificado",
}

    valid_types = {"Todos", "Empleo", "Pasantía"}

    selected_category = request.args.get("category", "Todas")
    selected_experience = request.args.get("experience", "Todas")
    selected_type = request.args.get("opportunity_type", "Todos")

    if selected_category not in valid_categories:
        selected_category = "Todas"

    if selected_experience not in valid_experiences:
        selected_experience = "Todas"

    if selected_type not in valid_types:
        selected_type = "Todos"

    # Aplicar filtros.
    filtered_jobs = jobs

    if selected_category != "Todas":
        filtered_jobs = [
            job for job in filtered_jobs
            if job["category"] == selected_category
        ]

    if selected_experience != "Todas":
        filtered_jobs = [
            job for job in filtered_jobs
            if job["experience"] == selected_experience
        ]

    if selected_type != "Todos":
        filtered_jobs = [
            job for job in filtered_jobs
            if job["opportunity_type"] == selected_type
        ]

    return render_template(
        "index.html",
        skills=skills,
        cybersecurity_skills=cybersecurity_skills,
        general_skills=general_skills,
        jobs=filtered_jobs,
        top_skills=top_skills,
        selected_category=selected_category,
        selected_experience=selected_experience,
        selected_type=selected_type,
        total_jobs=len(jobs),
        filtered_count=len(filtered_jobs)
    )


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
