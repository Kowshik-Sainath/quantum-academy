# Contributing to Quantum Computing Academy

Thank you for helping make quantum computing accessible to Python developers!

## Ways to Contribute

- **Fix typos or clarify explanations** in `docs/`
- **Improve code comments or visualizations** in `notebooks/`
- **Report broken links or rendering issues** by opening an issue
- **Expand the glossary** in `docs/resources/glossary.md`

## Content Guidelines

1. **Plain English first, then math.** Introduce intuition before writing equations.
2. **Scientific accuracy.** Be precise about quantum mechanics:
   - Never claim entanglement allows faster-than-light communication.
   - Emphasize that quantum speedups rely on **interference**, not trying all answers in parallel.
   - Hedge hardware numbers (gate errors, qubit counts, coherence times) with words like *roughly* or *typically*.
3. **Original content only.** Write original explanations and create local SVG or Mermaid diagrams—do not copy text or hotlink external images.
4. **Code blocks.** Always include a language tag (e.g., `python`, `bash`, `yaml`).
5. **Pinned dependencies.** Keep versions pinned in `requirements.txt` and `requirements-notebooks.txt`.

## Local Verification Before Opening a Pull Request

1. Build the documentation strictly to catch broken links or Markdown warnings:
   ```bash
   pip install -r requirements.txt
   mkdocs build --strict
   ```
2. If you edited a notebook, execute it top-to-bottom and confirm all assertions pass before committing.
