
# Sampling Distributions and the Central Limit Theorem

## Overview

This experiment investigates the Central Limit Theorem (CLT)
through computational simulation.

It examines how the sampling distributions of sample means
change as sample size increases across three populations:

- Uniform distribution: Uniform(0, 1)
- Exponential distribution: Exponential(rate = 1)
- Bernoulli distribution: Bernoulli(p = 0.3)

The sample means are standardized and compared against the
standard normal distribution to investigate convergence
towards normality.

## Objectives

- Understand the behaviour of sampling distributions.
- Investigate the effect of increasing sample size.
- Compare convergence across different population distributions.
- Validate the theoretical mean and standard deviation of
  standardized sample means.
- Demonstrate the Central Limit Theorem computationally.

---

## Mathematical Background

### Sampling Distribution

A sampling distribution is the probability distribution of
a statistic calculated from repeated samples drawn from a
population.

For a sample of size $n$, the sample mean is defined as:

$$
\bar{X} = \frac{1}{n}\sum_{i=1}^{n}X_i
$$

For independent and identically distributed observations:

$$
E[\bar{X}] = \mu
$$

$$
\operatorname{Var}(\bar{X}) = \frac{\sigma^2}{n}
$$

The standard deviation of the sampling distribution,
known as the standard error, is:

$$
SE(\bar{X}) = \frac{\sigma}{\sqrt{n}}
$$

As sample size increases, sample means become more
concentrated around the population mean.

The inverse square-root relationship between sample size
and standard error was investigated in the previous
Monte Carlo Convergence experiment.

This experiment focuses primarily on distributional shape
and convergence towards normality.

### Central Limit Theorem

The Central Limit Theorem states that for independent and
identically distributed random variables with finite mean
and finite, non-zero variance, the standardized sample mean
converges in distribution to a standard normal random
variable as sample size approaches infinity.

$$
\frac{\bar{X}-\mu}{\sigma/\sqrt{n}}
\xrightarrow{d} N(0,1)
$$

The original population does not need to follow a normal
distribution.

### Standardization

The sample means are standardized using:

$$
Z = \frac{\bar{X}-\mu}{\sigma/\sqrt{n}}
$$

Standardization centres the theoretical distribution at
zero and scales its variance to one.

It allows sampling distributions from different populations
and sample sizes to be compared on a common scale.

Standardization itself does not make a distribution normal.
It only changes its location and scale.

### Standard Normal Probability Density Function

The standardized sampling distributions are compared
against the standard normal PDF:

$$
\phi(z) = \frac{1}{\sqrt{2\pi}}e^{-z^2/2}
$$

---

## Experimental Design

### Population Parameters

| Population | Mean | Standard Deviation | Characteristics |
|---|---:|---:|---|
| Uniform(0, 1) | 0.5 | 0.288675 | Symmetric, bounded |
| Exponential(rate = 1) | 1 | 1 | Right-skewed, continuous |
| Bernoulli(p = 0.3) | 0.3 | 0.458258 | Discrete, binary |

### Simulation Configuration

| Parameter | Value |
|---|---:|
| Sample sizes | 5, 10, 30, 100, 500 |
| Repetitions per configuration | 10,000 |
| Random seed | 42 |
| Number of populations | 3 |
| Total sampling experiments | 150,000 |
| Total individual observations | 19,350,000 |

### Simulation Methodology

For each population and sample size:

1. Generate 10,000 independent random samples.
2. Calculate the mean of each sample.
3. Construct the empirical sampling distribution.
4. Standardize the sample means using the theoretical
   population parameters.
5. Calculate the empirical mean and standard deviation
   of the standardized sample means.
6. Compare the standardized distribution against the
   standard normal PDF.

---

## Implementation

The experiment is implemented in Python using NumPy
and Matplotlib.

### NumPy

- Random number generation
- Vectorized sampling
- Sample mean calculation
- Standardization
- Empirical statistical metrics

### Matplotlib

- Sampling distribution histograms
- Standardized distribution histograms
- Standard normal PDF overlays
- Automatic figure export

### Reproducibility

A fixed random seed is used:

```python
rng = np.random.default_rng(42)
```

This ensures reproducible simulation results under the
same implementation and compatible library environment.

---

## Results and Observations

### 1. Uniform Population

The Uniform(0, 1) population is symmetric and bounded.

#### Sampling Distributions

![Uniform Sampling Distributions](images/clt/uniform_sampling.png)

As sample size increases, the sampling distribution becomes
increasingly concentrated around the population mean of 0.5.

The distribution develops a bell-shaped appearance
relatively quickly.

#### Standardized Sampling Distributions

![Uniform Standardized Distributions](images/clt/uniform_standardized.png)

After standardization, the sampling distributions can be
compared directly against the standard normal PDF.

