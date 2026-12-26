# Generative AI beyond text: diffusion, GANs and VAEs

> Models that learn what real data looks like, and then produce new pictures, sounds and videos of the same kind.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L3 → L4 | 30 minutes | [Neural networks](neural_networks.md), [Probability](../03_cs_core/probability.md) | [DLR305](../../03_majors/deep_learning/year_3/DLR305_generative_models_vaes_gans_and_diffusion/README.md), [DLR402](../../03_majors/deep_learning/year_4/DLR402_multimodal_models/README.md) |

## What it is and why it exists

Most models answer a question about data: is this a cat, what will sales be. A **generative model** learns the data itself well enough to produce new examples of it.

That is hard. A small colour image of 512 by 512 pixels is about 786,000 numbers. Almost every possible setting of those numbers looks like static. Real photographs are a tiny, oddly shaped corner of that space. The model must learn where that corner is.

The common trick is to start from something easy to produce, **random noise**, and learn to turn it into realistic data. Different noise gives a different result.

Three families are worth knowing. [Language models](large_language_models.md) are also generative; they produce one token at a time.

## How it works

### Autoencoders and VAEs

An **autoencoder** has two parts. The **encoder** squeezes an input into a short list of numbers, the **latent code**. The **decoder** rebuilds the input from it. Training makes the rebuilt version match the original.

A plain autoencoder cannot generate well, because the codes it uses are scattered and most random codes decode to rubbish. A **variational autoencoder (VAE)** fixes this. The encoder outputs a small cloud (a mean and a spread) instead of a point, and an extra loss pulls all the clouds towards a standard bell curve. Then you can draw a code from that bell curve and decode it.

### GANs

A **generative adversarial network (GAN)**, introduced in 2014, trains two networks against each other. The **generator** turns noise into samples. The **discriminator** tries to tell them from real ones. The generator improves by fooling the discriminator.

GANs produce sharp results in a single pass, so they are fast. They are also delicate to train. A known failure is **mode collapse**: the generator finds a few outputs that fool the judge and stops covering the rest.

### Diffusion

**Diffusion** splits one hard job into many easy ones.

```mermaid
flowchart LR
    X0["Real image"] -->|"add a little noise"| X1["Slightly noisy"]
    X1 -->|"add more"| X2["Very noisy"]
    X2 -->|"add more"| XT["Pure noise"]
    XT -.->|"remove a little noise"| X2
    X2 -.->|"remove more"| X1
    X1 -.->|"remove the rest"| X0
```

The **forward process** (solid arrows) adds Gaussian noise in many small steps until nothing is left. It needs no learning. There is a shortcut formula that jumps straight to any step:

`x_t = √ᾱ_t · x_0 + √(1 − ᾱ_t) · noise`

Here `ᾱ_t` is the share of the original signal that survives at step `t`. It falls from near 1 to near 0.

The **reverse process** (dotted arrows) is learned. During training you take a real image, pick a random step, add that much noise, and ask a network: which noise did I add? The loss is just the squared error of its guess. This is stable, much more so than the GAN game.

To generate, start with pure noise and repeat: guess the noise, subtract part of it, add a little fresh noise. The DDPM paper (2020) used 1,000 steps. Later methods such as DDIM need far fewer, and **flow matching** trains the network to predict a direction of travel from noise to data, which allows straighter paths.

### Latent diffusion and text control

Running 786,000 numbers through a large network many times is expensive. **Latent diffusion** first uses an autoencoder to compress the image, runs diffusion on the small latent code, and decodes once at the end. The denoising network is often a U-Net (a convolutional design) or a [Transformer](transformers.md) over patches.

```mermaid
flowchart LR
    P["Text prompt"] --> TE["Text encoder"]
    TE --> D["Denoiser, run many times"]
    N["Random latent noise"] --> D
    D -->|"next step"| D
    D --> Z["Clean latent"]
    Z --> V["Decoder"]
    V --> I["Image"]
```

**Classifier-free guidance** controls how strongly the prompt is followed. The model is trained both with and without the prompt. At each step you compute both guesses and push further in the direction of the difference. A larger **guidance weight** follows the prompt more closely and gives less variety. Too large, and images look harsh and over-saturated.

### Audio and video

The same ideas carry over. **Audio** can be generated as a waveform, as a spectrogram (a picture of frequencies over time), or as a sequence of compressed audio tokens fed to a language-style model. **Video** adds a time axis: the model must keep objects consistent from frame to frame, which needs attention across time and a great deal of compute. Keeping long videos physically consistent is hard.

## Worked example

**Diffusion in one dimension.** The "real data" is two clumps of numbers, at −2 (30%) and +2 (70%). For such simple data the best possible noise guess has an exact formula, so we use it and train nothing. A real system trains a network to approximate this same function.

