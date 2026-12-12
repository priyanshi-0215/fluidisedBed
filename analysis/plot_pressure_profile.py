from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Locate the pressure-sampling output from OpenFOAM.
files = list(Path("postProcessing").glob("graphCellFace*/2/line.xy"))

if not files:
    raise FileNotFoundError("Could not find the graphCellFace line.xy file.")

# Read distance and pressure, skipping the comment header.
data = np.loadtxt(files[0], comments="#")

distance = data[:, 0]
pressure = data[:, 1]

# The sampling line starts at y = 0.05 m.
height = distance + 0.05

# Save the data used for the plot.
out = Path("analysis")
out.mkdir(exist_ok=True)

np.savetxt(
    out / "pressure_profile.csv",
    np.column_stack((height, pressure)),
    delimiter=",",
    header="height_m,pressure_Pa",
    comments=""
)

# Plot pressure against vertical height.
plt.figure(figsize=(8, 5))
plt.plot(pressure / 1000, height, linewidth=1.8)
plt.xlabel("Physical pressure (kPa)")
plt.ylabel("Height, y (m)")
plt.title("Fluidized-bed pressure profile at t = 2 s")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(out / "pressure_profile.png", dpi=200)
plt.close()

print(f"Pressure samples: {len(data)}")
print(f"Height range: {height.min():.4f} to {height.max():.4f} m")
print(f"Pressure range: {pressure.min():.2f} to {pressure.max():.2f} Pa")
print("Saved: analysis/pressure_profile.png")
print("Saved: analysis/pressure_profile.csv")

