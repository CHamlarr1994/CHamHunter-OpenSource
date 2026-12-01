import unittest

from chamhunter.analyzer import analyze_job, extract_skills


class ExtractSkillsTests(unittest.TestCase):
    def test_detects_guidewire_claimcenter(self) -> None:
        self.assertIn(
            "Guidewire ClaimCenter",
            extract_skills("Développeur Guidewire ClaimCenter avec Java"),
        )

    def test_extracts_aliases_accents_and_phrases(self) -> None:
        text = "Maîtrise de Python, PostgreSQL, k8s et esprit d'équipe."

        self.assertEqual(
            extract_skills(text),
            ("Kubernetes", "Python", "SQL", "Travail en equipe"),
        )

    def test_does_not_confuse_java_with_javascript(self) -> None:
        self.assertEqual(extract_skills("Développement JavaScript"), ("JavaScript",))

    def test_recognizes_ai_and_cross_functional_teamwork(self) -> None:
        self.assertEqual(
            extract_skills("Projet IA dans une equipe transversale"),
            ("Intelligence artificielle", "Travail en equipe"),
        )

    def test_rejects_non_text_input(self) -> None:
        with self.assertRaises(TypeError):
            extract_skills(None)  # type: ignore[arg-type]

    def test_extracts_data_science_stack(self) -> None:
        text = (
            "Python, NumPy, pandas, scikit-learn, OpenCV, Pillow, PyTorch, "
            "statistiques appliquees, traitement d'images, LLM et LightRAG."
        )

        self.assertEqual(
            extract_skills(text),
            (
                "LLM",
                "NumPy",
                "OpenCV",
                "pandas",
                "Pillow",
                "Python",
                "PyTorch",
                "RAG",
                "scikit-learn",
                "Statistiques",
                "Traitement d'images",
            ),
        )


class AnalyzeJobTests(unittest.TestCase):
    def test_compares_offer_and_cv(self) -> None:
        result = analyze_job(
            "Python, SQL, Docker et communication",
            "Python, PostgreSQL et communication",
        )

        self.assertEqual(result.required_skills, ("Communication", "Docker", "Python", "SQL"))
        self.assertEqual(result.matched_skills, ("Communication", "Python", "SQL"))
        self.assertEqual(result.missing_skills, ("Docker",))
        self.assertEqual(result.score, 75)

    def test_empty_offer_has_zero_score(self) -> None:
        result = analyze_job("", "Python")

        self.assertEqual(result.score, 0)
        self.assertEqual(result.required_skills, ())


if __name__ == "__main__":
    unittest.main()

