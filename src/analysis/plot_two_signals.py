import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

# Input CSV
csv_file = REPO_ROOT / 'data/experiments/position/MOVE PS 100 90.csv'
csv_base = os.path.splitext(os.path.basename(csv_file))[0]

# Read and parse
data = []
with open(csv_file, 'r') as f:
    next(f)  # Skip header
    for line in f:
        parts = [v.strip() for v in line.strip().rstrip(',').split(',')]
        if len(parts) == 4:
            try:
                row = list(map(float, parts))
                data.append(row)
            except ValueError:
                continue

# DataFrame
df = pd.DataFrame(data, columns=['Time_POS', 'Position', 'Time_CR', 'Current'])

# Output directory
output_dir = REPO_ROOT / 'results/exploratory_plots/experiments/position/signals'
output_dir.mkdir(parents=True, exist_ok=True)

# Plot 1: Signals
plt.figure(figsize=(10, 4))
plt.plot(df['Time_POS'], df['Position'], label='Position', linewidth=2)
plt.plot(df['Time_CR'], df['Current'], label='Current', linewidth=2)
plt.xlabel('Time [s]')
plt.ylabel('Value')
plt.title('Position and Current vs Time - Position Control')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(output_dir, f'{csv_base}_signals.png'))

# Plot 2: Sampling frequencies
plt.figure(figsize=(10, 4))

for name, time_col in [('Position', 'Time_POS'), ('Current', 'Time_CR')]:
    times = df[time_col].values
    dt = np.diff(times)
    freq = 1.0 / dt
    plt.plot(times[1:], freq, label=f'{name} Freq', linewidth=1.8)

plt.xlabel('Time [s]')
plt.ylabel('Sampling Frequency [Hz]')
plt.title('Sampling Frequency vs Time')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(output_dir, f'{csv_base}_frequencies.png'))

plt.show()
