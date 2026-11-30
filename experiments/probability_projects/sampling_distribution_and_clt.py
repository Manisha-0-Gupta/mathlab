"""
Sampling Distributions and the Central Limit Theorem

Populations:

    1. Unifrom(0,1)
    2. Exponential(rate=1)
    3. Bernoulli(p=0.3)

Objective:
    Observe how the sampling distributions of sample means
    approach the standard noraml distribution as sample size increases

"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(42)

SAMPLE_SIZES = [5, 10, 30, 100, 500]
REPETITIONS = 10_000

OUTPUT_DIR = (
    Path(__file__).resolve().parents[2]
    / "docs"
    / "probability_projects"
    / "images"
    / "clt"
)

# -------------------------------------------------------------------------------------------------------
# POPULATION PARAMETERS
# -------------------------------------------------------------------------------------------------------

DISTRIBUTIONS = {
    "Uniform": {"mean": 0.5, "std": np.sqrt(1 / 12)},
    "Exponential": {"mean": 1, "std": 1},
    "Bernoulli": {"mean": 0.3, "std": np.sqrt(0.21)},
}

# -----------------------------------------------------------------------
# POPULATION SAMPLERS
# -----------------------------------------------------------------------


def uniform_sampler(rng, size):
    return rng.uniform(0, 1, size=size)


def exponential_sampler(rng, size):
    return rng.exponential(scale=1, size=size)


def bernoulli_sampler(rng, size):
    return rng.binomial(n=1, p=0.3, size=size)


SAMPLERS = {
    "Uniform": uniform_sampler,
    "Exponential": exponential_sampler,
    "Bernoulli": bernoulli_sampler,
}

# ------------------------------------------------------------------------
# GENERATE SAMPLE MEANS
# ------------------------------------------------------------------------


def generate_sample_means(sampler, sample_lst, repetitions, rng):
    results = {}  # sample means

    for sample_size in sample_lst:
        samples = sampler(rng, (repetitions, sample_size))
        results[sample_size] = samples.mean(axis=1)

    return results


# --------------------------------------------------------
# STANDARDIZE SAMPLE MEANS
# ------------------------------------------------------


def standardize_sample_means(
    sample_means, population_mean, population_std, sample_size
):

    standard_error = population_std / np.sqrt(sample_size)

    z_scores = (sample_means - population_mean) / standard_error

    return z_scores


def standardize_all_sample_sizes(results, mean, std, sample_sizes):
    standardized_results = {}

    for n in sample_sizes:
        standardized_results[n] = standardize_sample_means(results[n], mean, std, n)

    return standardized_results


# ----------------------------------------------------
# std normal pdf
# ----------------------------------------------------


def standard_normal_pdf(z):
    return (1 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * z**2)


# ------------------------------------------------------
# plot sampling distribution
# -----------------------------------------------------
def plot_sampling_distributions(results, population_name):

    sample_sizes = list(results.keys())

    x_min = min(data.min() for data in results.values())
    x_max = max(data.max() for data in results.values())

    fig, axes = plt.subplots(len(sample_sizes), 1, figsize=(9, 15), squeeze=False)
    axes = axes.flatten()

    for ax, n in zip(axes, sample_sizes):
        ax.hist(results[n], bins=30)

        ax.set_title(f"Sample Size = {n}", pad=8)
        ax.set_xlim(x_min, x_max)
        ax.set_ylabel("Frequency")
        ax.grid(alpha=0.3)

    axes[-1].set_xlabel("Sample Mean")

    fig.suptitle(f"{population_name}:Sampling Distribution", fontsize=15, y=0.995)

    fig.tight_layout(rect=[0, 0, 1, 0.96], h_pad=3)

    fig.savefig(
        OUTPUT_DIR / f"{population_name.lower()}_sampling.png",
        dpi=200,
        bbox_inches="tight",
    )

    plt.show()
    plt.close(fig)


# -------------------------------------------------
# plot standardized distributions for all n


def plot_standardized_distributions(standardized_results, population_name):

    sample_sizes = list(standardized_results.keys())

    fig, axes = plt.subplots(len(sample_sizes), 1, figsize=(9, 15), squeeze=False)
    axes = axes.flatten()

    z_min = min(data.min() for data in standardized_results.values())
    z_max = max(data.max() for data in standardized_results.values())

    z_values = np.linspace(z_min, z_max, 500)
    pdf_values = standard_normal_pdf(z_values)

    for ax, n in zip(axes, sample_sizes):
        z = standardized_results[n]

        ax.hist(z, bins=40, density=True, alpha=0.7, label="Empirical Distribution")

        ax.plot(z_values, pdf_values, "r--", label="Standard Normal PDF")

        ax.set_title(f"Sample Size = {n}", pad=8)
        ax.set_ylabel("Probability Density")
        ax.set_xlim(z_min, z_max)
        ax.legend()
        ax.grid(alpha=0.3)

    axes[-1].set_xlabel("Z-score")

    fig.suptitle(
        f"{population_name}: Standardized Sampling Distributions", fontsize=14, y=0.995
    )

    fig.tight_layout(rect=[0, 0, 1, 0.97], h_pad=3)

    fig.savefig(
        OUTPUT_DIR / f"{population_name.lower()}_standardized.png",
        dpi=200,
        bbox_inches="tight",
    )

    plt.show()
    plt.close(fig)


# --------------------------------------------------------
def calculate_metrics(z_scores):
    z_mean = z_scores.mean()
    z_std = z_scores.std()

    return {"z_mean": z_mean, "z_std": z_std}


def display_metrics(result_metrices):

    for name, sample_results in result_metrices.items():
        print(f"\n{name.upper()}")
        print("-" * 55)

        print(f"{'Sample Size':<15}{'Empirical Mean':<20}{'Empirical SD':<15}")

        for n, values in sample_results.items():
            print(f"{n:<15}{values['z_mean']:<20.4f}{values['z_std']:<15.4f}")


# ------------------------------------------------------
# VISUALIZE RESULTS
# ------------------------------------------------------
def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    results = {}

    for name, sampler in SAMPLERS.items():
        results[name] = generate_sample_means(sampler, SAMPLE_SIZES, REPETITIONS, rng)

    standardized_results = {}

    for name, parameters in DISTRIBUTIONS.items():
        standardized_results[name] = standardize_all_sample_sizes(
            results[name], parameters["mean"], parameters["std"], SAMPLE_SIZES
        )

    result_metrics = {}

    for name in standardized_results:
        result_metrics[name] = {}
        for n in SAMPLE_SIZES:
            result_metrics[name][n] = calculate_metrics(standardized_results[name][n])

    display_metrics(result_metrics)

    for name, result in results.items():
        plot_sampling_distributions(result, name)

    for name, distribution_results in standardized_results.items():
        plot_standardized_distributions(distribution_results, name)

    print(f"\nAll figures saved to:\n{OUTPUT_DIR}")


if __name__ == "__main__":
    main()
