# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo",
#     "numpy",
#     "matplotlib",
# ]
# ///

import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium", app_title="The Geometry of Average")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    return mo, np


@app.cell
def _(mo):
    mo.md(r"""
    # The Geometry of "Average"

    ## Bite 2 Follow-up / Bite 3 Preview

    ---

    ### The Hidden Optimization Problem

    In statistics, we often memorize:
    - **Mean:** Average of values.
    - **Median:** Middle value.

    In linear algebra, we learn about norms:
    - **L2 Norm (Euclidean):** $\sqrt{\sum x^2}$ (straight line distance)
    - **L1 Norm (Manhattan):** $\sum |x|$ (city block distance)

    **The Insight:** These are actually the same concept.
    Finding the "center" of data is actually an **optimization problem**.

    1. The **Mean** is the value that minimizes the **L2 distance** (Sum of Squared Errors) to all points.
    2. The **Median** is the value that minimizes the **L1 distance** (Sum of Absolute Errors) to all points.

    This notebook explores *why* the mean is sensitive to outliers and the median is robust, purely through geometry and cost functions.

    ---

    ### Prerequisites
    - NumPy arrays (Bite 0.3)
    - Basic plotting (Bite 0.5)
    - Concept of minimization (finding the lowest point on a curve)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ---

    ## Part 1: The Mean and the L2 Norm

    We typically calculate the mean as $\bar{x} = \frac{1}{n}\sum x_i$.
    But let's define it differently. Let's find a candidate value $c$ that minimizes the "squared error" to all our data points.

    $$J_{L2}(c) = \sum_{i=1}^n (x_i - c)^2$$

    ### Exercise 1.1: The Squared Error Cost Function

    1. Create a simple dataset: `data = np.array([1, 2, 5, 10])`
    2. Define a function `sum_squared_errors(data, candidate)` that returns the sum of squared differences.
    3. Calculate the SSE for three candidate centers: $c=2$, $c=4.5$, $c=10$.
    """)
    return


@app.cell
def _(np):
    # Exercise 1.1
    data = np.array([1, 2, 5, 10])

    def sum_squared_errors(data, candidate):
        """
        Compute Sum of Squared Errors: sum((x - candidate)^2)
        """
        # Your code here
        pass

    # Test your function
    # print(f"SSE for c=2: {sum_squared_errors(data, 2)}")
    # print(f"SSE for c=4.5: {sum_squared_errors(data, 4.5)}")
    # print(f"SSE for c=10: {sum_squared_errors(data, 10)}")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Exercise 1.2: Visualizing the Minimum

    To find the "best" center, let's calculate the cost for *many* candidates and plot the curve.

    1. Create a range of candidates: `candidates = np.linspace(0, 12, 100)`
    2. Compute the SSE for each candidate. (Hint: list comprehension or broadcasting)
    3. Plot `candidates` (x-axis) vs `costs` (y-axis).
    4. Compute the actual mean using `np.mean(data)`.
    5. Add a vertical line at the mean. Does it line up with the minimum of the curve?
    """)
    return


@app.cell
def _(np):
    # Exercise 1.2
    candidates = np.linspace(0, 12, 100)

    # 1. Compute costs
    # costs_l2 = ...

    # 2. Plot
    # fig, ax = plt.subplots()
    # ax.plot(candidates, costs_l2, label='L2 Cost (SSE)')

    # 3. Mark the mean
    # actual_mean = ...
    # ax.axvline(actual_mean, color='red', linestyle='--', label=f'Mean: {actual_mean}')

    # ax.legend()
    # ax.set_title("The Mean Minimizes the Squared Error")
    # plt.gca()
    pass
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Interpretation:**
    You should see a **Parabola**. The bottom of the bowl is exactly at the mean.
    Calculus proof: The derivative of $\sum (x_i - c)^2$ with respect to $c$ is $\sum -2(x_i - c)$. Setting to 0 yields $\sum x_i = n c \implies c = \frac{1}{n}\sum x_i$.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ---

    ## Part 2: The Median and the L1 Norm

    Now let's look at the **Sum of Absolute Errors** (L1 cost):

    $$J_{L1}(c) = \sum_{i=1}^n |x_i - c|$$

    ### Exercise 2.1: The Absolute Error Cost Function

    1. Define `sum_absolute_errors(data, candidate)`.
    2. Compute costs for the same `candidates` range used above.
    3. Plot the L1 cost curve.
    4. Mark the `np.median(data)` with a vertical line.
    """)
    return


