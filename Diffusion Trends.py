import numpy as np
import matplotlib.pyplot as plt

# Parameters (Same as before)
N = 1000
beta = 0.5
gamma = 0.1
sigma = 0.2

# Time setup
dt = 0.1  # Step size (smaller is more accurate)
t = np.arange(0, 160, dt)
steps = len(t)

# --- 1. SIR Model (Manual Simulation) ---
# Initialize arrays
S = np.zeros(steps)
I = np.zeros(steps)
R = np.zeros(steps)

# Initial conditions
S[0], I[0], R[0] = 999, 1, 0

# The Loop (Euler's Method)
for k in range(steps - 1):
    # Calculate derivatives at current step
    dS = -beta * S[k] * I[k] / N
    dI = (beta * S[k] * I[k] / N) - (gamma * I[k])
    dR = gamma * I[k]
    
    # Update next step
    S[k+1] = S[k] + dS * dt
    I[k+1] = I[k] + dI * dt
    R[k+1] = R[k] + dR * dt

# --- 2. SEIR Model (Manual Simulation) ---
S_e = np.zeros(steps)
E_e = np.zeros(steps)
I_e = np.zeros(steps)
R_e = np.zeros(steps)

# Initial conditions (Starting with 1 infected to match previous logic)
S_e[0], E_e[0], I_e[0], R_e[0] = 999, 0, 1, 0

for k in range(steps - 1):
    # Calculate derivatives
    dS = -beta * S_e[k] * I_e[k] / N
    dE = (beta * S_e[k] * I_e[k] / N) - (sigma * E_e[k])
    dI = (sigma * E_e[k]) - (gamma * I_e[k])
    dR = gamma * I_e[k]
    
    # Update
    S_e[k+1] = S_e[k] + dS * dt
    E_e[k+1] = E_e[k] + dE * dt
    I_e[k+1] = I_e[k] + dI * dt
    R_e[k+1] = R_e[k] + dR * dt

# Plotting
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Plot SIR
ax1.plot(t, S, 'b', alpha=0.7, label='Susceptible')
ax1.plot(t, I, 'r', alpha=0.7, label='Infected')
ax1.plot(t, R, 'g', alpha=0.7, label='Recovered')
ax1.set_title("SIR Model (Manual Euler Method)")
ax1.set_xlabel('Time (days)')
ax1.legend()
ax1.grid(True, linestyle='--', alpha=0.6)

# Plot SEIR
ax2.plot(t, S_e, 'b', alpha=0.7, label='Susceptible')
ax2.plot(t, E_e, 'orange', alpha=0.7, label='Exposed')
ax2.plot(t, I_e, 'r', alpha=0.7, label='Infected')
ax2.plot(t, R_e, 'g', alpha=0.7, label='Recovered')
ax2.set_title("SEIR Model (Manual Euler Method)")
ax2.set_xlabel('Time (days)')
ax2.legend()
ax2.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig('epidemic_manual_euler.png')
