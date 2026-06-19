from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
csv_file = REPO_ROOT / 'data/experiments/speed/MOVE SP 100 C.csv'

with open(csv_file, 'r') as file:
    header = next(file)  # Skip header
    print("Header:", header)
    for i, line in enumerate(file, start=2):
        print(f"\nLine {i}: {repr(line)}")
        values = line.strip().rstrip(',').split(',')
        print("→ split values:", values)
        if len(values) < 6:
            print("⛔ Skipped: Less than 6 values")
            continue
        try:
            floats = [float(v.strip()) for v in values[:6]]
            print("✅ Parsed successfully:", floats)
            break  # Success — stop here
        except ValueError as e:
            print(f"❌ ValueError: {e}")
