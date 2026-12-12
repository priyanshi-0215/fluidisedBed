
import csv
import matplotlib.pyplot as plt

filename = "analysis/fluidization_data.csv"

velocities = []
pressure_drops = []

with open(filename, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        velocities.append(float(row["gas_velocity_m_s"]))
        pressure_drops.append(float(row["pressure_drop_Pa"]))

plt.figure(figsize=(8, 5))
plt.plot(velocities, pressure_drops, "o-")
plt.xlabel("Superficial gas velocity (m/s)")
plt.ylabel("Pressure drop (Pa)")
plt.title("Fluidized-bed pressure drop")
plt.grid(True)
plt.tight_layout()
plt.savefig("analysis/pressure_drop.png", dpi=300)
plt.show()
