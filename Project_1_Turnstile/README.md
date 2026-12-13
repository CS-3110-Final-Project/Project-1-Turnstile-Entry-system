# Turnstile DFA — CS 3110 Project 1

## What this project is
A five-state deterministic turnstile model with emergency override. All 30 state-input entries are stored in `model/dfa.json`.

## Prerequisites (versions)
Python 3.9 or newer; Python standard library only.

## Build
No build step is required.

## Run on one input
From the repository root: `python src/turnstile.py`; choose a menu action.

## Reproduce the report's tables
From the root, run `python tests/run.py`. This writes `results/test_results.csv` and prints 26 test traces' final states. The formal transition table is `model/dfa.json`.

The IEEE report is at `docs/report.pdf`; LaTeX source at `docs/report.tex`. AI assistance was used and disclosed in the report.
