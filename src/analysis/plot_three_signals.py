import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

# File assumed to be in the same directory as the script
csv_file = REPO_ROOT / 'data/experiments/speed/MOVE SP 100 O.csv'

# Extract base name for dynamic naming
base_name = os.path.splitext(os.path.basename(csv_file))[0]  # 'MOVE SP 25 C'

# Read and clean the data
cleaned_data = []
with open(csv_file, 'r') as file:
    next(file)  # skip header
    for line in file:
        values = [v.strip() for v in line.strip().split(',') if v.strip()]
        if len(values) == 6:
            cleaned_data.append(values)

df = pd.DataFrame(cleaned_data, columns=['Time_POS', 'Position', 'Time_SP', 'Speed', 'Time_CR', 'Current'])
df = df.astype(float)

# Create output directory on Desktop
output_dir = REPO_ROOT / 'results/exploratory_plots/experiments/speed/signals'
output_dir.mkdir(parents=True, exist_ok=True)

# Plot main signals
plt.figure(figsize=(12, 6))
plt.plot(df['Time_POS'], df['Position'], label='Position', linewidth=2)
plt.plot(df['Time_SP'], df['Speed'], label='Speed', linewidth=2)
plt.plot(df['Time_CR'], df['Current'], label='Current', linewidth=2)
plt.xlabel('Time (s)')
plt.ylabel('Value')
plt.title('Position, Speed, and Current Over Time')
plt.legend()
plt.grid(True)
plt.tight_layout()

main_plot_path = os.path.join(output_dir, f'{base_name}.png')
plt.savefig(main_plot_path)
plt.close()

# Sampling frequency analysis (all in one plot)
plt.figure(figsize=(12, 5))
for label, time_col in [('Position', 'Time_POS'), ('Speed', 'Time_SP'), ('Current', 'Time_CR')]:
    time_array = df[time_col].values
    dt = np.diff(time_array)
    f_s = 1.0 / dt  # Sampling frequency
    plt.plot(time_array[1:], f_s, label=f'{label}', linewidth=1.8)

plt.xlabel('Time (s)')
plt.ylabel('Sampling Frequency (Hz)')
plt.title('Sampling Frequency over Time (1/T) for Position, Speed, and Current')
plt.grid(True)
plt.legend()
plt.tight_layout()

freq_plot_path = os.path.join(output_dir, f'frequency_{base_name}.png')
plt.savefig(freq_plot_path)
plt.close()
