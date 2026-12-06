# Worked Example: Diffusion Score Matching

**Question:** Why can we train a model to estimate the marginal Score without evaluating the marginal density?

For a variance-preserving forward process, define:

```math
x_t = sqrt(alpha_bar_t) x_0 + sqrt(1-alpha_bar_t) epsilon
epsilon ~ Normal(0,I)
```

The conditional distribution is Gaussian:

```math
p_t(x_t | x_0) = Normal(sqrt(alpha_bar_t)x_0, (1-alpha_bar_t)I)
```

Its conditional Score is computable:

```math
grad_(x_t) log p_t(x_t | x_0) = -epsilon / sqrt(1-alpha_bar_t)
```

The marginal density, however, integrates all possible originals:

```math
p_t(x_t) = integral p_t(x_t|x_0) p_data(x_0) dx_0
```

We need not evaluate this high-dimensional integral. Under usual regularity conditions, the Fisher identity gives:

```math
E[grad_(x_t) log p_t(x_t|x_0) | x_t] = grad_(x_t) log p_t(x_t)
```

MSE training against conditional Scores therefore estimates the **marginal** Score when the network sees only `x_t,t`.

## Distinctions
- `p_t(x_t|x_0)`: forward noising around a particular clean image.
- `p_t(x_t)`: marginal mixture over all clean images.
- `p_t(x_t|c)`: distribution given a *generation condition* such as “dog” or text.
- Unconditional generation uses marginal Score; controllable class/text generation learns or guides a conditional Score.

## Mapping to PyTorch-style pseudocode
```python
noise = torch.randn_like(x0)
xt = scheduler.add_noise(x0, noise, t)
noise_pred = model(xt, t).sample
loss = F.mse_loss(noise_pred, noise)
```

| Math | Code | Meaning |
|---|---|---|
| `epsilon` | `noise` | sampled Gaussian noise |
| `x_t` | `xt` | noisy image |
| `epsilon_theta` | `noise_pred` | predicted noise |
| `E ||epsilon_theta-epsilon||^2` | `F.mse_loss(...)` | simple DDPM noise objective |

**Caveat:** the simplified noise-prediction MSE and unweighted denoising Score Matching differ by time-dependent weighting. The code above is explanatory pseudocode, not an executed training script.

**Related questions:** Why is the marginal Score used at generation? How does class-conditioning modify the Score? How does CFG change the sampling direction?
