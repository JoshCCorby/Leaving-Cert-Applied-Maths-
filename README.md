# Basketball Bounce Height Modelling

Mathematical modelling and simulation of a basketball's bounce height as a function of internal air pressure (PSI), accounting for the Coefficient of Restitution (COR) and aerodynamic drag.

## Overview

How does air pressure affect the bounce of a basketball? This project develops a mathematical model to answer that question, iterating from a simple constant energy model to a complex numerical simulation involving atmospheric drag.

The goal is to predict the bounce height $h_1$ when a standard indoor basketball is dropped from $h_0 = 2.0$ metres across a range of pressures (4.5 to 9.0 PSI).

### Physics Constants
- **Mass ($m$):** 0.62 kg
- **Circumference:** 0.75 m (Radius $\approx$ 0.12 m)
- **Air Density ($\rho$):** 1.2 kg/m³
- **Gravity ($g$):** 9.8 m/s²
- **Drag Coefficient ($C_d$):** 0.47 (Sphere)

---

## The Modelling Process

### Iteration 1: Constant Coefficient of Restitution (COR)
The baseline model assumes a constant COR ($e$) regardless of pressure. Using energy conservation:
$$e = \sqrt{\frac{h_1}{h_0}}$$

At regulation pressure (8.0 PSI), $h_1 = 1.497 \text{m}$, giving $e = 0.865$. This model results in significant error at lower pressures because it fails to account for ball stiffness.

### Iteration 2: Pressure-Dependent COR
Applying linear regression to experimental data from Nguyen & Murray, we derived a relationship between pressure and COR:
$$\text{COR} = 0.730 + 0.0166 \times \text{PSI}$$
$$h_1 = \text{COR}^2 \times h_0$$

This dramatically improved accuracy, reducing error from $>$15% to $<$2.5%.

### Iteration 3: Physics Engine with Aerodynamic Drag
I introduced a numerical simulation (Euler's Method) to account for air resistance ($F_d = \frac{1}{2} C_d \rho A v^2$).
- **Fall Phase:** $m \frac{dv}{dt} = mg - kv^2$
- **Rise Phase:** $m \frac{dv}{dt} = -mg - kv^2$

*Note: This iteration initially showed high error because it used the "apparent" COR from Iteration 2, which already implicitly included drag losses.*

### Iteration 4: The "True COR" Model
To isolate the impact of pressure from drag, we used the **Shooting Method** to calculate the "True COR"—the velocity loss due *only* to the collision itself.

**True COR Model:**
$$\text{True COR} = 0.7539 + 0.0176 \times \text{PSI}$$

| PSI | Measured $h_1$ (m) | Apparent COR | True COR |
|-----|--------------------|--------------|----------|
| 4.5 | 1.281              | 0.8003       | 0.8275   |
| 6.0 | 1.397              | 0.8358       | 0.8652   |
| 8.0 | 1.497              | 0.8652       | 0.8966   |
| 9.0 | 1.518              | 0.8712       | 0.9030   |

---

## Technical Setup

### Files
- [iteration_3.py](file:///Users/joshuacorbett/Code/Leaving-Cert-Applied-Maths-/iteration_3.py): Preliminary drag simulation.
- [iteration_4.py](file:///Users/joshuacorbett/Code/Leaving-Cert-Applied-Maths-/iteration_4.py): Final "True COR" simulation using the shooting method.

### Running the Simulations
Ensure you have Python 3 installed. Run either script directly to see the data comparison:
```bash
python3 iteration_4.py
```

---

## References
1. [Bouncing Ball Physics](https://www.real-world-physics-problems.com/bouncing-ball-physics.html)
2. [NBA Rules & Regulations](https://www.nba.com/news/rules-regulations)
3. Nguyen, J. & Murray, C. (2018). *PSI effect on rebound height and velocity of a basketball*. IB Physics, Tualatin High School.
4. [Basketball Specifications](https://www.researchgate.net/publication/basketball_specifications)
