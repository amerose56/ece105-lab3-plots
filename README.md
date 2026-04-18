# ECE 105 Lab 3: Sensor Data Visualization

A Python script that generates synthetic temperature sensor data and produces publication-quality visualizations.

## Installation

1. Activate the `ece105` conda environment:
   ```bash
   conda activate ece105
   ```

2. Install required dependencies:
   ```bash
   conda install numpy matplotlib
   ```
   
   Or if using mamba:
   ```bash
   mamba install numpy matplotlib
   ```

## Usage

Run the script with:
```bash
python generate_plots.py
```

This will generate synthetic sensor data and produce a visualization file.

## Example Output

The script generates `sensor_analysis.png`, a 1×3 subplot figure containing:

1. **Scatter Plot**: Temperature readings from both sensors plotted over time (0–10 seconds). Sensor A points are blue and Sensor B points are orange, showing how temperatures vary throughout the measurement period.

2. **Histogram**: Overlaid temperature distributions for both sensors using 30 bins with transparency (α=0.5). Vertical dashed lines indicate the mean temperature for each sensor, allowing comparison of the distribution shapes and centers.

3. **Box Plot**: Side-by-side box plots for both sensors showing quartiles, median, and outliers. A horizontal dashed red line marks the overall mean temperature across both sensors combined.

## AI Tools Used and Disclosure

[I used AI to generate the code i needed. I would describe what I needed to be made then ask AI to make it. I reviewed the code after every AI prompt ot check the accuracy.]
