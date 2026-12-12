from pathlib import Path
import re
import numpy as np
import matplotlib.pyplot as plt

# Find the freshly sampled physical pressure field.
files = list(Path("postProcessing").glob("probes*/2/p"))
if not files:
    raise FileNotFoundError("Final-time pressure probe file not found.")

# Use the newest matching probe file.
probe_file = max(files, key=lambda p: p.stat().st_mtime)

text = probe_file.read_text()
heights = []

for line in text.splitlines():
    match = re.match(
        r"#\s*Probe\s+\d+\s+\([^ ]+\s+([^ ]+)\s+[^ ]+\)",
        line
    )
    if match:
        heights.append(float(match.group(1)))

rows = []
for line in text.splitlines():
    stripped = line.strip()
    if not stripped or stripped.startswith("#"):
        continue
    values = np.fromstring(stripped, sep=" ")
    if len(values) >= 2:
        rows.append(values)

if not rows:
    raise ValueError("No numerical pressure data found.")

data = rows[-1]
time = data[0]
pressure = data[1:]

if len(heights) != len(pressure):
    raise ValueError(
        f"Probe count mismatch: {len(heights)} heights, "
        f"{len(pressure)} pressure values."
    )

order = np.argsort(heights)
heights = np.array(heights)[order]
pressure = pressure[order]

out = Path("presentation_results/plots")
out.mkdir(parents=True, exist_ok=True)

np.savetxt(
    out / "pressure_probes_t2.csv",
    np.column_stack((heights, pressure)),
    delimiter=",",
    header="height_m,pressure_Pa",
    comments=""
)

plt.figure(figsize=(8, 5))
plt.plot(pressure / 1000, heights, marker="o", linewidth=1.8)
plt.xlabel("Physical pressure, p (kPa)")
plt.ylabel("Height, y (m)")
plt.title(f"Fluidised-bed pressure at t = {time:g} s")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(out / "pressure_probes_t2.png", dpi=200)
plt.close()

print(f"Source: {probe_file}")
print(f"Sample time: {time:g} s")
print(f"Pressure range: {pressure.min():.0f} to {pressure.max():.0f} Pa")
print(f"Top-to-bottom difference (0.10 to 0.90 m): "
      f"{pressure[0] - pressure[-1]:.0f} Pa")
print(f"Saved: {out / 'pressure_probes_t2.png'}")
print(f"Saved: {out / 'pressure_probes_t2.csv'}")
