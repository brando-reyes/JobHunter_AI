
import requests
import re

from urllib.parse import urljoin

from service.analyzer import analyze_job

REMOTEOK_URL = "https://remoteok.com/api"

HEADERS = {
    "User-Agent": "JobHunterAI/1.0 (personal portfolio project)"
}

CYBERSECURITY_KEYWORDS = [
    "cybersecurity",
    "cyber security",
    "information security",
    "infosec",
    "security analyst",
    "soc analyst",
    "security engineer",
    "security operations",
    "incident response",
    "vulnerability assessment",
    "penetration testing",
    "penetration tester",
    "ethical hacking",
    "digital forensics",
    "malware analysis",
    "network security",
    "application security",
    "cloud security",
    "threat intelligence",
    "siem",
    "wazuh",
    "splunk",
    "nessus",
    "burp suite",
    "nmap",
    "director of security",
    "security director",
    "chief information security officer",
    "information security officer",
    "ciso",
    "security operations center",
    "security operations",
    "security administrator",
    "security specialist",
    "security consultant",
    "security architect",
]

INTERNSHIP_KEYWORDS = [
    "intern",
    "internship",
    "interns",
    "pasantia",
    "pasantía",
]

NO_EXPERIENCE_KEYWORDS = [
    "no experience",
    "without experience",
    "entry level",
    "entry-level",
    "no prior experience",
    "sin experiencia",
]


JUNIOR_KEYWORDS = [
    "junior",
    "jr.",
    "trainee",
    "graduate",
    "entry level",
    "entry-level",
]

SENIOR_KEYWORDS = [
    "senior",
    "sr.",
    "lead",
    "principal",
    "staff engineer",
    "director",
    "head of",
]



def contains_keyword(text, keywords):
    for keyword in keywords:
        pattern = rf"(?<!\w){re.escape(keyword.lower())}(?!\w)"

        if re.search(pattern, text):
            return True

    return False


def classify_job(title, description, tags):
    title_text = title.lower()

    tags_text = " ".join(tags).lower()

    description_text = description.lower()

    # Clasificar el área usando principalmente el título y las etiquetas.
    classification_text = f"{title_text} {tags_text}"

    if contains_keyword(classification_text, CYBERSECURITY_KEYWORDS):
        category = "Ciberseguridad"
    else:
        category = "General"

    # Las pasantías deben estar identificadas en el título o las etiquetas.
    if contains_keyword(
        f"{title_text} {tags_text}",
        INTERNSHIP_KEYWORDS
    ):
        experience = "Pasantía"
        opportunity_type = "Pasantía"

    elif contains_keyword(
        f"{title_text} {description_text}",
        NO_EXPERIENCE_KEYWORDS
    ):
        experience = "Sin experiencia"
        opportunity_type = "Empleo"

    elif contains_keyword(title_text, SENIOR_KEYWORDS):
        experience = "Senior"
        opportunity_type = "Empleo"

    elif contains_keyword(title_text, JUNIOR_KEYWORDS):
        experience = "Junior"
        opportunity_type = "Empleo"

    else:
        experience = "No especificado"
        opportunity_type = "Empleo"

    return category, experience, opportunity_type


def get_jobs(limit=100):
    try:
        response = requests.get(
            REMOTEOK_URL,
            headers=HEADERS,
            timeout=20
        )
        response.raise_for_status()
        data = response.json()

    except requests.RequestException as error:
        print(f"Error al consultar RemoteOK: {error}")
        return []

    except ValueError as error:
        print(f"Error al interpretar la respuesta de RemoteOK: {error}")
        return []

    if not isinstance(data, list):
        print("RemoteOK devolvió un formato inesperado.")
        return []

    jobs = []

    for job in data[1:]:
        if not isinstance(job, dict):
            continue

        title = (job.get("position") or "").strip()
        description = job.get("description") or ""
        company = job.get("company") or "Empresa no especificada"
        location = job.get("location") or "Remoto"

        raw_tags = job.get("tags") or []
        tags = [
            str(tag).strip()
            for tag in raw_tags
            if tag
        ] if isinstance(raw_tags, list) else []

        if not title:
            continue

        skills = analyze_job(
            f"{title} {description} {' '.join(tags)}"
        )

        category, experience, opportunity_type = classify_job(
            title,
            description,
            tags
        )

        raw_url = job.get("url") or job.get("apply_url") or ""
        url = urljoin(REMOTEOK_URL, raw_url) if raw_url else ""

        jobs.append({
            "title": title,
            "company": company,
            "location": location,
            "tags": tags,
            "date": job.get("date", ""),
            "url": url,
            "skills": skills,
            "category": category,
            "experience": experience,
            "opportunity_type": opportunity_type,
        })

        if len(jobs) >= limit:
            break

    return jobs
