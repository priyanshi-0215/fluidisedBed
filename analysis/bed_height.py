

from pathlib import Path
import re
import numpy as np
import matplotlib.pyplot as plt

# Read an ASCII OpenFOAM scalar field.
def read_scalar_field(filename):
    text = Path(filename).read_text(errors="replace")

    # Find the number of internal cell values.
    match = re.search(
        r"internalField\s+nonuniform\s+List<scalar>\s+(\d+)\s*\(",
        text
    )
    if not match:
        raise ValueError(f"Could not find scalar values in {filename}")

    count = int(match.group(1))
    start = match.end()
    end = text.find(")", start)
    if end == -1:
        raise ValueError(f"Could not find end of values in {filename}")

    values = np.fromstring(text[start:end], sep=" ")
    if len(values) != count:
        raise ValueError(
            f"{filename}: expected {count} values, read {len(values)}"
        )
    return values


case = Path("analysis/asciiCase")
time_dir = case / "2"

# Read cell-centre y coordinates and solids volume fractions.
y = read_scalar_field(time_dir / "Ccy")
alpha = read_scalar_field(time_dir / "alpha.particles")

if len(y) != len(alpha):
    raise ValueError("Cell-coordinate and volume-fraction counts differ.")

# Group cells by their vertical coordinate.
# This mesh has horizontal layers, so equal y-centres can be grouped.
levels, inverse = np.unique(np.round(y, 8), return_inverse=True)
alpha_sum = np.bincount(inverse, weights=alpha)
cell_count = np.bincount(inverse)
alpha_mean = alpha_sum / cell_count

# Operational expanded-bed threshold.
threshold = 0.05
occupied = levels[alpha_mean >= threshold]

if len(occupied) == 0:
    raise ValueError(
        "No height level meets the threshold. Inspect alpha.particles."
    )

# Interpolate the threshold crossing at the top of the bed.
top_index = np.where(alpha_mean >= threshold)[0].max()

if top_index < len(levels) - 1:
    y1, y2 = levels[top_index], levels[top_index + 1]
    a1, a2 = alpha_mean[top_index], alpha_mean[top_index + 1]

    if a2 != a1:
        bed_height = y1 + (threshold - a1) * (y2 - y1) / (a2 - a1)
    else:
        bed_height = y1
else:
    bed_height = levels[top_index]

print(f"Time: 2 s")
print(f"Cells read: {len(alpha)}")

print(f"Height-averaged alpha threshold: {threshold}")
print(f"Estimated bed top y: {bed_height:.4f} m")

# Save the height profile.
out_dir = Path("analysis")
out_dir.mkdir(exist_ok=True)

plt.figure(figsize=(7, 5))
plt.plot(alpha_mean, levels, marker="o", markersize=3)
plt.axvline(threshold, linestyle="--",
            label=f"Threshold = {threshold}")
plt.axhline(bed_height, linestyle="--",
            label=f"Estimated bed top = {bed_height:.3f} m")
plt.xlabel("Height-averaged particle volume fraction")
plt.ylabel("Height y (m)")
plt.title("Fluidized-bed solids profile at t = 2 s")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(out_dir / "bed_height_profile.png", dpi=200)
plt.close()

np.savetxt(
    out_dir / "bed_height_profile.csv",
    np.column_stack((levels, alpha_mean)),
    delimiter=",",
    header="height_m,mean_alpha_particles",
    comments=""
)

print("Saved: analysis/bed_height_profile.png")
print("Saved: analysis/bed_height_profile.csv")

