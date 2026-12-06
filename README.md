# Quantum Computing Academy

An open-source, hands-on quantum computing course built for Python programmers—from fundamental quantum mechanics concepts to runnable circuits in Qiskit and Google Colab.

## What's Inside

- **Interactive Course Website** powered by MkDocs Material + MathJax
- **Module 0: Orientation** (`docs/getting-started/module-0-orientation.md`)
- **Zero-Setup Colab Notebook** (`notebooks/00_coin_flip_simulator.ipynb`) comparing classical randomness, quantum superposition, and quantum interference
- **Resources** (`docs/resources/tools.md`, `docs/resources/glossary.md`)

## Repository & Live Links

- **GitHub Repository:** <https://github.com/Kowshik-Sainath/quantum-academy>
- **GitHub Pages Site:** <https://kowshik-sainath.github.io/quantum-academy/>
- **Module 0 Colab Notebook:** <https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/00_coin_flip_simulator.ipynb>

## Local Setup

### 1. Preview the documentation site

Requires Python 3.11+:

```bash
python -m venv .venv
# On Windows (PowerShell): .venv\Scripts\Activate.ps1
# On macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
mkdocs serve
```

Then open <http://127.0.0.1:8000> in your browser.

To run strict build checks (the same check used in CI):

```bash
mkdocs build --strict
```

### 2. Run the notebooks locally (optional)

Learners can run all notebooks directly in Google Colab with zero local installation. If you prefer running locally:

```bash
pip install -r requirements-notebooks.txt
jupyter lab
```

## Deploying to GitHub Pages

The included workflow at `.github/workflows/deploy.yml` builds the site with `mkdocs build --strict` and deploys it to the `gh-pages` branch whenever you push to `main`.

To enable GitHub Pages on GitHub:
1. Push your repository to GitHub (`main` branch).
2. Let the **Deploy MkDocs Site** GitHub Action run once to create the `gh-pages` branch.
3. Go to **Settings -> Pages**.
4. Under **Build and deployment**, select **Deploy from a branch**, choose **`gh-pages`** and **`/ (root)`**, and click **Save**.

## Contributing

Contributions, typo fixes, and clarity improvements are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.
