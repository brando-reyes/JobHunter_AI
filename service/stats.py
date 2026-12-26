
from collections import Counter


def count_skills(jobs, limit=10):
    skill_counter = Counter()

    for job in jobs:
        if not isinstance(job, dict):
            continue

        skills = job.get("skills", [])

        if not isinstance(skills, list):
            continue

        skill_counter.update(
            skill.lower()
            for skill in skills
            if isinstance(skill, str) and skill.strip()
        )

    return skill_counter.most_common(limit)
