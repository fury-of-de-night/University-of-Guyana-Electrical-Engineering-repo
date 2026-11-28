ELE2124 Electronics Circuits

CREDITS:3

ANASWARA VISWANATH

1

Operational amplifiers

•Introduction to Operational Amplifiers
• The ideal op-amp
•The Practical Op-Amp
•Internal Block Diagram of an Op-Amp
•Op-Amp Input Modes

TOPICS
COVERED

•Op-Amp Parameters
•Negative Feedback
•Op-Amps with Negative Feedback
o Noninverting Amplifier
o Voltage-Follower
o Inverting Amplifier

2

Introduction
The standard operational amplifier (op-amp) symbol is shown below.
 It has two input terminals, the inverting (-) input and the noninverting
(+) input, and one output terminal.
 Most op-amps operate with two dc supply voltages, one positive and
the other negative, although some have a single dc supply.
Usually these dc voltage terminals are left off the schematic symbol for
simplicity but are understood to be there.

3

The Ideal Op-Amp
Ideal op-amp has infinite voltage gain and infinite bandwidth.
It has an infinite input impedance so that it does not load the driving
source.
 It has a zero output impedance.
Op-amp characteristics are illustrated in Figure a
The input voltage, Vin, appears between the two input terminals,
and the output voltage is AvVin, as indicated by the internal voltage
source symbol.

4

The Practical Op-Amp
Characteristics of a practical op-amp are very high voltage gain, very
high input impedance, and very low output impedance.
Another practical consideration is that, there is always noise
generated within the op-amp.
Noise is an undesired signal that affects the quality of a desired
signal.
Today, circuit designers are using smaller voltages that require high
accuracy, so low-noise components are in greater demand.
All circuits generate noise; op-amps are no exception.

5

Internal Block Diagram of an OpAmp
A typical op-amp is made up of three types of amplifier circuits: a
differential amplifier, a voltage amplifier, and a push-pull amplifier.
The differential amplifier is the input stage for the op-amp. It provides
amplification of the difference voltage between the two inputs.
The second stage is usually a class A amplifier that provides additional
gain. Some op-amps may have more than one voltage amplifier stage.
A push-pull class B amplifier is typically used for the output stage

6

Internal Block Diagram of an OpAmp
The term differential comes from the amplifier’s ability to amplify the
difference of two input signals applied to its inputs.
Only the difference in the two signals is amplified; if there is no
difference, the output is zero.
The differential amplifier exhibits two modes of operation based on
the type of input signals. These modes are differential and common.
 Since the differential amplifier is the input stage of the op-amp, the
op-amp exhibits the same modes

7

Op-Amp Input Modes
Input Signal Modes
Differential Mode -In the differential mode, either one signal is applied
to an input with the other input grounded or two opposite-polarity
signals are applied to the inputs.
When an op-amp is operated in the single-ended differential mode, one
input is grounded and a signal voltage is applied to the other input, as
shown in Figure a.
In the case where the signal voltage is applied to the inverting input , an
inverted, amplified signal voltage appears at the output.

 In the case where the signal is applied to the noninverting input with
the inverting input grounded as in Figure (b), a noninverted, amplified
signal voltage appears at the output

8

Op-Amp Input Modes

In the double-ended differential mode, two opposite-polarity (out-of-phase) signals are
applied to the inputs, as shown in Figure 12–5(a).

The amplified difference between the two inputs appears on the output. Equivalently, the
double-ended differential mode can be represented by a single source connected
between the two inputs.

9

Op-Amp Input Modes
Common Mode
 Two signal voltages of the same phase, frequency, and amplitude are applied to the
two inputs.
When equal input signals are applied to both inputs, they tend to cancel, resulting in
a zero output voltage.

This action is called common-mode rejection. Its importance lies in the situation
where an unwanted signal appears commonly on both op-amp inputs.
Common-mode rejection means that this unwanted signal will not appear on the
output and distort the desired signal.

10

Op-Amp Parameters
Desired signals can appear on only one input or with opposite polarities
on both input lines.
Unwanted signals (noise) appearing with the same polarity on both
input lines are essentially cancelled by the op-amp and do not appear
on the output.
 The measure of an amplifier’s ability to reject common-mode signals is
a parameter called the CMRR (common-mode rejection ratio).
Ideally, an op-amp provides a very high gain for differential-mode
signals and zero gain for common-mode signals.
The open loop voltage gain, Aol, of an op-amp is the internal voltage
gain of the device and represents the ratio of output voltage to input
voltage when there are no external components.
11

Op-Amp Parameters
The higher the open-loop gain with respect to the common-mode gain,
the better the performance of the op-amp in terms of rejection of
common-mode signals.
This suggests that a good measure of the op-amp’s performance in
rejecting unwanted common-mode signals is the ratio of the open-loop
differential voltage gain, Aol, to the common-mode gain, Acm.
This ratio is the common-mode rejection ratio, CMRR.

The CMRR is often expressed in decibels (dB) as

12

Op-Amp Parameters
Input Offset Voltage
The ideal op-amp produces zero volts out for zero volts in.
In a practical op-amp, however, a small dc voltage, VOUT(error), appears at
the output when no differential input voltage is applied.

 Its primary cause is a slight mismatch of the base-emitter voltages of
the differential amplifier input stage of an op-amp.
Input offset voltage, VOS, is the differential dc voltage required between
the inputs to force the output to zero volts.

Typical values of input offset voltage are in the range of 2 mV or less.

13

