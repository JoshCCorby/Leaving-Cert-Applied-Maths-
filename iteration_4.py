import math

# --- 1. CONFIGURATION & CONSTANTS ---
g = 9.8           # Gravity (m/s^2)
rho = 1.2         # Air density (kg/m^3)
m = 0.62          # Mass of basketball (kg)
circ = 0.75       # Circumference (m)
radius = circ / (2 * math.pi)
area = math.pi * radius**2
Cd = 0.47         # Drag coefficient for a sphere
dt = 0.0001       # Time step (s) - very small for high precision

# Drag constant k used in F = kv^2
k = 0.5 * rho * area * Cd

# Your Experimental Data from Nguyen & Murray
# Format: (PSI, Measured_Height_h1)
experimental_data = [
    (4.5, 1.281),
    (5.0, 1.307),
    (5.5, 1.350),
    (6.0, 1.397),
    (6.5, 1.416),
    (7.0, 1.467),
    (7.5, 1.477),
    (8.0, 1.497),
    (8.5, 1.509),
    (9.0, 1.518)
]

# --- 2. PHYSICS ENGINE FUNCTIONS ---

def simulate_fall(drop_height):
    """
    Simulates the ball falling from drop_height.
    Returns the velocity just before impact.
    """
    y = drop_height
    v = 0  # Initial velocity
    
    while y > 0:
        # Forces: Gravity (down) - Drag (up)
        # We take 'down' as positive velocity for the fall
        F_drag = k * v**2
        F_gravity = m * g
        a = (F_gravity - F_drag) / m
        
        # Euler integration
        v += a * dt
        y -= v * dt
        
    return v # Impact velocity

def simulate_rise(initial_v):
    """
    Simulates the ball rising with specific initial velocity.
    Returns the maximum height reached.
    """
    y = 0
    v = initial_v
    
    while v > 0:
        # Forces: Gravity (down) + Drag (down)
        # We take 'up' as positive motion here
        F_drag = k * v**2
        F_gravity = m * g
        a = -(F_gravity + F_drag) / m  # Both oppose motion
        
        v += a * dt
        y += v * dt
        
    return y # Max height

def find_required_rebound_velocity(target_height):
    """
    'Shooting Method': Guesses a rebound velocity and refines it
    until the simulation matches the target height.
    """
    low = 0
    high = 10.0 # Reasonable upper bound (m/s)
    tolerance = 0.0001 # precision
    
    # Binary search to find the exact velocity needed
    for _ in range(100):
        mid = (low + high) / 2
        simulated_h = simulate_rise(mid)
        
        if simulated_h < target_height:
            low = mid
        else:
            high = mid
            
        if abs(simulated_h - target_height) < tolerance:
            break
            
    return (low + high) / 2

# --- 3. MAIN EXECUTION ---

print(f"{'PSI':<6} | {'Meas. h1':<8} | {'Apparent COR':<12} | {'True COR':<10}")
print("-" * 46)

# Step A: Calculate Impact Velocity (constant for all trials)
# Theoretical vacuum impact would be sqrt(2*9.8*2) = 6.26 m/s
v_impact_drag = simulate_fall(2.0)
print(f"Impact Velocity (with drag): {v_impact_drag:.4f} m/s (Vacuum: 6.261 m/s)")
print("-" * 46)

results = []

for psi, h1 in experimental_data:
    # Step B: Calculate Apparent COR (The flawed Iteration 2 method)
    # e = sqrt(h1 / h0)
    apparent_cor = math.sqrt(h1 / 2.0)
    
    # Step C: Calculate True COR (The Iteration 4 method)
    # Find what velocity is actually needed to reach h1 while fighting drag
    v_required = find_required_rebound_velocity(h1)
    
    # True COR = (Required Rebound V) / (Actual Impact V)
    true_cor = v_required / v_impact_drag
    
    results.append((psi, true_cor))
    
    print(f"{psi:<6.1f} | {h1:<8.3f} | {apparent_cor:<12.4f} | {true_cor:<10.4f}")

# --- 4. LINEAR REGRESSION FOR TRUE COR ---
# Calculate the new line of best fit: True COR = m * PSI + c
n = len(results)
sum_x = sum(r[0] for r in results)
sum_y = sum(r[1] for r in results)
sum_xy = sum(r[0]*r[1] for r in results)
sum_xx = sum(r[0]**2 for r in results)

slope = (n*sum_xy - sum_x*sum_y) / (n*sum_xx - sum_x**2)
intercept = (sum_y - slope*sum_x) / n

print("-" * 46)
print(f"\nNEW MODEL EQUATION (Iteration 4):")
print(f"True COR = {intercept:.4f} + {slope:.4f} * PSI")