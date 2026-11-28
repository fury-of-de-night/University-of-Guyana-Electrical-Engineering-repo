ELE2124 Electronics Circuits

CREDITS:3

ANASWARA VISWANATH

Operational amplifiers

•Summing Amplifier

TOPICS
COVERED

•Comparator
•Integrators and Differentiators

Summing Amplifier with Unity Gain
A summing amplifier has two or more inputs, and its output voltage is
proportional to the negative of the algebraic sum of its input voltages.
A two-input summing amplifier is shown.

Two voltages, VIN1 and VIN2, are applied to the inputs and
produce currents I1 and I2.

Summing Amplifier with Unity Gain
Using the concepts of infinite input impedance and virtual ground,we can
determine that the inverting (-) input of the op-amp is approximately 0 V
and has no current through it.

This means that both input currents I1 and I2 combine at a summing
point, A, and form the total current (IT), which goes through Rf.

Summing Amplifier with Unity Gain
The output voltage has the same magnitude as the sum of the two input
voltages but with a negative sign, indicating inversion.
A general expression is given in Equation for a unity-gain summing
amplifier with n inputs, as shown in Figure where all resistors are equal in
value.

Summing Amplifier with Gain Other
Than Unity
 When Rf is different from the input resistors, the amplifier has a gain
of Rf >R, where R is the value of each equal-value input resistor. The
general expression for the output is

The output voltage has the same magnitude as the sum of all the input
voltages multiplied by a constant determined by the ratio -(Rf/R). The
gain can be greater or less than unity, depending on the ratio of Rf /R.

Comparator
A comparator is a specialized op-amp circuit that compares two input
voltages and produces an output that is always at either one of two
states, indicating the greater or less than relationship between the
inputs.
 Because the output is always in one of two states, comparators are
often used to interface between an analog and digital circuit.
For less critical applications, an op-amp running without negative
feedback (open-loop) is often used as a comparator.
Although op-amps are much slower and lack other special features,
they have very high open-loop gain, which enables them to detect
very tiny differences in the inputs.

Comparator
•Zero-Level Detection: One application of an op-amp used as a
comparator is to determine when an input voltage exceeds a certain
level.
•Notice that the inverting (-) input is grounded to produce a zero level
and that the input signal voltage is applied to the noninverting (+)
input.
•Because of the high open-loop voltage gain, a very small difference
voltage between the two inputs drives the amplifier into saturation,
causing the output voltage to go to its limit.

•Figure 13–1(b) shows the result of a sinusoidal input voltage applied to
the noninverting (+) input of the zero-level detector.

Comparator
•When the sine wave is positive, the output is at its maximum positive
level. When the sine wave crosses 0, the amplifier is driven to its opposite
state and the output goes to its maximum negative level
•Zero-level detector can be used as a squaring circuit to produce a
square wave from a sine wave. The rise and fall time of the square wave
is determined by the slew rate of the opamp; a true comparator will have
a shorter rise and fall time and better response.

Comparator
•Nonzero-Level Detection: The zero-level detector can be modified to
detect positive and negative voltages by connecting a fixed reference
voltage source to the inverting (-) input.
• A more practical arrangement is shown using a voltage divider to set the
reference voltage, VREF, as follows
where +V is the positive op-amp dc supply voltage. The circuit in Figure(c)
uses a Zener diode to set the reference voltage (VREF = VZ).

Comparator
•As long as Vin is less than VREF, the output remains at the
maximum negative level.
•When the input voltage exceeds the reference voltage, the output goes
to its maximum positive voltage, as shown with a sinusoidal input voltage.

Integrators and Differentiators
•An op-amp integrator simulates mathematical integration, which is
basically a summing process that determines the total area under the
curve of a function.
•An op-amp differentiator simulates mathematical differentiation, which
is a process of determining the instantaneous rate of change of a
function.

The Op-Amp Integrator
The Ideal Integrator: the feedback element is a capacitor that forms an
RC circuit with the input resistor

How a Capacitor Charges
Charge Q on a capacitor is proportional to the charging current (IC) and
the time (t).
Also, in terms of the voltage, the charge on a capacitor is

•The general formula for a straight line is y = mx + b. In this case, y = VC,
m = IC/C, x = t, and b = 0.

•Capacitor voltage in a simple RC circuit with a constant input voltage is
not linear but is exponential.
•Charging current continuously decreases as the capacitor charges and
causes the rate of change of the voltage to continuously decrease.

•If the capacitor’s charging current is made constant, the output will be a
straight-line (linear) voltage rather than an exponential voltage.
•The inverting input of the op-amp is at virtual ground (0 V), so the
voltage across Ri equals Vin.
•Therefore, the input current is

•If Vin is a constant voltage, then Iin is also a constant because the
inverting input always remains at 0 V, keeping a constant voltage across
Ri.
•Because of the very high input impedance of the op-amp, there is
negligible current at the inverting input.
•This makes the constant input current charge the capacitor,

IC = Iin

The Capacitor Voltage
•The constant IC charges the capacitor linearly and produces a linear
voltage across C.
•The positive side of the capacitor is held at 0 V by the virtual ground of
the op-amp.

•The voltage on the negative side of the capacitor, which is the op-amp
output voltage, decreases linearly from zero as the capacitor charges.
•This voltage, VC, is called a negative ramp and is the consequence of a
constant positive input.

The Output Voltage:
• Vout is the same as the voltage on the negative side of the capacitor.
•When a constant positive input voltage in the form of a step or pulse (a
pulse has a constant amplitude when high) is applied, the output ramp
decreases negatively until the op-amp saturates at its maximum
negative level.

Rate of Change of the Output Voltage
•The rate at which the capacitor charges, and therefore the slope of the
output ramp, is set by the ratio IC /C, as you have seen.
•Since IC = Vin/Ri, the rate of change or slope of the integrator’s output
voltage is

The Op-Amp Differentiator
The Ideal Differentiator
The capacitor is now the input element, and the resistor is the feedback
element.
A differentiator produces an output that is proportional to the rate of
change of the input voltage.

•apply a positive-going ramp voltage to the input
•In this case, IC = Iin and the voltage across the capacitor is equal to Vin at
all times (VC = Vin) because of virtual ground on the inverting input.
•From the basic formula, VC = (IC/C)t, the capacitor current is

•Since the current at the inverting input is negligible, IR = IC.
•Both currents are constant because the slope of the capacitor voltage
(VC/t) is constant.
•The output voltage is also constant and equal to the voltage across Rf.

•The output is negative when the input is a positive-going ramp and
positive when the input is a negative-going ramp

•During the positive slope of the input, the capacitor is charging from the
input source and the constant current through the feedback resistor is
in the direction shown.
•During the negative slope of the input, the current is in the opposite
direction because the capacitor is discharging.

•Term VC/t is the slope of the input. If the slope increases, Vout
increases.

• If the slope decreases, Vout decreases.
•The output voltage is proportional to the slope (rate of change) of the
input.
•The constant of proportionality is the time constant, RfC.

THANK YOU

