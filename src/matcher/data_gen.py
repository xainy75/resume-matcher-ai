
from __future__ import annotations

import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
OUTPUT_DIR = BASE_DIR / "data" / "synthetic"

SEED = 42
REFERENCE_DATE = datetime(2026, 12, 31, tzinfo=timezone.utc)

SKILL_VARIANTS = {
    "Python": ["Python", "python ", "PYTHON", "py"],
    "SQL": ["SQL", "sql ", "Sql"],
    "Excel": ["Excel", "excel ", "MS Excel"],
    "Power BI": ["Power BI", "powerbi", "PowerBI"],
    "Machine Learning": ["Machine Learning", "machine learning", "ML"],
    "JavaScript": ["JavaScript", "javascript ", "JS"],
    "Node.js": ["Node.js", "NodeJS", "node js"],
    "React": ["React", "react ", "ReactJS"],
    "FastAPI": ["FastAPI", "fast api", "fastapi"],
    "Pandas": ["Pandas", "pandas ", "pd"],
    "Statistics": ["Statistics", "statistics ", "Stats"],
    "Git": ["Git", "git ", "GitHub"],
    "Tableau": ["Tableau", "tableau "],
    "AWS": ["AWS", "aws ", "Amazon Web Services"],
}

SKILL_POOL = list(SKILL_VARIANTS.keys())

JOB_TEMPLATES = [
    ("Data Analyst", ["Python", "SQL", "Excel"], ["Power BI", "Statistics"]),
    ("Junior Python Developer", ["Python", "Git"], ["FastAPI", "SQL"]),
    ("Machine Learning Engineer", ["Python", "Machine Learning"], ["Pandas", "Statistics"]),
    ("Business Analyst", ["Excel", "SQL"], ["Power BI", "Tableau"]),
    ("Frontend Developer", ["JavaScript", "React"], ["Git", "Node.js"]),
    ("Backend Developer", ["Python", "Node.js"], ["FastAPI", "SQL"]),
    ("BI Developer", ["SQL", "Power BI"], ["Excel", "Tableau"]),
    ("Data Science Intern", ["Python", "Statistics"], ["Pandas", "Machine Learning"]),
]

def random_timestamp(rng: random.Random, days_back: int) -> str:
    """Generate a deterministic UTC timestamp."""
    offset = rng.randint(0, days_back * 24 * 60 * 60)
    timestamp = REFERENCE_DATE - timedelta(seconds=offset)
    return timestamp.isoformat().replace("+00:00", "Z")

def generate_candidates(rng: random.Random) -> list[dict]:
    candidates = []

    cities = [
        "Multan", "Lahore", "Karachi", "Islamabad",
        "Faisalabad", "Rawalpindi", "Peshawar", "Quetta"
    ]

    for i in range(1, 301):
        # Include both fresh graduates and experienced candidates.
        years_exp = (
            rng.choices([0, 1, 2, 3, 4, 5, 6, 7, 8],
                        weights=[30, 20, 15, 12, 8, 6, 4, 3, 2])[0]
        )

        skill_count = rng.randint(1, 2) if years_exp == 0 else rng.randint(2, 7)
        selected_skills = rng.sample(SKILL_POOL, skill_count)

        raw_skills = [
            rng.choice(SKILL_VARIANTS[skill])
            for skill in selected_skills
        ]

        # Some profiles have missing or incomplete skill information.
        if rng.random() < 0.12:
            raw_skills = raw_skills[:1]

        resume_text = (
            f"Candidate profile {i}. "
            f"Experience: {years_exp} years. "
            f"Skills: {', '.join(raw_skills)}. "
            f"Interested in professional development and technology."
        )

        candidates.append({
            "candidate_id": f"CAND-{i:04d}",
            "city": rng.choice(cities),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": resume_text,
        })

    return candidates

def generate_jobs(rng: random.Random) -> list[dict]:
    jobs = []

    for i in range(1, 61):
        title, required, preferred = rng.choice(JOB_TEMPLATES)

        # Introduce inconsistent skill naming in job requirements too.
        required_skills = [
            rng.choice(SKILL_VARIANTS[skill])
            for skill in required
        ]

        preferred_skills = [
            rng.choice(SKILL_VARIANTS[skill])
            for skill in preferred
        ]

        jobs.append({
            "job_id": f"JOB-{i:04d}",
            "title": title,
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": random_timestamp(rng, 180),
        })

    return jobs

def generate_outcomes(
    rng: random.Random,
    candidates: list[dict],
    jobs: list[dict],
) -> list[dict]:
    outcomes = []

    # Unique candidate-job combinations.
    all_pairs = [
        (candidate, job)
        for candidate in candidates
        for job in jobs
    ]

    selected_pairs = rng.sample(all_pairs, 1200)

    for candidate, job in selected_pairs:
        candidate_skills = set(candidate["raw_skills"])
        required_skills = set(job["required_skills"])
        preferred_skills = set(job["preferred_skills"])

        # Simple synthetic outcome logic.
        required_match = len(candidate_skills & required_skills)
        preferred_match = len(candidate_skills & preferred_skills)

        score = (
            required_match * 0.35
            + preferred_match * 0.15
            + min(candidate["years_exp"], 5) * 0.05
        )

        probability = min(0.85, max(0.05, 0.15 + score))
        shortlisted = int(rng.random() < probability)

        outcomes.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": random_timestamp(rng, 180),
            "shortlisted": shortlisted,
        })

    return outcomes

def save_jsonl(records: list[dict], filepath: Path) -> None:
    """Save records in deterministic JSON Lines format."""
    filepath.parent.mkdir(parents=True, exist_ok=True)

    with filepath.open("w", encoding="utf-8", newline="\n") as file:
        for record in records:
            line = json.dumps(
                record,
                ensure_ascii=False,
                sort_keys=True,
                separators=(",", ":"),
            )
            file.write(line + "\n")

def generate_dataset(
    seed: int = SEED,
    output_dir: Path = OUTPUT_DIR,
) -> dict:
    """Generate all datasets using a local seeded RNG."""
    rng = random.Random(seed)

    candidates = generate_candidates(rng)
    jobs = generate_jobs(rng)
    outcomes = generate_outcomes(rng, candidates, jobs)

    save_jsonl(candidates, output_dir / "candidates.jsonl")
    save_jsonl(jobs, output_dir / "jobs.jsonl")
    save_jsonl(outcomes, output_dir / "outcomes.jsonl")

    return {
        "candidates": len(candidates),
        "jobs": len(jobs),
        "outcomes": len(outcomes),
        "output_directory": str(output_dir),
        "seed": seed,
    }

if __name__ == "__main__":
    result = generate_dataset()

    print("\nSynthetic dataset generated successfully!")
    for key, value in result.items():
        print(f"{key}: {value}")


