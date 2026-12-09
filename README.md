# Prompt Injection Detection

A defensive machine-learning notebook project for distinguishing prompt injection from benign text.

## Method

- Inspect label balance and dataset sources.
- Compare the characteristics of benign and injection-labeled examples.
- Prepare text and labels for model evaluation.

## Evaluation

Report precision, recall, F1, and false positives on benign samples. Split by source where feasible to reduce leakage between training and evaluation.

## Project status

The existing notebook is an exploratory prototype. This repository documents the project scope. No benchmark score is claimed.

## Run the notebook

Open [prompt-injection-analysis.ipynb](prompt-injection-analysis.ipynb) in Jupyter with pandas and Matplotlib installed. Place a CSV named `prompts.csv` beside the notebook with columns `text`, `label`, `category`, `source`, `complexity`, and `target_goal`. Use `injection` for the positive label. The repository includes the exploratory notebook. Provide a dataset you have permission to use.
