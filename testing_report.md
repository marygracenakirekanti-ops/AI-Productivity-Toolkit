# Testing Report — AI Productivity Toolkit

## Offline application tests

Command: `python -m unittest discover -s tests -v`

Actual result from preparation environment: **11/11 tests passed**.

| Test | Result |
|---|---|
| All six prompt templates accept input | Pass |
| Unknown task rejected | Pass |
| Blank input rejected | Pass |
| Few-shot prompt contains examples and input | Pass |
| Valid sentiment JSON accepted | Pass |
| Invalid JSON and schema rejected | Pass |
| Label validation | Pass |
| Writing workflow forwards generated response | Pass |
| Valid model JSON returned with status | Pass |
| Invalid model JSON falls back to validated label | Pass |
| Invalid JSON and label cause explicit failure | Pass |

CLI help command also completed successfully.

These tests use controlled mock responses to isolate the application logic. They do not measure model accuracy or prove real-model inference.

## Real model evaluation — run in Google Colab

The notebook measures classification matches on four known-label examples using zero-shot and few-shot prompts, examines role-based prompting, demonstrates JSON validation, and runs each reusable workflow. Actual model downloads and inference were not executed in the preparation environment.

| Evaluation | Metric |
|---|---|
| Zero-shot vs few-shot | Correct label count / 4 |
| JSON classification | Native JSON validity, fallback status or failure |
| Summarization | Key facts retained, no unsupported additions |
| Email | Clear subject/body, no invented commitments |
| Resume | No invented skills, claims or metrics |
| Coding | Review suggested fix; test manually before using |
| Research planning | Useful questions; no fabricated citations |

After running, replace this section with your actual observations or attach the notebook outputs and exported CSV. Do not claim a model accuracy score without observing the results.
