
import requests

from service.analyzer import analyze_job

REMOTEOK_URL = "https://remoteok.com/api"

HEADERS = {
    "User-Agent": "JobHunterAI/1.0 (personal portfolio project)"
}


def get_jobs(limit=20):
    try:
        response = requests.get(
            REMOTEOK_URL,
            headers=HEADERS,
            timeout=15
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

        title = job.get("position", "").strip()
        description = job.get("description", "")

        if not title:
            continue

        skills = analyze_job(f"{title} {description}")

        jobs.append({
            "title": title,
            "skills": skills
        })

        if len(jobs) >= limit:
            break

    return jobs
