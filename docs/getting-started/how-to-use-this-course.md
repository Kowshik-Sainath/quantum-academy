# How to Use This Course

Welcome to **Quantum Computing Academy**! This guide explains how lessons are organized, what you need before starting, and how to run the interactive labs in Google Colab.

## Prerequisites

You do **not** need a physics degree or advanced linear algebra to get started. You only need:

- **Basic Python:** variables, `for` loops, dictionaries, functions, and basic plotting intuition.
- **High-school algebra:** fractions, squares, and square roots.
- **A modern web browser:** to run visual simulators like Quirk and Python notebooks in Google Colab.

We introduce all quantum notation (such as kets like \(|0\rangle\) and amplitudes) gently in plain English before showing any equations.

## How Each Lesson Works

Every module follows a consistent, hands-on structure:

1. **Header & Objectives:** Clear prerequisites, estimated time, and five concrete learning goals.
2. **Conceptual Walkthrough:** Plain-English explanations paired with tables, diagrams, and callouts highlighting key ideas and common misconceptions.
3. **Explore Visually:** Step-by-step exercises in browser-based circuit tools like [Quirk](https://algassert.com/quirk) so you can *see* quantum behavior before coding it.
4. **Hands-On Lab (Google Colab):** A runnable Qiskit notebook with line-by-line code explanations and built-in checks.
5. **Challenges, Quiz & Mini-Project:** Experiment prompts, collapsible self-check questions, and a small coding extension.

## Using Google Colab (Zero Local Setup)

Every lab includes an **Open in Colab** badge that launches the notebook directly in your browser:

1. Click the **Open in Colab** badge in the lesson.
2. Sign in with a Google account (required by Colab to run code on Google's free cloud runtime).
3. If Colab displays a warning saying *"Warning: This notebook was not authored by Google"*, click **Run anyway**—this is standard for all GitHub-hosted notebooks.
4. Run the cells **in order from top to bottom** using `Shift + Enter` (or the play icon next to each cell).
5. The first code cell installs the exact pinned versions of `qiskit`, `qiskit-aer`, `matplotlib`, and `numpy` needed for that notebook.

!!! tip "Saving your edits"
    Changes you make in Colab are temporary unless you save a copy. Use **File → Save a copy in Drive** in Colab to keep your experiments and mini-project work.

## Optional: Running Notebooks Locally

If you prefer working on your own machine with Python 3.11+, clone the repository and install the pinned notebook dependencies:

```bash
pip install -r requirements-notebooks.txt
jupyter lab
```

Then open the notebooks inside the `notebooks/` folder.

## Ready to Begin?

Jump straight into [Module 0: Orientation](module-0-orientation.md) or browse the [Glossary](../resources/glossary.md) and [Interactive Tools](../resources/tools.md) whenever you need a reference.
