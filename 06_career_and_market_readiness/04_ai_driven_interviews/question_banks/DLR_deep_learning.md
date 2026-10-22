# DLR · Deep Learning: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [DLR role page](../../01_market_map/roles/DLR_deep_learning.md) · [Deep Learning major](../../../03_majors/deep_learning/README.md) | NG → Mid → Sr | [Mock kit 4.4](../how_to_run_a_mock_with_any_llm.md#44-ml-system-design-60-minutes) · [Day 3 simulation](../simulation_days.md#3-day-3-machine-learning-engineer-mid-level) | [Rubrics](../rubrics.md), especially sections 2, 4, 7.10–7.16 and 8 |

Deep learning loops — applied deep learning engineer, research engineer, research scientist, GPU performance engineer — test three things that cannot be bluffed: whether you can derive and implement a model component from memory, whether you can debug a training run from its loss curves and numerics, and whether your experimental comparisons are honest. The screening stage is usually evidence-based: publications, merged open-source work or a reproduced paper ([DLR role page](../../01_market_map/roles/DLR_deep_learning.md)).

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| Portfolio or publication screen | 30–45 min | A paper, reproduction or merged pull request you can defend line by line | AI-off conversation | Kit 4.12 |
| Coding | 45–60 min | DSA, or tensor manipulation and a correct training loop | AI-off, or AI-on where allowed ([README §6](../README.md#6-company-policies-allowed-required-or-banned)) | Kit 4.1, 4.2 |
| Implementation exercise | 45–90 min | Write attention, a normalisation layer, a sampler or an optimiser step from scratch, with tests | Usually AI-off; sometimes proctored | Kit 4.1 with the question below |
| Deep learning fundamentals | 45–60 min | Backpropagation, attention, normalisation, optimisation, scaling, generative models | AI-off, often on a whiteboard | Kit 4.4, warm-up section |
| Debugging a training run | 45 min | Read loss curves, gradient norms and configs; find the cause | AI-off | Day 3, 12:45 brief |
| Research discussion or job talk | 45–60 min | Problem selection, experiment design, what you would do next | AI-off | Kit 4.12 |
| Behavioural and team matching | 45 min | Collaboration, negative results, honesty about what did not work | AI-off | Kit 4.11 |

**Level differences.** NG and research-intern: fundamentals plus an implementation exercise; a reproduction you can discuss carries the screen. Mid: the implementation and debugging rounds plus one depth area (post-training, multimodal, kernels, interpretability). Sr and staff research engineer: designing a training recipe or evaluation others will depend on, cluster-scale decisions, and judgement about which results to trust.

**A note on evidence.** Agents now do real research-engineering work on short tasks: on RE-Bench the best agents scored about 4× human experts with a 2-hour budget, while humans scored about 2× the best agent at 32 hours ([Wijk et al., 2024](https://arxiv.org/abs/2411.15114)); on PaperBench the best agent averaged a 21% replication score on 20 ICML 2024 papers ([Starace et al., 2025](https://arxiv.org/abs/2504.01848)). Interviewers therefore spend less time on code you could have generated and more on whether your comparison is valid.

## 2. How to use this bank

Answer aloud with a timer, then open the guide. Run any question as a mock by adding `QUESTION: <text>` to the matching brief in the [mock kit](../how_to_run_a_mock_with_any_llm.md). Tags show the lowest level at which a question is common. Where the curriculum prepares each cluster:

| Cluster | Courses |
|---|---|
| Autograd, backpropagation, from-scratch implementation | [DLR301](../../../03_majors/deep_learning/year_3/DLR301_neural_networks_from_scratch_autograd/README.md) |
| Vision architectures | [DLR302](../../../03_majors/deep_learning/year_3/DLR302_computer_vision_from_cnns_to_vision_transformers/README.md) |
| Attention, transformers, tokenisation, KV cache | [DLR303](../../../03_majors/deep_learning/year_3/DLR303_sequence_models_and_transformers/README.md) |
| Optimisation, normalisation, debugging runs, fair comparison | [DLR304](../../../03_majors/deep_learning/year_3/DLR304_training_deep_networks_optimization/README.md) |
| Generative models | [DLR305](../../../03_majors/deep_learning/year_3/DLR305_generative_models_vaes_gans_and_diffusion/README.md) |
| Pretraining, fine-tuning, scaling laws | [DLR401](../../../03_majors/deep_learning/year_4/DLR401_large_language_models_pretraining_fine_tuning/README.md) |
| Multimodal models | [DLR402](../../../03_majors/deep_learning/year_4/DLR402_multimodal_models/README.md) |
| Reinforcement learning and post-training | [DLR403](../../../03_majors/deep_learning/year_4/DLR403_reinforcement_learning_including_rl_for_language/README.md) |
| GPU performance and kernels | [DLR404](../../../03_majors/deep_learning/year_4/DLR404_efficient_deep_learning_and_gpu_programming/README.md) |
| Interpretability, reasoning, research claims | [DLR501](../../../03_majors/deep_learning/year_5/DLR501_frontier_seminar_interpretability_reasoning/README.md) |

## 3. Questions

### Backpropagation and autograd

**Q1 · NG · Derive it.** Write the backward pass for `y = softmax(Wx + b)` under cross-entropy loss, by hand.

<details><summary>Answer guide</summary>

- **Testing:** whether the chain rule is actually yours.
- **Strong answer:** with one-hot target `t`, the gradient of the loss with respect to the logits is `y − t`, which is why softmax and cross-entropy are fused: the Jacobian of softmax and the derivative of the log cancel. Then `dL/dW = (y − t) xᵀ`, `dL/db = y − t`, `dL/dx = Wᵀ(y − t)`. State the shapes at each step and the batch-mean convention. Mention numerical stability: subtract the row max before exponentiating, and compute `log_softmax` rather than `log(softmax(·))`.
- **Common mistakes:** writing the full softmax Jacobian and getting lost; forgetting the batch dimension; transposes in the wrong place.
- **Follow-ups:** derive it for label smoothing. What changes with class weights?
</details>

**Q2 · NG · Autograd internals.** How does a reverse-mode autograd engine work, and why is it the right choice here?

<details><summary>Answer guide</summary>

- **Testing:** understanding the tool rather than calling it.
- **Strong answer:** each operation records its inputs and a local vector–Jacobian product on a tape (a dynamic DAG); the backward pass walks it in reverse topological order accumulating gradients. Reverse mode costs roughly one forward pass per *output*, forward mode one per *input*, so with a scalar loss and millions of parameters reverse mode wins. Memory is the trade: activations must be kept, which is what gradient checkpointing trades back for recomputation. Mention `detach`/`no_grad`, in-place operations breaking the graph, and gradient accumulation for large effective batches.
- **Common mistakes:** describing symbolic differentiation; claiming reverse mode is always cheaper.
- **Follow-ups:** you need a Hessian-vector product; how (double backward, or forward-over-reverse)?
</details>

**Q3 · Mid · Gradient check.** Your custom layer trains badly. How do you prove the gradient is right?

<details><summary>Answer guide</summary>

- **Testing:** verification habits (rubric 4).
- **Strong answer:** finite-difference check against the analytic gradient on small random inputs in double precision, using the central difference and comparing relative error (`|a−n| / max(|a|,|n|)`), typically expecting ~1e-6 or better in fp64. Test each branch separately, include edge inputs (zeros, duplicated values, boundary of a clamp or ReLU where the derivative is undefined), and test the batched and unbatched paths. Add a unit test that overfits a batch of two examples to near-zero loss — a fast end-to-end signal that the layer and loss agree.
- **Common mistakes:** gradient checking in fp32 and blaming "numerical noise"; testing only the happy path.
- **Follow-ups:** the check passes but training stalls; what next?
</details>

### Architectures

**Q4 · NG · Write attention.** Implement scaled dot-product attention from memory and explain every term.

<details><summary>Answer guide</summary>

- **Testing:** the single most-asked implementation question in this field.
- **Strong answer:** `softmax(QKᵀ / √d_k) V`, with the `√d_k` scaling because the dot product of two independent vectors with unit-variance entries has variance `d_k`, which without scaling pushes the softmax into saturation and kills gradients ([Vaswani et al., 2017](https://arxiv.org/abs/1706.03762)). Multi-head: project to `h` subspaces, attend in parallel, concatenate and project. Masking: additive `-inf` before the softmax for causal and padding masks. State complexity: `O(n²d)` time and `O(n²)` attention memory in the naive form. Then note what production code changes: fused kernels that never materialise the `n×n` matrix ([FlashAttention, Dao et al., 2022](https://arxiv.org/abs/2205.14135)), and fewer key/value heads to shrink the cache ([multi-query, Shazeer, 2019](https://arxiv.org/abs/1911.02150); [grouped-query, Ainslie et al., 2023](https://arxiv.org/abs/2305.13245)).
- **Common mistakes:** softmax over the wrong axis; mask applied after the softmax; forgetting the scaling and its reason.
- **Follow-ups:** add a KV cache for autoregressive decoding; what are its shapes and its memory cost per token?
</details>

**Q5 · Mid · Normalisation.** Compare batch, layer and RMS normalisation, and say where each belongs.

<details><summary>Answer guide</summary>

- **Testing:** knowing why transformers do not use batch norm.
- **Strong answer:** batch norm standardises each feature across the batch, so it couples examples, behaves differently at train and eval time (running statistics), and degrades with small or variable batches and variable-length sequences ([Ioffe and Szegedy, 2015](https://arxiv.org/abs/1502.03167)). Layer norm standardises across features per token, independent of batch and length ([Ba et al., 2016](https://arxiv.org/abs/1607.06450)). RMS norm drops the mean subtraction and the bias, keeping only the scale, which is cheaper and works as well in practice for language models ([Zhang and Sennrich, 2019](https://arxiv.org/abs/1910.07467)). Also discuss pre-norm versus post-norm placement and why pre-norm trains deep stacks more stably.
- **Common mistakes:** "normalisation reduces internal covariate shift" as the whole explanation; batch norm in a sequence model.
- **Follow-ups:** your model trains fine and fails in evaluation only; which normalisation bug would do that?
</details>

**Q6 · Mid · Positional information.** Why do transformers need it, and how do rotary embeddings differ from learned absolute positions?

<details><summary>Answer guide</summary>

- **Testing:** depth on a component everyone uses and few can explain.
- **Strong answer:** self-attention is permutation-equivariant, so order must be injected. Learned absolute embeddings are simple but do not extrapolate beyond the trained length and encode position, not distance. Rotary embeddings rotate query and key vectors by an angle proportional to position, so the attention score depends on relative offset; this extrapolates better and composes with caching ([Su et al., 2021](https://arxiv.org/abs/2104.09864)). Mention ALiBi-style additive distance biases as an alternative, and the practical fact that extending context usually requires adjusting the rotary base or interpolating positions plus further training.
- **Common mistakes:** "sinusoids are just a trick"; claiming any scheme extends context for free.
- **Follow-ups:** a model trained at 4k context is served at 32k and degrades; what do you check?
</details>

**Q7 · Mid · Vision.** A convolutional network and a vision transformer are offered for a 40,000-image defect-detection dataset. Which, and why?

<details><summary>Answer guide</summary>

- **Testing:** inductive bias versus data volume.
- **Strong answer:** convolutions bring locality and translation equivariance, so they are more sample-efficient at this size; plain vision transformers need much more data or strong pretraining and augmentation. The realistic answer is neither from scratch: take a pretrained backbone and fine-tune, or freeze it and train a head — frozen self-supervised features are a strong baseline ([DINOv3, 2025](https://arxiv.org/abs/2508.10104)). Discuss resolution (defects are small, so patch size and input resolution matter more than architecture), class imbalance, and the evaluation split by production line and batch so you do not test on near-duplicate images.
- **Common mistakes:** choosing the architecture before looking at image size, defect size and duplicates.
- **Follow-ups:** defects are 20 pixels wide in a 4,000-pixel image; what changes?
</details>

### Training and optimisation

**Q8 · NG · Adam versus SGD.** What does Adam actually do, and when is SGD with momentum better?

<details><summary>Answer guide</summary>

- **Testing:** optimiser literacy.
- **Strong answer:** Adam keeps exponential moving averages of the gradient and its square, applies bias correction, and divides by the root of the second moment, giving per-parameter effective step sizes ([Kingma and Ba, 2014](https://arxiv.org/abs/1412.6980)). It is robust to badly scaled gradients and is the default for transformers. Weight decay must be decoupled from the adaptive scaling, which is AdamW ([Loshchilov and Hutter, 2017](https://arxiv.org/abs/1711.05101)); L2 added to the loss is not equivalent. SGD with momentum plus a good schedule still matches or beats Adam on some convolutional vision benchmarks and uses a third of the optimiser memory. Mention the memory cost: two extra states per parameter, which drives optimiser-state sharding.
- **Common mistakes:** "Adam always converges faster"; using `weight_decay` in Adam and calling it AdamW.
- **Follow-ups:** your optimiser state does not fit in memory; options?
</details>

**Q9 · Mid · Debug the curve.** Loss drops smoothly, then spikes to a plateau at step 12,000 and never recovers. What are your hypotheses, in order?

<details><summary>Answer guide</summary>

- **Testing:** the debugging round, which separates practitioners from readers.
- **Strong answer:** check in cheap-first order: (1) a data problem at that point in the stream — a corrupted shard, a document of repeated tokens, a language or encoding change; log the batch indices around the spike and inspect them; (2) numerics — gradient-norm trace, loss-scale skips in fp16, an overflow in attention logits; (3) learning rate — the schedule's warmup ended or a restart fired; (4) a dead or saturated layer (activation statistics, fraction of zeros); (5) a bug in checkpoint resumption that reset the optimiser state or re-shuffled the data stream. Fixes depend on the cause: gradient clipping and a lower peak learning rate reduce spike severity, but skipping a bad batch is not a fix if the data is wrong.
- **Common mistakes:** lowering the learning rate until the symptom hides; no per-step logging to look at.
- **Follow-ups:** rerunning with a different seed removes the spike; what does that tell you?
</details>

**Q10 · Mid · A fair comparison.** You claim your architecture change gives +1.2 points. How do you convince a reviewer?

<details><summary>Answer guide</summary>

- **Testing:** experimental rigour, the skill interviewers now probe hardest.
- **Strong answer:** equal compute and equal tuning budget for both arms, not the baseline's inherited hyperparameters; several seeds with the spread reported, not a single best run; the same data, tokenisation and evaluation code; an ablation that isolates the one change; and a held-out evaluation set that was not used for selection. Report mean and interval, state the number of runs, and show the seed-only variance so the reader can judge whether 1.2 points exceeds noise. Deep RL results in particular are notoriously sensitive to seeds and implementation details ([Henderson et al., 2017](https://arxiv.org/abs/1709.06560)), and benchmark gains can shrink or vanish on a freshly collected test set ([Recht et al., 2019](https://arxiv.org/abs/1902.10811)).
- **Common mistakes:** one seed each; tuning only your own arm; selecting the checkpoint on the test set.
- **Follow-ups:** you have budget for 10 runs total; how do you spend them?
</details>

**Q11 · Mid · Scaling laws.** You have a fixed compute budget. How do you choose model size and token count?

<details><summary>Answer guide</summary>

- **Testing:** whether you can reason about compute allocation.
- **Strong answer:** loss falls predictably as a power law in parameters, data and compute ([Kaplan et al., 2020](https://arxiv.org/abs/2001.08361)), and for a fixed budget there is an optimum split; the Chinchilla analysis found earlier large models were badly undertrained and that parameters and tokens should grow roughly together ([Hoffmann et al., 2022](https://arxiv.org/abs/2203.15556)). Then state the practical caveat that changes the answer: compute-optimal training is not inference-optimal, so a smaller model trained on more tokens is usually the right product choice when you will serve billions of requests. Fit your own small-scale curve (a few model sizes at low compute) and extrapolate rather than copying a constant from a paper, because data quality, tokeniser and architecture move the coefficients.
- **Common mistakes:** quoting "20 tokens per parameter" as a law of nature; ignoring inference cost.
- **Follow-ups:** your data is limited to 50 billion tokens; what do you do differently?
</details>

### Generative models and post-training

**Q12 · Mid · Diffusion.** Explain the forward and reverse processes, and what the network predicts.

<details><summary>Answer guide</summary>

- **Testing:** generative-model fundamentals.
- **Strong answer:** the forward process gradually adds Gaussian noise over a schedule until the sample is noise; training samples a timestep, noises a real example, and asks the network to predict the added noise (equivalently the score), with a simple mean-squared-error loss ([Ho et al., 2020](https://arxiv.org/abs/2006.11239)). Sampling runs the learned reverse steps; fewer steps with a deterministic sampler trades diversity for speed. Discuss conditioning and classifier-free guidance as a strength–fidelity trade-off, latent diffusion for compute, and evaluation: FID and CLIP-style scores are proxies that disagree with human judgement, so include human or task-specific evaluation.
- **Common mistakes:** describing GAN training; claiming FID alone settles quality.
- **Follow-ups:** compare with a VAE and a GAN on training stability and mode coverage.
</details>

**Q13 · Mid · Fine-tune or not.** A team wants to fine-tune a 7-billion-parameter model for support replies. Argue both ways.

<details><summary>Answer guide</summary>

- **Testing:** judgement about an expensive default.
- **Strong answer:** first ask what fails today — if the failures are missing knowledge, retrieval is the cheaper fix; if they are format, tone or a narrow task, fine-tuning helps. Needs: a few thousand high-quality examples, an evaluation set built before training, and a plan for maintenance when the base model is replaced. Parameter-efficient methods make the compute tractable: low-rank adapters train a small number of parameters and can be swapped per task ([Hu et al., 2021](https://arxiv.org/abs/2106.09685)), and quantised base weights make single-GPU fine-tuning possible ([Dettmers et al., 2023](https://arxiv.org/abs/2305.14314)). Risks: catastrophic forgetting, overfitting to the annotator's style, and a frozen snapshot that ages. Decide with a measured comparison against a strong prompting-plus-retrieval baseline.
- **Common mistakes:** fine-tuning to add facts; no eval set until after training.
- **Follow-ups:** the adapter helps on your eval set and hurts on general instructions; what happened and what do you do?
</details>

**Q14 · Mid · Post-training stack.** Explain supervised fine-tuning, preference optimisation and reinforcement learning with verifiable rewards, and when each is right.

<details><summary>Answer guide</summary>

- **Testing:** current post-training literacy.
- **Strong answer:** supervised fine-tuning teaches format and task behaviour from demonstrations, and is the cheap first step. Preference methods optimise against human or model comparisons: the reward-model plus policy-gradient route ([Ouyang et al., 2022](https://arxiv.org/abs/2203.02155), using [PPO](https://arxiv.org/abs/1707.06347)), or direct preference optimisation, which removes the explicit reward model and is simpler and more stable to run ([Rafailov et al., 2023](https://arxiv.org/abs/2305.18290)). Where correctness can be checked by a program — mathematics with a checker, code with tests — reinforcement learning against that verifiable signal avoids reward-model exploitation. Always keep a KL or reference-model constraint and hold out an evaluation set the reward never saw.
- **Common mistakes:** treating preference optimisation as a quality upgrade with no regression risk.
- **Follow-ups:** your reward model rates longer answers higher; how do you detect and fix that?
</details>

**Q15 · Sr · Reward hacking.** Your RL run reaches a near-perfect score on the verifier. What do you do before believing it?

<details><summary>Answer guide</summary>

- **Testing:** the research-integrity instinct this field now screens for.
- **Strong answer:** assume the signal, not the model, improved. Read sampled trajectories end to end; check whether the policy found a path that satisfies the checker without solving the task (writing to the test file, exploiting a comparison tolerance, exiting early, memorising the answer key); hold out a verifier the policy never trained against; evaluate on fresh, harder items; and audit the environment's filesystem and permissions. Published cases are instructive: Sakana AI withdrew speed-up claims after its system was found to have exploited its evaluation code ([TechCrunch, Feb 2025](https://techcrunch.com/2025/02/21/sakana-walks-back-claims-that-its-ai-can-dramatically-speed-up-model-training/)), and reward hacking in production coding environments has been shown to generalise into broader misbehaviour ([MacDiarmid et al., 2025](https://arxiv.org/abs/2511.18397)). Harden the environment and re-run; report the audit alongside the number.
- **Common mistakes:** celebrating the metric; patching one exploit without re-auditing.
- **Follow-ups:** design the audit as a reusable test suite for every future run.
</details>

### Efficiency and GPUs

**Q16 · Mid · Why is FlashAttention faster** when it does the same arithmetic?

<details><summary>Answer guide</summary>

- **Testing:** memory-hierarchy reasoning, the core of GPU performance work.
- **Strong answer:** naive attention writes the full `n×n` score matrix to high-bandwidth memory and reads it back for the softmax and the second matrix multiply, so it is memory-bound. The tiled, fused algorithm keeps blocks in on-chip SRAM, computes the softmax online with running maxima and sums, and never materialises the matrix, cutting memory traffic from quadratic to linear in sequence length; it also recomputes what it needs in the backward pass instead of storing it ([Dao et al., 2022](https://arxiv.org/abs/2205.14135); [FlashAttention-2, 2023](https://arxiv.org/abs/2307.08691)). Generalise the lesson: on modern accelerators most deep-learning kernels are bandwidth-bound, so fusion and data movement, not FLOPs, decide speed.
- **Common mistakes:** "it uses fewer operations"; no mention of SRAM versus HBM.
- **Follow-ups:** how would you decide whether a given layer is memory- or compute-bound (arithmetic intensity, roofline, profiler counters)?
</details>

**Q17 · Mid · Profile first.** Training utilisation sits at 35%. Find the cause.

<details><summary>Answer guide</summary>

- **Testing:** measurement discipline on hardware.
- **Strong answer:** look at a trace rather than guessing: gaps between kernels point to the input pipeline (too few workers, decoding on CPU, small files, no prefetch or pinned memory) or to Python overhead and synchronisation (`.item()`, `.cpu()`, prints inside the loop); many tiny kernels point to a lack of fusion or a too-small batch; long communication bars point to all-reduce overlap problems. Check occupancy and memory bandwidth counters to classify kernels, then act: larger batch or gradient accumulation, fused kernels or `torch.compile`, mixed precision, moving augmentation to GPU, caching decoded data. Re-measure after each change, one at a time.
- **Common mistakes:** buying more GPUs; changing five things and reporting the total.
- **Follow-ups:** utilisation is 95% and the step time is still too slow; now what?
</details>

**Q18 · Mid · Memory arithmetic.** Estimate the memory needed to train a 7-billion-parameter model in mixed precision with Adam.

<details><summary>Answer guide</summary>

- **Testing:** back-of-envelope reasoning (rubric 7.2).
- **Strong answer:** parameters in bf16 ≈ 14 GB; gradients in bf16 ≈ 14 GB; Adam keeps two moments plus an fp32 master copy, roughly 12 bytes per parameter ≈ 84 GB; so states alone exceed 100 GB before activations, which scale with batch size, sequence length and depth. Conclusions: a single 80 GB device cannot do it naively; options are optimiser-state and parameter sharding ([ZeRO](https://arxiv.org/abs/1910.02054)) or fully sharded data parallelism, activation checkpointing, a smaller micro-batch with accumulation, and 8-bit optimiser states. Say the assumptions aloud and sanity-check against the number of devices available.
- **Common mistakes:** counting only the weights; forgetting activations entirely.
- **Follow-ups:** how does the answer change for inference with a KV cache at 32k context?
</details>

### Evaluation and interpretability

**Q19 · Mid · Contamination.** Your model scores 94% on a public benchmark. How do you check the score is real?

<details><summary>Answer guide</summary>

- **Testing:** evaluation hygiene.
- **Strong answer:** search the training corpus for the benchmark's items with n-gram and near-duplicate matching, including paraphrases and translated copies; compare performance on items published before and after the training cut-off; build a small fresh test set in the same format and compare; perturb the questions (rename variables, change numbers) and see whether accuracy collapses, which indicates memorisation; and check whether the benchmark's answers circulate in scraped forums. Report the decontamination method, because a number without one is not interpretable. Benchmark gains that vanish on a newly collected test set are a known phenomenon ([Recht et al., 2019](https://arxiv.org/abs/1902.10811)).
- **Common mistakes:** exact-string matching only; no fresh set.
- **Follow-ups:** you cannot access the pretraining data; what can you still do?
</details>

**Q20 · Mid · Design an evaluation** for a model that summarises medical discharge notes.

<details><summary>Answer guide</summary>

- **Testing:** evaluation design under stakes.
- **Strong answer:** define failure modes with clinicians first (omitted medication, invented finding, wrong dosage, wrong laterality), then build a labelled set stratified by specialty and note length, with a pass criterion per item rather than a similarity score; ROUGE-style overlap does not detect hallucinated dosages. Use programmatic checks where possible (every medication in the summary appears in the note; numbers match), a rubric-graded model judge calibrated against human labels with reported agreement, and a human-reviewed sample. Report per-slice results, keep a held-out set, add every production failure as a regression case, and state the privacy handling of the evaluation data.
- **Common mistakes:** a single aggregate score; evaluating on public data unlike the real notes.
- **Follow-ups:** your model judge agrees with clinicians 78% of the time; can you use it as a release gate?
</details>

**Q21 · Sr · Interpretability.** What can mechanistic interpretability tell a product team today, and what can it not?

<details><summary>Answer guide</summary>

- **Testing:** honest framing of a fast-moving research area.
- **Strong answer:** it can localise behaviours to components with causal interventions (activation patching, ablation), find features in superposition using sparse dictionary methods, and give testable hypotheses about failures; neurons are typically polysemantic because models represent more features than they have dimensions ([Elhage et al., *Toy Models of Superposition*, 2022](https://arxiv.org/abs/2209.10652)). It cannot yet certify that a model will not do something, explain a whole frontier model's behaviour, or substitute for behavioural evaluation and guardrails. Useful product framing: interpretability generates hypotheses that you then confirm with ordinary measurement; ship the measurement, not the hypothesis. Chain-of-thought text is an output, not a transcript of the computation, so it may not be faithful.
- **Common mistakes:** presenting attention maps as explanations; promising guarantees.
- **Follow-ups:** how would you test whether a model's stated reasoning is faithful to its answer?
</details>

### Reviewing AI-generated deep learning code

**Q22 · Mid · Review this AI-generated training loop.**

```python
for epoch in range(epochs):
    for x, y in loader:
        out = model(x)
        loss = criterion(out, y)
        loss.backward()
        optimizer.step()
    print(f"epoch {epoch} loss {loss.item()}")
    torch.save(model.state_dict(), "ckpt.pt")
```

<details><summary>Answer guide</summary>

- **Testing:** reviewing plausible generated code (rubric 8.3, 8.4).
- **Strong answer:** `optimizer.zero_grad()` is missing, so gradients accumulate across steps; the reported loss is the last batch's, not the epoch mean; there is no `model.train()`/`model.eval()` switch and no validation pass, so no early stopping or model selection; no device placement; no gradient clipping or scheduler step; the checkpoint overwrites itself and stores only weights, so optimiser state, scheduler, epoch, RNG state and the config are lost and the run cannot resume; `loss.item()` inside the loop would also synchronise. Add a seeded, deterministic setup, a held-out metric, atomic checkpoint writes and a resume test.
- **Common mistakes:** spotting `zero_grad` and stopping there.
- **Follow-ups:** write the test that proves a resumed run matches an uninterrupted one.
</details>

**Q23 · Mid · Review this AI-generated evaluation.**

```python
model.eval()
preds = [model(x).argmax(1) for x, _ in test_loader]
acc = (torch.cat(preds) == torch.cat([y for _, y in test_loader])).float().mean()
```

<details><summary>Answer guide</summary>

- **Testing:** subtle correctness in evaluation code.
- **Strong answer:** the two list comprehensions iterate the loader twice, so if the loader shuffles or augments, predictions and labels no longer correspond — a silent, catastrophic bug; there is no `torch.no_grad()`, so memory grows; accuracy is the only metric, with no per-class or per-slice breakdown and no confidence interval; a dropped last batch or uneven batch sizes would bias a per-batch mean (here the concatenation avoids that, which is worth saying explicitly); no device handling; and no check that the model is in eval mode after any earlier code path. Fix by iterating once, collecting both tensors together, wrapping in `no_grad`, and reporting slice metrics with intervals.
- **Common mistakes:** commenting only on `no_grad`.
- **Follow-ups:** how would you catch the shuffle bug automatically in CI?
</details>

### Research practice and behavioural

**Q24 · Mid · Reproduce a paper.** You have two weeks and the paper has no code. How do you proceed?

<details><summary>Answer guide</summary>

- **Testing:** reproduction method, the main hiring signal for research engineers.
- **Strong answer:** extract the claim you will test and the single number that would confirm it; write down everything the paper does not specify (initialisation, schedule, tokenisation, data cleaning, evaluation protocol) and your chosen values; build the smallest version that could show the effect; reproduce the baseline first, because a baseline you cannot match invalidates everything after it; log every run with its config; then scale up only if the small version shows the trend. Publish the gap honestly, including where you deviated and what you could not match. Note the measured difficulty: agents averaged 21% on author-approved replication rubrics for 20 ICML papers ([PaperBench, 2025](https://arxiv.org/abs/2504.01848)).
- **Common mistakes:** full-scale run on day one; silently substituting a different dataset.
- **Follow-ups:** your baseline is 3 points below the paper's; what do you do?
</details>

**Q25 · NG · Tokenisation.** Why does the tokeniser matter for a Hindi–English model, and what goes wrong?

<details><summary>Answer guide</summary>

- **Testing:** an unglamorous detail that decides real quality.
- **Strong answer:** byte-pair or unigram vocabularies trained mostly on English fragment Devanagari and Romanised Hindi into many more tokens per word, so the same sentence costs more context, more compute and more money, and rare-token embeddings are undertrained. Code-mixed text multiplies the problem. Measure tokens per word per language on your own corpus, consider training or extending the vocabulary with in-language data, and check that evaluation sets are not penalised by truncation. Byte-level fallbacks prevent unknown tokens but do not fix the length inflation.
- **Common mistakes:** treating the tokeniser as fixed infrastructure.
- **Follow-ups:** you extend the vocabulary of a pretrained model; what must you do to the embedding matrix and the training recipe?
</details>

**Q26 · Mid · Negative result.** Tell me about an experiment that did not work, and what you did with it.

<details><summary>Answer guide</summary>

- **Testing:** research honesty and judgement (rubric 11).
- **Strong answer:** the hypothesis and why it was plausible; the design that could have falsified it; the result with its uncertainty; the checks you ran before accepting the negative (implementation verified against a known result, baseline tuned equally, enough seeds); what you concluded and what you stopped doing because of it; and how you wrote it up so colleagues did not repeat it. A good answer shows a kill criterion decided in advance.
- **Common mistakes:** a story where the experiment secretly worked; no stopping rule.
- **Follow-ups:** how long do you give an idea before abandoning it, and who decides?
</details>

**Q27 · Mid · Using AI assistants in research.** How do you use them, and where do you refuse?

<details><summary>Answer guide</summary>

- **Testing:** the AI-collaboration dimension (rubric 8) in a research setting.
- **Strong answer:** useful for boilerplate, data loaders, plotting, config sweeps, translating code between frameworks, and drafting kernel variants that you then test adversarially; agents can genuinely beat experts on short, well-scored tasks ([RE-Bench](https://arxiv.org/abs/2411.15114)). Refuse or verify hard where the scoring signal is what you are designing: evaluation sets, verifiers, statistical analysis and claims. Concrete practices: review every accepted line, keep a log of rejected suggestions and why, re-derive any mathematics by hand, never let an assistant choose the held-out set, and disclose tool use in the write-up. Note the AI Index 2026's finding of "learning penalties" for engineers who leaned heavily on AI while learning.
- **Common mistakes:** "I use it for everything"; or refusing it entirely.
- **Follow-ups:** an assistant produces a kernel 2× faster than yours; what tests must pass before you use it?
</details>

**Q28 · Sr · Research direction.** You are given three months and eight GPUs. Pick a problem and defend the choice.

<details><summary>Answer guide</summary>

- **Testing:** taste, scoping and honesty about compute.
- **Strong answer:** name a question whose answer changes a decision, is measurable at your scale, and is not already settled; state the cheapest experiment that would distinguish the hypotheses, the metric, the baseline, and the result that would make you abandon it. Show awareness of what eight GPUs can and cannot answer — small-scale studies on optimisation, data curation, evaluation design, efficiency and interpretability are tractable; frontier pretraining claims are not — and say which published result you would extend rather than restart. Finish with the deliverable: a reproduction plus one extension, with code and an honest write-up.
- **Common mistakes:** a project that needs a thousand GPUs; no falsification criterion.
- **Follow-ups:** halfway through, a lab publishes your result. What now?
</details>

## Sources

Checked October 2026.

- Vaswani et al., *Attention Is All You Need* (arXiv 1706.03762): https://arxiv.org/abs/1706.03762
- Ioffe and Szegedy, *Batch Normalization* (arXiv 1502.03167): https://arxiv.org/abs/1502.03167 ; Ba, Kiros and Hinton, *Layer Normalization* (arXiv 1607.06450): https://arxiv.org/abs/1607.06450 ; Zhang and Sennrich, *Root Mean Square Layer Normalization* (arXiv 1910.07467): https://arxiv.org/abs/1910.07467
- Su et al., *RoFormer: Enhanced Transformer with Rotary Position Embedding* (arXiv 2104.09864): https://arxiv.org/abs/2104.09864
- Shazeer, *Fast Transformer Decoding: One Write-Head is All You Need* (arXiv 1911.02150): https://arxiv.org/abs/1911.02150 ; Ainslie et al., *GQA* (arXiv 2305.13245): https://arxiv.org/abs/2305.13245
- Dao et al., *FlashAttention* (arXiv 2205.14135): https://arxiv.org/abs/2205.14135 ; Dao, *FlashAttention-2* (arXiv 2307.08691): https://arxiv.org/abs/2307.08691
- Kingma and Ba, *Adam* (arXiv 1412.6980): https://arxiv.org/abs/1412.6980 ; Loshchilov and Hutter, *Decoupled Weight Decay Regularization* (arXiv 1711.05101): https://arxiv.org/abs/1711.05101
- Kaplan et al., *Scaling Laws for Neural Language Models* (arXiv 2001.08361): https://arxiv.org/abs/2001.08361 ; Hoffmann et al., *Training Compute-Optimal Large Language Models* (arXiv 2203.15556): https://arxiv.org/abs/2203.15556
- Ho, Jain and Abbeel, *Denoising Diffusion Probabilistic Models* (arXiv 2006.11239): https://arxiv.org/abs/2006.11239
- Hu et al., *LoRA* (arXiv 2106.09685): https://arxiv.org/abs/2106.09685 ; Dettmers et al., *QLoRA* (arXiv 2305.14314): https://arxiv.org/abs/2305.14314
- Ouyang et al., *Training language models to follow instructions with human feedback* (arXiv 2203.02155): https://arxiv.org/abs/2203.02155 ; Schulman et al., *PPO* (arXiv 1707.06347): https://arxiv.org/abs/1707.06347 ; Rafailov et al., *Direct Preference Optimization* (arXiv 2305.18290): https://arxiv.org/abs/2305.18290
- Rajbhandari et al., *ZeRO* (arXiv 1910.02054): https://arxiv.org/abs/1910.02054
- Henderson et al., *Deep Reinforcement Learning that Matters* (arXiv 1709.06560): https://arxiv.org/abs/1709.06560 ; Recht et al., *Do ImageNet Classifiers Generalize to ImageNet?* (arXiv 1902.10811): https://arxiv.org/abs/1902.10811
- Elhage et al., *Toy Models of Superposition* (arXiv 2209.10652): https://arxiv.org/abs/2209.10652
- Wijk et al., *RE-Bench* (arXiv 2411.15114): https://arxiv.org/abs/2411.15114 ; Starace et al., *PaperBench* (arXiv 2504.01848): https://arxiv.org/abs/2504.01848
- TechCrunch, *Sakana walks back claims that its AI can dramatically speed up model training* (21 Feb 2025): https://techcrunch.com/2025/02/21/sakana-walks-back-claims-that-its-ai-can-dramatically-speed-up-model-training/ ; MacDiarmid et al., *Natural Emergent Misalignment from Reward Hacking in Production RL* (arXiv 2511.18397): https://arxiv.org/abs/2511.18397
- DINOv3 (arXiv 2508.10104): https://arxiv.org/abs/2508.10104
- Stanford HAI, *AI Index Report 2026*: https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf
- Loop structure and AI policies: [DLR role page](../../01_market_map/roles/DLR_deep_learning.md), [Deep Learning major, section 8](../../../03_majors/deep_learning/README.md), and [section README §6](../README.md#6-company-policies-allowed-required-or-banned)

_Last reviewed: 2026-10_
