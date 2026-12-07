# ELE 2127 — Homework 1 and 2 Study Guide

Work each question in three passes. Identify what is happening physically, write the governing equation with units, then compare your calculation with the check value. The capacitor walkthrough follows Chapter 3, Example 3.1 (Figure 3.3 and Eq. 3.15) of *Electric Machinery and Transformers*, 3rd edition.

## YouTube searches

| Question | Paste into YouTube |
| --- | --- |
| HW1 Q1 | parallel plate capacitor electrostatic force suspended mass energy method solved example |
| HW1 Q2 | magnetic field energy integral i d lambda flux linkage current worked example |
| HW1 Q3 | rotating coil generator EMF poles RPM frequency peak RMS average rectified voltage worked example |
| HW2 Q1 | Faraday law induced emf piecewise flux versus time graph transformer dot convention example |
| HW2 Q2 | single phase transformer efficiency at fractional load copper loss power factor worked example |
| HW2 Q3 | transformer equivalent circuit referred to primary efficiency voltage regulation lagging power factor solved problem |
| HW2 Q4 | transformer maximum efficiency copper loss equals iron loss fractional load solved example |

After watching one worked example, pause and solve the matching homework question before checking the results below.

## Homework 1

### Q1 — Capacitor lifting a mass

The upper plate is fixed. The electric field pulls the lower plate upward, while the suspended object pulls it downward. The homework gives the object mass as 0.02 kg. Take the gap as air and use the suspended mass as the downward load.

1. Convert the area and gap. $A=400(10^{-3})^2=4.00\times10^{-4}\,\mathrm{m^2}$ and $x=0.2\,\mathrm{cm}=0.002\,\mathrm m$. The conversion factor for area is squared.
2. Find the force the field must provide. $F_e=mg=0.02(9.81)=0.1962\,\mathrm N$.
3. Use the attractive force magnitude from Eq. (3.15), $F_e=\varepsilon_0 A V^2/(2x^2)$, with $\varepsilon_0=8.854\times10^{-12}\,\mathrm{F/m}$. This is pressure times area since $p_e=\tfrac12\varepsilon_0(V/x)^2$. The signed force is negative when positive displacement opens the gap.
4. Substitute to get $0.1962=(4.427\times10^{-10})V^2$. Divide by the coefficient and take the square root. **$V=21.05\,\mathrm{kV}$.**
5. For stored energy, calculate $C=\varepsilon_0 A/x=1.771\,\mathrm{pF}$ and use $W_e=\tfrac12 CV^2$. **$W_e=0.3924\,\mathrm{mJ}$.** As a check, combining the energy and force equations gives $W_e=F_e x=mgx$ at equilibrium.

### Q2 — Magnetic field energy from flux linkage

Magnetic field energy uses $dW_f=i\,d\lambda$. Put current on its own side so you can integrate with respect to flux linkage.

$$
\lambda=4i-2 \qquad\Rightarrow\qquad i=\frac{\lambda+2}{4}
$$

With $W_f(0)=0$,

$$
W_f(\lambda)=\int_0^\lambda \frac{\ell+2}{4}\,d\ell
=\frac{\lambda^2}{8}+\frac{\lambda}{2}.
$$

This gives energy in joules for $0<\lambda<4\,\mathrm{Wb\cdot turn}$. It approaches **4.00 J** at the upper endpoint. Integrating $\lambda\,di$ instead gives a coenergy change.

### Q3 — EMF of a six-pole generator

At 900 rpm the rotor makes 15 revolutions per second. Six poles give three electrical cycles per mechanical revolution. Assume sinusoidal flux linkage, with a 50-turn coil and 8 mWb per pole.

| Quantity | Working | Result |
| --- | --- | --- |
| Frequency | $f=(6/2)(900/60)$ | 45 Hz |
| Peak EMF | $E_{\max}=2\pi fN\Phi=2\pi(45)(50)(0.008)$ | 113.10 V |
| AC RMS EMF | $E_{\max}/\sqrt{2}$ | 79.97 V |
| DC average EMF | $2E_{\max}/\pi$ for the commutated waveform | 72.00 V |

The commutator reverses the coil connections each half-cycle, so both halves contribute positively to the terminal average.

## Homework 2

### Q1 — Transformer EMF from a flux graph

Read the graph slope on each interval. The dotted ends are $b$ and $c$. The table uses the marked voltage references $v_b-v_a$ and $v_c-v_d$ and the clockwise flux arrow in the figure.

| Time | Flux slope (Wb/s) | Left, 400 turns | Right, 800 turns |
| --- | ---: | ---: | ---: |
| 0–300 s | $(60-0)/300=+0.20$ | +80 V | +160 V |
| 300–600 s | 0 | 0 V | 0 V |
| 600–800 s | $(0-60)/200=-0.30$ | −120 V | −240 V |
| After 800 s | 0 | 0 V | 0 V |

The flat section gives zero EMF even at 60 Wb. If you define $e_{ab}=v_a-v_b$ by its subscript order, reverse the signs in the left column to match that reference.

### Q2 — Transformer efficiency at 80% load

The 25 kVA, 2500/250 V transformer has winding resistances of 10 Ω and 0.2 Ω. At 80% load, the winding currents are approximately 8 A and 80 A, using rated voltages and neglecting excitation current.

- Real output at 0.7 power factor is $0.8(25\,000)(0.7)=14\,000\,\mathrm W$.
- Copper loss is $8^2(10)+80^2(0.2)=1920\,\mathrm W$.
- Core loss is unspecified. With core loss neglected, $\eta=14\,000/(14\,000+1920)=\mathbf{87.94\%}$.

In this model leakage reactance affects voltage drop. The real winding loss comes from resistance.

### Q3 — Efficiency and regulation at 0.5 lagging power factor

Use the primary-referred approximate circuit. The referred rated output voltage is 600 V and the referred current is $9000/600=15\,\mathrm A$.

- Output power is $9000(0.5)=4500\,\mathrm W$.
- Copper loss is $15^2(2)=450\,\mathrm W$ and approximate core loss is $600^2/3000=120\,\mathrm W$.
- Efficiency is $4500/(4500+450+120)=\mathbf{88.76\%}$.
- Lagging power factor gives $\theta=60^\circ$. Approximate regulation is $100(15)[2\cos60^\circ+5\sin60^\circ]/600\approx\mathbf{13.33\%}$. Using the full voltage-drop phasor magnitude gives 13.34%.

### Q4 — Maximum efficiency and full-load efficiency

1. The maximum-efficiency load is $0.75(124)=\mathbf{93\,\mathrm{kVA}}$.
2. Refer the secondary resistance to the primary. $a=1200/120=10$ and $R_{\rm eq}=0.55+10^2(0.02)=2.55\,\Omega$.
3. Full-load primary current is $124\,000/1200=103.33\,\mathrm A$. Full-load copper loss is approximately $103.33^2(2.55)=27.228\,\mathrm{kW}$.
4. At maximum efficiency, copper loss equals core loss. Because copper loss scales with current squared, $P_{\rm core}=0.75^2(27.228)=15.316\,\mathrm{kW}$.
5. At 75% load and 0.65 power factor, $P_{\rm out}=93(0.65)=60.45\,\mathrm{kW}$. Efficiency is $60.45/(60.45+2(15.316))=\mathbf{66.37\%}$.
6. At full load and 0.8 power factor, $P_{\rm out}=124(0.8)=99.2\,\mathrm{kW}$. Efficiency is $99.2/(99.2+27.228+15.316)=\mathbf{69.99\%}$.

The two efficiencies use different power factors. The 75% load point maximizes efficiency over load at a given fixed power factor.
