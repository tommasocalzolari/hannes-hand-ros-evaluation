import pandas as pd
import matplotlib.pyplot as plt
import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

# Set your CSV file name here
csv_file = REPO_ROOT / 'data/experiments/current/MOVE CR 50 O.csv'
base_name = os.path.splitext(os.path.basename(csv_file))[0]  # e.g. 'MOVE PS 20 30'

# Read only the first two columns, ignoring the trailing comma column
df = pd.read_csv(csv_file, usecols=[0, 1])
df.columns = ['Time', 'Position']

# Clean strings and convert to float
df['Time'] = df['Time'].astype(str).str.replace(',', '').astype(float)
df['Position'] = df['Position'].astype(str).str.replace(',', '').astype(float)

# Compute sampling frequency
df['SamplingFreq'] = 1 / df['Time'].diff()

# Output directory
save_dir = REPO_ROOT / 'results/exploratory_plots/experiments/current/signals'
save_dir.mkdir(parents=True, exist_ok=True)

# Plot 1: Position vs Time
plt.figure(figsize=(10, 4))
plt.plot(df['Time'], df['Position'], label='Speed', linewidth=2)
plt.xlabel('Time [s]')
plt.ylabel('Speed')
plt.title('Speed vs Time')
plt.grid(True)
plt.tight_layout()
plt.savefig(os.path.join(save_dir, f'{base_name}.png'))
plt.close()

# Plot 2: Sampling Frequency vs Time
plt.figure(figsize=(10, 4))
plt.plot(df['Time'].iloc[1:], df['SamplingFreq'].iloc[1:], color='orange', label='Sampling Frequency')
plt.xlabel('Time [s]')
plt.ylabel('Sampling Frequency [Hz]')
plt.title('Sampling Frequency vs Time')
plt.grid(True)
plt.tight_layout()
plt.savefig(os.path.join(save_dir, f'frequency_{base_name}.png'))
plt.close()

print(f"✅ Saved plots to: {save_dir}")
