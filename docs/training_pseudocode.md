<!-- Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "in aligned_plan there another claude agent that
prepare and clean data let's focus on training see aligned_plan write pesudo code of loss, train scripts" -->
# Path B training: pseudocode

Pseudocode for the loss and the training script of Path B in `docs/aligned_plan.md`. The data side is handled
separately: here we only assume the parallel records that `src/datasets/*` already write,
`{"id", "en": {"prompt", "chosen", "rejected"}, "ar": {...}, "meta"}`.

## 1. One loss covers B0, B2 and B3

Each batch holds the same pairs in both languages. The model gives a scalar reward `r(prompt, response)`.

```
margin_en = r(en.prompt, en.chosen) - r(en.prompt, en.rejected)      # shape [B]
margin_ar = r(ar.prompt, ar.chosen) - r(ar.prompt, ar.rejected)      # shape [B]

bt_en  = -logsigmoid(margin_en).mean()           # Bradley-Terry, English
bt_ar  = -logsigmoid(margin_ar).mean()           # Bradley-Terry, Arabic
cons   = ((margin_en - margin_ar) ** 2).mean()   # cross-lingual consistency

loss = w_en * bt_en + w_ar * bt_ar + lam * cons
```

The three runs differ only in the config weights:

| run | w_en | w_ar | lam        | meaning                       |
|-----|------|------|------------|-------------------------------|
| B0  | 1    | 0    | 0          | English only                  |
| B2  | 1    | 1    | 0          | English + Arabic mixed        |
| B3  | 1    | 1    | 0.1 / 0.5  | English + Arabic + consistency |

B2 and B3 see the same batches, so the only difference between them is the consistency term. This keeps the
ablation clean. For B0 we skip the Arabic forward pass when `w_ar == 0 and lam == 0`, to save compute.

```python
def reward_loss(model, batch, w_en, w_ar, lam, clamp_min, clamp_max, detach_en):
    langs = ["en"] if (w_ar == 0 and lam == 0) else ["en", "ar"]
    margin = {}
    for lang in langs:
        # chosen and rejected stacked into one forward pass: [2B, T] -> [2B]
        ids, mask = concat(batch[lang].chosen_ids, batch[lang].rejected_ids), concat(...masks)
        r = model(ids, mask)                       # scalar per sequence
        r_c, r_r = r.split(B)
        margin[lang] = r_c - r_r

    loss = w_en * -logsigmoid(margin["en"]).mean()
    logs = {"acc_en": (margin["en"] > 0).float().mean()}
    if "ar" in margin:
        loss += w_ar * -logsigmoid(margin["ar"]).mean()
        m_en = margin["en"].clamp(clamp_min, clamp_max)   # clamp only inside the consistency term
        m_ar = margin["ar"].clamp(clamp_min, clamp_max)
        if detach_en:                                    # ablation: English margin is a fixed target
            m_en = m_en.detach()
        cons = ((m_en - m_ar) ** 2).mean()
        loss += lam * cons
        logs |= {"acc_ar": (margin["ar"] > 0).mean(), "cons": cons,
                 "flip": ((margin["en"] > 0) != (margin["ar"] > 0)).float().mean()}
    return loss, logs
```

Notes:
- The squared margin gap is unbounded, so margins are clamped to `[clamp_min, clamp_max]` (config) before the
  consistency term. The Bradley-Terry terms use the raw margins. Log `cons` to check its scale against `bt_*`.
- `detach_en` (config) is an ablation: `false` pulls both languages towards each other; `true` treats English
  as the teacher, so only the Arabic margin moves.

## 2. Model

Qwen3-0.6B + LoRA, with a linear scalar head on the hidden state of the last non-pad token.

```python
def build_model(cfg):
    model = AutoModelForSequenceClassification.from_pretrained(
        cfg.model.path, num_labels=1, torch_dtype=cfg.model.dtype)
    model.config.pad_token_id = tokenizer.pad_token_id       # needed to find the last token
    lora = LoraConfig(task_type="SEQ_CLS", r=cfg.model.lora.r, lora_alpha=cfg.model.lora.alpha,
                      lora_dropout=cfg.model.lora.dropout, target_modules=cfg.model.lora.target_modules)
    return get_peft_model(model, lora)                        # "score" head stays trainable (modules_to_save)
```

