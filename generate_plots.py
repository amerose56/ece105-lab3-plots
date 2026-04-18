"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""
import numpy as np
import matplotlib.pyplot as plt


def generate_data(seed):
    """Generate synthetic temperature sensor data.

    Creates simulated temperature readings from two sensors and corresponding
    timestamps. Data is generated using a seeded random number generator to
    ensure reproducibility.

    Parameters
    ----------
    seed : int
        Seed for the random number generator to ensure reproducible results.

    Returns
    -------
    sensor_a : ndarray, shape (200,)
        Temperature readings from Sensor A in Celsius. Data is normally
        distributed with mean 25°C and standard deviation 3°C.
    sensor_b : ndarray, shape (200,)
        Temperature readings from Sensor B in Celsius. Data is normally
        distributed with mean 27°C and standard deviation 4.5°C.
    timestamps : ndarray, shape (200,)
        Time values in seconds uniformly distributed from 0 to 10.
    """
    rng = np.random.default_rng(seed=seed)

    sensor_a = rng.normal(loc=25, scale=3, size=200)
    sensor_b = rng.normal(loc=27, scale=4.5, size=200)
    timestamps = rng.uniform(low=0, high=10, size=200)

    return sensor_a, sensor_b, timestamps


def plot_scatter(sensor_a, sensor_b, timestamps, ax):
    """Create a scatter plot of sensor temperatures vs time.

    Plots temperature readings from two sensors over time on the provided
    Axes object. Sensor A points are colored blue and Sensor B points are
    colored orange with transparency for visibility.

    Parameters
    ----------
    sensor_a : ndarray, shape (200,)
        Temperature readings from Sensor A in Celsius.
    sensor_b : ndarray, shape (200,)
        Temperature readings from Sensor B in Celsius.
    timestamps : ndarray, shape (200,)
        Time values in seconds.
    ax : matplotlib.axes.Axes
        Axes object to plot on. Modified in place.

    Returns
    -------
    None
    """
    ax.scatter(timestamps, sensor_a, color='blue', alpha=0.6, label='Sensor A', s=40)
    ax.scatter(timestamps, sensor_b, color='orange', alpha=0.6, label='Sensor B', s=40)
    ax.set_xlabel('Time (seconds)')
    ax.set_ylabel('Temperature (°C)')
    ax.set_title('Sensor Temperature Readings Over Time')
    ax.legend()
    ax.grid(True, alpha=0.3)

def plot_histogram(sensor_a, sensor_b, ax):
    """Create an overlaid histogram of sensor temperature distributions.

    Draws histograms of temperature readings from two sensors on the provided
    Axes object. Both histograms are displayed with transparency for visibility,
    and vertical dashed lines indicate the mean values for each sensor.

    Parameters
    ----------
    sensor_a : ndarray, shape (200,)
        Temperature readings from Sensor A in Celsius.
    sensor_b : ndarray, shape (200,)
        Temperature readings from Sensor B in Celsius.
    ax : matplotlib.axes.Axes
        Axes object to plot on. Modified in place.

    Returns
    -------
    None
    """
    ax.hist(sensor_a, bins=30, alpha=0.5, label='Sensor A')
    ax.hist(sensor_b, bins=30, alpha=0.5, label='Sensor B')
    ax.axvline(np.mean(sensor_a), color='blue', linestyle='--', linewidth=2)
    ax.axvline(np.mean(sensor_b), color='orange', linestyle='--', linewidth=2)
    ax.set_xlabel('Temperature (°C)')
    ax.set_ylabel('Frequency')
    ax.set_title('Distribution of Sensor Temperature Readings')
    ax.legend()


def plot_boxplot(sensor_a, sensor_b, ax):
    """Create a side-by-side box plot comparing sensor temperature distributions.

    Plots temperature data from two sensors as side-by-side box plots on the
    provided Axes object. A horizontal dashed line indicates the overall mean
    temperature across both sensors combined.

    Parameters
    ----------
    sensor_a : ndarray, shape (200,)
        Temperature readings from Sensor A in Celsius.
    sensor_b : ndarray, shape (200,)
        Temperature readings from Sensor B in Celsius.
    ax : matplotlib.axes.Axes
        Axes object to plot on. Modified in place.

    Returns
    -------
    None
    """
    ax.boxplot([sensor_a, sensor_b], labels=['Sensor A', 'Sensor B'])
    overall_mean = np.concatenate([sensor_a, sensor_b]).mean()
    ax.axhline(overall_mean, color='red', linestyle='--', linewidth=2,
               label=f'Overall Mean: {overall_mean:.2f}°C')
    ax.set_ylabel('Temperature (deg C)')
    ax.set_title('Temperature Distribution Comparison')
    ax.legend()
    ax.grid(True, alpha=0.3, axis='y')

     ax.grid(True, alpha=0.3, axis='y')


def main():
    """Generate sensor data and save publication-quality visualizations.

    Generates synthetic temperature sensor data, creates a figure with three
    subplots (scatter, histogram, and box plot), and saves the result as a
    PNG image file.

    Returns
    -------
    None
    """
    sensor_a, sensor_b, timestamps = generate_data(seed=4642)

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    plot_scatter(sensor_a, sensor_b, timestamps, axes[0])
    plot_histogram(sensor_a, sensor_b, axes[1])
    plot_boxplot(sensor_a, sensor_b, axes[2])

    plt.tight_layout()
    plt.savefig('sensor_analysis.png', dpi=150, bbox_inches='tight')
    print("Saved sensor_analysis.png")


if __name__ == '__main__':
    main()