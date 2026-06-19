import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / 'data/experiments/speed'

files = [
    (DATA_DIR / 'MOVE SP 50 O.csv', 'Opening', 'blue', 'Time_SP', 'Speed'),
    # ('MOVE SP 50 C.csv', '50% speed', 'Orange', 'Time_SP', 'Speed'),
    # ('MOVE SP 75 C.csv', '75% speed', 'green', 'Time_SP', 'Speed'),
    (DATA_DIR / 'MOVE SP 50 C.csv', 'Closing', 'Orange', 'Time_SP', 'Speed')
    ]

#REFERENCE
T = 15.6      # durata totale in secondi
dt = 0.03   # passo temporale (33Hz)
time1 = np.arange(0, T, dt) #crea un array di tempo da 0 a T con passo dt
step_reference = np.full_like(time1, 100)           #inizializza l'array reference con 100
step_reference[time1 > 0] = 100                      #imposta il valore della reference a posizione 0              
step_reference[time1 > 2.5] = 100
step_reference[time1 > 5] = 30
step_reference[time1 > 7.5] = 70
step_reference[time1 > 10] = 100
step_reference[time1 > 12.5] = 100

output_dir = REPO_ROOT / 'results/final_plots/speed'
output_dir.mkdir(parents=True, exist_ok=True)

plt.figure(figsize=(12, 6))

for file, label, color, time_col, value_col in files:
    df = pd.read_csv(file, usecols=[0, 1, 2, 3, 4, 5])
    
    df.columns = df.columns.str.strip()  # Remove spaces in column names
    
    plt.plot(df[time_col], df[value_col], label=label, color=color, linewidth=2)

# plt.plot(time1, step_reference, label="Speed Reference", color='Red',  linestyle='--')     #plotta la reference
plt.xlabel("Time [s]")
plt.ylabel("Speed (%)") 
plt.title("Speed control - Opening/Closing at 50% speeds - Speeds")
plt.grid(True)
plt.legend()
plt.tight_layout()
# plt.xlim(0, 1.5)

output_path = os.path.join(output_dir, "speed_50_speeds.png")
plt.savefig(output_path)
plt.show()

print(f"Plot saved to: {output_path}")