Op-Amp Parameters
Input Bias Current
The input bias current is the dc current required by the inputs of the
amplifier to properly operate the first stage.
 By definition, the input bias current is the average of both input
currents and is calculated as follows

14

Op-Amp Parameters
Input Offset Current
Ideally, the two input bias currents are equal, and thus their difference
is zero.
In a practical op-amp, however, the bias currents are not exactly equal.
The input offset current, IOS, is the difference of the input bias currents,
expressed as an absolute value.

15

Op-Amp Parameters
Maximum Output Voltage Swing (VO(p-p))

With no input signal, the output of an opamp is ideally 0 V. This is
called the quiescent output voltage.
When an input signal is applied, the ideal limits of the peak-to-peak
output signal are +/-VCC.

16

Negative Feedback
Negative feedback is illustrated in Figure . The inverting (-) input effectively
makes the feedback signal 180° out of phase with the input signal.

Inherent open-loop voltage gain of a typical op-amp is very high (usually
greater than 100,000).

 Extremely small input voltage drives the op-amp into its saturated output
states.
Even the input offset voltage of the op-amp can drive it into saturation.
17

Negative Feedback
§Since the output level of an op-amp can never reach 100 V, it is driven
deep into saturation and the output is limited to its maximum output
levels, for both a positive and a negative input voltage of 1 mV.
Without negative feedback, a small input voltage drives the op-amp to
its output limits and it becomes nonlinear.

With negative feedback, the closed loop voltage gain (Acl) can be
reduced and controlled so that the op-amp can function as a linear
amplifier.
18

Op-Amps with Negative Feedback
Closed-Loop Voltage Gain, Acl
The closed-loop voltage gain is the voltage gain of an op-amp with
external feedback.
The amplifier configuration consists of the op-amp and an external
negative feedback circuit that connects the output to the inverting
input.
The closed-loop voltage gain is determined by the external
component values and can be precisely controlled by them

19

Op-Amps with Negative Feedback
Noninverting Amplifier
An op-amp connected in a closed-loop configuration as a noninverting
amplifier with a controlled amount of voltage gain .

The input signal is applied to the noninverting (+) input.
The output is applied back to the inverting (-) input through the
feedback circuit formed by the input resistor Ri and the feedback
resistor Rf .
20

Op-Amps with Negative Feedback
Noninverting Amplifier
This creates negative feedback as follows. Resistors Ri and Rf form a
voltage-divider circuit, which reduces Vout and connects the reduced
voltage Vf to the inverting input. The feedback voltage is expressed as

The difference of the input voltage, Vin, and the feedback voltage, Vf , is
the differential input to the op-amp.
This differential voltage is amplified by the open-loop voltage gain of the
op-amp (Aol) and produces an output voltage expressed as

21

Op-Amps with Negative Feedback
Noninverting Amplifier
The attenuation, B, of the feedback circuit is
Substituting BVout for Vf in the Vout equation,

22

Op-Amps with Negative Feedback
Noninverting Amplifier

Closed-loop voltage gain is not at all dependent on the op-amp’s open-loop voltage gain under
the condition AolB>> 1.
The closed-loop gain can be set by selecting values of Ri and Rf .
23

Voltage-Follower
The voltage-follower configuration is a special case of the noninverting
amplifier where all of the output voltage is fed back to the inverting (-)
input .
 The straight feedback connection has a voltage gain of 1. The closed-loop
voltage gain of a noninverting amplifier is 1/B as previously derived. Since B
= 1 for a voltage-follower, the closed-loop voltage gain of the voltagefollower is:
The most important features of the voltage-follower configuration are its
very high input impedance and its very low output impedance.
These features make it a nearly ideal buffer amplifier for interfacing highimpedance sources and low-impedance loads.

24

Op-Amps with Negative Feedback
Inverting Amplifier
 An op-amp connected as an inverting amplifier with a controlled
amount of voltage gain.
 The input signal is applied through a series input resistor Ri to the
inverting (-) input.
 Also, the output is fed back through Rf to the same input. The
noninverting (+) input is grounded.

25

Op-Amps with Negative Feedback
Inverting Amplifier
 An infinite input impedance implies zero current at the inverting input.
 If there is zero current through the input impedance, then there must
be no voltage drop between the inverting and noninverting inputs.

 This means that the voltage at the inverting (-) input is ideally zero
because the noninverting (+) input is grounded.
 This zero voltage at the inverting input terminal is referred to as virtual
ground.

 Virtual ground is a point very nearly at ground potential due to the
presence of negative feedback and a high open-loop gain, but there is a
very small signal voltage present.

26

Op-Amps with Negative Feedback
Inverting Amplifier

 Since there is no current at the inverting input, the current through Ri
and the current through Rf are equal.

27

Op-Amps with Negative Feedback
Inverting Amplifier
 The voltage across Ri equals Vin because the resistor is connected
to virtual ground at the inverting input of the op-amp. Therefore,

 Also, the voltage across Rf equals -Vout because of virtual ground,
and therefore

28

Op-Amps with Negative Feedback
Inverting Amplifier
 Closed-loop voltage gain of the inverting amplifier (Acl(I)) is the ratio
of the feedback resistance (Rf ) to the input resistance (Ri ).

 The closed-loop gain is essentially independent of the op-amp’s
internal open-loop gain.
 Thus, the negative feedback stabilizes the voltage gain.
 The negative sign indicates inversion.

29

THANK YOU

30




## Related Vault Notes
- [[Diode Models and Circuit Analysis]]
- [[Zener Diode Applications and Design]]
- [[Inductor Fundamentals and Analysis]]
- [[Electrical Engineering]]

