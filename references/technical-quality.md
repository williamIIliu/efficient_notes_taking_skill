# Technical Study Notes: Three Quality Gates

## A. Mathematical derivation completeness
For every nontrivial derivation, check:

1. **Symbols:** define each variable and its domain, tensor shape and parameter dependence.
2. **Assumptions:** state distributions, independence, differentiability, boundary conditions, approximation regime.
3. **Transitions:** justify each equality, expectation, differentiation under integral, variable substitution, or limit; no unexplained leaps.
4. **Consistency:** check signs, factors, dimensions/units, time direction and indices.
5. **Special cases:** test zero-noise/no-conditioning/large-small-variance limits when relevant.
6. **Scope:** distinguish identity vs approximation vs model prediction; identify conditional vs marginal distributions.

Mark any unsupported step `待核验`. Do not invent citations or refer to tests not executed.

## B. Question-driven conceptual connections
Represent an explanatory note as:

`Question → Short answer → Motivation → Definitions → Derivation → Algorithm → Concept links → Unresolved`

Connect only meaningful relationships such as:
- *requires* / *is a special case of* / *differs from* / *is implemented by* / *implies*.
- Preserve the original question's intent; do not merge conditional score and marginal score.

Example:
- “Why is marginal Score needed?” → generation starts with noisy `x_t` and no known clean `x_0`.
- “How to control cat/dog generation?” → learn conditional Score given class `c`.

## C. Formula ↔ code traceability
Use this compact table for important equations:

| Formula term | Code expression | Shape | Convention | Verification |
|---|---|---|---|---|
| `x_t` | `noisy_images` | `[B,C,H,W]` | selected time step | static inspection |
| `ε` | `noise` | `[B,C,H,W]` | standard Gaussian | sampler check |
| `ε_θ(x_t,t)` | `noise_pred` | `[B,C,H,W]` | noise prediction | output contract |
| `||ε_θ−ε||²` | `F.mse_loss(noise_pred,noise)` | scalar | mean reduction | manual check |

For production code: also verify time discretization, broadcasting, normalization, training/eval behavior, and expected gradient flow. Do not claim actual runtime execution from pseudocode.

## D. Confidence / provenance
Use `来自资料` for direct source support, `推导或解释` for own logic, and `待核验` for questionable steps. If external references are used, preserve title, URL, version and accessed date when available.