Input text = the tokenizer chat template applied to `[user: prompt, assistant: response]`, truncated to
`cfg.data.max_len` (truncate the prompt from the left first, so the response end is kept).

## 3. Config (`experiments/00_<expr_name>/config.yaml`)

```yaml
run_name: 02_train_reward_bradley_consistency_lambda_0.1
seed: 0
model:
  path: Qwen/Qwen3-0.6B        # HF id or local path
  dtype: bfloat16
  lora: {r: 16, alpha: 32, dropout: 0.05, target_modules: [q_proj, k_proj, v_proj, o_proj]}
data:
  root: data
  train: [ultrafeedback_arabic, cultural_alignment]   # parallel mode
  val:   [ultrafeedback_arabic, cultural_alignment]   # validation splits
  max_len: 1024
loss:
  w_en: 1.0
  w_ar: 1.0
  lam: 0.1
  clamp_min: -10.0       # margin clamp inside the consistency term
  clamp_max: 10.0
  detach_en: false       # ablation: true = English margin is a fixed target
train:
  epochs: 1
  batch_size: 4          # pairs per step (x2 langs x2 responses = 16 sequences)
  grad_accum: 8
  lr: 2.0e-4
  warmup_ratio: 0.03
  eval_every: 500
  output_dir: outputs/02_train_reward_bradley_consistency_lambda_0.1
```

B0 and B2 are the same file with `loss` changed. One script, one config per run.

## 4. Train script (`src/train_rm.py`)

```python
cfg   = load_yaml(argv[1]); set_seed(cfg.seed)
tok   = AutoTokenizer.from_pretrained(cfg.model.path)
model = build_model(cfg)

train = ConcatDataset([DATASETS[n](cfg.data.root, "train", mode="parallel") for n in cfg.data.train])
val   = ConcatDataset([DATASETS[n](cfg.data.root, "validation", mode="parallel") for n in cfg.data.val])
collate = lambda recs: {lang: tokenize_pairs(tok, recs, lang, cfg.data.max_len) for lang in ["en", "ar"]}
loader  = DataLoader(train, cfg.train.batch_size, shuffle=True, collate_fn=collate)

opt   = AdamW(trainable_params(model), lr=cfg.train.lr)
sched = cosine_with_warmup(opt, warmup=cfg.train.warmup_ratio, total=steps)

for epoch in range(cfg.train.epochs):
    for step, batch in enumerate(loader):
        loss, logs = reward_loss(model, batch, **cfg.loss)
        (loss / cfg.train.grad_accum).backward()
        if (step + 1) % cfg.train.grad_accum == 0:
            clip_grad_norm_(model.parameters(), 1.0)
            opt.step(); sched.step(); opt.zero_grad()
            log(loss, logs)
        if global_step % cfg.train.eval_every == 0:
            log(evaluate(model, val))               # acc_en, acc_ar, flip
            save_if_best(model, by="mean(acc_en, acc_ar)")

model.save_pretrained(cfg.train.output_dir); save_yaml(cfg, cfg.train.output_dir)
```

Run:
```bash
python -m src.train_rm experiments/00_train_reward_bradley_en_only/config.yaml
python -m src.train_rm experiments/01_train_reward_bradley_en_ar/config.yaml
python -m src.train_rm experiments/02_train_reward_bradley_consistency_lambda_0.1/config.yaml
python -m src.train_rm experiments/03_train_reward_bradley_consistency_lambda_0.5/config.yaml
```

## 5. Evaluate (shared with Path A)

The trained model and the four Path A models go through the same scoring function, so the table compares
like with like.

```python
def score_parallel(reward_fn, dataset):            # ArabPref, M-RewardBench, (MM-Eval ar)
    rows = []
    for rec in dataset:
        for lang in ["en", "ar"]:
            rows += [(rec.id, lang, reward_fn(rec[lang].prompt, rec[lang].chosen),
                                    reward_fn(rec[lang].prompt, rec[lang].rejected))]
    return rows                                    # saved to outputs/<run>/scores_<dataset>.jsonl

def metrics(rows):
    acc[lang]  = mean(r_c > r_r)
    flip       = mean(sign(m_en) != sign(m_ar))    # paired by id
    spearman   = spearmanr(en scores, ar scores)   # same response in both languages, paired by id
    gap        = mean(z(ar scores) - z(en scores)) # z over all of this model's scores (both langs pooled)
```

The metrics are computed from the saved score files, so tables and figures never re-run the models.
