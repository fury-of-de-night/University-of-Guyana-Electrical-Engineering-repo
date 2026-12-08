# ELE 2127 — Midterms I and II

These questions are transcribed from the supplied exam text. The revision notes below connect them to the [Homework 1 and 2 study guide](Homework-1-and-2-Study-Guide.md).

## Midterm I

### Q1 — Parallel-plate capacitor on the Moon

The upper plate is stationary and the lower plate is free to move. Each plate has a surface area of 15 cm². The Moon's gravitational acceleration is 1.6 m/s². A 30 g mass is suspended from the lower plate, and the potential difference is 0.2 V.

1. Find the separation of the plates.
2. Find the energy stored in the electric field.

### Q2 — Magnetic field energy

The total flux linkage and coil current are related by $\lambda=2/I$, with $\lambda$ in weber-turns. Determine the energy stored in the magnetic field for $0<\lambda<3\,\mathrm{Wb\cdot turn}$.

### Q3 — Transformer efficiency

A 22 kVA, 2200/220 V, 60 Hz step-down transformer has $R_1=6\,\Omega$, $R_2=0.3\,\Omega$, $X_1=8\,\Omega$, and $X_2=0.4\,\Omega$. Determine its efficiency at 70% rated load and 0.6 leading power factor.

## Midterm II

### Q1 — Shunt motor efficiency

A 200 V shunt motor draws 2.0 A at no load. The armature circuit resistance is 1.5 Ω, and the shunt field winding resistance is 200 Ω. The motor draws 30 A at full load and operates at 2200 rpm. Determine its full-load efficiency.

### Q2 — DC machine induced EMF

A 20-slot, two-pole DC machine has 12 turns per coil. The average flux density per pole is 1.5 T. The effective length is 40 cm, the armature radius is 20 cm, and the poles cover 85% of the armature periphery. The armature angular velocity is 250 rad/s.

Determine the induced EMF:

1. Across the armature winding.
2. Per coil.
3. Per turn.

### Q3 — Series motor

A 1 hp, 100 V series motor operates at 1000 rpm at rated load. Its parameters are $R_a=1.5\,\Omega$, $R_s=0.5\,\Omega$, and $P_r=504\,\mathrm W$.

1. Find the armature current when the motor delivers rated load at 1000 rpm.
2. Find the full-load efficiency.

The exam formula sheet included the quadratic formula.

$$
x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}
$$

## Homework connections and revision notes

| Question | Practice method |
| --- | --- |
| Midterm I Q1 | HW1 Q1. Balance the upward electric attraction with the suspended weight. This time solve for the plate gap, then use $W_e=\tfrac12 CV^2$. |
| Midterm I Q2 | HW1 Q2. Rearrange for current in terms of flux linkage, then integrate $i\,d\lambda$. Check the lower limit before evaluating. |
| Midterm I Q3 | HW2 Q2. Calculate the winding currents at fractional load, add both winding copper losses, and use real output power to find efficiency. State how you treat unspecified core loss. |
| Midterm II Q1 | Separate the line current into armature and field currents. Use the no-load power balance to estimate rotational loss. |
| Midterm II Q2 | Find flux per pole from the effective pole area and flux density. Track the distinction between per-turn, per-coil, and terminal EMF. |
| Midterm II Q3 | Set up the full-load power balance. The winding loss $I_a^2(R_a+R_s)$ makes the current equation quadratic. |

### Midterm I Q2 and the lower limit

For HW1 Q2, $\lambda=4i-2$ gives $i=(\lambda+2)/4$, so the field energy relative to zero flux linkage is $\lambda^2/8+\lambda/2$. It approaches 4 J as $\lambda$ approaches 4 Wb·turn.

For the midterm equation as transcribed, $i=2/\lambda$. Between two positive flux linkages, the energy change is

$$
\Delta W_f=\int_{\lambda_0}^{\lambda}\frac{2}{\ell}\,d\ell
=2\ln\left(\frac{\lambda}{\lambda_0}\right).
$$

For instance, the energy added between 1 and 3 Wb·turn is $2\ln 3\approx2.20\,\mathrm J$. As $\lambda_0$ tends to zero from above, the energy change to any fixed positive $\lambda$ diverges. Thus the transcribed relation gives no finite field energy referenced to zero flux linkage.