```python
import math
import random

MODES, WEIGHTS, SPREAD = (-2.0, 2.0), (0.3, 0.7), 0.8   # the "real data": two clumps
T = 200
betas = [1e-4 + (0.05 - 1e-4) * t / (T - 1) for t in range(T)]
alpha_bar, running = [], 1.0
for b in betas:
    running *= 1 - b
    alpha_bar.append(running)                             # share of the signal left after step t

def noise_guess(x, t, which=None):
    """The ideal denoiser for this data. A real model is a network trained to imitate it."""
    a = alpha_bar[t]
    var = a * SPREAD ** 2 + (1 - a)
    parts = [w * math.exp(-(x - math.sqrt(a) * m) ** 2 / (2 * var)) for m, w in zip(MODES, WEIGHTS)]
    if which is not None:                                 # conditional: only one clump exists
        parts = [p if i == which else 0.0 for i, p in enumerate(parts)]
    mean = sum(p * math.sqrt(a) * m for p, m in zip(parts, MODES)) / sum(parts)
    return math.sqrt(1 - a) * (x - mean) / var

def generate(n, guess, seed):
    rng = random.Random(seed)
    xs = [rng.gauss(0, 1) for _ in range(n)]              # start from pure noise
    for t in reversed(range(T)):
        b, a = betas[t], alpha_bar[t]
        for i, x in enumerate(xs):
            x = (x - b / math.sqrt(1 - a) * guess(x, t)) / math.sqrt(1 - b)
            xs[i] = x + (math.sqrt(b) * rng.gauss(0, 1) if t else 0.0)
    return xs

def stats(xs):
    mean = sum(xs) / len(xs)
    return mean, math.sqrt(sum((x - mean) ** 2 for x in xs) / len(xs))

print("forward: add noise to a data point at +2")
for t in (0, 49, 99, 199):
    a = alpha_bar[t]
    print(f"  step {t + 1:>3}: mean {math.sqrt(a) * 2:.2f}, noise spread {math.sqrt(1 - a):.2f}")

xs = generate(1000, noise_guess, seed=1)
print("reverse: 1000 samples made from noise")
for low in range(-4, 4):
    share = sum(low <= x < low + 1 for x in xs) / len(xs)
    print(f"  {low:+d} to {low + 1:+d} {'#' * round(share * 50)} {share:.0%}")

print("guidance towards the +2 clump")
for w in (0, 1, 3, 7):
    def guided(x, t, w=w):
        plain = noise_guess(x, t)
        return plain + w * (noise_guess(x, t, which=1) - plain)
    ys = generate(500, guided, seed=2)
    mean, spread = stats(ys)
    print(f"  w={w}: mean {mean:+.2f}, spread {spread:.2f}, share above zero {sum(y > 0 for y in ys) / len(ys):.0%}")
```

Output:

```text
forward: add noise to a data point at +2
  step   1: mean 2.00, noise spread 0.01
  step  50: mean 1.71, noise spread 0.52
  step 100: mean 1.06, noise spread 0.85
  step 200: mean 0.16, noise spread 1.00
reverse: 1000 samples made from noise
  -4 to -3 ## 4%
  -3 to -2 ###### 12%
  -2 to -1 ##### 11%
  -1 to +0 ## 3%
  +0 to +1 ### 7%
  +1 to +2 ############### 30%
  +2 to +3 ############# 26%
  +3 to +4 #### 8%
guidance towards the +2 clump
  w=0: mean +0.74, spread 2.01, share above zero 68%
  w=1: mean +1.99, spread 0.78, share above zero 99%
  w=3: mean +2.21, spread 0.71, share above zero 100%
  w=7: mean +2.36, spread 0.70, share above zero 100%
```

Read it in three parts. Forward: by step 200 the data point is indistinguishable from noise. Reverse: noise turns back into two clumps, with roughly the 30 to 70 split of the data. Guidance: `w=0` ignores the condition, `w=1` follows it, and larger values push the results past the real centre of +2 and squeeze the variety. That is over-guidance in one line of numbers.

## Where it is used

- **Image creation and editing:** drafts for design, filling a removed object (**inpainting**), extending a picture, upscaling.
- **Speech:** natural text-to-speech, dubbing, restoring noisy recordings, giving a voice back to people who have lost theirs.
- **Video and games:** previews, effects, textures and assets.
- **Science:** proposing molecule and protein structures to test in a laboratory.
- **Data:** synthetic examples for training, used with care, since they copy the gaps of the model that made them.

## Choices and trade-offs

| Family | Sample speed | Quality and variety | Training |
|---|---|---|---|
| VAE | One pass | Smooth, often blurry | Stable |
| GAN | One pass | Sharp, may miss variety | Delicate |
| Diffusion and flow matching | Many passes, reducible | Sharp and varied | Stable, needs much compute |
| Autoregressive (token by token) | One pass per token | Strong for audio and also used for images | Stable |

The families are often combined. Latent diffusion uses an autoencoder inside, and **distillation** can turn a many-step diffusion model into a few-step one.

To build a product, do not train from scratch. Use a hosted service or an open model, and check the licence for commercial use.

### Misuse, provenance and law

The same tools can fake a person's face or voice, produce non-consensual intimate images, and support fraud and false news. Making such content of real people without consent is harmful and often illegal.

Defences work in layers, and none is complete:

