"""Analyse locale et explicable d'une offre d'emploi par rapport a un CV."""

from __future__ import annotations

from dataclasses import dataclass
import re
import unicodedata


# Chaque cle est le nom affiche. Les valeurs sont les formulations reconnues.
# Ce catalogue court est facile a relire et a enrichir au fil du projet.
SKILL_ALIASES: dict[str, tuple[str, ...]] = {
    "AWS": ("aws", "amazon web services"),
    "Azure": ("azure", "microsoft azure"),
    "Communication": ("communication", "communiquer"),
    "Docker": ("docker", "conteneurs"),
    "Excel": ("excel", "tableur"),
    "Git": ("git", "github", "gitlab"),
    "Guidewire ClaimCenter": ("guidewire", "claimcenter"),
    "HTML": ("html",),
    "Intelligence artificielle": ("intelligence artificielle", "artificial intelligence", "ia", "ai"),
    "Java": ("java",),
    "JavaScript": ("javascript", "js", "node.js", "nodejs"),
    "Jira": ("jira",),
    "Kubernetes": ("kubernetes", "k8s"),
    "Linux": ("linux",),
    "Luau": ("luau",),
    "LLM": ("llm", "large language model", "grands modeles de langage"),
    "Machine Learning": ("machine learning", "apprentissage automatique"),
    "NumPy": ("numpy",),
    "OpenCV": ("opencv",),
    "Power Automate": ("power automate",),
    "PowerApps": ("powerapps", "power apps"),
    "pandas": ("pandas",),
    "Pillow": ("pillow",),
    "Power BI": ("power bi", "powerbi"),
    "Python": ("python",),
    "PyTorch": ("pytorch",),
    "RAG": ("rag", "retrieval augmented generation", "lightrag"),
    "React": ("react", "react.js", "reactjs"),
    "Roblox Studio": ("roblox studio",),
    "scikit-learn": ("scikit-learn", "sklearn"),
    "SQL": ("sql", "postgresql", "mysql", "sqlite"),
    "Statistiques": ("statistiques", "statistique appliquee", "statistiques appliquees"),
    "Streamlit": ("streamlit",),
    "SharePoint": ("sharepoint",),
    "Traitement d'images": ("traitement d images", "computer vision", "vision par ordinateur"),
    "Travail en equipe": (
        "travail en equipe",
        "esprit d equipe",
        "equipe transversale",
        "collaboration",
    ),
}


@dataclass(frozen=True, slots=True)
class AnalysisResult:
    """Resultat structure d'une comparaison entre une offre et un CV."""

    required_skills: tuple[str, ...]
    matched_skills: tuple[str, ...]
    missing_skills: tuple[str, ...]
    score: int

    def as_dict(self) -> dict[str, object]:
        """Retourne une representation pratique pour une future interface."""

        return {
            "competences_recherchees": list(self.required_skills),
            "competences_correspondantes": list(self.matched_skills),
            "competences_a_developper": list(self.missing_skills),
            "score": self.score,
        }


def _normalize(text: str) -> str:
    """Met en minuscules, retire les accents et normalise la ponctuation."""

    decomposed = unicodedata.normalize("NFKD", text.casefold())
    without_accents = "".join(char for char in decomposed if not unicodedata.combining(char))
    return re.sub(r"[^a-z0-9+#.]+", " ", without_accents).strip()


def _contains_alias(normalized_text: str, alias: str) -> bool:
    """Cherche une formulation complete, sans confondre Java et JavaScript."""

    normalized_alias = _normalize(alias)
    pattern = rf"(?<![a-z0-9]){re.escape(normalized_alias)}(?![a-z0-9])"
    return re.search(pattern, normalized_text) is not None


def extract_skills(text: str) -> tuple[str, ...]:
    """Extrait les competences connues d'un texte, dans un ordre stable."""

    if not isinstance(text, str):
        raise TypeError("Le texte doit etre une chaine de caracteres.")

    normalized_text = _normalize(text)
    found = {
        skill
        for skill, aliases in SKILL_ALIASES.items()
        if any(_contains_alias(normalized_text, alias) for alias in aliases)
    }
    return tuple(sorted(found, key=str.casefold))


def analyze_job(job_text: str, cv_text: str) -> AnalysisResult:
    """Compare les competences detectees dans une offre et dans un CV.

    Le score indique le pourcentage de competences de l'offre qui apparaissent
    aussi dans le CV. Il ne mesure pas la valeur globale d'un candidat.
    """

    required = extract_skills(job_text)
    cv_skills = set(extract_skills(cv_text))
    matched = tuple(skill for skill in required if skill in cv_skills)
    missing = tuple(skill for skill in required if skill not in cv_skills)
    score = round(100 * len(matched) / len(required)) if required else 0

    return AnalysisResult(
        required_skills=required,
        matched_skills=matched,
        missing_skills=missing,
        score=score,
    )

