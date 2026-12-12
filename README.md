# Gas-Solid Fluidized Bed CFD Simulation (OpenFOAM)

Multiphase Computational Fluid Dynamics (CFD) simulation of a gas-solid fluidized bed modeled and solved in **OpenFOAM**, paired with **Python** post-processing scripts to analyze bed expansion, bubble dynamics, and axial pressure drop profiles across superficial gas velocities.

## Repository Structure

- **`0/`** – Initial and boundary condition field files (`U.air`, `U.particles`, `alpha.air`, `alpha.particles`, `p_rgh`, `T.air`, `T.particles`, `Theta.particles`, and turbulence fields `k`, `epsilon`, `nut`, `alphat`)
- **`constant/`** – Physical properties for air and solid particles, gravitational acceleration (`g`), drag/momentum transfer models, heat transfer, and phase properties
- **`system/`** – Mesh generation (`blockMeshDict`), solver and discretization schemes (`controlDict`, `fvSchemes`, `fvSolution`, `fvConstraints`), probe sampling (`sampleDict`, `functions`), and parallel domain decomposition (`decomposeParDict`)
- **`analysis/`** – Python scripts (`bed_height.py`, `plot_fluidization.py`, `plot_pressure_profile.py`, `plot_final_pressure_probes.py`) and extracted CSV datasets for bed height and pressure drop analysis
- **`presentation_results/`** – ParaView flow field renders and processed result plots (`01_particle_fraction.png`, `02_pressure.png`, `03_gas_velocity.png`, `04_particle_velocity.png`, `bed_height_profile.png`, `pressure_profile.png`)
- **`Allrun`** – Automation script for mesh generation, domain decomposition, and parallel solver execution

## Key Results & Visualizations

### Phase Volume Fraction & Pressure Contours
| Particle Volume Fraction | Pressure Contour |
| :---: | :---: |
| ![Particle Volume Fraction](presentation_results/screenshots/01_particle_fraction.png) | ![Pressure Contour](presentation_results/screenshots/02_pressure.png) |

### Gas & Particle Velocity Fields
| Gas Velocity Field | Particle Velocity Field |
| :---: | :---: |
| ![Gas Velocity](presentation_results/screenshots/03_gas_velocity.png) | ![Particle Velocity](presentation_results/screenshots/04_particle_velocity.png) |

### Bed Expansion & Pressure Drop Profiles
| Bed Height Profile | Pressure Drop vs. Superficial Velocity |
| :---: | :---: |
| ![Bed Height Profile](presentation_results/plots/bed_height_profile.png) | ![Pressure Drop](analysis/pressure_drop.png) |

## How to Run

1. **Generate the mesh and run the solver in parallel (OpenFOAM):**
   - Run `./Allrun` (or execute `blockMesh`, `decomposePar`, `mpirun -np <cores> foamRun -parallel`, and `reconstructPar` sequentially).

2. **Run Python post-processing scripts:**
   - Navigate to `analysis/` and run `python3 bed_height.py`, `python3 plot_fluidization.py`, and `python3 plot_pressure_profile.py`.

## Tools & Tech Stack
- **CFD Solver:** OpenFOAM (Eulerian-Eulerian Two-Fluid Model)
- **Visualization:** ParaView
- **Post-Processing & Plotting:** Python (NumPy, Matplotlib, CSV)

## Author
**Priyanshi Patel** – B.Tech Chemical Engineering, IIT Patna  
GitHub: [@priyanshi-0215](https://github.com/priyanshi-0215)
