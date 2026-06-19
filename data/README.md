# Experimental data

The CSV recordings are grouped by their experimental role:

- `experiments/`: primary position, speed, current, grasp, and tracking trials.
- `comparisons/`: recordings used to compare acquisitions or simulation runs.
- `development/`: early ROS tests and working copies formerly stored beside the code.

The original filenames are intentionally retained because they encode the Hannes command and setpoints used during acquisition.

## Integrity note

The original repository contained three duplicate-name collisions between the main `POSITION/data/` directory and experimental subdirectories:

- `MOVE PS 50 30.csv`
- `MOVE PS 0 30.csv`
- `MOVE PS 0 90.csv`

During the initial reorganization on 2026-06-19, the variants from the dedicated experimental subdirectories replaced the same-named files from `POSITION/data/`. The retained variants are now in `same_duty_different_positions/` and `three_signal_trials/`. The three earlier main-directory variants could not be recovered from the workspace; if a backup exists, restore them under a separate `base_trials/` directory to keep both acquisitions unambiguous.
