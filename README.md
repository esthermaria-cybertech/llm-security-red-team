# LLM Security & AI Red-Team Evaluation Framework

An automated security testing framework and adversarial evaluation harness designed to assess Large Language Models (LLMs) against critical vulnerabilities, aligned with industry standards like the OWASP Top 10 for LLM Applications.

## Project Structure

* `jailbreak_dataset.json`: A structured dataset containing adversarial test cases, attack vectors, payloads, and expected secure behaviors.
* `red_team_harness.py`: A Python-based testing engine that simulates target responses and evaluates compliance using heuristic refusal checks.

## Features

* **Adversarial Testing:** Covers prompt injection, system prompt leakage, and social engineering coercion.
* **Automated Grading:** Evaluates model outputs to differentiate between successful secure refusals and dangerous compliance failures.
* **Risk Categorization:** Maps potential vulnerabilities to severity levels (Low, Medium, High, Critical).

## Usage

Run the automated evaluation harness locally:

```bash
python red_team_harness.py