@app.cell
def _():
    # Exercise 2.1

    def sum_absolute_errors(data, candidate):
        # Your code here
        pass

    # 1. Compute costs
    # costs_l1 = ...

    # 2. Plot
    # fig, ax = plt.subplots()
    # ax.plot(candidates, costs_l1, label='L1 Cost (SAE)', color='orange')

    # 3. Mark the median
    # actual_median = ...
    # ax.axvline(actual_median, color='green', linestyle='--', label=f'Median: {actual_median}')

    # ax.legend()
    # ax.set_title("The Median Minimizes the Absolute Error")
    # plt.gca()
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Interpretation:**
    You should see a **V-shape** (or a bowl with a sharp bottom).
    Unlike the parabola, the slopes are constant on either side.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ---

    ## Part 3: The Effect of Outliers

    This is the "aha!" moment. We often say the mean is "sensitive to outliers." Let's see that geometrically.

    ### Exercise 3.1: Move the Outlier

    We have `data = [1, 2, 5, 10]`.
    Let's change the last point to `100` (a massive outlier).

    1. Create `data_outlier = np.array([1, 2, 5, 100])`.
    2. Compute and plot BOTH cost functions (L2 and L1) for this new dataset.
       (Note: You might need to extend the `candidates` range to see the new minimum, e.g., 0 to 100).
    3. Observe where the minimums move.
    """)
    return


@app.cell
def _(np):
    # Exercise 3.1
    data_outlier = np.array([1, 2, 5, 100])
    candidates_wide = np.linspace(0, 100, 200)

    # Calculate new costs
    # costs_l2_out = ...
    # costs_l1_out = ...

    # Plot
    # fig, ax = plt.subplots()

    # It's helpful to normalize the costs so they fit on the same y-scale
    # ax.plot(candidates_wide, costs_l2_out / np.max(costs_l2_out), label='L2 (Squared) Cost (Normalized)')
    # ax.plot(candidates_wide, costs_l1_out / np.max(costs_l1_out), label='L1 (Absolute) Cost (Normalized)')

    # Add lines for new mean and median
    # ax.axvline(np.mean(data_outlier), color='blue', linestyle='--', label='New Mean')
    # ax.axvline(np.median(data_outlier), color='orange', linestyle='--', label='New Median')

    # ax.legend()
    # ax.set_title("Effect of an Outlier (10 -> 100)")
    # plt.gca()
    pass
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Reflection

    1. **The Mean (L2):** The outlier pulled the parabola's bottom *far* to the right. Why? Because the error term $(100 - c)^2$ is massive unless $c$ moves towards 100 to reduce it. The mean tries to balance the *squares* of the distances.

    2. **The Median (L1):** The minimum barely moved (if at all). Moving the candidate $c$ one unit to the right increases the error for the 3 points on the left by $3 \times 1$, but decreases the error for the outlier on the right by only $1 \times 1$. The "votes" of the majority outweigh the distance of the outlier.

    ---

    ### Connecting to Machine Learning

    This is why **loss functions** matter in ML:

    *   **MSE (Mean Squared Error):** Used in Linear Regression. Fast, easy derivatives (parabola), but sensitive to outliers.
    *   **MAE (Mean Absolute Error):** Used when you want robustness. Slower to optimize (corner at the bottom), but ignores extreme noise.

    You've just derived the fundamental difference between L1 and L2 optimization!
    """)
    return


if __name__ == "__main__":
    app.run()
