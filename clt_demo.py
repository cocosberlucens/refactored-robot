# CLT Deep Dive: From Chaos to the Bell Curve
# Phase 1, Bite 4 (Preview/Deep Dive)

import numpy as np
import matplotlib.pyplot as plt

def get_chaotic_data(n_samples):
    """
    Generates a non-normal, 'chaotic' distribution.
    In this case, a mixture of two uniform distributions and some spikes.
    """
    s1 = np.random.uniform(0, 10, n_samples // 2)
    s2 = np.random.uniform(50, 60, n_samples // 2)
    return np.concatenate([s1, s2])

def generate_averages(n_experiments, sample_size):
    """
    PRODUCTIVE FRICTION EXERCISE:
    
    1. Create an empty list or array to store results.
    2. Loop 'n_experiments' times.
    3. In each iteration:
        a. Generate a new set of data using `get_chaotic_data(sample_size)`.
        b. Calculate the MEAN of that specific sample.
        c. Append that mean to your results.
    4. Return the results as a NumPy array.
    
    HINT: Use np.mean() or the .mean() method on an array.
    """
    # --- YOUR CODE HERE ---
    pass
    # ----------------------

def visualize_results():
    # Setup
    n_experiments = 10000
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # 1. Visualize the Source of Chaos
    raw_data = get_chaotic_data(1000)
    ax1.hist(raw_data, bins=50, color='red', alpha=0.6)
    ax1.set_title("Source Distribution (Chaos)")
    ax1.set_xlabel("Value")
    ax1.set_ylabel("Frequency")

    # 2. Visualize the Averages (The CLT in action)
    # Experiment with sample_size. Try 2, 5, 30, 100.
    sample_size = 30 
    averages = generate_averages(n_experiments, sample_size)
    
    if averages is not None:
        ax2.hist(averages, bins=50, color='blue', alpha=0.6)
        ax2.set_title(f"Distribution of Means (Sample Size = {sample_size})")
        ax2.set_xlabel("Average Value")
    else:
        ax2.text(0.5, 0.5, "Incomplete: Implement generate_averages()", 
                 ha='center', va='center', transform=ax2.transAxes)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    visualize_results()