- **Provenance metadata.** The open **C2PA** standard attaches signed "Content Credentials" that record how a file was made and edited. Metadata can be removed, so its absence proves nothing.
- **Watermarks** hidden in the content by the generator. They help only for systems that add them.
- **Detectors.** They make mistakes both ways and age quickly.
- **Process.** Confirm unusual requests, especially for money, through a second channel you already trust.

Law is moving. In the **EU**, the AI Act's transparency duties, including labelling deepfakes and machine-readable marking of generated content, apply from 2 August 2026. For the machine-readable marking duty, systems already on the market before that date had until 2 December 2026. In **India**, amended IT Rules in force since 20 February 2026 require platforms to label synthetic content prominently. Check the current text before you ship.

## Common mistakes

1. **Judging from your best samples.** Ten good pictures from a hundred tries describe your patience, not the model. Show a fixed set of prompts and seeds.
2. **Turning guidance up to fix everything.** It trades variety and natural look for obedience.
3. **Forgetting the seed.** Record seed, model version, settings and prompt, or you cannot reproduce a result.
4. **Treating one score as quality.** Common image metrics compare statistics of many samples. They miss wrong text, extra fingers and broken physics. Look at the outputs.
5. **Ignoring data rights and consent.** Who is in the training data, and who is in your fine-tuning set, are both your problem.

## What strong engineers know

- **Most of the control is in the conditioning.** A reference image, a mask, a depth map or a pose usually gets you closer than a longer prompt.
- **Cost is steps times network size times resolution.** Halving the steps, working in a smaller latent space or distilling the model changes the bill more than small code tuning.
- **Generated text and fine structure are stress tests.** Lettering, hands, counts and reflections show where a model has learned appearance without structure.
- **Models can memorise.** Images that appear many times in training can come out almost unchanged. Check outputs against your sources when rights matter.
- **Design for disclosure from the start.** Adding labels, logs and provenance to a finished product is far harder than building them in.

## Practice

1. **Change the data (30 min).** Give the 1-D demo three clumps. *Done when* the reverse histogram shows all three in roughly the right shares.
2. **Cut the steps (1 hour).** Run with `T` set to 100, 50 and 10, raising the largest beta so that little signal remains at the end. *Done when* you can say at what point the samples stop matching the data.
3. **Train a tiny denoiser (a weekend).** Replace `noise_guess` with a small network trained on points drawn from the two clumps, on a CPU. *Done when* its histogram is close to the exact one and you can show both.

## Check yourself

<details><summary>1. Why can the forward process jump straight to step 150?</summary>

Adding Gaussian noise many times is the same as adding one larger Gaussian noise with a combined size. The formula with `ᾱ_t` gives it directly.
</details>

<details><summary>2. What does the network predict during diffusion training in the DDPM design?</summary>

The noise that was added to a real example at a randomly chosen step.
</details>

<details><summary>3. What is mode collapse?</summary>

A GAN generator produces only a few kinds of output that fool the discriminator, and no longer covers the variety in the data.
</details>

<details><summary>4. Why is latent diffusion cheaper?</summary>

The repeated denoising runs on a compressed representation that has far fewer numbers than the pixels. The full image is decoded only once.
</details>

<details><summary>5. A photo has no Content Credentials. Is it fake?</summary>

No. Most files have none, and metadata can be stripped. Absence tells you nothing either way.
</details>

## Watch and read

- [But how do AI images and videos actually work?](https://www.youtube.com/watch?v=iv-5mZ_9CPY), a Welch Labs guest video on 3Blue1Brown. Diffusion with pictures, and how text steers it.
- [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239). The paper behind the two algorithms used above.
- [Flow Matching for Generative Modeling](https://arxiv.org/abs/2210.02747). The next step, for readers comfortable with calculus.

## Sources

Checked December 2026.

- [Kingma and Welling, Auto-encoding variational Bayes](https://arxiv.org/abs/1312.6114)
- [Goodfellow and others, Generative adversarial networks](https://arxiv.org/abs/1406.2661)
- [Ho, Jain and Abbeel, DDPM](https://arxiv.org/abs/2006.11239) (both processes, 1,000 steps, training loss)
- [Rombach and others, Latent diffusion](https://arxiv.org/abs/2112.10752)
- [Ho and Salimans, Classifier-free diffusion guidance](https://arxiv.org/abs/2207.12598)
- [Lipman and others, Flow matching](https://arxiv.org/abs/2210.02747)
- [C2PA specifications](https://spec.c2pa.org/specifications/)
- [European Commission: FAQ on the code of practice for AI-generated content](https://digital-strategy.ec.europa.eu/en/faqs/code-practice-transparency-ai-generated-content) (EU dates)
- [Regulation (EU) 2026/1744, amending the AI Act](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng/html) (the 2 December 2026 date for systems already on the market)
- [MeitY: FAQ on the IT Rules amendment of 10 February 2026](https://www.meity.gov.in/static/uploads/2025/10/065b6deb585441b5ccdf8be42502a49c.pdf) (in force 20 February 2026, prominent labelling)

_Last reviewed: 2026-12_
