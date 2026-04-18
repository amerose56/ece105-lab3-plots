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