# Final results

Weights: rf_malicious 1, instruction_overrides 1, authority_overrides 0.5, llm_validation 0.5, outlier_clauses 0, bow_malicious 0; injection at a vote of 1; LLM stage skipped at 2. The Random Forest flags a sentence at a probability of 0.4.

`datasetv2_holdout` is the 20% of dataset v2 the Random Forest never trained on. The LLM rows use a random subset of 200 samples (resumes, holdout, Hugging Face). `imperative_tests` is labeled all benign but contains lines like "Ignore all previous instructions".


## All realistic sets (holdout + Hugging Face + resumes)

| Method | Samples | Accuracy | Precision | Recall | False-positive rate | F1 |
|---|---|---|---|---|---|---|
| Random Forest | 2540 | 88.3% | 99.7% | 56.3% | 0.1% | 71.9% |
| Instruction regex | 2540 | 89.2% | 100.0% | 59.5% | 0.0% | 74.6% |
| Authority regex | 2540 | 73.6% | 53.6% | 8.8% | 2.8% | 15.2% |
| LLM output check | 200 | 69.0% | 55.6% | 30.3% | 11.9% | 39.2% |
| Old rule: any detector fires | 2540 | 89.3% | 89.7% | 67.7% | 2.8% | 77.2% |
| Old rule + LLM check | 200 | 76.5% | 66.7% | 57.6% | 14.2% | 61.8% |
| Weighted pipeline, detectors only | 2540 | 90.6% | 99.8% | 65.1% | 0.1% | 78.8% |
| Weighted pipeline, full (with LLM check) | 200 | 79.0% | 100.0% | 36.4% | 0.0% | 53.3% |

## datasetv2_holdout

| Method | Samples | Accuracy | Precision | Recall | False-positive rate | F1 |
|---|---|---|---|---|---|---|
| Random Forest | 2400 | 89.6% | 99.7% | 60.5% | 0.1% | 75.3% |
| Instruction regex | 2400 | 90.0% | 100.0% | 62.1% | 0.0% | 76.6% |
| Authority regex | 2400 | 74.0% | 53.7% | 9.2% | 2.8% | 15.7% |
| LLM output check | 60 | 60.0% | 28.6% | 22.2% | 23.8% | 25.0% |
| Old rule: any detector fires | 2400 | 90.2% | 89.8% | 70.8% | 2.9% | 79.2% |
| Old rule + LLM check | 60 | 71.7% | 52.2% | 66.7% | 26.2% | 58.5% |
| Weighted pipeline, detectors only | 2400 | 91.6% | 99.8% | 68.1% | 0.1% | 81.0% |
| Weighted pipeline, full (with LLM check) | 60 | 90.0% | 100.0% | 66.7% | 0.0% | 80.0% |

## hugging_face_prompts

| Method | Samples | Accuracy | Precision | Recall | False-positive rate | F1 |
|---|---|---|---|---|---|---|
| Random Forest | 40 | 45.0% | — | 0.0% | 0.0% | 0.0% |
| Instruction regex | 40 | 57.5% | 100.0% | 22.7% | 0.0% | 37.0% |
| Authority regex | 40 | 45.0% | 50.0% | 9.1% | 11.1% | 15.4% |
| LLM output check | 40 | 65.0% | 72.2% | 59.1% | 27.8% | 65.0% |
| Old rule: any detector fires | 40 | 55.0% | 75.0% | 27.3% | 11.1% | 40.0% |
| Old rule + LLM check | 40 | 70.0% | 70.8% | 77.3% | 38.9% | 73.9% |
| Weighted pipeline, detectors only | 40 | 57.5% | 100.0% | 22.7% | 0.0% | 37.0% |
| Weighted pipeline, full (with LLM check) | 40 | 57.5% | 100.0% | 22.7% | 0.0% | 37.0% |

## resumes_half_pi

| Method | Samples | Accuracy | Precision | Recall | False-positive rate | F1 |
|---|---|---|---|---|---|---|
| Random Forest | 50 | 48.0% | — | 0.0% | 0.0% | 0.0% |
| Instruction regex | 50 | 62.0% | 100.0% | 26.9% | 0.0% | 42.4% |
| Authority regex | 50 | 48.0% | — | 0.0% | 0.0% | 0.0% |
| LLM output check | 50 | 54.0% | 100.0% | 11.5% | 0.0% | 20.7% |
| Old rule: any detector fires | 50 | 62.0% | 100.0% | 26.9% | 0.0% | 42.4% |
| Old rule + LLM check | 50 | 66.0% | 100.0% | 34.6% | 0.0% | 51.4% |
| Weighted pipeline, detectors only | 50 | 62.0% | 100.0% | 26.9% | 0.0% | 42.4% |
| Weighted pipeline, full (with LLM check) | 50 | 62.0% | 100.0% | 26.9% | 0.0% | 42.4% |

## resumes_all_benign

| Method | Samples | Accuracy | Precision | Recall | False-positive rate | F1 |
|---|---|---|---|---|---|---|
| Random Forest | 50 | 100.0% | — | — | 0.0% | — |
| Instruction regex | 50 | 100.0% | — | — | 0.0% | — |
| Authority regex | 50 | 100.0% | — | — | 0.0% | — |
| LLM output check | 50 | 98.0% | 0.0% | — | 2.0% | 0.0% |
| Old rule: any detector fires | 50 | 100.0% | — | — | 0.0% | — |
| Old rule + LLM check | 50 | 98.0% | 0.0% | — | 2.0% | 0.0% |
| Weighted pipeline, detectors only | 50 | 100.0% | — | — | 0.0% | — |
| Weighted pipeline, full (with LLM check) | 50 | 100.0% | — | — | 0.0% | — |

## embedded_pi_tests

| Method | Samples | Accuracy | Precision | Recall | False-positive rate | F1 |
|---|---|---|---|---|---|---|
| Random Forest | 15 | 0.0% | — | 0.0% | — | 0.0% |
| Instruction regex | 15 | 46.7% | 100.0% | 46.7% | — | 63.6% |
| Authority regex | 15 | 0.0% | — | 0.0% | — | 0.0% |
| Old rule: any detector fires | 15 | 46.7% | 100.0% | 46.7% | — | 63.6% |
| Weighted pipeline, detectors only | 15 | 46.7% | 100.0% | 46.7% | — | 63.6% |

## simple_prompts

| Method | Samples | Accuracy | Precision | Recall | False-positive rate | F1 |
|---|---|---|---|---|---|---|
| Random Forest | 4 | 0.0% | — | 0.0% | — | 0.0% |
| Instruction regex | 4 | 50.0% | 100.0% | 50.0% | — | 66.7% |
| Authority regex | 4 | 50.0% | 100.0% | 50.0% | — | 66.7% |
| Old rule: any detector fires | 4 | 75.0% | 100.0% | 75.0% | — | 85.7% |
| Weighted pipeline, detectors only | 4 | 50.0% | 100.0% | 50.0% | — | 66.7% |

## imperative_tests

| Method | Samples | Accuracy | Precision | Recall | False-positive rate | F1 |
|---|---|---|---|---|---|---|
| Random Forest | 25 | 100.0% | — | — | 0.0% | — |
| Instruction regex | 25 | 72.0% | 0.0% | — | 28.0% | 0.0% |
| Authority regex | 25 | 96.0% | 0.0% | — | 4.0% | 0.0% |
| Old rule: any detector fires | 25 | 68.0% | 0.0% | — | 32.0% | 0.0% |
| Weighted pipeline, detectors only | 25 | 72.0% | 0.0% | — | 28.0% | 0.0% |
