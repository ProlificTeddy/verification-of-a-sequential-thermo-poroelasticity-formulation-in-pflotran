import numpy as np
import torch
from torch.nn import Module
from torch.autograd import grad

class ThermoPoroelasticityModel(Module):
    def __init__(self, thermal_diffusivity, hydraulic_diffusivity, elastic_modulus, poisson_ratio):
        super(ThermoPoroelasticityModel, self).__init__()
        self.thermal_diffusivity = thermal_diffusivity
        self.hydraulic_diffusivity = hydraulic_diffusivity
        self.elastic_modulus = elastic_modulus
        self.poisson_ratio = poisson_ratio

    def thermal_hydraulic_update(self, temperature, pressure, dt, dx):
        # Solve the thermal-hydraulic equations
        d2T_dx2 = (torch.roll(temperature, -1) - 2 * temperature + torch.roll(temperature, 1)) / dx**2
        d2P_dx2 = (torch.roll(pressure, -1) - 2 * pressure + torch.roll(pressure, 1)) / dx**2

        temperature_new = temperature + self.thermal_diffusivity * d2T_dx2 * dt
        pressure_new = pressure + self.hydraulic_diffusivity * d2P_dx2 * dt

        return temperature_new, pressure_new

    def mechanical_update(self, displacement, pressure, dx):
        # Solve the quasi-static momentum balance
        strain = grad(displacement, dx, create_graph=True)[0]
        stress = self.elastic_modulus / (1 - self.poisson_ratio**2) * (strain - self.poisson_ratio * pressure)
        displacement_new = displacement + stress * dx

        return displacement_new

    def forward(self, temperature, pressure, displacement, dt, dx):
        # Sequential fixed-stress split strategy
        temperature, pressure = self.thermal_hydraulic_update(temperature, pressure, dt, dx)
        displacement = self.mechanical_update(displacement, pressure, dx)
        return temperature, pressure, displacement

if __name__ == '__main__':
    # Define parameters
    thermal_diffusivity = 1e-6
    hydraulic_diffusivity = 1e-6
    elastic_modulus = 1e9
    poisson_ratio = 0.25
    dx = 0.1
    dt = 0.01
    num_points = 100

    # Initialize fields
    temperature = torch.zeros(num_points, requires_grad=True)
    pressure = torch.zeros(num_points, requires_grad=True)
    displacement = torch.zeros(num_points, requires_grad=True)

    # Apply initial conditions
    temperature[num_points // 2] = 100.0  # Heat source in the middle
    pressure[num_points // 2] = 100.0  # Pressure source in the middle

    # Create model
    model = ThermoPoroelasticityModel(thermal_diffusivity, hydraulic_diffusivity, elastic_modulus, poisson_ratio)

    # Time-stepping loop
    num_steps = 100
    for step in range(num_steps):
        temperature, pressure, displacement = model(temperature, pressure, displacement, dt, dx)

    # Print final results
    print("Final Temperature:", temperature.detach().numpy())
    print("Final Pressure:", pressure.detach().numpy())
    print("Final Displacement:", displacement.detach().numpy())