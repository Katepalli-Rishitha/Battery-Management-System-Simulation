import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Battery Parameters
capacity_ah = 100
rated_capacity = 100
voltage_nominal = 400

# Initial Conditions
soc = 100
temperature = 25

soc_history = []
temp_history = []
voltage_history = []
soh_history = []

time_steps = 100

for t in range(time_steps):

    current = np.random.uniform(10, 50)

    # SOC Estimation
    soc -= (current / capacity_ah) * 0.1

    if soc < 0:
        soc = 0

    # SOH Estimation
    current_capacity = rated_capacity - (t * 0.02)
    soh = (current_capacity / rated_capacity) * 100

    # Thermal Model
    cooling = 0

    if temperature > 40:
        cooling = 2

    temperature += (current * 0.05) - cooling

    # Voltage Model
    voltage = voltage_nominal * (soc / 100)

    soc_history.append(soc)
    temp_history.append(temperature)
    voltage_history.append(voltage)
    soh_history.append(soh)

# Save Data
df = pd.DataFrame({
    "SOC": soc_history,
    "SOH": soh_history,
    "Temperature": temp_history,
    "Voltage": voltage_history
})

df.to_csv("battery_data.csv", index=False)

# Plot Results
plt.figure(figsize=(12,8))

plt.subplot(2,2,1)
plt.plot(soc_history)
plt.title("SOC (%)")

plt.subplot(2,2,2)
plt.plot(soh_history)
plt.title("SOH (%)")

plt.subplot(2,2,3)
plt.plot(temp_history)
plt.title("Temperature (°C)")

plt.subplot(2,2,4)
plt.plot(voltage_history)
plt.title("Voltage (V)")

plt.tight_layout()
plt.savefig("output_graph.png")
plt.show()

print("Simulation Completed")