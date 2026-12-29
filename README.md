# AI Productivity Toolkit

**Codomax Internship — Module 2: Prompt Engineering & AI Productivity**

Prepared for Nakirekanti Mary Grace, B.Tech CSE–AIML, Aditya University.

A beginner-friendly Python command-line application with six reusable AI workflows and a self-contained Google Colab notebook. It uses the public instruction-tuned FLAN-T5-small model via Hugging Face Transformers. No API key or paid API is required; the first model download requires internet access.

## Features

| Workflow | What it does |
|---|---|
| summarize | Condenses a passage while requesting preservation of facts |
| email | Drafts a professional email |
| resume | Improves existing experience descriptions without requesting fabricated credentials |
| code | Suggests debugging explanations and corrected Python snippets |
| research | Generates a research plan, questions, and source types (not live web search) |
| classify | Produces a validated sentiment JSON object or explicitly reports failure |

The notebook compares zero-shot and few-shot prompting, explores roles/context/constraints, and evaluates actual model results. The coding suggestions are not automatically executed.

## Quick start (Google Colab)

1. Open https://colab.research.google.com/.
2. Upload `Codomax_Module_2_Prompt_Engineering.ipynb`.
3. Optionally select Runtime → Change runtime type → GPU.
4. Run all cells in order. Review generated responses and complete the observation cell.
5. Download `prompt_evaluation.csv` if you want to add real evaluation evidence to the repository.
6. Save the notebook with outputs. Share it as Viewer / Anyone with the link if submitting to Codomax.

## Local usage (Windows or Linux/macOS)

Use Python 3.10–3.12. Open a terminal inside this folder.

```bash
python -m venv .venv
```

Activate on Windows Command Prompt: `.venv\Scripts\activate.bat`  
Activate on Linux/macOS: `source .venv/bin/activate`

```bash
python -m pip install -r requirements.txt
python main.py summarize --text "The library opened a digital reading room. Students can access e-books."
python main.py email --text "Ask my professor for guidance on the Python project."
python main.py classify --text "I enjoyed the workshop."
python main.py resume --text "Built a Python expense tracker using CSV files."
python main.py code --text "Why does print(10/0) fail?"
python main.py research --text "AI applications in college education"
```

You can omit `--text` to interactively type your input, or use `--file input.txt` for multiline text. The first generation may be slow while weights download; a CPU works for the small model.

## Project structure

```text
AI-Productivity-Toolkit/
├── main.py                         # CLI
├── prompts.py                      # Reusable prompt templates
├── model.py                        # Real local model wrapper
├── toolkit.py                      # Workflows / JSON validation
├── requirements.txt
├── Codomax_Module_2_Prompt_Engineering.ipynb
├── testing_report.md
└── tests/test_toolkit.py
```

## Test

Run `python -m unittest discover -s tests -v`. The tests exercise application logic with mock generators (no model download); real inference evaluation belongs in the Colab notebook.

## Architecture

User input → task selection → reusable prompt → tokenizer + local language model → response → validation → review.

For classification the app tries JSON first. If invalid, it asks the model for one label and serializes that label in Python. The status records which method produced the output. If both attempts fail, the tool reports the failure rather than inventing a label.

## Limitations and responsible AI

FLAN-T5-small is a lightweight model and may omit information, fail instructions or produce incorrect answers. The demonstration limits the input to 512 tokens and output to 128 generated tokens. No live web research is performed; verify all claims and code. Avoid sensitive or confidential data. Model outputs are suggestions, not verified facts. Model weights have their own terms: https://huggingface.co/google/flan-t5-small.

## Submission

Upload this project's files (not the ZIP itself) to a new GitHub repository called `AI-Productivity-Toolkit`. Include the notebook with your real outputs if possible. Submit the repository link, Colab link and your LinkedIn post link.
