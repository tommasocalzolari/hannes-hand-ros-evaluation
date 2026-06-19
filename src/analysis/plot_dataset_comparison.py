import pandas as pd
import matplotlib.pyplot as plt
import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
POSITION_DIR = REPO_ROOT / 'data/experiments/position'

# Define datasets: (full_path_to_csv, label, time_column_name, value_column_name)
datasets = [
    (POSITION_DIR / 'three_signal_trials/MOVE PS 0 30.csv', '30% duty cycle', 'Time', 'Current'),
    (POSITION_DIR / 'MOVE PS 0 60.csv', '60% duty cycle', 'Time_CR', 'Current'),
    (POSITION_DIR / 'three_signal_trials/MOVE PS 0 90.csv', '90% duty cycle', 'Time_CR', 'Current')
]

# Output directory
output_dir = REPO_ROOT / 'results/final_plots/position'
output_dir.mkdir(parents=True, exist_ok=True)

# Create figure
plt.figure(figsize=(12, 6))

# Loop through datasets and plot
for csv_file, label, time_col, value_col in datasets:
    try:
        # Read and clean file
        df = pd.read_csv(csv_file, skipinitialspace=True)
        df.columns = df.columns.str.strip()

        # Remove trailing commas in all string cells
        df = df.map(lambda x: str(x).replace(",", "").strip() if isinstance(x, str) else x)

        # Convert to numeric
        df[time_col] = pd.to_numeric(df[time_col], errors='coerce')
        df[value_col] = pd.to_numeric(df[value_col], errors='coerce')

        # Drop invalid rows
        df.dropna(subset=[time_col, value_col], inplace=True)

        # Plot
        plt.plot(df[time_col], df[value_col], label=label, linewidth=2)

    except Exception as e:
        print(f"⚠️ Error processing {csv_file}: {e}")

# Format and save plot
plt.xlabel("Time [s]")
plt.ylabel("Current [A]")  # Adjust unit if needed
plt.title("Position control - Current consumption at different duty cycles - Position 0")
plt.grid(True)
plt.legend()
plt.tight_layout()

output_path = os.path.join(output_dir, "currents_position_0.png")
plt.savefig(output_path)
plt.show()

print(f"Plot saved to: {output_path}")
