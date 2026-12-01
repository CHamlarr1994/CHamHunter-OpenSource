"""Point d'entree en ligne de commande de CHamHunter 0.1."""

from __future__ import annotations

import argparse
from pathlib import Path

from chamhunter import AnalysisResult, analyze_job


DEMO_JOB = """
Nous recherchons une personne maitrisant Python, SQL, Git et Docker.
Le travail en equipe et une bonne communication sont importants.
"""

DEMO_CV = """
Developpeuse Python avec experience SQL et Git.
J'apprecie la collaboration et la communication avec les equipes metier.
"""


def _read_text(path: str | None, fallback: str) -> str:
    return Path(path).read_text(encoding="utf-8") if path else fallback


def _format_list(values: tuple[str, ...]) -> str:
    return ", ".join(values) if values else "Aucune"


def display_result(result: AnalysisResult) -> None:
    print("\n=== Analyse CHamHunter 0.1 ===")
    print(f"Score indicatif : {result.score} %")
    print(f"Recherchees     : {_format_list(result.required_skills)}")
    print(f"Correspondantes : {_format_list(result.matched_skills)}")
    print(f"A developper    : {_format_list(result.missing_skills)}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Compare les competences d'une offre et d'un CV."
    )
    parser.add_argument("--offre", help="Chemin d'un fichier texte contenant l'offre")
    parser.add_argument("--cv", help="Chemin d'un fichier texte contenant le CV")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    job_text = _read_text(args.offre, DEMO_JOB)
    cv_text = _read_text(args.cv, DEMO_CV)
    display_result(analyze_job(job_text, cv_text))


if __name__ == "__main__":
    main()

