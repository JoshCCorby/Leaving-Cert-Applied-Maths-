import math

# --- 1. PHYSICAL CONSTANTS ---
g = 9.8           # Gravity (m/s^2)
rho = 1.2         # Air density (kg/m^3)
m = 0.62          # Mass (kg)
circ = 0.75       # Circumference (m)
radius = circ / (2 * math.pi)
area = math.pi * radius**2
Cd = 0.47         # Drag coefficient
dt = 0.001        # Time step (s)

# Drag factor k
k = 0.5 * rho * area * Cd

# --- 2. ITERATION 2 REGRESSION MODEL ---
# This is the formula you derived: COR = a + b * PSI
def get_apparent_cor(psi):
    return 0.730 + 0.0166 * psi

# --- 3. THE PHYSICS ENGINE ---
def run_iteration_3_simulation(psi, h0=2.0):
    # FALLING PHASE
    y = h0
    v = 0
    while y > 0:
        # Gravity is down (+), Drag is up (-)
        a = (m*g - k*v**2) / m
        v += a * dt
        y -= v * dt
    
    v_impact = v
    
    # COLLISION
    # Apply the COR from Iteration 2
    cor = get_apparent_cor(psi)
    v_rebound = v_impact * cor
    
    # RISING PHASE
    y = 0
    v = v_rebound
    max_h = 0
    while v > 0:
        # Gravity is down (-), Drag is down (-)
        a = (-m*g - k*v**2) / m
        v += a * dt
        y += v * dt
        if y > max_h:
            max_h = y
            
    return max_h

# --- 4. DATA COMPARISON ---
experimental_data = [
    (4.5, 1.281), (5.0, 1.307), (5.5, 1.350), (6.0, 1.397), (6.5, 1.416),
    (7.0, 1.467), (7.5, 1.477), (8.0, 1.497), (8.5, 1.509), (9.0, 1.518)
]

print(f"{'PSI':<5} | {'Measured':<10} | {'Iter 3 Pred.':<12} | {'Error (%)'}")
print("-" * 45)

for psi, h_meas in experimental_data:
    h_pred = run_iteration_3_simulation(psi)
    error = ((h_pred - h_meas) / h_meas) * 100
    print(f"{psi:<5.1f} | {h_meas:<10.3f} | {h_pred:<12.3f} | {error:<8.1f}%")
