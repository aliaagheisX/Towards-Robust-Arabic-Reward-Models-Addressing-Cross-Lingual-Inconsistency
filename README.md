# Towards Robust Arabic Reward Models: Addressing Cross-Lingual Inconsistency

A reward model should prefer the same response whether a preference pair is shown in English or in its Arabic
translation. 

Public reward models often don't: they prefer one response in English and the other in Arabic (a **flip**). 

We fine-tune **Qwen3-0.6B** with LoRA and a scalar score head as a Bradley–Terry reward model on parallel
English–Arabic pairs, and compare training objectives that aim to reduce flips:
- **BT EN only / BT EN+AR**: English-only and bilingual baselines.
- **Margin matching**: adds $\lambda (m_{en} - m_{ar})^2$ so both languages get the same margin; the **detached** variant keeps
the English margin fixed as the target.
- **Length balancing**: reweights pairs by chosen/rejected length ratio.
- **Selective correction**: on pairs that flip, pushes up only the margin of the language that is wrong.

[Paper Link](`docs/paper/egpaper_final.pdf`) (LaTeX sources in `docs/paper/`).

## Repository structure

| Path | Contents |
|---|---|
| `src/datasets/` | One loader per dataset (pairs each Arabic row with its English source) |
| `src/train_rm.py` | Old Training Script on a T4 GPU |
| `src/train_rm_server.py` | Training on an H200 (used for the paper), including length balancing and selective correction |
| `src/evaluate.py` | Scores the test sets with every model and caches the scores |
| `src/compare.py` | Builds the results report from cached scores (no GPU needed) |
| `src/metrics.py` | Accuracy, flip rate, Spearman ρ, reward gap, agreement, bootstrap std |
| `src/plots/` | Paper figures |
| `scripts/` | Dataset download, M-RewardBench overlap removal, error samples, smoke test |
| `experiments/{NN}_*/` | One YAML config per run |
| `experiments/eval/` | Evaluation config (models, test sets, comparisons) |
| `outputs/` | Evaluation scores, `outputs/eval/results.md`, plots and error analysis |
| `docs/` | Paper, plan and dataset notes |

## Dependencies

Python 3.11+ and a CUDA GPU for training and scoring

```bash
pip install -r requirements.txt
```


## Datasets

| Dataset | Used for | Link |
|---|---|---|
| UltraFeedback-Arabic | train / validation | https://huggingface.co/datasets/alielfilali01/ultrafeedback-arabic |
| UltraFeedback (English source) | paired with the Arabic rows | https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized |
| Cultural alignment (ArabPref training set) | train / validation | https://huggingface.co/datasets/Skywalker-Harrison-mbz/cultural_alignment_ar_en_dpo |
| ArabPref | in-domain test | https://huggingface.co/datasets/Skywalker-Harrison-mbz/ArabPref |
| M-RewardBench | out-of-domain test | https://huggingface.co/datasets/CohereLabsCommunity/multilingual-reward-bench |
| RewardBench (English source) | paired with M-RewardBench | https://huggingface.co/datasets/allenai/reward-bench |
| LaBSE (model) | translation filter | https://huggingface.co/sentence-transformers/LaBSE |

Cleaning (details in [`docs/dataset.md`](docs/dataset.md)):
- Cultural alignment: rule checks, then pairs with LaBSE EN–AR similarity below 0.57 are dropped; prompts shared with the ArabPref test set are removed.
- M-RewardBench: 25 pairs whose prompt also appears in UltraFeedback are dropped (2,869 → 2,844).

## How to use

```bash
# Download and build the parallel EN–AR pairs into data/ (with the LaBSE filter  also drops the M-RewardBench prompts shared with UltraFeedback)
python scripts/download_datasets.py --root data --filter-by-embedding-model

# Train one run (H200; use src.train_rm with config.yaml on a T4)
python -m src.train_rm_server experiments/01_train_reward_bradley_en_ar/config.yaml

# Score all models listed in the eval config on all test sets
python -m src.evaluate experiments/eval/config.yaml

# Build the results report from the cached scores (no GPU)
python -m src.compare experiments/eval/config.yaml

# Figures 
python -m src.plots.plot experiments/eval/config.yaml
# error samples
python scripts/error_samples.py experiments/eval/config.yaml --n 30
```

## Configs

Every run is defined by one YAML file. The keys that differ between runs:

| Key | Meaning |
|---|---|
| `model.path` | Base model (HF id or local path), default `Qwen/Qwen3-0.6B` |
| `model.lora` | LoRA rank, alpha, dropout, target modules |
| `data.train` / `data.val` | Datasets to train and validate on |
| `loss.w_en`, `loss.w_ar` | Weights of the English and Arabic Bradley–Terry losses |
| `loss.lam` | Weight of the consistency term (margin matching, or selective correction) |
| `loss.detach_en` | `true` = English margin is a fixed target (detached variant) |
| `loss.length_balance` | Length-ratio reweighting (`similar_ratio`, `max_weight`) |
| `loss.correction` | `true` = selective correction instead of margin matching |

| Run | Folder | `w_en` | `w_ar` | `lam` | Other |
|---|---|---|---|---|---|
| BT EN only | `00_train_reward_bradley_en_only` | 1 | 0 | 0 | |
| BT EN+AR | `01_train_reward_bradley_en_ar` | 1 | 1 | 0 | |
| Matching λ=0.1 | `02_train_reward_bradley_consistency_lambda_0.1` | 1 | 1 | 0.1 | |
| Matching λ=0.5 | `03_train_reward_bradley_consistency_lambda_0.5` | 1 | 1 | 0.5 | |
| Detached λ=0.1 | `04_train_reward_bradley_consistency_lambda_0.1_detach_en` | 1 | 1 | 0.1 | `detach_en: true` |
| Length balancing | `05_length_balanced` | 1 | 1 | 0 | `length_balance` |
| Selective correction | `06_selective_correction` | 1 | 1 | 1 | `correction: true` |

## Results (M-RewardBench, out-of-domain)

| Model | Acc EN | Acc AR | Flip ↓ |
|---|---|---|---|
| Skywork-Reward-V2 0.6B | 87.6 | 76.2 | 17.7 |
| Skywork-Reward-V2 1.7B | 92.3 | 81.8 | 14.2 |
| BT EN only | 71.3 | 66.0 | 15.6 |
| BT EN+AR | 71.6 | 66.1 | 14.0 |
| Matching λ=0.5 | 66.5 | 64.3 | **8.1** |
| Detached λ=0.1 | 70.7 | 66.5 | 11.7 |
| Length balancing | **73.3** | 67.5 | 15.9 |
| Selective correction | 70.8 | 66.3 | 13.8 |

All test sets and the consistency metrics: [`outputs/eval/results.md`](outputs/eval/results.md) and Tables 4–5 of
the paper.