The symmetric nature of the original population contributes
to relatively rapid convergence towards normality.

---

### 2. Exponential Population

The exponential population is continuous and strongly
right-skewed.

#### Sampling Distributions

![Exponential Sampling Distributions](images/clt/exponential_sampling.png)

For small sample sizes, the sampling distribution retains
noticeable right-skewness.

As sample size increases, the distribution becomes more
symmetric and increasingly concentrated around the
population mean of 1.

#### Standardized Sampling Distributions

![Exponential Standardized Distributions](images/clt/exponential_standardized.png)

The standardized sampling distributions gradually approach
the standard normal PDF.

Compared with the uniform population, the exponential
population exhibits more gradual convergence due to its
initial asymmetry.

---

### 3. Bernoulli Population

The Bernoulli population contains only two possible
outcomes: 0 and 1.

#### Sampling Distributions

![Bernoulli Sampling Distributions](images/clt/bernoulli_sampling.png)

For a sample of size $n$, the sample mean can take only
the values:

$$
\bar{X}\in
\left\{0,\frac{1}{n},\frac{2}{n},\ldots,1\right\}
$$

At small sample sizes, the discrete nature of the
sampling distribution is clearly visible.

As sample size increases, the possible sample means
become more closely spaced.

#### Standardized Sampling Distributions

![Bernoulli Standardized Distributions](images/clt/bernoulli_standardized.png)

The standardized sampling distribution increasingly
resembles the standard normal distribution as sample
size increases.

However, it remains discrete for every finite sample size.

This demonstrates that the Central Limit Theorem applies
to discrete populations as well as continuous populations,
provided its assumptions are satisfied.

---

## Numerical Validation

The empirical mean and standard deviation of the
standardized sample means are calculated for every
population and sample size.

The theoretical values are:

$$
E[Z] = 0
$$

$$
\operatorname{SD}(Z) = 1
$$

These properties hold for every sample size under the
assumptions of the experiment, not only for large samples.

The empirical results are close to their theoretical
values, with small deviations caused by Monte Carlo
sampling variability.

These metrics validate the centring and scaling of the
standardized sampling distributions.

However, matching the mean and standard deviation of a
normal distribution does not establish normality.

The histogram comparisons provide additional qualitative
evidence of convergence in distributional shape.

---

## Comparative Analysis

| Population | Original Shape | Observed Behaviour |
|---|---|---|
| Uniform | Symmetric | Relatively rapid convergence |
| Exponential | Right-skewed | More gradual convergence |
| Bernoulli | Discrete | Increasingly normal-shaped distribution |

The experiment illustrates how the characteristics of the
original population influence the observed convergence
towards normality.

Although the three populations have different
distributional properties, their standardized sample
means increasingly resemble the standard normal
distribution as sample size increases.

---

## Limitations

- The experiment uses a finite number of repetitions.
- Empirical results contain Monte Carlo variability.
- Histogram appearance depends on bin selection.
- Bernoulli sampling distributions remain discrete for
  every finite sample size.
- Mean and standard deviation alone cannot establish
  normality.
- Convergence is assessed visually rather than through
  a formal distributional distance metric.
- The simulation illustrates the Central Limit Theorem
  but does not constitute a mathematical proof.

---

## Conclusion

This experiment computationally illustrates the Central
Limit Theorem across symmetric, skewed and discrete
population distributions.

The results demonstrate that:

- Sampling distributions become more concentrated around
  the population mean as sample size increases.
- Standardization enables comparisons across different
  populations and sample sizes.
- Standardized sample means increasingly resemble a
  standard normal distribution.
- The original population does not need to be normally
  distributed for the Central Limit Theorem to apply.
- Population characteristics influence the observed
  convergence towards normality.

The Central Limit Theorem provides a fundamental
mathematical foundation for statistical inference,
parameter estimation and uncertainty quantification.

---

## How to Run

### Requirements

- Python 3.x
- NumPy
- Matplotlib

Install dependencies:

```bash
pip install numpy matplotlib
```

From the MathLab repository root, run:

```bash
python examples/probability_projects/sampling_distribution_clt.py
```

The script:

- Generates repeated random samples.
- Calculates and standardizes sample means.
- Displays empirical statistical metrics.
- Generates six figures.
- Automatically saves all figures as PNG files.

---

## Project Structure

```text
MathLab/
├── examples/
│   └── probability_projects/
│       └── sampling_distribution_clt.py
│
└── docs/
    └── probability_projects/
        ├── sampling_distribution_clt.md
        └── images/
            └── clt/
                ├── uniform_sampling.png
                ├── uniform_standardized.png
                ├── exponential_sampling.png
                ├── exponential_standardized.png
                ├── bernoulli_sampling.png
                └── bernoulli_standardized.png
```
