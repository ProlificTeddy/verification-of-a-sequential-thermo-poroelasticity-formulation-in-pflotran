# Verification of a Sequential Thermo-Poroelasticity Formulation in PFLOTRAN

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Research Paper](https://img.shields.io/badge/DOI-arxiv.org%2F2607.01156v1-orange)](https://arxiv.org/pdf/2607.01156v1)

---

## Overview

This repository contains the Python implementation of the research paper **"Verification of a Sequential Thermo-Poroelasticity Formulation in PFLOTRAN"** by J. Al Kubaisy et al. The paper introduces a novel approach to simulate coupled thermal-hydrologic-mechanical (THM) processes in geologic porous media. This implementation is designed to verify the paper's findings through benchmark-based assessments and provide a foundation for modeling applications such as enhanced geothermal systems and subsurface energy storage.

### Core Idea of the Paper

The paper focuses on the verification of a sequential coupling strategy for thermo-poroelasticity in PFLOTRAN, a subsurface flow and reactive transport modeling framework. The coupling is achieved using a **fixed-stress split strategy**, which involves:

1. Solving the thermal-hydrologic (TH) equations for mass and energy balance implicitly.
2. Updating the mechanical equations for displacement in a quasi-static manner.

Key features include:
- **Control-volume discretization** for TH equations.
- **Element-based dual mesh** for quasi-static momentum balance.
- Handling **discontinuities (e.g., fractures)** through mapping between mechanical and flow degrees of freedom.

The implementation is verified against analytical and semi-analytical benchmarks, demonstrating its accuracy in modeling pressure diffusion, temperature fields, and mechanical deformation.

---

## How It Works

The implementation follows the sequential coupling strategy described in the paper:

1. **Thermal-Hydrologic Solver**:
   - Solves the mass and energy balance equations for pressure and temperature using implicit methods.
   - Discretizes the domain into control-volume blocks or Voronoi cells.

2. **Mechanical Solver**:
   - Solves the quasi-static momentum balance equations to update displacement fields.
   - Utilizes an element-based dual mesh for mechanical calculations.

3. **Fixed-Stress Split Strategy**:
   - A non-iterative approach where the TH system is solved first, followed by the mechanics update.
   - Ensures stability and computational efficiency for coupled THM simulations.

4. **Discontinuity Treatment**:
   - Handles fractures and other discontinuities by mapping between mechanical and flow degrees of freedom.
   - Validated against analytical solutions for fractured domains.

The Python implementation encapsulates these steps, allowing users to simulate and verify thermo-poroelastic processes efficiently.

---

## Installation

To use the implementation, ensure you have Python 3.8 or later installed. Clone this repository and install the required dependencies:

```bash
git clone https://github.com/yourusername/thermo-poroelasticity-pflotran.git
cd thermo-poroelasticity-pflotran
pip install -r requirements.txt
```

---

## Usage Instructions

The main script for the implementation is `implementation.py`. Below are the steps to run the simulation:

### Input Configuration

Prepare an input configuration file (`input_config.json`) that specifies the domain properties, boundary conditions, and simulation parameters. An example configuration file is provided in the repository.

### Running the Simulation

To run the simulation, execute the following command:

```bash
python implementation.py --config input_config.json
```

### Output

The script generates the following outputs:
- **Pressure Field**: Results for pressure diffusion across the domain.
- **Temperature Field**: Simulated temperature distribution over time.
- **Displacement Field**: Mechanical deformation results.
- **Benchmark Comparison**: Verification results against analytical benchmarks.

Output files are stored in the `results/` directory.

---

## Example

Here is an example of how to use the implementation:

1. Create an input configuration file (`input_config.json`):

```json
{
    "domain": {
        "length": 100,
        "width": 100,
        "height": 50,
        "mesh_size": 1
    },
    "material_properties": {
        "porosity": 0.25,
        "permeability": 1e-12,
        "thermal_conductivity": 2.5,
        "specific_heat_capacity": 1000,
        "youngs_modulus": 1e9,
        "poisson_ratio": 0.3
    },
    "boundary_conditions": {
        "temperature": {"type": "Dirichlet", "value": 300},
        "pressure": {"type": "Neumann", "gradient": 0.01},
        "displacement": {"type": "Dirichlet", "value": 0}
    },
    "simulation_parameters": {
        "time_step": 1,
        "total_time": 100,
        "output_frequency": 10
    }
}
```

2. Run the simulation:

```bash
python implementation.py --config input_config.json
```

3. View the results in the `results/` directory.

---

## Contributing

We welcome contributions to improve the implementation and extend its functionality. Please follow these steps:

1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Submit a pull request with a detailed description of your changes.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## References

- J. Al Kubaisy, G. E. Hammond, S. Karra, J. Burghardt, L. Murdoch, T. Johnson, K. M. Rosso, *Verification of a sequential thermo-poroelasticity formulation in PFLOTRAN*, [arXiv:2607.01156v1](https://arxiv.org/pdf/2607.01156v1).

---

## Contact

For questions or feedback, feel free to reach out via GitHub issues or email at [your-email@example.com](mailto:your-email@example.com).