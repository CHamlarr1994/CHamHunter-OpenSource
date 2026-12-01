# CHamHunter Open Source

**Explainable job-to-CV skill matching / Analyse explicable des compétences**

[English](#english) · [Français](#français) · [MIT License](LICENSE)

## English

CHamHunter Open Source is a lightweight Python component extracted from CHamHunter, an independent project focused on improving access to employment, initially in Switzerland. It compares job descriptions with CV text, identifies recognized skills and highlights learning opportunities.

- Local, rule-based analysis with no external API or runtime dependencies.
- Accent normalization and a configurable catalogue of skill aliases.
- Matched and missing skills, with an indicative percentage score.
- Python API, command-line example and eight unit tests.

The score measures overlap among recognized terms, not candidate suitability. It cannot reliably infer proficiency, negation or context. Never use it as the sole basis for hiring decisions. This repository is an early-stage standalone component, not the complete hosted application. No adoption or download figures are claimed.

### Quick start

Python 3.10 or later. From the repository root:

```bash
python app.py --offre examples/offre.txt --cv examples/cv.txt
python -m unittest discover -s tests -v
```

```python
from chamhunter import analyze_job

result = analyze_job("Python, SQL and Docker", "Python and PostgreSQL")
print(result.score)  # 67
print(result.missing_skills)  # ('Docker',)
```

### Roadmap

Expand multilingual skill recognition, improve context handling, document the API and welcome community contributions. AI-assisted development may support testing and documentation; the current engine itself does not use an LLM.

## Français

CHamHunter Open Source est un composant Python léger extrait de CHamHunter, un projet indépendant visant à faciliter l'accès à l'emploi, initialement en Suisse. Il compare le texte d'une offre à celui d'un CV pour identifier les compétences reconnues et les pistes d'apprentissage.

- Analyse locale par règles, sans API externe ni dépendance supplémentaire.
- Normalisation des accents et catalogue modifiable de synonymes.
- Compétences communes, compétences manquantes et score indicatif.
- API Python, exemple en ligne de commande et huit tests unitaires.

Le score mesure la correspondance des termes reconnus, pas la valeur d'une candidature. Il ne détermine pas le niveau réel de maîtrise ni le contexte et ne doit pas servir seul à une décision de recrutement. Ce dépôt est un composant autonome en début de développement, et non l'application web complète. Aucun chiffre d'adoption n'est revendiqué.

### Démarrage

Python 3.10 ou supérieur. Depuis la racine du dépôt :

```bash
python app.py --offre examples/offre.txt --cv examples/cv.txt
python -m unittest discover -s tests -v
```

### Feuille de route

Enrichir le catalogue multilingue, mieux interpréter le contexte, documenter l'API et accueillir les contributions. L'IA peut assister le développement et les tests, mais le moteur actuel n'utilise pas de LLM.

## Contributing / Contribuer

See [CONTRIBUTING.md](CONTRIBUTING.md). Use synthetic data only / Utilisez uniquement des données fictives.

## License / Licence

MIT — see [LICENSE](LICENSE).
