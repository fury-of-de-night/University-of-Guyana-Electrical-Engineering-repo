236  ◆  Transistor Bias Circuits
EXAMPLE 5–10 Calculate the Q-point values (I  and V ) for the circuit in Figure 5–23.
C CE
▶ FIGURE 5–23
V
CC
+10 V
R
C
10 kV
R B
180 kV
|     |     |     | + b DC  = 100 |     |
| --- | --- | --- | ------------- | --- |
0.7 V
–
Solution Using Equation 5–13, the collector current is
|     | V   | V        | 10  V 0 . 7  V   |          |
| --- | --- | -------- | ---------------- | -------- |
|     |     | C C - BE | -                |          |
|     | I = | =        |                  | = 788 MA |
|     | C R | R b      | 10 kV 1 80   k V | 100      |
|     | C   | + B DC   | +                |          |
Using Equation 5–14, the collector-to-emitter voltage is
|     |         | >        | >               |        |
| --- | ------- | -------- | --------------- | ------ |
|     | V V     | I R 10 V | (788 mA)(10 kV) | 2.12 V |
|     | CE = CC | - C C =  | -               | =      |
Related Problem Calculate the Q-point values in Figure 5–23 for b = 200 and determine the percent
DC
| change in the Q-point from b |     | 100 to b | 200. |     |
| ---------------------------- | --- | -------- | ---- | --- |
|                              |     | DC =     | DC = |     |
Open the Multisim file EXM05-10 or LT Spice file EXS05-10 in the Examples
| folder on the website. Measure I |     |  and V | . Compare with the calculated values. |     |
| -------------------------------- | --- | ------ | ------------------------------------- | --- |
|                                  |     | C      | CE                                    |     |
SECTION 5–3  1.  Why is emitter bias more stable than base bias?
CHECKUP 2.  What is the main disadvantage of emitter bias?
3.  Explain how an increase in b  causes a reduction in base current in a collector-
DC
feedback circuit.
4.  What is the main disadvantage of the base bias method?
5.  Explain why the base bias Q-point changes with temperature.
6.  How does emitter-feedback bias improve on base bias?
7.  In emitter-feedback bias, what current is in the collector resistor?
5–4   TrouBleshooTing
In a biased transistor circuit, the transistor can fail or a resistor in the bias circuit can
fail. We will examine several possibilities in this section using the voltage-divider bias
arrangement. Many circuit failures result from open resistors, internally open transistor
leads and junctions, or shorted junctions. Often, these failures can produce an apparent
cutoff or saturation condition when voltage is measured at the collector.
After completing this section, you should be able to
❑  Troubleshoot faults in transistor bias circuits
❑  Troubleshoot a voltage-divider biased transistor circuit
◆ Troubleshoot the circuit for several common faults  ◆ Use voltage measurement
to isolate a fault

Troubleshooting  ◆  237
Troubleshooting a Voltage-divider Biased Transistor
An example of a transistor with voltage-divider bias is shown in Figure 5–24. For the
specific component values shown, you should get the voltage readings approximately as
indicated when the circuit is operating properly.
|     |     | V   | ◀ FIGURE 5–24 |     |     |     |
| --- | --- | --- | ------------- | --- | --- | --- |
CC
+10 V
A voltage-divider biased transistor
V
+ – with correct voltages.
R R
1 C
10 kV 1.0 kV
V
– +
V
+ –
b = 300
R R
2 E
4.7 kV 470 V
For this type of bias circuit, a particular group of faults will cause the transistor collec-
tor to be at V  when measured with respect to ground. Five faults are indicated for the
CC
circuit in Figure 5–25(a). The collector voltage is equal to 10 V with respect to ground for
each of the faults as indicated in the table in part (b). Also, for each of the faults, the base
voltage and the emitter voltage with respect to ground are given.
V
CC
+10 V
V
+ –
R R
| 1 C |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
10 kV 1.0 kV
|     |     | FAULT DESCRIPTION |     | V    | V   | V   |
| --- | --- | ----------------- | --- | ---- | --- | --- |
|     |     |                   |     | C    | E   | B   |
|     |     | 1 R  open         |     | 10 V | 0 V | 0 V |
1
|     |     | 2 R  open |     | 10 V | 2.5 V | 3.2 V |
| --- | --- | --------- | --- | ---- | ----- | ----- |
E
|     |     | 3 Base internally open |     | 10 V | 0 V | 3.2 V |
| --- | --- | ---------------------- | --- | ---- | --- | ----- |
R R
| 2 E |     | 4 Emitter internally open |     | 10 V | 0 V | 3.2 V |
| --- | --- | ------------------------- | --- | ---- | --- | ----- |
4.7 kV 470 V
|                    |     | 5 Collector internally open                 |     | 10 V | 0.4 V | 1.1 V |
| ------------------ | --- | ------------------------------------------- | --- | ---- | ----- | ----- |
| (a) Faulty circuit |     | (b) Possible faults for circuit in part (a) |     |      |       |       |
▲ FIGURE 5–25
| Faults for which V |  5 V . |     |     |     |     |     |
| ------------------ | ------ | --- | --- | --- | --- | --- |
C CC
Fault 1: Resistor R  Open  This fault removes the bias voltage from the base, thus con-
1
necting the base to ground through R  and forcing the transistor into cutoff because V = 0 V
|     |     | 2   |     | B   |     |     |
| --- | --- | --- | --- | --- | --- | --- |
and I 0 A. The transistor is nonconducting, so there is no I  and, therefore, no voltage
| B = |     |     | C   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
drop across R . This makes the collector voltage equal to V  (10 V). Since there is no base
| C                                                                    |     |     | CC  |      |     |     |
| -------------------------------------------------------------------- | --- | --- | --- | ---- | --- | --- |
| current or collector current, there is also no emitter current and V |     |     |     | 0 V. |     |     |
|                                                                      |     |     | E = |      |     |     |
Fault 2: Resistor R  Open  This fault prevents base current, emitter current, and collec-
E
tor current except for a very small I  that can be neglected. Since I 0 A, there is no
|     |     | CBO |     | C = |     |     |
| --- | --- | --- | --- | --- | --- | --- |
voltage drop across R C  and, therefore, V C = V CC = 10 V. The voltage divider produces a
voltage at the base with respect to ground as follows:
|     | R   | 2 4.7 kV     |               |     |     |     |
| --- | --- | ------------ | ------------- | --- | --- | --- |
|     | V = | V =          | 10 V = 3.20 V |     |     |     |
|     | B R | R CC 14.7 kV |               |     |     |     |
|     | 1   | + 2          |               |     |     |     |
|     | a   | b a          | b             |     |     |     |

238  ◆  Transistor Bias Circuits
When a voltmeter is connected to the emitter, it provides a high-resistance current
path through its internal impedance, resulting in a forward-biased base-emitter junction.
Therefore, the emitter voltage is V = V - V . The amount of the forward voltage drop
|     |     |     | E   | B BE |     |     |     |     |
| --- | --- | --- | --- | ---- | --- | --- | --- | --- |
across the BE junction depends on the current. V  = 0.7 V is assumed for purposes of
BE
illustration, but it may be much less. The result is an emitter voltage as follows:
|     |     | V   | V V    | 3.2 V | 0.7 V | 2.5 V |     |     |
| --- | --- | --- | ------ | ----- | ----- | ----- | --- | --- |
|     |     | E = | B - BE | =     | -     | =     |     |     |
Fault 3: Base Internally Open  An internal transistor fault is more likely to happen than
| an open resistor. Again, the transistor is nonconducting so I |     |     |     |     |     | 0 A and V |     | V               |
| ------------------------------------------------------------- | --- | --- | --- | --- | --- | --------- | --- | --------------- |
|                                                               |     |     |     |     |     | C =       |     | C = CC = 10 V.  |
Just as for the case of the open R , the voltage divider produces 3.2 V at the external base
E
connection. The voltage at the external emitter connection is 0 V because there is no emitter
| current through R | E  and, thus, no voltage drop. |     |     |     |     |     |     |     |
| ----------------- | ------------------------------ | --- | --- | --- | --- | --- | --- | --- |
Again, the transistor is nonconducting, so I
| Fault 4: Emitter Internally Open  |     |     |     |     |     |     |     | C = 0 A  |
| --------------------------------- | --- | --- | --- | --- | --- | --- | --- | -------- |
and V = V = 10 V. Just as for the case of the open R  and the internally open base, the
| C   | CC  |     |     |     |     | E   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
voltage divider produces 3.2 V at the base. The voltage at the external emitter lead is 0 V
because that point is open and connected to ground through R E . Notice that Faults 3 and 4
produce identical symptoms.
Fault 5: Collector Internally Open  Since there is an internal open in the transistor col-
lector, there is no I  and, therefore, V V 10 V. In this situation, the voltage divider
|     | C   |     | C   | = CC | =   |     |     |     |
| --- | --- | --- | --- | ---- | --- | --- | --- | --- |
is loaded by R E  through the forward-biased BE junction, as shown by the approximate
equivalent circuit in Figure 5–26. The base voltage and emitter voltage are determined as
follows:
R uuR
|     |  V  | 2     | E V |         |     |     |     |     |
| --- | --- | ----- | --- | ------- | --- | --- | --- | --- |
|     | B > |       | CC  | + 0.7 V |     |     |     |     |
|     |     | R + R | uuR |         |     |     |     |     |
|     |     | 1 2   | E   |         |     |     |     |     |
|     |     | a     | b   |         |     |     |     |     |
427 V
|     |  =  |     | 10 V | 0.7 V | 0.41 V | 0.7 V | 1.11 V |     |
| --- | --- | --- | ---- | ----- | ------ | ----- | ------ | --- |
|     |     |     |      | +     | =      | +     | =      |     |
10.427 kV
|                                       |  V = | aV - V | = 1b.11 V | - 0.7 V | = 0.41 V |     |     |     |
| ------------------------------------- | ---- | ------ | --------- | ------- | -------- | --- | --- | --- |
|                                       | E    | B BE   |           |         |          |     |     |     |
| ▶ FIGURE 5–26                         |      |        |           | V CC    |          |     |     |     |
| Equivalent bias circuit for an inter- |      |        | +10 V     |         |          |     |     |     |
nally open collector.
R
|     |     |     |     | 1   | Diode equivalent of BE junction |     |     |     |
| --- | --- | --- | --- | --- | ------------------------------- | --- | --- | --- |
10 kV
|     |     |     | V   |        | V   |       |     |     |
| --- | --- | --- | --- | ------ | --- | ----- | --- | --- |
|     |     |     | B   |        |     | E     |     |     |
|     |     |     |     | R 2    |     | R E   |     |     |
|     |     |     |     | 4.7 kV |     | 470 V |     |     |
There are two possible additional faults for which the transistor is conducting or
appears to be conducting, based on the collector voltage measurement. These are indicated
in Figure 5–27.
Fault 6: Resistor R  Open  For this fault, which is illustrated in Figure 5–27(a), the
C
collector voltage may lead you to think that the transistor is in saturation, but actually it is

Troubleshooting  ◆  239
|     | V     |     |     |     |     | V     | ◀ FIGURE 5–27 |
| --- | ----- | --- | --- | --- | --- | ----- | ------------- |
|     | CC    |     |     |     |     | CC    |               |
|     | +10 V |     |     |     |     | +10 V |               |
Faults for which the transistor is con-
|             |        |     | mV  |       |       | V            |                                      |
| ----------- | ------ | --- | --- | ----- | ----- | ------------ | ------------------------------------ |
|             |        | +   | –   |       |       | + –          | ducting or appears to be conducting. |
| R           | R      |     |     |       |       | R R          |                                      |
| 1           | C      |     |     |       |       | 1 C          |                                      |
| 10 kV       | 1.0 kV |     |     |       |       | 10 kV 1.0 kV |                                      |
| V           |        |     |     |       | V     |              |                                      |
| – +         |        |     |     |       | – +   |              |                                      |
|             |        |     | mV  |       |       | V            |                                      |
|             |        | +   | –   |       |       | + –          |                                      |
| b = 300     |        |     |     |       |       | b = 300      |                                      |
| R           | R      |     |     |       |       | R R          |                                      |
| 2           | E      |     |     |       |       | 2 E          |                                      |
| 4.7 kV      | 470 V  |     |     |       |       | 4.7 kV 470 V |                                      |
| (a) R  open |        |     |     | (b) R |  open |              |                                      |
C 2
nonconducting. Obviously, if R  is open, there can be no collector current. In this situation,
C
the equivalent bias circuit is the same as for Fault 5, as illustrated in Figure 5–26. There-
fore, V B = 1.11 V and since the BE junction is forward-biased,
|     | V   | V   | V    | 1.11 V 0.7 V | 0.41 V |     |     |
| --- | --- | --- | ---- | ------------ | ------ | --- | --- |
|     | E = | B - | BE = | -            | =      |     |     |
When a voltmeter is connected to the collector to measure V , a current path is provided through
C
the internal impedance of the meter and the BC junction is forward-biased by V . Therefore,
B
|     | V = | V - | V = | 1.11 V - 0.7 V | = 0.41 V |     |     |
| --- | --- | --- | --- | -------------- | -------- | --- | --- |
|     | C   | B   | BC  |                |          |     |     |
Again the forward drops across the internal transistor junctions depend on the current.
We are using 0.7 V for illustration, but the forward drops may be much less.
Fault 7: Resistor R 2  Open  When R 2  opens as shown in Figure 5–27(b), the base volt-
age and base current increase from their normal values because the voltage divider is now
formed by R  and R . The circuit is equivalent to base bias with a small value bias
1 IN(BASE)
resistor. In this case, the base voltage is determined by the emitter voltage (V = V + V ).
|     |     |     |     |     |     | B E BE |     |
| --- | --- | --- | --- | --- | --- | ------ | --- |
First, verify whether the transistor is in saturation or not. The collector saturation cur-
rent and the base current required to produce saturation are determined as follows (assum-
ing V = 0.2 V):
CE(sat)
|     |        | V   | V         |         |           |     |     |
| --- | ------ | --- | --------- | ------- | --------- | --- | --- |
|     |        | CC  | - CE(sat) | 9.8 V   |           |     |     |
|     |  I     | =   |           | =       | = 6.67 mA |     |     |
|     | C(sat) | R   | R         | 1.47 kV |           |     |     |
C + E
|     |     | I   | 6.67 mA |     |     |     |     |
| --- | --- | --- | ------- | --- | --- | --- | --- |
C(sat)
|     |  I B(sat) | =   | =   | = 22.2 mA |     |     |     |
| --- | --------- | --- | --- | --------- | --- | --- | --- |
|     |           | b   |     | 300       |     |     |     |
DC
Assuming the transistor is saturated, the maximum base current is determined.
|     | I   | > 6.67 mA |     |     |     |     |     |
| --- | --- | --------- | --- | --- | --- | --- | --- |
E(sat)
|     |  V  | = I      | R = | 3.13 V   |     |     |     |
| --- | --- | -------- | --- | -------- | --- | --- | --- |
|     |     | E E(sat) | E   |          |     |     |     |
|     |  V  | = V      | + V | = 3.83 V |     |     |     |
|     |     | B E      | BE  |          |     |     |     |
B V (300)(3.83 V)
D C B
|     |  R       | =   | =   |         | = 172 kV |     |     |
| --- | -------- | --- | --- | ------- | -------- | --- | --- |
|     | IN(BASE) |     | I   | 6.67 mA |          |     |     |
E
|     |     |     | V   | 10 V |     |     |     |
| --- | --- | --- | --- | ---- | --- | --- | --- |
C C
|     |     |  I B = |     | =      | = 54.9 mA |     |     |
| --- | --- | ------ | --- | ------ | --------- | --- | --- |
|     |     | R      | + R | 182 kV |           |     |     |
1 IN (BASE)
Since this amount of base current is more than enough to produce saturation, the transistor
| is definitely saturated. Therefore, V |     |     | , V , and V |  are as follows: |     |     |     |
| ------------------------------------- | --- | --- | ----------- | ---------------- | --- | --- | --- |
|                                       |     |     | E B         | C                |     |     |     |
 V 3.13 V
E =
 V = 3.83 V
B
|  V  | V      | I R      | 10 V | (6.67 mA)(1.0 kV) |     | 3.33 V |     |
| --- | ------ | -------- | ---- | ----------------- | --- | ------ | --- |
| C   | = CC - | C(sat) C | =    | -                 |     | =      |     |

240 ◆ Transistor Bias Circuits
Multisim Troubleshooting Exercises
These file circuits are in the Troubleshooting Exercises folder on the website. Open each
file and determine if the circuit is working properly. If it is not working properly, determine
the fault.
1. Multisim file TSM05-01
2. Multisim file TSM05-02
3. Multisim file TSM05-03
4. Multisim file TSM05-04
5. Multisim file TSM05-05
SECTION 5–4 1. How do you determine when a transistor is saturated? When a transistor is in cutoff?
CHECKUP
2. In a voltage-divider biased npn transistor circuit, you measure V at the collector and
CC
an emitter voltage 0.7 V less than the base voltage. Is the transistor functioning in
cutoff, or is R open?
E
3. What symptoms does an open R produce?
C
4. For the circuit in Figure 5–25, assume the emitter is shorted to ground. What do you
expect will happen?
Device Application: Temperature to Voltage Conversion
The focus of this Device Application is a temperature-sensing circuit that converts the tem-
perature of a liquid to a proportional voltage for the purpose of maintaining the temperature
of the liquid within a specified range. Figure 5–28 illustrates a system that controls the
temperature of liquid in a tank and keeps it at a preset value. The temperature sensor is a
thermistor, which is a device whose resistance changes with temperature. The thermistor is
connected to a temperature-to-voltage conversion circuit that is biased for linear operation.
▶ FIGURE 5–28
Temperature-control system. DC power
supply
Thermistor
Temperature-
to-voltage
conversion
circuit
Valve Set-point
control voltage
circuit
Continuously
variable valve
Fuel flow
Burner

Device Application: Temperature to Voltage Conversion ◆ 241
The output voltage of the circuit is proportional to the thermistor resistance and thus to the
temperature of the liquid in the tank. The resistance of the thermistor is converted to a volt-
age which is sent to a valve-control circuit that compares the output voltage to a set-point
voltage. When the temperature in the tank is below the set-point value, the valve-control cir-
cuit causes the valve to turn on the burner and increase the temperature. When the tempera-
ture in the tank is above the set-point value, the burner is off and the temperature decreases.
The temperature is to be maintained at approximately 75°C.
Designing the Circuit
Circuit Configuration A voltage-divider biased linear amplifier is used for the temperature-
to-voltage conversion. The thermistor is used as one of the resistors in the voltage-divider
bias. This thermistor has a positive temperature coefficient so, if the temperature increases,
the resistance of the thermistor increases and if the temperature decreases, the resistance de-
creases. The base voltage changes proportionally to the change in thermistor resistance. The
output voltage is inversely proportional to the base voltage, so as the temperature goes up,
the output voltage decreases and reduces the fuel flow to the burner. As the temperature goes
down, the output voltage increases and allows more fuel to flow to the burner.
Components As shown in Figure 5–29(a), the circuit is implemented with a 2N3904
transistor, three resistors and a thermistor with the values shown, and a +9 V dc source.
The thermistor has the temperature characteristic shown in part (b).
▶ FIGURE 5–29
+9 V
Temperature-to-voltage conversion
circuit.
R
2
R 1 1 kV THERMISTOR
4.7 kV V TEMPERATURE,8C
OUT RESISTANCE, kV
Q
1
60 1.256
2N3904
65 1.481
T R Therm
R 70 1.753
3
470 V 75 2.084
80 2.490
(a) Circuit (b) Temperature characteristic of the thermistor for the
specified range
1. Plot a graph of the thermistor temperature characteristic.
2. Refer to Figure 5–29 and calculate the emitter and collector currents for each tem-
perature shown.
3. Calculate the output voltage for each temperature shown in Figure 5–29.
Simulation
The temperature-to-voltage conversion circuit is simulated to determine how the output
voltage changes with temperature, as shown in Figure 5–30. The thermistor is represented
by a resistor with values corresponding to each specified temperature.
4. Compare your calculations for the output voltage with the simulated values.
Simulate the circuit using your Multisim or LT Spice software. Observe the operation
with the multimeter.
Prototyping and Testing
Now that all the components have been selected, the prototype circuit is constructed and tested.
After the circuit is successfully tested, it is ready to be finalized on a printed circuit board.

242 ◆ Transistor Bias Circuits
Lab Experiment
To build and test a similar circuit, go to Experiment 5 in your lab manual (Laboratory
Exercises for Electronic Devices by David Buchla and Steven Wetterling).
(a) Circuit output voltage at 608 C
R = 1.481 kV R = 1.753 kV R = 2.084 kV R = 2.490 kV
therm therm therm therm
(b) Circuit output voltages at 658, 708, 758, and 808
▲ FIGURE 5–30
Operation of the temperature-to-voltage conversion circuit over temperature.
The Printed Circuit Board
A partially completed printed circuit board is shown in Figure 5–31. Indicate how you would
add conductive traces to complete the circuit and show the input/output terminal functions.
▶ FIGURE 5–31
Partially complete temperature-to-
voltage conversion circuit PC board.
E B C

Summary of Transistor Bias Circuits  ◆  243
SUMMARY OF TRANSISTOR BIAS CIRCUITS
npn transistors are shown. Supply voltage polarities are reversed for pnp transistors.
VOLTAGE-DIVIDER BIAS EMITTER BIAS
| V CC |     | V CC |     |
| ---- | --- | ---- | --- |
V B = V  + V
|     | E BE           | V B = V  + V |        |
| --- | -------------- | ------------ | ------ |
|     |                | E            | BE     |
| R   | R              |              |        |
| 1   | C              | R            |        |
|     | V C = V  – I R | C            |        |
|     | CC C C         | V C = V      |  – I R |
|     | R              | CC           | C C    |
B
V E = I  R
|     | E E               | V E = V |  + I R |
| --- | ----------------- | ------- | ------ |
|     | V  – V            | EE      | E E    |
| R   | R TH B E          | –V      |  – V   |
| 2   | E I E = R  +  R b | R E EE  | BE     |
|     | E TH/ DC          | I E >   | R      |
E
I C ù I
|     | E   | I C > I |     |
| --- | --- | ------- | --- |
E
|     | V B       | V      |     |
| --- | --------- | ------ | --- |
|     | I B ùR    | EE V B |     |
|     | IN(B ASE) | I B =  |     |
R B
COLLECTOR-FEEDBACK BIAS BASE BIAS
| V CC |     | V CC      |      |
| ---- | --- | --------- | ---- |
|      |     | V B = I R |  + V |
|      | R   | E         | E BE |
C
R
|     |     | C V C = V CC |  – I C R C |
| --- | --- | ------------ | ---------- |
V C = V  – I R
CC C C R
B V E = V  – V
|     |         | B         | BE    |
| --- | ------- | --------- | ----- |
|     |         | V         |  – V  |
|     |         | C         | C B E |
| R B | V B = V | I E = R + |  R /b |
|     | BE      | E         | B D C |
R
|     | V E = 0 V | E   |     |
| --- | --------- | --- | --- |
I C > I E
I V CC  – V BE
|     | C > | V        |  – V |
| --- | --- | -------- | ---- |
|     | R C | I B = CC | B    |
R
|     | I E > I |     | B   |
| --- | ------- | --- | --- |
C
V C  – V BE
I B =
R B
EMITTER-FEEDBACK BIAS
V
CC
V B = V BE
R
C
| R   | V C = V CC  – I C R C |     |     |
| --- | --------------------- | --- | --- |
B
V E = 0 V
V  – V
I C = b CC BB
DC R
B
I E > I
C
V  – V
I B = CC BE
R
B

244  ◆  Transistor Bias Circuits
SUMMARY
Section 5–1  ◆  The purpose of biasing a circuit is to establish a proper stable dc operating point (Q-point).
    ◆  The Q-point of a circuit is defined by specific values for I  and V . These values are called the
C CE
coordinates of the Q-point.
    ◆  A dc load line passes through the Q-point on a transistor’s collector curves intersecting the verti-
| cal axis at approximately I |     |        |  and the horizontal axis at V | .   |
| --------------------------- | --- | ------ | ----------------------------- | --- |
|                             |     | C(sat) | CE(off)                       |     |
    ◆  The linear (active) operating region of a transistor lies along the load line below saturation and
above cutoff.
  Section 5–2  ◆  Loading effects on the bias circuit can be neglected for a stiff voltage divider.
    ◆  The dc input resistance at the base of a BJT is approximately b R .
DC E
    ◆  Voltage-divider bias provides good Q-point stability with a single-polarity supply voltage. It is
the most common bias circuit.
  Section 5–3  ◆  Emitter bias generally provides good Q-point stability but requires both positive and negative
supply voltages.
    ◆  The base bias circuit arrangement has poor stability because its Q-point varies directly with b .
DC
    ◆  Emitter-feedback bias combines base bias with the addition of an emitter resistor.
    ◆  Collector-feedback bias provides good stability using negative feedback from collector to base.
KEY TERMS
Key terms and other bold terms in the chapter are defined in the end-of-book glossary.
| DC load line  | A straight line plot of I |     |  and V  for a transistor circuit. |     |
| ------------- | ------------------------- | --- | --------------------------------- | --- |
|               |                           |     | C CE                              |     |
Feedback  The process of returning a portion of a circuit’s output back to the input in such a way as
to oppose or aid a change in the output.
| Linear region  | The region of operation along the load line between saturation and cutoff. |     |     |     |
| -------------- | -------------------------------------------------------------------------- | --- | --- | --- |
Q-point  The dc operating (bias) point of an amplifier specified by voltage and current values.
| Stiff voltage divider  |     | A voltage divider for which loading effects can be neglected. |     |     |
| ---------------------- | --- | ------------------------------------------------------------- | --- | --- |
KEY FORMULAS
Voltage-divider Bias
|      |          | R 2 |                               |     |
| ---- | -------- | --- | ----------------------------- | --- |
| 5–1  | V        | V   |   for a stiff voltage divider |     |
|      | B @ R    | 1 R | CC                            |     |
|      | 1        | 2   |                               |     |
| 5–2  | V 5 Va 2 | V b |                               |     |
|      | E B      | BE  |                               |     |
V
E
| 5–3  | I C @ I E 5 |     |     |     |
| ---- | ----------- | --- | --- | --- |
R
E
| 5–4  | V 5 V | 2 I R |     |     |
| ---- | ----- | ----- | --- | --- |
|      | C CC  | C C   |     |     |
B V
| 5–5  | R 5 | DC B |     |     |
| ---- | --- | ---- | --- | --- |
IN(BASE)
I
E
|      | V TH   | 2 V BE |     |     |
| ---- | ------ | ------ | --- | --- |
| 5–6  | I 5    |        |     |     |
|      | E R 1  | R TH,B |     |     |
|      | E      | DC     |     |     |
|      | 2V     | 1 V    |     |     |
|      |        | TH BE  |     |     |
| 5–7  | I E 5  |        |     |     |
|      | R 1    | R TH,B |     |     |
|      | E      | DC     |     |     |
|      | V      | 1 V 2  | V   |     |
| 5–8  | I 5 TH | BE     | EE  |     |
E
|     | R E | 1 R TH,B DC |     |     |
| --- | --- | ----------- | --- | --- |
Emitter Bias
|      | 2V    | 2 V   |     |     |
| ---- | ----- | ----- | --- | --- |
|      |       | EE BE |     |     |
| 5–9  | I 5   |       |     |     |
|      | E R 1 | R B,B |     |     |
|      | E     | DC    |     |     |

Circuit-Action Quiz  ◆  245
Base Bias
| 5–10 | V 5 V  | 2 I R |
| ---- | ------ | ----- |
|      | CE CC  | C C   |
|      |        | V 2 V |
|      | I B    | CC BE |
| 5–11 | C 5 DC |       |
R
B
|     | a   | b   |
| --- | --- | --- |
Emitter-Feedback Bias
|      | V      | 2 V |
| ---- | ------ | --- |
| 5–12 | I 5 CC | BE  |
E
|     | R E 1 | R B,B DC |
| --- | ----- | -------- |
Collector-Feedback Bias
|      | V     | 2 V   |
| ---- | ----- | ----- |
|      | CC    | BE    |
| 5–13 | I 5   |       |
|      | C R 1 | R B,B |
|      | C     | DC    |
| 5–14 | V 5 V | 2 I R |
|      | CE CC | C C   |
TRUE/FALSE QUIZ  Answers can be found at www.pearsonhighered.com/floyd.
1.  DC bias establishes the dc operating point for an amplifier.
2.  Q-point is the quadratic point in a bias circuit.
3.  The dc load line intersects the horizontal axis of a transistor characteristic curve at V V .
CE = CC
4.  The dc load line intersects the vertical axis of a transistor characteristic curve at I 0.
C =
5. The linear region of a transistor’s operation lies between saturation and cutoff.
6. Voltage-divider bias is rarely used.
7. Input resistance at the base of the transistor can affect voltage-divider bias.
8. Stiff voltage-divider bias is essentially independent of base loading.
9. Emitter bias uses one dc supply voltage.
10. Negative feedback is employed in collector-feedback bias.
11. Base bias is less stable than voltage-divider bias.
12. A pnp transistor requires bias voltage polarities opposite to an npn transistor.
13. A voltage written with a single subscript is referenced to ground.
14. When a transistor is saturated, V V .
CE = CC
15. When a BJT amplifier is biased for linear operation, V  should be about 0.7 V.
CE
| 16. If a transistor amplifier has V |     | = 0 V, the fault may be the power supply. |
| ----------------------------------- | --- | ----------------------------------------- |
C
CIRCUIT-ACTION QUIZ  Answers can be found at www.pearsonhighered.com/floyd.
    1. If V  in Figure 5–7 is increased, the Q-point value of collector current will
BB
(a) increase    (b) decrease    (c) not change
    2. If V BB  in Figure 5–7 is increased, the Q-point value of V CE  will
(a) increase    (b) decrease    (c) not change
    3. If the value of R  in Figure 5–10 is reduced, the base voltage will
2
(a) increase    (b) decrease    (c) not change
    4. If the value of R  in Figure 5–10 is increased, the emitter current will
1
(a) increase    (b) decrease    (c) not change
    5. If R  in Figure 5–15 is decreased, the collector current will
E
(a) increase    (b) decrease    (c) not change
    6. If R  in Figure 5–18 is reduced, the base-to-emitter voltage will
B
(a) increase    (b) decrease    (c) not change
    7. If V CC  in Figure 5–20 is increased, the base-to-emitter voltage will
(a) increase    (b) decrease    (c) not change

246  ◆  Transistor Bias Circuits
    8. If R  in Figure 5–24 opens, the collector voltage will
1
(a) increase    (b) decrease    (c) not change
    9. If R 2  in Figure 5–24 opens, the collector voltage will
(a) increase    (b) decrease    (c) not change
    10. If R  in Figure 5–24 is increased, the emitter current will
2
(a) increase    (b) decrease    (c) not change
SELF-TEST  Answers can be found at www.pearsonhighered.com/floyd.
|     | Section 5–1 | 1.  The maximum value of collector current in a biased transistor is |      |             |                               |     |     |             |         |     |
| --- | ----------- | -------------------------------------------------------------------- | ---- | ----------- | ----------------------------- | --- | --- | ----------- | ------- | --- |
|     |             | (a) b                                                                | DC I | B     (b) I | C(sat)     (c) greater than I |     |     | E     (d) I | E - I B |     |
    2.  Ideally, a dc load line is a straight line drawn on the collector characteristic curves between
(a) the Q-point and cutoff    (b) the Q-point and saturation
|     |     | (c) V |            |  and I |       (d) I |     | = 0 and I | = I b |     |     |
| --- | --- | ----- | ---------- | ------ | ----------- | --- | --------- | ----- | --- | --- |
|     |     |       | CE(cutoff) |        | C(sat)      |     | B         | B C   | DC  |     |
    3.  If a sinusoidal voltage is applied to the base of a biased npn transistor and the resulting sinusoi-
>
dal collector voltage is clipped near zero volts, the transistor is
(a) being driven into saturation    (b) being driven into cutoff
(c) operating nonlinearly         (d) answers (a) and (c)
(e) answers (b) and (c)
|     | Section 5–2  | 4.  The input resistance at the base of a biased transistor depends mainly on |           |     |         |             |        |     |     |     |
| --- | ------------ | ----------------------------------------------------------------------------- | --------- | --- | ------- | ----------- | ------ | --- | --- | --- |
|     |              | (a) b                                                                         |     (b) R |     |     (c) | R     (d) b |  and R |     |     |     |
|     |              |                                                                               | DC        |     | B       | E           | DC     | E   |     |     |
    5.  In a voltage-divider biased transistor circuit such as in Figure 5–13, R IN(BASE)  can generally be
neglected in calculations when
|     |     | (a) R | IN(BASE) | 7 R 2 |     (b) R | 2 7 10R | IN(BASE) |     (c) R | IN(BASE) 7 10R 2     (d) R | 1  66 R 2 |
| --- | --- | ----- | -------- | ----- | --------- | ------- | -------- | --------- | -------------------------- | --------- |
    6.  In a certain voltage-divider biased npn transistor, V B  is 2.95 V. The dc emitter voltage is
approximately
(a) 2.25 V    (b) 2.95 V    (c) 3.65 V    (d) 0.7 V
|     |     |   7.  Voltage-divider bias     |     |     |     |                                            |     |     |     |     |
| --- | --- | ------------------------------ | --- | --- | --- | ------------------------------------------ | --- | --- | --- | --- |
|     |     | (a) cannot be independent of b |     |     |     |    (b) can be essentially independent of b |     |     |     |     |
|     |     |                                |     |     |     | DC                                         |     |     | DC  |     |
(c) is not widely used            (d) requires fewer components than all the other methods
|     | Section 5–3  | 8.  Emitter bias is              |     |     |     |                                |     |     |     |     |
| --- | ------------ | -------------------------------- | --- | --- | --- | ------------------------------ | --- | --- | --- | --- |
|     |              | (a) essentially independent of b |     |     |     | DC     (b) very dependent on b |     |     | DC  |     |
(c) provides a stable bias point       (d) answers (a) and (c)
    9.  In an emitter bias circuit, R = 2.7 kV and V = 15 V. The emitter current
|     |     |                                              |     |     |     | E   | EE               |     |                      |     |
| --- | --- | -------------------------------------------- | --- | --- | --- | --- | ---------------- | --- | -------------------- | --- |
|     |     | (a) is 5.3 mA    (b) is 2.7 mA    (c)        |     |     |     |     | is 180 mA    (d) |     | cannot be determined |     |
|     |     |   10.  The disadvantage of base bias is that |     |     |     |     |                  |     |                      |     |
(a) it is very complex        (b) it produces low gain
(c) it is too beta dependent    (d) it produces high leakage current
|     |     |   11.  Collector-feedback bias is |     |     |     |     |     |     |     |     |
| --- | --- | --------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
(a) based on the principle of positive feedback     (b) based on beta multiplication
(c) based on the principle of negative feedback    (d) not very stable
  Section 5–4  12.  In a voltage-divider biased npn transistor, if the upper voltage-divider resistor (the one con-
|     |     |     | nected to V | CC ) opens, |     |     |     |     |     |     |
| --- | --- | --- | ----------- | ----------- | --- | --- | --- | --- | --- | --- |
(a) the transistor goes into cutoff    (b) the transistor goes into saturation
(c) the transistor burns out         (d) the supply voltage is too high
    13.  In a voltage-divider biased npn transistor, if the lower voltage-divider resistor (the one con-
nected to ground) opens,
(a) the transistor is not affected                (b) the transistor may be driven into cutoff
(c) the transistor may be driven into saturation    (d) the collector current will decrease

Problems  ◆  247
    14.  In a voltage-divider biased pnp transistor, there is no base current, but the base voltage is
 approximately correct. The most likely problem(s) is
(a) a bias resistor is open             (b) the collector resistor is open
(c) the base-emitter junction is open    (d) the emitter resistor is open
(e) answers (a) and (c)               (f) answers (c) and (d)
    15.  If R 1  in Figure 5–25 is open, the base voltage is
(a) +10 V    (b) 0 V    (c) 3.13 V    (d) 0.7 V
    16.  If R  is open, the collector current in Figure 5–25 is
1
(a) 5.17 mA    (b) 10 mA    (c) 4.83 mA    (d) 0 mA
PROBLEMS
Answers to all odd-numbered problems are at the end of the book.
BASIC PROBLEMS
Section 5–1   The dC Operating Point
1.  Explain how to prevent a transistor from going into cutoff or saturation when an input signal is
applied.
 2.  Describe what the collector characteristic curves of a biased transistor show.
 3.  The output (collector voltage) of a biased transistor amplifier is shown in Figure 5–32. Is the
transistor biased too close to cutoff or too close to saturation?
▶ FIGURE 5–32
ø 0 V
| 4.  What is the Q-point for a biased transistor as in Figure 5–2 with I |           |     | B = 150 mA, b | DC  | = 75,  |
| ----------------------------------------------------------------------- | --------- | --- | ------------- | --- | ------ |
| V = 18 V, and R                                                         | = 1.0 kV? |     |               |     |        |
| CC                                                                      | C         |     |               |     |        |
5.  What is the saturation value of collector current in Problem 4?
|  6.  What is the cutoff value of V |  in Problem 4? |     |     |     |     |
| ---------------------------------- | -------------- | --- | --- | --- | --- |
CE
7.  Determine the intercept points of the dc load line on the vertical and horizontal axes of the
collector-characteristic curves for the circuit in Figure 5–33.
▶ FIGURE 5–33
| Multisim and LT Spice file circuits  |     |     | R   |     |     |
| ------------------------------------ | --- | --- | --- | --- | --- |
C
10 kV
are identified with a logo and are in
R
| the Problems folder on the website.  |     | B   |     | +   |     |
| ------------------------------------ | --- | --- | --- | --- | --- |
V
CC
| Filenames correspond to figure num- |     |     |     | –20 V |     |
| ----------------------------------- | --- | --- | --- | ----- | --- |
+ 1.0 MV
| bers (e.g., FGM05-33 or FGS05-33). | V   |     |     |     |     |
| ---------------------------------- | --- | --- | --- | --- | --- |
BB
10 V–
 8.  Assume that you wish to bias the transistor in Figure 5–33 with I 20 mA. To what voltage
B =
| must you change the V |  supply? What are I |  and V  at the Q-point, given that b |     |     | 50?  |
| --------------------- | ------------------- | ------------------------------------ | --- | --- | ---- |
|                       | BB                  | C CE                                 |     |     | DC = |
9.  Design a biased-transistor circuit using V V 10 V for a Q-point of I 5 mA and
|     |     | BB = CC = |     | C = |     |
| --- | --- | --------- | --- | --- | --- |
V = 4 V. Assume b = 100. The design involves finding R , R , and the minimum power
| CE  | DC  |     | B C |     |     |
| --- | --- | --- | --- | --- | --- |
rating of the transistor. (The actual power rating should be greater.) Sketch the circuit.
 10.  Determine whether the transistor in Figure 5–34 is biased in cutoff, saturation, or the linear
|  region. Remember that I | = b I  is valid only in the linear region. |     |     |     |     |
| ------------------------ | ------------------------------------------ | --- | --- | --- | --- |
C DC B

248  ◆  Transistor Bias Circuits
|     |     | V   | I  (mA) |     |     |
| --- | --- | --- | ------- | --- | --- |
|     |     | CC  | C       |     |     |
+8 V
600 m  A
60
|     |     | R   | 50  |     | 500 m  A |
| --- | --- | --- | --- | --- | -------- |
C
390 V
400 m  A
40
R
B
|     | V BB  |         |     |         | 300 m  A |
| --- | ----- | ------- | --- | ------- | -------- |
|     |       | b  = 75 | 30  |         |          |
|     | 1.5 V | DC      |     | Q-point |          |
10 kV
|     |     |     | 20  |     | 200 m  A |
| --- | --- | --- | --- | --- | -------- |
100 m  A
10
V  (V)
0 CE
|     |     |     | 1 2 3 | 4 5 6 7 | 8 9 10 |
| --- | --- | --- | ----- | ------- | ------ |
▲ FIGURE 5–34
▲ FIGURE 5–35
 11.  From the collector characteristic curves and the dc load line in Figure 5–35, determine the
following:
(a) Collector saturation current
(b) V  at cutoff
CE
|     | (c) Q-point values of I | , I , and V |     |     |     |
| --- | ----------------------- | ----------- | --- | --- | --- |
|     |                         | B C         | CE  |     |     |
12.  From Figure 5–35 determine the following:
(a) Maximum collector current for linear operation
(b) Base current at the maximum collector current
(c) V  at maximum collector current
CE
| Section 5–2   | Voltage-divider Bias                |     |                              |          |     |
| ------------- | ----------------------------------- | --- | ---------------------------- | -------- | --- |
|               | 13.  What is the minimum value of b |     |  in Figure 5–36 that makes R |  ^ 10R?  |     |
| +15 V         |                                     |     | DC                           | IN(BASE) | 2   |
14.  The bias resistor R  in Figure 5–36 is replaced by a 15 kV potentiometer. What minimum
2
resistance setting causes saturation?
R R
1 C 15.  If the potentiometer described in Problem 14 is set at 2 kV, what are the values for I  and V ?
| 22 kV 1.5 kV |     |     |     |     | C CE |
| ------------ | --- | --- | --- | --- | ---- |
16.  Determine all transistor terminal voltages with respect to ground in Figure 5–37.
b DC = 150 17.  Show the connections required to replace the transistor in Figure 5–37 with a pnp device.
|     | 18. (a) Determine V B |  in Figure 5–38. |     |     |     |
| --- | --------------------- | ---------------- | --- | --- | --- |
R 2 R E    (b) How is V B  affected if the transistor is replaced by one with a b DC  of 50?
| 4.7 kV 680 V | 19.  Determine the following in Figure 5–38: |     |     |     |     |
| ------------ | -------------------------------------------- | --- | --- | --- | --- |
(a) Q-point values
(b) The minimum power rating of the transistor
▲ FIGURE 5–36
|     | 20.  Determine I 1 , I 2 , and I | B  in Figure 5–38. |     |     |     |
| --- | -------------------------------- | ------------------ | --- | --- | --- |
V
CC
|     | +9 V          |            |               |        | –12 V      |
| --- | ------------- | ---------- | ------------- | ------ | ---------- |
|     | R             | R          |               | R      | R          |
|     | 1             | C          |               | 1      | C          |
|     | 47 kV         | 2.2 kV     |               | 33 kV  | 1.8 kV     |
|     |               | b DC = 110 |               |        | b DC = 150 |
|     | R             | R          |               | R      | R          |
|     | 2             | E          |               | 2      | E          |
|     | 15 kV         | 1.0 kV     |               | 5.6 kV | 560 V      |
|     | ▲ FIGURE 5–37 |            | ▲ FIGURE 5–38 |        |            |

Problems  ◆  249
| Section 5–3   | Other Bias Methods |     |     |     |     |     |
| ------------- | ------------------ | --- | --- | --- | --- | --- |
21.  Analyze the circuit in Figure 5–39 to determine the correct voltages at the transistor terminals
| V   | with respect to ground. Assume b |     |     | 100. |     |     |
| --- | -------------------------------- | --- | --- | ---- | --- | --- |
| CC  |                                  |     |     | DC = |     |     |
+5 V
  22.  To what value can R  in Figure 5–39 be reduced without the transistor going into saturation?
E
23.  Taking V  into account in Figure 5–39, how much will I  change with a temperature increase
|     |     | BE  |     |     | E   |     |
| --- | --- | --- | --- | --- | --- | --- |
R from 258C to 1008C? The V  is 0.7 V at 258C and decreases 2.5 mV per degree Celsius.
| C      |                         |     | BE  |     |     |     |
| ------ | ----------------------- | --- | --- | --- | --- | --- |
| 1.0 kV | Neglect any change in b |     | .   |     |     |     |
DC
R 24.  When can the effect of a change in b  be neglected in the emitter bias circuit?
| B   |                   |        |                                                           | DC  |     |        |
| --- | ----------------- | ------ | --------------------------------------------------------- | --- | --- | ------ |
|     |  25.  Determine I |  and V |  in the pnp emitter bias circuit of Figure 5–40. Assume b |     |     | = 100. |
|     |                   | C      | CE                                                        |     |     | DC     |
10 kV
|     | 26.  Determine V | , V , and I |  in Figure 5–41. |     |     |     |
| --- | ---------------- | ----------- | ---------------- | --- | --- | --- |
B C C
R
E
2.2 kV
–5 V
V
| EE  |     | V   | EE  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
+10 V
▲ FIGURE 5–39
|     |     |     | R     |     |     | V    |
| --- | --- | --- | ----- | --- | --- | ---- |
|     |     |     | E     |     |     | CC   |
|     |     |     | 470 V |     |     | +3 V |
R B
R C
|     |     |     |     |     | R   | B 1.8 kV |
| --- | --- | --- | --- | --- | --- | -------- |
10 kV
33 kV
R C
b DC = 90
33 0 V
–10 V
V CC
|     | ▲ FIGURE 5–40        |                            |     |                        | ▲ FIGURE 5–41 |     |
| --- | -------------------- | -------------------------- | --- | ---------------------- | ------------- | --- |
|     | 27.  What value of R |  can be used to decrease I |     |  in Problem 26 by 25%? |               |     |
|     |                      | C                          |     | C                      |               |     |
28.  What is the minimum power rating for the transistor in Problem 27?
|     | 29.  A collector-feedback circuit uses an npn transistor with V           |     |     |     | CC = 12 V, R | C = 1.2 kV, and  |
| --- | ------------------------------------------------------------------------- | --- | --- | --- | ------------ | ---------------- |
|     | R = 47 kV. Determine the collector current and the collector voltage if b |     |     |     |              | = 200.           |
|     | B                                                                         |     |     |     |              | DC               |
V CC 30.  Determine I B , I C , and V CE  for a base-biased transistor circuit with the following values:
+9 V
|     | b = 90, V |  = 12 V, R | = 22 kV, and R | = 100 V. |     |     |
| --- | --------- | ---------- | -------------- | -------- | --- | --- |
|     | DC        | CC         | B              | C        |     |     |
31.  If b DC  in Problem 30 doubles over temperature, what are the Q-point values?
32.  You have two base-bias circuits connected for testing. They are identical except that one is bi-
R R C
B
15 kV 100 V ased with a separate V BB  source and the other is biased with the base resistor connected to V CC .
Ammeters are connected to measure collector current in each circuit. You vary the V  supply
CC
voltage and observe that the collector current varies in one circuit, but not in the other. In which
circuit does the collector current change? Explain your observation.
33.  The datasheet for a particular transistor specifies a minimum b  of 50 and a maximum b  of
DC DC
125. What range of Q-point values can be expected if an attempt is made to mass-produce the
circuit in Figure 5–42? Is this range acceptable if the Q-point must remain in the transistor’s
▲ FIGURE 5–42 linear region?
 34.  The base-bias circuit in Figure 5–42 is subjected to a temperature variation from 08C to 708C.
The b DC  decreases by 50% at 08C and increases by 75% at 708C from its nominal value of 110
|     | at 258C. What are the changes in I |     |     |  and V  over the temperature range of 08C to 708C? |     |     |
| --- | ---------------------------------- | --- | --- | -------------------------------------------------- | --- | --- |
|     |                                    |     |     | C CE                                               |     |     |

250 ◆ Transistor Bias Circuits
Section 5–4 Troubleshooting
35. Determine the meter readings in Figure 5–43 if R is open.
1
▶ FIGURE 5–43 V
CC
+8 V
+ –
V
R R 3
1 C
33 kV 2.2 kV
– +
V
1
+ –
b DC = 200 V 2
R R
2 E
10 kV 1.0 kV
36. Assume the emitter becomes shorted to ground in Figure 5–43 by a solder splash or stray wire
clipping. What do the meters read? When you correct the problem, what do the meters read?
37. Determine the most probable failures, if any, in each circuit of Figure 5–44, based on the indi-
cated measurements.
V V
CC CC
+12 V +20 V
V V
+ – + –
R R R R
1 C 1 C
10 kV 1.0 kV 100 kV 10 kV
V V
– + – +
mV V
+ – + –
b = 180 b = 200
DC DC
R R R R
2 E 2 E
1.0 kV 100 V 10 kV 1.0 kV
(a) (b)
V V
CC CC
+10 V +9 V
V V
+ – + –
R R R R
1 C 1 C
12 kV 680 V 8.2 kV 1.0 kV
V V
– + – +
V V
+ – + –
b = 100 b = 120
DC DC
R R R R
2 E 2 E
27 kV 1.5 kV 22 kV 3.3 kV
(c) (d)
▲ FIGURE 5–44
38. Determine if the DMM readings 2 through 4 in the breadboard circuit of Figure 5–45 are cor-
rect. If they are not, isolate the problem(s). The transistor is a pnp device with a specified dc
beta range of 35 to 100.

Problems ◆ 251
1 2 3 4
V V V V
COM V V COM V V COM V V COM V V
V V V V
2 1 DC 3 1 DC 4 1 DC 5 1 DC
2
EBC
3 5
4
1
▲ FIGURE 5–45
39. Determine each meter reading in Figure 5–45 for each of the following faults:
(a) the 680 V resistor open (b) the 5.6 kV resistor open
(c) the 10 kV resistor open (d) the 1.0 kV resistor open
(e) a short from emitter to ground (f) an open base-emitter junction
dEVICE APPLICATION PROBLEMS
40. Determine V , V , and V in the temperature-to-voltage conversion circuit in Figure 5–29(a) if
B E C
R fails open.
1
41. What faults will cause the transistor in the temperature-to-voltage conversion circuit to go into cutoff?
42. A thermistor with the characteristic curve shown in Figure 5–46 is used in the circuit of Figure
5–29(a). Calculate the output voltage for temperatures of 458C, 488C, and 538C. Assume a stiff
voltage divider.
43. Explain how you would identify an open collector-base junction in the transistor in Figure 5–29(a).
▶ FIGURE 5–46 R (kV)
2.6
2.4
2.2
2.0
1.8
1.6
1.4
T (8C)
45 46 47 48 49 50 51 52 53 54 55

252  ◆  Transistor Bias Circuits
dATASHEET PROBLEMS
44.  Analyze the temperature-to-voltage conversion circuit in Figure 5–47 at the temperature ex-
tremes indicated on the graph in Figure 5–46 for both minimum and maximum specified data-
| sheet values of h FE . Refer to the partial datasheet in Figure 5–48. |     |     |     |
| --------------------------------------------------------------------- | --- | --- | --- |
45.  Verify that no maximum ratings are exceeded in the temperature-to-voltage conversion circuit
in Figure 5–47. Refer to the partial datasheet in Figure 5–48.
▶ FIGURE 5–47 V
CC
+9.1 V
R R
1 C
5.6 kV 1.0 kV
Output
2N3904
R E
T R 2
470 V
Absolute Maximum Ratings*
TA = 25°C unless otherwise noted
| Symbol                                                    | Parameter | Value       | Units |
| --------------------------------------------------------- | --------- | ----------- | ----- |
| VCEO Collector-Emitter Voltage                            |           | 40          | V     |
| VCBO Collector-Base Voltage                               |           | 60          | V     |
| VEBO Emitter-Base Voltage                                 |           | 6.0         | V     |
| IC Collector Current - Continuous                         |           | 200         | mA    |
| TJ, Tstg Operating and Storage Junction Temperature Range |           | -55 to +150 | °C    |
*These ratings are limiting values above which the serviceability of any semiconductor device may be impaired.
NOTES:
1) These ratings are based on a maximum junction temperature of 150 degrees C.
2) These are steady state limits. The factory should be consulted on applications involving pulsed or low duty cycle operations.
ON CHARACTERISTICS*
| hFE DC Current Gain | IC = 0.1 mA, VCE = 1.0 V | 40  |     |
| ------------------- | ------------------------ | --- | --- |
IC = 1.0 mA, VCE = 1.0 V 70
|     | IC = 10 mA, VCE = 1.0 V | 100 | 300 |
| --- | ----------------------- | --- | --- |
IC = 50 mA, VCE = 1.0 V 60
IC = 100 mA, VCE = 1.0 V 30
VCE(sat) Collector-Emitter Saturation Voltage IC = 10 mA, IB = 1.0 mA 0.2 V
IC = 50 mA, IB = 5.0 mA 0.3 V
VBE(sat) Base-Emitter Saturation Voltage IC = 10 mA, IB = 1.0 mA 0.65 0.85 V
IC = 50 mA, IB = 5.0 mA 0.95 V
▲ FIGURE 5–48
Partial datasheet for the 2N3904 transistor. Copyright Fairchild Semiconductor Corporation. Used by
permission.
46.  Refer to the partial datasheet in Figure 5–49.
(a) What is the maximum collector current for a 2N2222A?
(b) What is the maximum reverse base-emitter voltage for a 2N2218A?
47.  Determine the maximum power dissipation for a 2N2222A at 1008C.
48.  When you increase the collector current in a 2N2219A from 1 mA to 500 mA, how much does
| the minimum b  (h FE ) change? |     |     |     |
| ------------------------------ | --- | --- | --- |
DC

Problems  ◆  253
Maximum Ratings
|                                |     |             | 2N2218   | 2N2218A     |        |       |     |     |     |
| ------------------------------ | --- | ----------- | -------- | ----------- | ------ | ----- | --- | --- | --- |
|                                |     |             | 2N2219   | 2N2219A     |        |       |     |     |     |
|                                |     |             | 2N2221   | 2N2221A     | 2N5581 |       |     |     |     |
| Rating                         |     | Symbol      | 2N2222   | 2N2222A     | 2N5582 | Unit  |     |     |     |
| Collector-Emitter voltage      |     | V CEO       | 30       | 40          | 40     | V dc  |     |     |     |
| Collector-Base voltage         |     | VCBO        | 60       | 75          | 75     | V dc  |     |     |     |
| Emitter-Base voltage           |     | VEBO        | 5.0      | 6.0         | 6.0    | V dc  |     |     |     |
| Collector current — continuous |     | IC          | 800      | 800         | 800    | mA dc |     |     |     |
|                                |     |             | 2N2218,A | 2N2221,A    | 2N5581 |       |     |     |     |
|                                |     |             | 2N2219,A | 2N2222,A    | 2N5582 |       |     |     |     |
| Total device dissipation       |     | PD          |          |             |        |       |     |     |     |
|    @ TA = 258C                 |     |             | 0.8      | 0.5         | 0.6    | Watt  |     |     |     |
|    Derate above 258C           |     |             | 4.57     | 2.28        | 3.33   | mW/8C |     |     |     |
| Total device dissipation       |     | PD          |          |             |        |       |     |     |     |
|    @ TC = 258C                 |     |             | 3.0      | 1.2         | 2.0    | Watt  |     |     |     |
|    Derate above 258C           |     |             | 17.1     | 6.85        | 11.43  | mW/8C |     |     |     |
| Operating and storage junction |     | T J , T stg |          | –65 to +200 |        | 8C    |     |     |     |
   Temperature range
Electrical Characteristics (TA = 258C unless otherwise noted.)
|     |     | Characteristic |     |     |     | Symbol | Min | Max | Unit |
| --- | --- | -------------- | --- | --- | --- | ------ | --- | --- | ---- |
O� Characteristics
| Collector-Emitter breakdown voltage |     |     |                          |     |     | V (BR)CEO |     |     | V dc |
| ----------------------------------- | --- | --- | ------------------------ | --- | --- | --------- | --- | --- | ---- |
|    (IC = 10 mA dc, IB = 0)          |     |     | Non-A Suffix             |     |     |           | 30  | —   |      |
|                                     |     |     | A-Suffix, 2N5581, 2N5582 |     |     |           | 40  | —   |      |
| Collector-Base breakdown voltage    |     |     |                          |     |     | V(BR)CBO  |     |     | V dc |
|    (IC = 10 m  A dc, IE = 0)        |     |     | Non-A Suffix             |     |     |           |     | —   |      |
60
|                                        |                            |     | A-Suffix, 2N5581, 2N5582 |     |     |          | 75  | —    |         |
| -------------------------------------- | -------------------------- | --- | ------------------------ | --- | --- | -------- | --- | ---- | ------- |
| Emitter-Base breakdown voltage         |                            |     |                          |     |     | V(BR)EBO |     |      | V dc    |
|    (IE = 10 m  A dc, IC = 0)           |                            |     | Non-A Suffix             |     |     |          | 5.0 | —    |         |
|                                        |                            |     | A-Suffix, 2N5581, 2N5582 |     |     |          | 6.0 | —    |         |
| C o ll ec t o r   c u t                | o f f  c u rr e n t        |     |                          |     |     | ICEX     |     | 10   | nA dc   |
|     (V   =   6 0   V                   |   d c ,  V off) = 3.0 V dc |     | A-Suffix, 2N5581, 2N5582 |     |     |          | —   |      |         |
| C E                                    | E B (                      |     |                          |     |     |          |     |      |         |
| C o ll ec t o r   c u t                | o f f  c u r r e n t       |     |                          |     |     | ICBO     |     |      | m  A dc |
|     (V   =   5 0   V                   |   d c ,  I   =   0)        |     | Non-A Suffix             |     |     |          | —   | 0.01 |         |
| C B                                    | E                          |     |                          |     |     |          | —   |      |         |
|    (VCB = 60 V dc, IE = 0)             |                            |     | A-Suffix, 2N5581, 2N5582 |     |     |          |     | 0.01 |         |
|    (VCB = 50 V dc, IE = 0, TA = 1508C) |                            |     | Non-A Suffix             |     |     |          | —   | 10   |         |
|    (VCB = 60 V dc, IE = 0, TA = 1508C) |                            |     | A-Suffix, 2N5581, 2N5582 |     |     |          | —   |      |         |
10
| Emitter cutoff current      |     |     |                          |     |     | IEBO | —   | 10  | nA dc |
| --------------------------- | --- | --- | ------------------------ | --- | --- | ---- | --- | --- | ----- |
|    (VEB = 3.0 V dc, IC = 0) |     |     | A-Suffix, 2N5581, 2N5582 |     |     |      |     |     |       |
| Base cutoff current         |     |     |                          |     |     | IBL  | —   | 20  | nA dc |
A-Suffix
   (VCE = 60 V dc, VEB(off) = 3.0 V dc)
On Characteristics
| DC current gain                    |     |     |                               |     |     | hFE |     |     | —   |
| ---------------------------------- | --- | --- | ----------------------------- | --- | --- | --- | --- | --- | --- |
|    (IC = 0.1 mA dc, VCE = 10 V dc) |     |     | 2N2218,A, 2N2221,A, 2N5581(1) |     |     |     | 20  | —   |     |
—
|                                    |     |     | 2N2219,A, 2N2222,A, 2N5582(1) |     |     |     | 35  |     |     |
| ---------------------------------- | --- | --- | ----------------------------- | --- | --- | --- | --- | --- | --- |
|    (IC = 1.0 mA dc, VCE = 10 V dc) |     |     | 2N2218,A, 2N2221,A, 2N5581    |     |     |     | 25  | —   |     |
|                                    |     |     | 2N2219,A, 2N2222,A, 2N5582    |     |     |     | 50  | —   |     |
|    (IC = 10 mA dc, VCE = 10 V dc)  |     |     | 2N2218,A, 2N2221,A, 2N5581(1) |     |     |     | 35  | —   |     |
—
|     |     |     | 2N2219,A, 2N2222,A, 2N5582(1) |     |     |     | 75  |     |     |
| --- | --- | --- | ----------------------------- | --- | --- | --- | --- | --- | --- |
—
|    (IC = 10 mA dc, VCE = 10 V dc, TA = – 558C) |     |     | 2N2218,A, 2N2221,A, 2N5581 |     |     |     | 15  |     |     |
| ---------------------------------------------- | --- | --- | -------------------------- | --- | --- | --- | --- | --- | --- |
|                                                |     |     | 2N2219,A, 2N2222,A, 2N5582 |     |     |     | 35  | —   |     |
|    (IC = 150 mA dc, VCE = 10 V dc)             |     |     | 2N2218,A, 2N2221,A, 2N5581 |     |     |     | 40  | 120 |     |
300
|     |     |     | 2N2219,A, 2N2222,A, 2N5582 |     |     |     | 100 |     |     |
| --- | --- | --- | -------------------------- | --- | --- | --- | --- | --- | --- |
—
|    (IC = 150 mA dc, VCE = 1.0 V dc) |     |     | 2N2218,A, 2N2221,A, 2N5581 |     |     |     | 20  |     |     |
| ----------------------------------- | --- | --- | -------------------------- | --- | --- | --- | --- | --- | --- |
|                                     |     |     | 2N2219,A, 2N2222,A, 2N5582 |     |     |     | 50  | —   |     |
|    (IC = 500 mA dc, VCE = 10 V dc)  |     |     | 2N2218, 2N2221             |     |     |     | 20  | —   |     |
|                                     |     |     | 2N2219, 2N2222             |     |     |     |     | —   |     |
30
|                                      |     |     | 2N2218A, 2N2221A, 2N5581 |                            |     |          | 25  | —     |      |
| ------------------------------------ | --- | --- | ------------------------ | -------------------------- | --- | -------- | --- | ----- | ---- |
|                                      |     |     | 2N2219A, 2N2222A, 2N5582 |                            |     |          | 40  | —     |      |
| Collector-Emitter saturation voltage |     |     |                          |                            |     | VCE(sat) |     |       | V dc |
|    (IC = 150 mA dc, IB = 15 mA dc)   |     |     | N o                      | n -A  S u ffi x            |     |          | —   | 0 . 4 |      |
|                                      |     |     | A -S                     | u ffi x,  2 N 5581, 2N5582 |     |          | —   | 0 . 3 |      |
|   (IC = 500 mA dc, IB = 50 mA dc)    |     |     | Non-A Suffix             |                            |     |          | —   | 1.6   |      |
|                                      |     |     | A-Suffix, 2N5581, 2N5582 |                            |     |          | —   |       |      |
1.0
| Base-Emitter saturation voltage    |     |     |              |     |     | VBE(sat) |     |     | V dc |
| ---------------------------------- | --- | --- | ------------ | --- | --- | -------- | --- | --- | ---- |
|    (IC = 150 mA dc, IB = 15 mA dc) |     |     | Non-A Suffix |     |     |          |     | 1.3 |      |
0.6
|                                    |     |     | A-Suffix, 2N5581, 2N5582 |     |     |     | 0.6 | 1.2 |     |
| ---------------------------------- | --- | --- | ------------------------ | --- | --- | --- | --- | --- | --- |
|    (IC = 500 mA dc, IB = 50 mA dc) |     |     | Non-A Suffix             |     |     |     | —   | 2.6 |     |
|                                    |     |     | A-Suffix, 2N5581, 2N5582 |     |     |     | —   | 2.0 |     |
▲ FIGURE 5–49
Partial datasheet for 2N2218A–2N2222A.

254  ◆  Transistor Bias Circuits
AdVANCEd PROBLEMS
49.  Design a circuit using base bias that operates from a 15 V dc voltage and draws a maximum
|     | current from the dc source (I |                                                                | ) of 10 mA. The Q-point values are to be I |     | 5 mA and  |     |
| --- | ----------------------------- | -------------------------------------------------------------- | ------------------------------------------ | --- | --------- | --- |
|     |                               | CC(max)                                                        |                                            |     | C =       |     |
|     | V CE =                        | 5 V. The transistor is a 2N3904. Assume a midpoint value for b |                                            | DC  | .         |     |
50.  Design a circuit using emitter bias that operates from dc voltages of 112 V and  -12 V. The
maximum I CC  is to be 20 mA and the Q-point is at 10 mA and 4 V. The transistor is a 2N3904.
|     |  51.  Design a circuit using voltage-divider bias for the following specifications: V |     |     |     | 9 V,   |     |
| --- | ------------------------------------------------------------------------------------- | --- | --- | --- | ------ | --- |
CC =
|     | I CC(max) | = 5 mA, I C = 1.5 mA, and V | CE = 3 V. The transistor is a 2N3904. |     |     |     |
| --- | --------- | --------------------------- | ------------------------------------- | --- | --- | --- |
 52.  Design a collector-feedback circuit using a 2N2222A with V 5 V, I 10 mA, and
|     |        |        |     | CC = | C = |     |
| --- | ------ | ------ | --- | ---- | --- | --- |
|     | V CE = | 1.5 V. |     |      |     |     |
 53.  Can you replace the 2N3904 in Figure 5–47 with a 2N2222A and maintain the same range of
output voltage over a temperature range from 458C to 558C?
54.  Refer to the datasheet graph in Figure 5–50 and the partial datasheet in Figure 5–49. Determine
|     | the minimum dc current gain for a 2N2222A at  -558C, 258C, and 1758C for V |     |     |     | CE = 1 V. |     |
| --- | -------------------------------------------------------------------------- | --- | --- | --- | --------- | --- |
4.0
| 3.0 |     |     |     |     | V CE  = 1.0 V |     |
| --- | --- | --- | --- | --- | ------------- | --- |
niag tnerruc cd dezilamron ,
|     |     | T = 1758C J |     |     | V CE  = 10 V |     |
| --- | --- | ----------- | --- | --- | ------------ | --- |
2.0
258C
1.0
0.7
–558 C
0.5
EF
h 0.3
0.2
| 0.5 0.7 1.0 | 2.0 3.0 | 5.0 10 | 20 30 | 50 70 100 | 200 300 | 500 |
| ----------- | ------- | ------ | ----- | --------- | ------- | --- |
I , collector current (mA)
C
▲ FIGURE 5–50
55.  A design change is required in the valve interface circuit of the temperature-control system
shown in Figure 5–28. The new design will have a valve interface input resistance of 10 kV.
Determine the effect this change has on the temperature-to-voltage conversion circuit.
56.  Investigate the feasibility of redesigning the temperature-to-voltage conversion circuit in Figure
5–29 to operate from a dc supply voltage of 5.1 V and produce the same range of output volt-
ages determined in the Device Application over the required thermistor temperature range from
608C to 808C.
MULTISIM TROUBLESHOOTING PROBLEMS
These file circuits are in the Troubleshooting Problems folder on the website.
57.  Open file TPM05-57 and determine the fault.
58.  Open file TPM05-58 and determine the fault.
59.  Open file TPM05-59 and determine the fault.
60.  Open file TPM05-60 and determine the fault.
61.  Open file TPM05-61 and determine the fault.
62.  Open file TPM05-62 and determine the fault.

6
BJT A
mplifiers
CHAPTER OUTLINE VISIT THE WEBSITE
6–1 Amplifier Operation Study aids, Multisim, and LT Spice files for this chapter are
6–2 Transistor AC Models available at https://www.pearsonhighered.com
/careersresources/
6–3 The Common-Emitter Amplifier
6–4 The Common-Collector Amplifier
INTROdUCTION
6–5 The Common-Base Amplifier
6–6 Multistage Amplifiers The things you learned about biasing a transistor in Chapter 5
6–7 The Differential Amplifier are now applied in this chapter where bipolar junction tran-
sistor (BJT) circuits are used as small-signal amplifiers. The
6–8 Troubleshooting
term small-signal refers to the use of signals that take up
Device Application
a relatively small percentage of an amplifier’s operational
range. Additionally, you will learn how to reduce an ampli-
CHAPTER OBJECTIVES fier to an equivalent dc and ac circuit for easier analysis, and
you will learn about multistage amplifiers. The differential
◆◆ Describe amplifier operation
amplifier is also covered.
◆◆ Discuss transistor models
◆◆ Describe and analyze the operation of common-emitter
dEVICE APPLICATION PREVIEW
amplifiers
The Device Application in this chapter involves a preampli-
◆◆ Describe and analyze the operation of common-collector
fier circuit for a public address system. The complete system
amplifiers
includes the preamplifier, a power amplifier, and a dc power
◆◆ Describe and analyze the operation of common-base
supply. You will focus on the preamplifier in this chapter
amplifiers
and then on the power amplifier in Chapter 7.
◆◆ Describe and analyze the operation of multistage
amplifiers
◆◆ Discuss the differential amplifier and its operation
◆◆ Troubleshoot amplifier circuits
KEY TERMS
◆◆ r parameter ◆◆ Emitter-follower
◆◆ Common-emitter ◆◆ Common-base
◆◆ ac ground ◆◆ Decibel
◆◆ Input resistance ◆◆ Differential amplifier
◆◆ Output resistance ◆◆ Common mode
◆◆ Attenuation ◆◆ CMRR (Common-mode
◆◆ Bypass capacitor rejection ratio)
◆◆ Common-collector

256 ◆ BJT Amplifiers
6–1 Amplifier OperATiOn
The biasing of a transistor is purely a dc operation. The purpose of biasing is to es-
tablish a Q-point about which variations in current and voltage can occur in response
to an ac input signal. In applications where small signal voltages must be amplified—
such as from an antenna or a microphone—variations about the Q-point are relatively
small. Amplifiers designed to handle these small ac signals are often referred to as
small-signal amplifiers.
After completing this section, you should be able to
❑ Describe amplifier operation
❑ Identify ac quantities
◆ Distinguish ac quantities from dc quantities
❑ Discuss the operation of a linear amplifier
◆ Define phase inversion ◆ Graphically illustrate amplifier operation
◆ Analyze ac load line operation
AC Quantities
In the previous chapters, dc quantities were identified by nonitalic uppercase (capital)
subscripts such as I , I , V , and V . Lowercase italic subscripts are used to indicate ac
C E C CE
quantities of rms, peak, and peak-to-peak currents and voltages: for example, I , I , I ,
c e b
V, and V (rms values are assumed unless otherwise stated). Instantaneous quantities are
c ce
represented by both lowercase letters and subscripts such as i, i, i , and v . Figure 6–1
c e b ce
illustrates these quantities for a specific voltage waveform.
▶ FIGURE 6–1 V
V can represent rms, average, peak,
ce
or peak-to-peak, but rms will be
assumed unless stated otherwise. v peak
ce
can be any instantaneous value on rms
the curve. avg V
ce
V ce V ce
V CE V ce
v
ce
0 t
0
In addition to currents and voltages, resistances often have different values when a cir-
cuit is analyzed from an ac viewpoint as opposed to a dc viewpoint. Lowercase subscripts
are used to identify ac resistance values. For example, R is the ac collector resistance, and
c
R is the dc collector resistance. You will see the need for this distinction later. Resistance
C
values internal to the transistor use a lowercase r9 to show it is an ac resistance. An exam-
ple is the internal ac emitter resistance, r9.
e

Amplifier Operation  ◆  257
The Linear Amplifier
A linear amplifier provides amplification of a signal without any distortion so that the output
signal is an exact amplified replica of the input signal. A voltage-divider biased transistor
with a sinusoidal ac source capacitively coupled to the base through C  and a load capaci-
1
tively coupled to the collector through C  is shown in Figure 6–2. The coupling capacitors
2
block dc and thus prevent the internal source resistance, R, and the load resistance, R , from
|     |     |     | s   |     | L   |     |
| --- | --- | --- | --- | --- | --- | --- |
changing the dc bias voltages at the base and collector. The capacitors ideally appear as
shorts to the signal voltage. The sinusoidal source voltage causes the base voltage to vary
sinusoidally above and below its dc bias level, V . The resulting variation in base current
BQ
produces a larger variation in collector current because of the current gain of the transistor.
|     |     |     | +V  |     | ◀ FIGURE 6–2 |     |
| --- | --- | --- | --- | --- | ------------ | --- |
CC
|     |     |     |     | I   | An amplifier with voltage-divider  |     |
| --- | --- | --- | --- | --- | ---------------------------------- | --- |
c
V
|     |     | b   | ICQ |     | bias driven by an ac voltage source  |     |
| --- | --- | --- | --- | --- | ------------------------------------ | --- |
V
|     | BQ  | R   | R     |      | with an internal resistance, R | .   |
| --- | --- | --- | ----- | ---- | ------------------------------ | --- |
|     |     | 1   | C     |      |                                | s   |
|     |     |     |       | V C  |                                |     |
|     |     |     |       | ce 2 |                                |     |
|     | R   |     | V CEQ |      |                                |     |
s C I b
1
I
BQ
| V   |     | R   | R   |     | R   |     |
| --- | --- | --- | --- | --- | --- | --- |
| s   |     | 2   | E   |     | L   |     |
As the sinusoidal collector current increases, the collector voltage decreases. The col-
lector current varies above and below its Q-point value, I , in phase with the base current.
CQ
The sinusoidal collector-to-emitter voltage varies above and below its Q-point value, V ,
CEQ
1808 out of phase with the base voltage, as illustrated in Figure 6–2. A transistor always
produces a phase inversion between the base voltage and the collector voltage.
A Graphical Picture  The operation just described can be illustrated graphically on the
ac load line, as shown in Figure 6–3. The ac signal varies along the ac load line, which is
different from the dc load line because the capacitors are seen ideally as a short to the ac
signal but an open to the dc bias. The sinusoidal voltage at the base produces a base current
that varies above and below the Q-point on the ac load line, as shown by the arrows.
Determination of the Q-point was discussed in Chapter 5, Section 5–1. The ac load line
intersects the vertical axis (I ) at the ac value of the collector saturation current I  and
|     |     | C   |     |     | c(sat) |     |
| --- | --- | --- | --- | --- | ------ | --- |
◀ FIGURE 6–3
I C
Graphical ac load line operation of
Q
IB
|     |     | I   |     |     | the amplifier showing the variation  |     |
| --- | --- | --- | --- | --- | ------------------------------------ | --- |
c(sat)
Ib of the base current, collector cur-
rent, and collector-to-emitter voltage
|     |     | I c |     |     | about their dc Q-point values. I |  and  |
| --- | --- | --- | --- | --- | -------------------------------- | ----- |
b
I are on different scales.
|     | I   |     |     |     | c   |     |
| --- | --- | --- | --- | --- | --- | --- |
CQ Q
ac load line
V
|     |     | 0   |     | ce(cuto�) | V   |     |
| --- | --- | --- | --- | --------- | --- | --- |
CE
V
ce
V
CEQ

258  ◆  BJT Amplifiers
intersects the horizontal axis (V ) at the ac value of the collector-to-emitter cutoff voltage
CE
V
ce(cutoff) . These values are determined as follows:
|     |                                          |     |  I         | = V    | R + I   |     |     |
| --- | ---------------------------------------- | --- | ---------- | ------ | ------- | --- | --- |
|     |                                          |     | c(sat)     |        | CEQ c   | CQ  |     |
|     |                                          |     | V          | = V    | + I R   |     |     |
|     |                                          |     | ce(cutoff) |        | CEQ> CQ | c   |     |
|     | Where R is the parallel combination of R |     |            |  and R | .       |     |     |
|     | c                                        |     |            | C      | L       |     |     |
Lines projected from the peaks of the base current, across to the I  axis, and down to
C
the V
CE  axis, indicate the peak-to-peak variations of the collector current and collector-
to-emitter voltage, as shown. The ac load line differs from the dc load line because the
capacitors C  and C  effectively change the resistance seen by the ac signal. In the circuit
1 2
in Figure 6–2, notice that the ac collector resistance is R  in parallel with R , which is less
|     |     |     |     |     |     | L   | C   |
| --- | --- | --- | --- | --- | --- | --- | --- |
than the dc collector resistance R  alone. This difference between the dc and the ac load
C
lines is covered further in Chapter 7 in relation to power amplifiers.
EXAMPLE 6–1 Given the Q-point value of I 4 mA, V 2 V, R 1 kV, and R 10 kV for
|          |                                                             |     | CQ =   | CEQ  | = C | =                 | L = |
| -------- | ----------------------------------------------------------- | --- | ------ | ---- | --- | ----------------- | --- |
|          | a certain amplifier, determine the ac load line values of I |     |        |      |     |  and V            | .   |
|          |                                                             |     |        |      |     | c(sat) ce(cutoff) |     |
| Solution | The ac load line values of I                                |     |  and V |  are |     |                   |     |
c(sat) ce(cutoff)
|     |     | R c      | = R C    R L = 1 kV  |  10 kV     | = 909 V |          |        |
| --- | --- | -------- | -------------------- | ---------- | ------- | -------- | ------ |
|     |     | I c(sat) | = V CE7Q R c +       | I CQ = 2 V | 909V    | + 4 mA = | 6.2 mA |
7
|     |     | V ce(cutoff) | = V CEQ> + I CQ |  R c = 2 V | + 4 mA (909 V) | =   | 5.64 V |
| --- | --- | ------------ | --------------- | ---------- | -------------- | --- | ------ |
>
Related Problem* If the Q-point is changed to 3 V and 6 mA, what is the intersection values of the ac
load line on the two axes?
* Answers can be found at www.pearsonhighered.com/floyd.
EXAMPLE 6–2 The ac load line operation of a certain amplifier extends 10 mA above and below the
Q-point base current value of 50 mA, as shown in Figure 6–4. Determine the resulting
peak-to-peak values of collector current and collector-to-emitter voltage from the graph.
▶ FIGURE 6–4
60   mA
50   mA
Ib
40   mA
I C  (mA)
8
|     |     | 7   |     |     |     | 70 m  A |     |
| --- | --- | --- | --- | --- | --- | ------- | --- |
I
|     | c   | 6   |     |     |     | 60 m  A |     |
| --- | --- | --- | --- | --- | --- | ------- | --- |
Q
|     |     | 5   |     |     |     | 50 m  A |     |
| --- | --- | --- | --- | --- | --- | ------- | --- |
|     |     | 4   |     |     |     | 40 m  A |     |
|     |     | 3   |     |     |     | 30 m  A |     |
20 m  A
2
10 m  A
1
|     |     |     |     |     |     | V  (V) |     |
| --- | --- | --- | --- | --- | --- | ------ | --- |
|     |     | 0   | 1 2 | 3   | 4   | CE     |     |
V ce

Transistor AC Models  ◆  259
Projections on the graph of Figure 6–4 show the collector current varying from 6 mA
Solution
to 4 mA for a peak-to-peak value of 2 mA and the collector-to-emitter voltage varying
from 1 V to 2 V for a peak-to-peak value of 1 V.
| What are the Q-point values of I |  and V |  in Figure 6–4? |     |
| -------------------------------- | ------ | --------------- | --- |
Related Problem C CE
SECTION 6–1  1.  When I  is at its positive peak, I is at its _____ peak, and V  is at its _____ peak.
| b   | c   |     | ce  |
| --- | --- | --- | --- |
CHECKUP
| 2.  What is the difference between V |  and V | ?   |     |
| ------------------------------------ | ------ | --- | --- |
|                                      | CE     | ce  |     |
Answers can be found at www
3.  What is the difference between R and r9?
| .pearsonhighered.com/floyd. | e   | e   |     |
| --------------------------- | --- | --- | --- |
4.  Why is the ac resistance seen by the collector different from the dc resistance?
6–2   TrAnsisTOr AC mOdels
To visualize the operation of a transistor in an amplifier circuit, it is often useful to
represent the device by a model circuit. A transistor model circuit uses various internal
transistor parameters to represent its operation. Transistor models are described in this
section based on resistance or r parameters. Another system of parameters, called
hybrid or h parameters, is briefly described.
After completing this section, you should be able to
❑  Discuss transistor models
❑  List and define the r parameters
❑  Describe the r-parameter transistor model
❑  Determine r e 9 using a formula
❑  Compare ac beta and dc beta
❑  List and define the h parameters
r Parameters
The r parameters that are commonly used for BJTs are given in Table 6–1. Strictly speaking,
a  and b  are current ratios, not r parameters, but they are used with the resistance param-
ac ac
eters to model basic transistor circuits. The italic lowercase letter r with a prime denotes
resistances internal to the transistor.
◀ TABLE 6–1
| r PARAMETERS | DESCRIPTION |     |     |
| ------------ | ----------- | --- | --- |
r parameters.
| r9  | ac emitter resistance |     |     |
| --- | --------------------- | --- | --- |
e
| r9  | ac base resistance |     |     |
| --- | ------------------ | --- | --- |
b
| r9  | ac collector resistance |     |     |
| --- | ----------------------- | --- | --- |
c
| a   | ac alpha (I | I )  |     |
| --- | ----------- | ---- | --- |
| ac  |             | c e  |     |
| b   | ac beta (I  | I )  |     |
| ac  |             | c >b |     |
>
r-Parameter Transistor Model
An r-parameter model for a BJT is shown in Figure 6–5(a). For most general analysis
work, it can be simplified as follows: The effect of the ac base resistance (r9) is usually
b

260  ◆  BJT Amplifiers
C C
| a I r 9 | a I eùb | I   |
| ------- | ------- | --- |
| ac e c  | ac ac   | b   |
r9
b
| B   | B   |     |
| --- | --- | --- |
I b
r 9 r 9
I e e e
E E
| (a) Generalized r-parameter model for a BJT | (b) Simplified r-parameter model for a BJT |     |
| ------------------------------------------- | ------------------------------------------ | --- |
▲ FIGURE 6–5
r-parameter transistor model.
small enough to neglect, so it can generally be replaced by a short. The ac collector resistance
(r9) is usually several hundred kilohms and can approximately be replaced by an open. The
c
resulting simplified r-parameter equivalent circuit is shown in Figure 6–5(b).
The interpretation of this model circuit in terms of a transistor’s ac operation is as follows:
A resistance (r9) appears between the emitter and base terminals. This is the resistance
e
“seen” looking into the emitter of a forward-biased transistor. The collector effectively acts
as a dependent current source of a I or, equivalently, b I , represented by the diamond-
| ace | acb |     |
| --- | --- | --- |
shaped symbol. These factors are shown with a transistor symbol in Figure 6–6.
| ▶ FIGURE 6–6 | C   | C   |
| ------------ | --- | --- |
Relation of transistor symbol to
I c = b I
| r-parameter model. | b I | ac b |
| ------------------ | --- | ---- |
ac b
| B   | B   |  r  e 9 |
| --- | --- | ------- |
I
b
 r 9
e
|     | E   | E   |
| --- | --- | --- |
determining r9 by a Formula
e
| For amplifier analysis, the ac emitter resistance, r9, is the most important of the r param- | e   |     |
| -------------------------------------------------------------------------------------------- | --- | --- |
eters. To calculate the approximate value of r9, you can use Equation 6–1, which is derived
e
assuming an abrupt junction between the n and p regions. It is also temperature dependent
and is based on an ambient temperature of 208C.
25 mV
Equation 6–1 r 9 G
e I
E
The numerator will be slightly larger for higher temperatures or transistors with a gradual
(instead of an abrupt) junction. Although these cases will yield slightly different results,
| most designs are not critically dependent on the value of r9, and you will generally obtain  | e   |     |
| -------------------------------------------------------------------------------------------- | --- | --- |
excellent agreement with actual circuits using the equation as given. The derivation for
Equation 6–1 can be found in “Derivations of Selected Equations” at www.pearsonhighered
.com/floyd.

Transistor AC Models  ◆  261
EXAMPLE 6–3 Determine the r9 of a transistor that is operating with a dc emitter current of 2 mA.
e
|     |     |           |     |     |       | 25 mV | 25 mV |          |
| --- | --- | --------- | --- | --- | ----- | ----- | ----- | -------- |
|     |     | Solution  |     |     | r 9 > |       | =     | = 12.5 V |
|     |     |           |     |     | e     | I     | 2 mA  |          |
E
|     | Related Problem |     | What is I |  ifr e 9= | 8 V? |     |     |     |
| --- | --------------- | --- | --------- | --------- | ---- | --- | --- | --- |
E
| Comparison of the AC Beta (B |     |     | ) to the dC Beta (B |     |     | )   |     |     |
| ---------------------------- | --- | --- | ------------------- | --- | --- | --- | --- | --- |
|                              |     |     | ac                  |     |     | dC  |     |     |
For a typical transistor, a graph of I C  versus I B  is nonlinear, as shown in Figure 6–7(a). If
you pick a Q-point on the curve and cause the base current to vary an amount DI , then the
B
collector current will vary an amount DI  as shown in part (b). At different points on the
C
nonlinear curve, the ratio DI DI  will be different, and it may also differ from the I I
|     |     | C   | B   |     |     |     |     | C B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
ratio at the Q-point. Since b = I I  and b = DI DI , the values of these two quanti-
|     |     | DC  | C B | ac  | C B |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | >   |     |     |     |     |     | >   |
ties can differ slightly.
|     |      |     | >   |         | >                 |                             |         |        |
| --- | ---- | --- | --- | ------- | ----------------- | --------------------------- | ------- | ------ |
| I   |      | I   |     |         | ◀ FIGURE 6–7      |                             |         |        |
| C   |      | C   |     |         |                   |                             |         |        |
|     |      |     |     |         | I -versus-I       |  curve illustrates the dif- |         |        |
|     | Q    |     |     |         | C                 | B                           |         |        |
| I   |      | DI  | Q   | (I ,I ) | ference between B |                             | 5 I C,I |  and   |
| CQ  |      | C   |     | B  C    |                   |                             | DC      | B      |
|     |      |     |     |         | B 5 DI            | C,DI .                      |         |        |
|     |      |     |     |         | ac                | B                           |         |        |
|     |      | I   |     |         | I                 |                             |         |        |
|     |      | B   |     |         | B                 |                             |         |        |
| 0   | I BQ | 0   |     | DI      |                   |                             |         |        |
B
| (a) b  = I | /I  at Q-point | (b) b | ac  = DI C /DI B |     |     |     |     |     |
| ---------- | -------------- | ----- | ---------------- | --- | --- | --- | --- | --- |
| DC         | C B            |       |                  |     |     |     |     |     |
h Parameters
A manufacturer’s datasheet typically specifies h (hybrid) parameters (h, h, h, and h ) be-
|     |     |     |     |     |     |     | i r f | o   |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- |
cause they are relatively easy to measure.
The four basic ac h parameters and their descriptions are given in Table 6–2. Each of
the four h parameters carries a second subscript letter to designate the common-emitter (e),
common-base (b), or common-collector (c) amplifier configuration, as listed in Table 6–3.
The term common refers to one of the three terminals (E, B, or C) that is referenced to ac
ground for both input and output signals. The characteristics of each of these three BJT
amplifier configurations are covered later in this chapter.
|     | h PARAMETER |     | DESCRIPTION |     |     |     | CONDITION | ◀ TABLE 6–2  |
| --- | ----------- | --- | ----------- | --- | --- | --- | --------- | ------------ |
Basic ac h parameters.
|     |     | h   | Input impedance (resistance) |     |     |     | Output shorted |     |
| --- | --- | --- | ---------------------------- | --- | --- | --- | -------------- | --- |
i
|     |     | h   | Voltage feedback ratio |     |     |     | Input open |     |
| --- | --- | --- | ---------------------- | --- | --- | --- | ---------- | --- |
r
h
|     |     | f   | Forward current gain            |     |     |     | Output shorted |     |
| --- | --- | --- | ------------------------------- | --- | --- | --- | -------------- | --- |
|     |     | h   | Output admittance (conductance) |     |     |     | Input open     |     |
o
|     |     |     | CONFIGURATION |     |     |     | h PARAMETERS | ◀ TABLE 6–3  |
| --- | --- | --- | ------------- | --- | --- | --- | ------------ | ------------ |
Subscripts of h parameters for each
|     |     |     | Common-Emitter |     |     |     | h ie , h re , h fe , h | oe  |
| --- | --- | --- | -------------- | --- | --- | --- | ---------------------- | --- |
of the three amplifier configurations.
|     |     |     | Common-Base      |     |     |     | h , h , h , h |     |
| --- | --- | --- | ---------------- | --- | --- | --- | ------------- | --- |
|     |     |     |                  |     |     |     | ib rb fb      | ob  |
|     |     |     | Common-Collector |     |     |     | h , h , h , h |     |
|     |     |     |                  |     |     |     | ic rc fc      | oc  |

262 ◆ BJT Amplifiers
Relationships of h Parameters and r Parameters
The ac current ratios, a and b , convert directly from h parameters as follows:
ac ac
a ac = h fb
b ac = h fe
Because datasheets often provide only common-emitter h parameters, the following
formulas show how to convert them to r parameters. We will use r parameters throughout
the text because they are easier to apply and more practical.
h
r
e
9=
h
re
oe
r
c
9= h re
h
+ 1
oe
h
r b 9 = h ie - h re(1 + h fe )
oe
SECTION 6–2 1. Define each of the parameters: A , B , r9, r9, r9.
ac ac e b c
CHECKUP 2. Which h parameter is equivalent to B ?
ac
3. If I 5 15 mA, what is the approximate value of r9.
E e
4. What is the difference between B and B ?
ac DC
6–3 The COmmOn-emiTTer Amplifier
As you have learned, a BJT can be represented in an ac model circuit. Three amplifier
configurations are the common-emitter, the common-base, and the common-collector.
The common-emitter (CE) configuration has the emitter as the common terminal, or
ground, to an ac signal. CE amplifiers exhibit high voltage gain and high current gain.
The common-collector and common-base configurations are covered in the Sections
6–4 and 6–5.
After completing this section, you should be able to
❑ Describe and analyze the operation of common-emitter amplifiers
❑ Discuss a common-emitter amplifier with voltage-divider bias
◆ Show input and output signals ◆ Discuss phase inversion
❑ Perform a dc analysis
◆ Represent the amplifier by its dc equivalent circuit
❑ Perform an ac analysis
◆ Represent the amplifier by its ac equivalent circuit ◆ Define ac ground
◆ Discuss the voltage at the base ◆ Discuss the input resistance at the base and
the output resistance
❑ Analyze the amplifier for voltage gain
◆ Define attenuation ◆ Define bypass capacitor ◆ Describe the effect of an
emitter bypass capacitor on voltage gain ◆ Discuss voltage gain without a bypass
capacitor ◆ Explain the effect of a load on voltage gain
❑ Discuss the stability of the voltage gain
◆ Define stability ◆ Explain the purpose of swamping r e 9 and the effect on input
resistance
❑ Determine current gain and power gain

The Common-Emitter Amplifier  ◆  263
V
c
8.42 V
DC
V
CC
+12 V
|     |     |     |     |     |     |     |     | b  = 150 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | --- | --- |
DC
|        | V   |     |     |     |       | R      |     | b ac  = 160 |       |     |
| ------ | --- | --- | --- | --- | ----- | ------ | --- | ----------- | ----- | --- |
|        |     | b   |     |     |       | C      |     |             |       |     |
|        |     |     |     |     |       | 1.0 kV |     | C           | V out |     |
| 2.70 V |     |     |     |     | R     |        |     | 3           |       |     |
|        | DC  |     |     |     | 1     |        |     | V out       |       |     |
|        |     |     |     |     | 22 kV |        |     | 0           |       |     |
C
|     | V   |     |     | 1   |     |     |     | 1 m  F |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- |
in
0
|     |     |     |     | 1 m  F |     |     | 2.00 V |     |     |     |
| --- | --- | --- | --- | ------ | --- | --- | ------ | --- | --- | --- |
DC R
|     |     |     |     |     | R   |     |     | L   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2
6.8 kV
|     |     |     |     |     |     |     | R E   | C 2     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | ------- | --- | --- |
|     |     |     |     |     |     |     | 560 V | 10 m  F |     |     |
▲ FIGURE 6–8
A common-emitter amplifier.
Figure 6–8 shows a common-emitter amplifier with voltage-divider bias and coupling
capacitors C  and C  on the input and output and a bypass capacitor, C , from emitter
|     |     | 1   | 3   |     |     |     |     | 2   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
to ground. The input signal, V , is capacitively coupled to the base terminal, the output
in
signal, V , is capacitively coupled from the collector to the load. The amplified output is
out
1808 out of phase with the input. Because the ac signal is applied to the base terminal as
the input and taken from the collector terminal as the output, the emitter is common to both
the input and output signals. There is no signal at the emitter because the bypass capacitor
effectively shorts the emitter to ground at the signal frequency. All amplifiers have a com-
bination of both ac and dc operation, which must be considered, but keep in mind that the
common-emitter designation refers to the ac operation.
Phase Inversion  The output signal is 1808 out of phase with the input signal. As the
input signal voltage changes, it causes the ac base current to change, resulting in a change
in the collector current from its Q-point value. If the base current increases, the collector
current increases above its Q-point value, causing an increase in the voltage drop across R .
C
V
This increase in the voltage across R  means that the voltage at the collector decreases from  CC
|     |     |     |     |     | C   |     |     |     |     | +12 V |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
its Q-point. So, any change in input signal voltage results in an opposite change in collector
signal voltage, which is a phase inversion.
|             |     |     |     |     |     |     |     |     | R     | R C     |
| ----------- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | ------- |
| dC Analysis |     |     |     |     |     |     |     |     | 1     |         |
|             |     |     |     |     |     |     |     |     | 22 kV | 1. 0 kV |
To analyze the amplifier in Figure 6–8, the dc bias values must first be determined. To do
this, a dc equivalent circuit is developed by removing the coupling and bypass capacitors  b  = 150
DC
because they appear open as far as the dc bias is concerned. This also removes the load
resistor and signal source. The dc equivalent circuit is shown in Figure 6–9.
R 2
Theveninizing the bias circuit and applying Kirchhoff’s voltage law to the base-emitter  R E
6. 8 kV
| circuit, |     |     |     |                   |     |         |     |     |              | 560 V |
| -------- | --- | --- | --- | ----------------- | --- | ------- | --- | --- | ------------ | ----- |
|          |     |     | R   | R (6.8 kV)(22 kV) |     |         |     |     |              |       |
|          |     |  R  | 1   | 2                 |     | 5.19 kV |     |     |              |       |
|          |     | TH  | =   | =                 |     | =       |     |     |              |       |
|          |     |     | R + | R 6.8 kV          | +   | 22 kV   |     |     |              |       |
|          |     |     | 1   | 2                 |     |         |     |     | ▲ FIGURE 6–9 |       |
|          |     |     |     | R                 |     | 6.8 kV  |     |     |              |       |
 V 2 V 12 V 2.83 V D C   e q u i v a l e n t   ci r cuit for the ampli-
|     |     | TH  | =   | CC    | =      |         |     | =   |                    |                 |
| --- | --- | --- | --- | ----- | ------ | ------- | --- | --- | ------------------ | --------------- |
|     |     |     | R 1 | + R 2 | 6.8 kV | + 22 kV |     |     | fie r   in   F i g | u r e   6 – 8 . |
|     |     |     | a   | b     | a      |         | b   |     |                    |                 |

264  ◆  BJT Amplifiers
|     |     | V     | - V                |     | 2 . 8 3  V | - 0 . 7   |   V |         |     |
| --- | --- | ----- | ------------------ | --- | ---------- | --------- | --- | ------- | --- |
|     |     |       | TH B               | E   |            |           |     |         |     |
|     |  I  | E =   |                    | =   |            |           | =   | 3.58 mA |     |
|     |     | R     | + R                | b   | 5 6 0   V  | + 3 4 . 6 |   V |         |     |
|     |     | E     | TH                 | DC  |            |           |     |         |     |
|     |  I  | > I   | = 3.58  mA         |     |            |           |     |         |     |
|     | C   | E     | >                  |     |            |           |     |         |     |
|     |  V  | = I R | = (3.58 mA)(560 V) |     |            | = 2.00 V  |     |         |     |
E E E
|     |  V  | = V | + 0.7 V | = 2.70 V |     |     |     |     |     |
| --- | --- | --- | ------- | -------- | --- | --- | --- | --- | --- |
B E
|     |  V  | = V  | - I R | = 12 V | - (3.58 mA)(1.0 kV) |     |        | = 8.42 V |     |
| --- | --- | ---- | ----- | ------ | ------------------- | --- | ------ | -------- | --- |
|     |     | C CC | C C   |        |                     |     |        |          |     |
|     |  V  | = V  | - V = | 8.42 V | - 2.00 V            | =   | 6.42 V |          |     |
|     | CE  | C    | E     |        |                     |     |        |          |     |
AC Analysis
To analyze the ac signal operation of an amplifier, an ac equivalent circuit is developed as
follows:
1. The capacitors C , C , and C  are replaced by effective shorts because their values
|                        |     | 1   | 2                                                               | 3   |     |     |     |     |     |
| ---------------------- | --- | --- | --------------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
| are selected so that X |     |     | C  is negligible at the signal frequency and can be considered  |     |     |     |     |     |     |
to be 0 V.
2. The dc source is replaced by ground.
A dc voltage source has an internal resistance of near 0 V because it holds a constant volt-
age independent of the load (within limits); no ac voltage can be developed across it so it
appears as an ac short. This is why a dc source is called an ac ground.
The ac equivalent circuit for the common-emitter amplifier in Figure 6–8 is shown in
Figure 6–10(a). Notice that both R  and R  have one end connected to ac ground (red) be-
|                                                       |     |     |     | C   | 1   |                                  |     |     |     |
| ----------------------------------------------------- | --- | --- | --- | --- | --- | -------------------------------- | --- | --- | --- |
| cause, in the actual circuit, they are connected to V |     |     |     |     |     |  which is, in effect, ac ground. |     |     |     |
CC
▶ FIGURE 6–10 ac source
AC equivalent circuit for the ampli-
fier in Figure 6–8. R
|                                     |        |     | R      |     |                                  | s   |     |              | R      |
| ----------------------------------- | ------ | --- | ------ | --- | -------------------------------- | --- | --- | ------------ | ------ |
|                                     |        |     | C      |     |                                  |     |     |              | C      |
|                                     |        |     | 1.0 kV |     |                                  |     |     |              | 1.0 kV |
| R                                   | R      |     |        |     |                                  |     |     | R R          |        |
| 1                                   | 2      |     |        |     |                                  |     |     | 1 2          |        |
| 22 kV                               | 6.8 kV |     |        |     | V s                              |     |     | 22 kV 6.8 kV |        |
| (a) Without an input signal voltage |        |     |        |     | (b) With an input signal voltage |     |     |              |        |
(AC ground is shown in red.)
In ac analysis, the ac ground and the actual ground are treated as the same point electri-
cally. The amplifier in Figure 6–8 is called a common-emitter amplifier because the bypass
capacitor C 2  keeps the emitter at ac ground. Ground is the common point in the circuit.
Signal (AC) Voltage at the Base  An ac voltage source, V, is shown connected to the
s
input in Figure 6–10(b). If the internal resistance of the ac source is 0 V, then all of the
source voltage appears at the base terminal. If, however, the ac source has a nonzero inter-
nal resistance, then three factors must be taken into account in determining the actual signal
voltage at the base. These are the source resistance (R), the bias resistance (R R ), and
|     |     |     |     |     |     |     | s   |     | 1 2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the ac input resistance at the base of the transistor (R ). This is illustrated in Figure
in(base)
 in parallel to get the to7tal input
| 6–11(a) and is simplified by combining R |     |     |     |     | 1 , R 2 , and R | in(base) |     |     |     |
| ---------------------------------------- | --- | --- | --- | --- | --------------- | -------- | --- | --- | --- |
resistance, R , which is the resistance “seen” by an ac source connected to the input,
in(tot)
as shown in Figure 6–11(b). A high value of input resistance is desirable so that the amplifier
will not excessively load the signal source. This is opposite to the requirement for a stable

The Common-Emitter Amplifier  ◆  265
|     | R   |     |      |     |     | R   |      |     | ◀ FIGURE 6–11 |     |     |
| --- | --- | --- | ---- | --- | --- | --- | ---- | --- | ------------- | --- | --- |
|     | s   |     | Base |     |     | s   | Base |     |               |     |     |
AC equivalent of the base circuit.
|     |     | R   | R   | R        |     |     | R  = R 1 || R | 2 || R   |     |     |     |
| --- | --- | --- | --- | -------- | --- | --- | ------------- | -------- | --- | --- | --- |
|     |     | 1   | 2   | in(base) |     |     | V in(tot)     | in(base) |     |     |     |
| V   |     |     |     |          | V   |     | in            |          |     |     |     |
| s   |     |     |     |          | s   |     |               |          |     |     |     |
| (a) |     |     |     |          | (b) |     |               |          |     |     |     |
Q-point, which requires smaller resistors. The conflicting requirement for high input re-
sistance and stable biasing is but one of the many trade-offs that must be considered when
choosing components for a circuit. The total input resistance is expressed by the following
formula:
|     |     |     |     | R 5     | R   R  |  R       |     |     |     | Equation 6–2 |     |
| --- | --- | --- | --- | ------- | ------ | -------- | --- | --- | --- | ------------ | --- |
|     |     |     |     | in(tot) | 1 2    | in(base) |     |     |     |              |     |
As you can see in the figure, the source voltage, V, is divided down by R (source resist-
|     |     |     |     |     | 7 7 | s   | s   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ance) and R in(tot)  so that the signal voltage at the base of the transistor is found by the
voltage-divider formula as follows:
R
in(tot)
|            |         |          |     | V =                               |             | V   |                     |     |     |     |     |
| ---------- | ------- | -------- | --- | --------------------------------- | ----------- | --- | ------------------- | --- | --- | --- | --- |
|            |         |          |     | b R                               | R           | s   |                     |     |     |     |     |
|            |         |          |     |                                   | s + in(tot) |     |                     |     |     |     |     |
|            |         |          |     | a                                 |             | b   |                     |     |     |     |     |
| If R s 66  | R       | , then V | > V |  where V  is the input voltage, V |             |     | , to the amplifier. |     |     |     |     |
|            | in(tot) |          | b s | b                                 |             |     | in                  |     |     |     |     |
Input Resistance at the Base  To develop an expression for the ac input resistance look-
|     |     |     |     |     |     |     |     |     |     | +V  | CC  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ing in at the base, use the simplified r-parameter model of the transistor. Figure 6–12 shows
the transistor model connected to the external collector resistor, R . The input resistance
|     |     |     |     |     |     |     | C   |     |     |     | R   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
C
looking in at the base is
C
V V
|     |     |     |     |            | in  | b   |     |     |     |     | b I  = I |
| --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | -------- |
|     |     |     |     | R in(base) | =   | =   |     |     |     |     | ac b c   |
|     |     |     |     |            | I   | I   |     |     |     |     |          |
in b
| The base voltage is |     |     |     |     |     |     |     |     |     | B   |     |
| ------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
I
b
|             |     |     |     | V   | I r 9   |     |     |     |     |         |  r  e 9 |
| ----------- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | ------- | ------- |
|             |     |     |     |     | b = e e |     |     |     |     |         |         |
|             |     |     |     |     |         |     |     |     |     | V b I e | E       |
| and since I | >   | I,  |     |     |         |     |     |     |     |         |         |
e c
I
e
I >
|     |     |     |     | b   | b   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ac
| Substituting for V |     |  and I | ,   |     |     |      |     |     | ▲ FIGURE 6–12                         |     |     |
| ------------------ | --- | ------ | --- | --- | --- | ---- | --- | --- | ------------------------------------- | --- | --- |
|                    |     | b      | b   |     |     |      |     |     |                                       |     |     |
|                    |     |        |     |     | V   | I r9 |     |     | r-parameter transistor model (inside  |     |     |
b e e
|     |     |     |     | R        | = = |      |     |     | shaded block) connected to external  |     |     |
| --- | --- | --- | --- | -------- | --- | ---- | --- | --- | ------------------------------------ | --- | --- |
|     |     |     |     | in(base) | I   | I b  |     |     |                                      |     |     |
|     |     |     |     |          | b   | e ac |     |     | circuit.                             |     |     |
Cancelling I,
|     | e   |     |     |          |      | >   |     |     |     |              |     |
| --- | --- | --- | --- | -------- | ---- | --- | --- | --- | --- | ------------ | --- |
|     |     |     |     | R        | B    | r9  |     |     |     |              |     |
|     |     |     |     | in(base) | 5 ac | e   |     |     |     | Equation 6–3 |     |
Output Resistance  The output resistance of the common-emitter amplifier is the re-
sistance looking in at the collector and is approximately equal to the collector resistor.
|     |     |     |     | R   |  @ R  |     |     |     |     | Equation 6–4 |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | ------------ | --- |
|     |     |     |     |     | out C |     |     |     |     |              |     |
Actually, R R r9 , but since the internal ac collector resistance of the transistor, r9 , is
|                              | out | = C c |     |                                       |     |     |     | c   |     |     |     |
| ---------------------------- | --- | ----- | --- | ------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
| typically much larger than R |     |       |     | , the approximation is usually valid. |     |     |     |     |     |     |     |
C
7

266  ◆  BJT Amplifiers
EXAMPLE 6–4 Determine the signal voltage at the base of the transistor in Figure 6–13. This circuit
is the ac equivalent of the amplifier in Figure 6–8 with a 10 mV rms, 300 V signal
source. I  was previously found to be 3.58 mA.
E
▶ FIGURE 6–13
R
s
b  = 160
ac
300 V
R
C
1.0 kV
|     |     |     | V   |     |     | R 1 | R 2 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
s
|     |     |     | 10 mV |     |     | 22 kV | 6.8 kV |     |     |     |     |
| --- | --- | --- | ----- | --- | --- | ----- | ------ | --- | --- | --- | --- |
First, determine the ac emitter resistance.
Solution
|     |     |     |     |     |     |     | 25 mV | 25 mV   |     |        |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | ------- | --- | ------ | --- |
|     |     |     |     |     |     | r 9 |       |         |     | 6.98 V |     |
|     |     |     |     |     |     | e   | >     | =       | =   |        |     |
|     |     |     |     |     |     |     | I     | 3.58 mA |     |        |     |
E
Then,
|     |     |     |     |     |     | R        | = b r | 9= 160(6.98 V) |     | = 1.12 kV |     |
| --- | --- | --- | --- | --- | --- | -------- | ----- | -------------- | --- | --------- | --- |
|     |     |     |     |     |     | in(base) | ac    | e              |     |           |     |
Next, determine the total input resistance viewed from the source.
1
|     |     |     |                                               | R in(tot) | = R | 1    R 2   |  R in(base) = |       |        |                                 | = 920 V |
| --- | --- | --- | --------------------------------------------- | --------- | --- | ---------- | ------------- | ----- | ------ | ------------------------------- | ------- |
|     |     |     |                                               |           |     |            |               | 1     | 1      | 1                               |         |
|     |     |     |                                               |           |     |            |               | +     |        | +                               |         |
|     |     |     |                                               |           |     | 7 7        |               | 22 kV | 6.8 kV | 1.12 kV                         |         |
|     |     |     | The source voltage is divided down by R and R |           |     |            |               |       |        | , so the signal voltage at the  |         |
s in(tot)
|     |     |     | base is the voltage across R |     |     |     | .   |     |     |     |     |
| --- | --- | --- | ---------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
in(tot)
|     |     |     |                                                                                         |     |     | R     | in(tot)   | 920 V  |       |         |     |
| --- | --- | --- | --------------------------------------------------------------------------------------- | --- | --- | ----- | --------- | ------ | ----- | ------- | --- |
|     |     |     |                                                                                         |     | V   |       | V         |        | 10 mV | 7.53 mV |     |
|     |     |     |                                                                                         |     | b = |       |           | s =    |       | =       |     |
|     |     |     |                                                                                         |     |     | R s + | R in(tot) | 1221 V |       |         |     |
|     |     |     | As you can see, there is significant attenuation (reduction) of the source voltage due  |     |     | a     | b         | a      | b     |         |     |
to the source resistance and amplifier’s input resistance combining to act as a voltage
divider.
Related Problem Determine the signal voltage at the base of Figure 6–13 if the source resistance is
75 V and another transistor with an ac beta of 200 is used.
C
V
|     |     | c R C | Voltage Gain |     |     |     |     |     |     |     |     |
| --- | --- | ----- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
a ac I e
The ac voltage gain expression for the common-emitter amplifier is developed using the
B
model circuit in Figure 6–14. The gain is the ratio of ac output voltage at the collector (V)
c
|       |           | r9        | to ac input voltage at the base (V |     |     |     | ).     |              |     |                   |     |
| ----- | --------- | --------- | ---------------------------------- | --- | --- | --- | ------ | ------------ | --- | ----------------- | --- |
|       |           | e         |                                    |     |     |     | b      |              |     |                   |     |
|       | V         |           |                                    |     |     |     |        | V            | V   |                   |     |
|       | b         | E I       |                                    |     |     |     | A      | out          | c   |                   |     |
|       |           | e         |                                    |     |     |     |        | v =          | =   |                   |     |
|       |           |           |                                    |     |     |     |        | V in         | V b |                   |     |
|       |           |           | Notice in the figure that V        |     |     |     | a I R  | > I R  and V |     | I r 9. Therefore, |     |
|       |           |           |                                    |     |     | c = | ac e C | e C          | b = | e e               |     |
| ▲   F | I G U R E |   6 – 1 4 |                                    |     |     |     |        | I            | R   |                   |     |
|       |           |           |                                    |     |     |     |        | A e          | C   |                   |     |
v =
M o d e l  ci rc u i t  fo r  obtaining ac voltage  I e r e 9
gain.

The Common-Emitter Amplifier  ◆  267
The I terms cancel, so
e
R C
A 5 Equation 6–5
|     | v r9 |     |
| --- | ---- | --- |
e
Equation 6–5 is the voltage gain from base to collector. To get the overall gain of the
amplifier from the source voltage to collector, the attenuation of the input circuit must be
included.
Attenuation is the reduction in signal voltage as it passes through a circuit and cor-
responds to a gain of less than 1. For example, if the signal amplitude is reduced by half,
the attenuation is 2, which can be expressed as a gain of 0.5 because gain is the reciprocal
of attenuation. Suppose a source produces a 10 mV input signal and the source resistance
combined with the load resistance results in a 2 mV output signal. In this case, the attenu-
ation is 10 mV 2 mV 5. That is, the input signal is reduced by a factor of 5. This can be
=
expressed in terms of gain as 1 5 = 0.2.
Assume that> the amplifier in Figure 6–15 has a voltage gain from base to collector of A
v
and the attenuation from the so>urce to the base is V
s V b . This attenuation is produced by
the source resistance and total input resistance of the amplifier acting as a voltage divider
and can be expressed as >
|             | V   | R + R     |
| ----------- | --- | --------- |
| Attenuation | s   | s in(tot) |
|             | = = |           |
|             | V   | R         |
b in(tot)
The overall voltage gain of the amplifier, A9, is the voltage gain from base to collector, V V ,
v c b
times the reciprocal of the attenuation, V b V. s
>
|     | V V     | V   |
| --- | ------- | --- |
|     | >c b    | c   |
|     | A v 9 = | =   |
|     | V V     | V   |
|     | b s     | s   |
|     | a ba    | b   |
Overall
voltage gain
Voltage
V c /V s
gain
base-to-
collector
Attenuation
V /V V
| V /V | c b c |     |
| ---- | ----- | --- |
s b
V
| R   | b   | V   |
| --- | --- | --- |
| s   |     | out |
R C
V R  || R
s 1 2
▲ FIGURE 6–15
Base circuit attenuation and overall voltage gain.
Effect of the Emitter Bypass Capacitor on Voltage Gain  The emitter bypass capaci-
tor, which is C  in Figure 6–8, provides an effective short to the ac signal around the
2
emitter resistor, thus keeping the emitter at ac ground, as you have seen. With the bypass
capacitor, the gain of a given amplifier is maximum and equal to R C r9. e
The value of the bypass capacitor must be large enough so that its reactance over the
frequency range of the amplifier is very small (ideally 0 V) compar>ed to R . A good rule
E
of thumb is that the capacitive reactance, X , of the bypass capacitor should be at least
C
10 times smaller than R  at the minimum frequency for which the amplifier must operate.
E
|     | 10X … R |     |
| --- | ------- | --- |
|     | C       | E   |

268  ◆  BJT Amplifiers
EXAMPLE 6–5 Select a minimum value for the emitter bypass capacitor, C , in Figure 6–16 if the am-
2
plifier must operate over a frequency range from 200 Hz to 10 kHz.
▶ FIGURE 6–16
V
CC
+12 V
R
|     |     |     | C C      |     |     |
| --- | --- | --- | -------- | --- | --- |
|     |     | R   | 1.0 kV 3 |     |     |
1
22 kV V
out
C 1
| V   |     |     | 2N3904 |     |     |
| --- | --- | --- | ------ | --- | --- |
in
|     |     | R 2 | R E C |     |     |
| --- | --- | --- | ----- | --- | --- |
2
6.8 kV 560 V
Solution The X  of the bypass capacitor, C , should be at least ten times less than R .
|     | C   |     | 2   |     | E   |
| --- | --- | --- | --- | --- | --- |
R 560 V
E
|     |     |     | X C2 = = = | 56 V |     |
| --- | --- | --- | ---------- | ---- | --- |
10 10
Determine the capacitance value at the minimum frequency of 200 Hz as follows:
1 1
|     |     | C 2 = | =                | = 14.2 MF |     |
| --- | --- | ----- | ---------------- | --------- | --- |
|     |     | 2pfX  | 2p(200 Hz)(56 V) |           |     |
C2
This is the minimum value for the bypass capacitor for this circuit. You can always use
a larger value, although cost and physical size may impose limitations.
Related Problem If the minimum frequency is reduced to 100 Hz, what value of bypass capacitor must
you use?
Voltage Gain Without the Bypass Capacitor  To see how the bypass capacitor affects
ac voltage gain, let’s remove it from the circuit in Figure 6–16 and compare voltage gains.
Without the bypass capacitor, the emitter is no longer at ac ground. Instead, R  is seen
E
by the ac signal between the emitter and ground and effectively adds to r9 in the voltage
e
gain formula.
R
| Equation 6–6 |     |     | A C |     |     |
| ------------ | --- | --- | --- | --- | --- |
v 5
r91 R
e E
The effect of R  is to decrease the ac voltage gain.
E
EXAMPLE 6–6 Calculate the base-to-collector voltage gain of the amplifier in Figure 6–16 both with-
out and with an emitter bypass capacitor if there is no load resistor.
| From Example 6–4, r9 |     | 6.98 V for this same amplifier. Without C |     | , the gain is |     |
| -------------------- | --- | ----------------------------------------- | --- | ------------- | --- |
| Solution             |     | e =                                       |     | 2             |     |
R 1.0 kV
|     |     |     | A C   | 1.76 |     |
| --- | --- | --- | ----- | ---- | --- |
|     |     |     | v = = | =    |     |
r 9+ R 567 V
e E

The Common-Emitter Amplifier  ◆  269
With C , the gain is
2
R 1.0 kV
|     |     |     | A   | C     | 143 |     |
| --- | --- | --- | --- | ----- | --- | --- |
|     |     |     |     | v = = | =   |     |
r9 6.98 V
e
As you can see, the bypass capacitor makes quite a difference.
  Related Problem  Determine the base-to-collector voltage gain in Figure 6–16 with R E  bypassed, for the
following circuit values: R = 1.8 kV, R = 1.0 kV, R = 33 kV, and R = 6.8 kV.
|     |     |     | C   | E   | 1   | 2   |
| --- | --- | --- | --- | --- | --- | --- |
Effect of a Load on the Voltage Gain  A load is the amount of current drawn from the
output of an amplifier or other circuit through a load resistance. When a resistor, R , is
L
connected to the output through the coupling capacitor C 3 , as shown in Figure 6–17(a), it
creates a load on the circuit. The collector resistance at the signal frequency is effectively
R  in parallel with R . Remember, the upper end of R  is effectively at ac ground. The ac
| C   | L   | C   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
equivalent circuit is shown in Figure 6–17(b). The total ac collector resistance is
R R
C L
R =
c R + R
C L
| Replacing R C  with R in the voltage gain expression gives | c   |     |     |     |     |     |
| ---------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
R
c
|     | A v 5 |     |     |     | Equation 6–7 |     |
| --- | ----- | --- | --- | --- | ------------ | --- |
r9
e
When R R  because of R , the voltage gain is reduced. However, if R R , then
| c 6 C | L   |     |     | L W C |     |     |
| ----- | --- | --- | --- | ----- | --- | --- |
R > R  and the load has very little effect on the gain.
c C
+V
CC
R C
C 3
R
| 1   | V out |     |     |     |     |     |
| --- | ----- | --- | --- | --- | --- | --- |
C
1
V
in
|     | R   |     |        | R  = R C || R |     |     |
| --- | --- | --- | ------ | ------------- | --- | --- |
|     | L   |     |        | c L           |     |     |
|     |     |     | R || R |               |     |     |
|     |     |     | 1  2   |               |     |     |
R R C
2 E 2
| (a) Complete amplifier |     | (b) AC equivalent (X |  = X |  = X  = 0) |     |     |
| ---------------------- | --- | -------------------- | ---- | ---------- | --- | --- |
|                        |     |                      | C1   | C2 C3      |     |     |
▲ FIGURE 6–17
A common-emitter amplifier with an ac (capacitively) coupled load.
EXAMPLE 6–7 Calculate the base-to-collector voltage gain of the amplifier in Figure 6–16 when a
load resistance of 5 kV is connected to the output. The emitter is effectively bypassed
and r e 9= 6.98 V.
Solution The ac collector resistance is
|     |     |     | R     | R (1.0 kV)(5 kV) |         |     |
| --- | --- | --- | ----- | ---------------- | ------- | --- |
|     |     |     | C     | L                |         |     |
|     |     |     | R =   | =                | = 833 V |     |
|     |     |     | c R + | R 6 kV           |         |     |
|     |     |     | C     | L                |         |     |

270  ◆  BJT Amplifiers
Therefore,
|     |     | R     | 833 V  |     |     |     |
| --- | --- | ----- | ------ | --- | --- | --- |
|     |     | A c   |        | 119 |     |     |
|     |     | v = = |        | =   |     |     |
|     |     | r9    | 6.98 V |     |     |     |
e
The unloaded gain was found to be 143 in Example 6–6.
Related Problem Determine the base-to-collector voltage gain in Figure 6–16 when a 10 kV load resist-
ance is connected from collector to ground. Change the resistance values as follows:
| R 1.8 kV, R                | 1.0 kV, R | 33 kV, and R |     | 6.8 kV. The emitter resistor is   |     |     |
| -------------------------- | --------- | ------------ | --- | --------------------------------- | --- | --- |
| C =                        | E =       | 1 =          | 2 = |                                   |     |     |
| effectively bypassed and r |           | 9= 18.5 V.   |     |                                   |     |     |
e
Stability of the Voltage Gain
Stability is a measure of how well an amplifier maintains its design values over changes in
temperature or for a transistor with a different b. Although bypassing R  does produce the
E
maximum voltage gain, there is a stability problem because the ac voltage gain is depend-
ent on r 9 since A R r 9. Also, r 9 depends on I  and on temperature. This causes the gain
| e   | v = C e | e   | E   |     |     |     |
| --- | ------- | --- | --- | --- | --- | --- |
to be unstable over changes in temperature because when r9 increases, the gain decreases
e
| and vice versa. | >   |     |     |     |     |     |
| --------------- | --- | --- | --- | --- | --- | --- |
With no bypass capacitor, the gain is decreased because R  is now in the ac circuit
E
(A = R (r 9+ R )). However, with R  unbypassed, the gain is much less dependent on r 9.
| v C    | e E                                         | E   |     |           |     | e   |
| ------ | ------------------------------------------- | --- | --- | --------- | --- | --- |
| If R r | 9, the gain is essentially independent of r |     |     | 9 because |     |     |
| E W    | e                                           |     |     | e         |     |     |
>
R
A C
v >
R
E
Swamping r9 to Stabilize the Voltage Gain  Swamping is a method used to minimize the
e
effect of r9 without reducing the voltage gain to its minimum value. This method “swamps”
e
out the effect of r9 on the voltage gain. Swamping is, in effect, a compromise between hav-
e
ing a bypass capacitor across R  and having no bypass capacitor at all. Whenever a bypass
E
capacitor is used, its reactance should be small compared to the ac emitter resistance at the
lowest frequency at which the amplifier will be used.
In a swamped amplifier, R  is partially bypassed so that a reasonable gain can be
E
achieved, and the effect of r9 on the gain is greatly reduced or eliminated. The total ex-
e
ternal emitter resistance, R , is formed with two separate emitter resistors, R  and R , as
|                                                   |     | E   |                                     |     | E1  | E2  |
| ------------------------------------------------- | --- | --- | ----------------------------------- | --- | --- | --- |
| indicated in Figure 6–18. One of the resistors, R |     |     | , is bypassed and the other is not. |     |     |     |
E2
Both resistors (R  + R ) affect the dc bias while only R  affects the ac voltage gain.
|     | E1  | E2  |     | E1  |     |     |
| --- | --- | --- | --- | --- | --- | --- |
R
C
|     |     | A v = |     |     |     |     |
| --- | --- | ----- | --- | --- | --- | --- |
r 9+ R
e E1
| ▶ FIGURE 6–18 |     |     |     | +V  |     |     |
| ------------- | --- | --- | --- | --- | --- | --- |
CC
A swamped amplifier uses a partially
bypassed emitter resistance to mini-
R C
| mize the effect of r9 on the gain in  |     |     |     | C 3 |       |     |
| ------------------------------------- | --- | --- | --- | --- | ----- | --- |
|                                       | e   |     |     | R   |       |     |
| order to achieve gain stability.      |     |     |     | 1   | V out |     |
C
1
V
in
R E1
R
2
R E2 C 2

The Common-Emitter Amplifier  ◆  271
If R  is at least ten times larger than r9, then the effect of r9 is minimized and the ap-
| E1  |     | e   | e   |     |     |
| --- | --- | --- | --- | --- | --- |
proximate voltage gain for the swamped amplifier is
R
C
|     | A v |  @  |     |     | Equation 6–8 |
| --- | --- | --- | --- | --- | ------------ |
R
E1
EXAMPLE 6–8 Determine the voltage gain of the swamped amplifier in Figure 6–19. Assume that the
bypass capacitor has a negligible reactance for the frequency at which the amplifier is
|     | operated. Assume r | 9=  | 15 V. |     |     |
| --- | ------------------ | --- | ----- | --- | --- |
e
|     | ▶ FIGURE 6–19 |     |     |     | V   |
| --- | ------------- | --- | --- | --- | --- |
CC
+10 V
R
C C
|     |     |     |     | R 1 | 2.7kV 3 |
| --- | --- | --- | --- | --- | ------- |
V
33 kV out
C
|     |     |     |     | 1   | 1 m  F |
| --- | --- | --- | --- | --- | ------ |
V
in
1 m  F
R E1
|     |     |     |     | R   | 220 V |
| --- | --- | --- | --- | --- | ----- |
2
10 kV
R C
E2 2
470 V 100 m  F
Solution R  is bypassed by C . R  is more than ten times r9 so the approximate voltage gain is
|     | E2  | 2   | E1  | e   |     |
| --- | --- | --- | --- | --- | --- |
R 2.7 kV
C
|     |     |     | A > = | = 12  |     |
| --- | --- | --- | ----- | ----- | --- |
|     |     |     | v R   | 220 V |     |
E1
Related Problem What would be the voltage gain without C 2 ? What would be the approximate voltage
|     | gain if R |  and R  were exchanged? |     |     |     |
| --- | --------- | ----------------------- | --- | --- | --- |
E1 E2
The Effect of Swamping on the Amplifier’s Input Resistance  The ac input resist-
ance, looking in at the base of a common-emitter amplifier with R  completely bypassed, is
E
R = b r 9. When the emitter resistance is partially bypassed, the portion of the resistance
in ac e
that is unbypassed is seen by the ac signal and results in an increase in the ac input resist-
ance by appearing in series with r9. The formula is
e
|             | R 5                               | B (r91 R ) |     |     | Equation 6–9 |
| ----------- | --------------------------------- | ---------- | --- | --- | ------------ |
|             | in(base)                          | ac e E1    |     |     |              |
| EXAMPLE 6–9 | For the amplifier in Figure 6–20, |            |     |     |              |
(a) Determine the dc collector voltage.
(b) Determine the ac collector voltage.
(c) Draw the total collector voltage waveform and the total output voltage waveform.

272 ◆ BJT Amplifiers
▶ FIGURE 6–20
V
CC
+10 V b = 150
DC
b = 175
ac
R
R 1 4. C 7 kV C 3 V
47 kV out
C
V 1
in 10 m F
R
10 m F L
47 kV
R s R 2 R E1
600 V 10 kV 470 V
V
s R C
10 mV E2 2
470 V 100 m F
Solution (a) Determine the dc bias values using the dc equivalent circuit in Figure 6–21.
▶ FIGURE 6–21
V
CC
DC equivalent for the circuit in +10 V
Figure 6–20.
R
C
R 1 4.7 kV
47 kV
b = 150
DC
R
E1
470 V
R
2
10 kV
R
E2
470 V
Apply Thevenin’s theorem and Kirchhoff’s voltage law to the base-emitter circuit in
Figure 6–21.
R R (47 kV)(10 kV)
R TH = R 1 1 + 2 R 2 = 47 kV + 10 kV = 8.25 kV
R 10 kV
V TH = R 1 + 2 R 2 V CC = 47 kV + 10 kV 10 V = 1.75 V
I E = a R E V + TH R - TH Vb B b E DC = a1 9 . 4 7 0 5 V V + - 5 0. 5 7 V V = b 1.06 mA
I C > I E = 1.06 > mA
V E = I E (R E1 + R E2 ) = (1.06 mA)(940 V) = 1 V
V B = V E + 0.7 V = 1 V + 0.7 V = 1.7 V
V C = V CC - I C R C = 10 V - (1.06 mA)(4.7 kV) = 5.02 V

The Common-Emitter Amplifier ◆ 273
(a) The ac analysis is based on the ac equivalent circuit in Figure 6–22.
▶ FIGURE 6–22
AC equivalent for the circuit in V
b
Figure 6–20. b ac = 175
R
s R R
600 V R = C L
c R + R
R || R R C L
1 2 E1
V 8.25 kV 470 V
s
10 mV
The first thing to do in the ac analysis is calculate r9.
e
25 mV 25 mV
r e 9 > I = 1.06 mA = 23.6 V
E
Next, determine the attenuation in the base circuit. Looking from the 600 V
source, the total R is
in
R in(tot) = R 1 R 2 R in(base)
R in(base) = b ac ( 7 r e 9+ 7 R E1 ) = 175(494 V) = 86.5 kV
Therefore,
R in(tot) = 47 kV 10 kV 86.5 kV = 7.53 kV
The attenuation from source to base is
7 7
Attenuation = V s = R s + R in(tot) = 600 V + 7.53 kV = 1.08
V R 7.53 kV
b in(tot)
Before A can be determined, you must know the ac collector resistance R.
v c
R R (4.7kV)(47kV)
R c = R C C + L R L = 4.7 kV + 47 kV = 4.27 kV
The voltage gain from base to collector is
R 4.27 kV
A v > R c = 470 V = 9.09
E1
The overall voltage gain is the reciprocal of the attenuation times the amplifier
voltage gain.
V
A9 v = V b A v = (0.93)(9.09) = 8.45
s
a b
The source produces 10 mV rms, so the rms voltage at the collector is
V c = A9 v V s = (8.45)(10 mV) = 84.5 mV
(b) The total collector voltage is the signal voltage of 84.5 mV rms riding on a dc
level of 4.74 V, as shown in Figure 6–23(a), where approximate peak values are
determined as follows:
Max V c(p) = V C + 1.414 V c = 5.02 V + (84.5 mV)(1.414) = 5.14 V
Min V c(p) = V C - 1.414 V c = 5.02 V - (84.5 mV)(1.414) = 4.90 V
The coupling capacitor, C , keeps the dc level from getting to the output. So, V is equal
3 out
to the ac component of the collector voltage (V out(p) = (84.5 mV)(1.414) = 119 mV),

274 ◆ BJT Amplifiers
▶ FIGURE 6–23
5.14 V
Voltages for Figure 6–20.
V 5.02 V
c
4.90 V
(a) Total collector voltage
V
out
+119 mV
V
s
0 V
–119 mV
(b) Source and output ac voltages
as indicated in Figure 6–23(b). The source voltage, V, is shown to emphasize the
s
phase inversion.
Related Problem What is A in Figure 6–20 with R removed?
v L
Open the Multisim file EXM06-09 or the LT Spice file EXS06-09 in the Examples
folder on the website. Measure the dc and the ac values of the collector voltage and
compare with the calculated values.
Current Gain
The focus in this section has been on voltage gain because that is the principal use for a
CE amplifier. However, for completeness, we end this section with a discussion of current
and power gain. The current gain from base to collector is I I or b . However, the overall
c b ac
current gain of the common-emitter amplifier is
>
I
Equation 6–10 A 5 c
i I
s
I is the total signal input current produced by the source, part of which (I ) is base current
s b
and part of which (I ) goes through the bias circuit (R R ), as shown in Figure 6–24. The
bias 1 2
source “sees” a total resistance of R s + R in(tot) . The total current produced by the source is
7
V
I s = R s + R s in(tot)
▶ FIGURE 6–24 V
R c
in(tot)
Signal currents (directions shown are
I s V I b I c
for the positive half-cycle of V). b
s
R
s
+ R
c
V R || R I
s 1 2 bias
–

The Common-Collector Amplifier ◆ 275
The ac current in the collector circuit is composed of current in the collector resistor, R
C
and current in the load resistor R . If you are interested in current gain to the load, you need
L
to apply the current divider rule to these resistors to determine ac load current.
Power Gain
As mentioned, CE amplifiers are rarely used to provide power gain. However, for com-
pleteness, the overall power gain is the product of the overall voltage gain (A9) and the
v
overall current gain (A).
i
A 5 A9A Equation 6–11
p v i
where A
v
9= V
c
V
s
. If you are interested in power gain to just the load, then the formula
uses voltage gain times the current gain to the load rather than the overall current gain.
>
SECTION 6–3 1. In the dc equivalent circuit of an amplifier, how are the capacitors treated?
CHECKUP
2. When the emitter resistor is bypassed with a capacitor, how is the gain of the amplifier
affected?
3. Explain swamping.
4. List the elements included in the total input resistance of a common-emitter
amplifier.
5. What elements determine the overall voltage gain of a common-emitter amplifier?
6. When a load resistor is capacitively coupled to the collector of a CE amplifier, is the
voltage gain increased or decreased?
7. What is the phase relationship of the input and output voltages of a CE amplifier?
6–4 The COmmOn-COlleCTOr Amplifier
The common-collector (CC) amplifier is usually referred to as an emitter-follower
(EF). The input is applied to the base through a coupling capacitor, and the output is at
the emitter. The voltage gain of a CC amplifier is approximately 1, and its main advan-
tages are its high input resistance and current gain.
After completing this section, you should be able to
❑ Describe and analyze the operation of common-collector amplifiers
❑ Discuss the emitter-follower amplifier with voltage-divider bias
❑ Analyze the amplifier for voltage gain
◆ Explain the term emitter-follower
❑ Discuss and calculate input resistance
❑ Determine output resistance
❑ Determine current gain to the load
❑ Determine power gain to the load
❑ Describe the Darlington pair
◆ Discuss an application
❑ Discuss the Sziklai pair
An emitter-follower circuit with voltage-divider bias is shown in Figure 6–25. Notice
that the input signal is capacitively coupled to the base, the output signal is capacitively
coupled from the emitter, and the collector is at ac ground. There is no phase inversion, and
the output is approximately the same amplitude as the input.

276 ◆ BJT Amplifiers
▶ FIGURE 6–25 +V
CC
Emitter-follower with voltage-divider
bias.
R
1
C
1
V
in C
2
V
out
R
2
R R
E L
Voltage Gain
As in all amplifiers, the voltage gain is A v = V out V in . The capacitive reactances are assumed
to be negligible at the frequency of operation. For the emitter-follower, as shown in the ac
model in Figure 6–26, >
V out = I e R e
and
V in = I e (r e 9+ R e )
Therefore, the voltage gain is
I R
A v = I e (r e 9 e + e R e )
The I current terms cancel, and the base-to-emitter voltage gain expression simplifies to
e
R
A v = r
e
9+ e R
e
where R e is the parallel combination of R E and RL. If there is no load, then R e = R E . Notice
that the voltage gain is always less than 1. If R e W r e 9, then a good approximation is
Equation 6–12 A v @ 1
Since the output voltage is at the emitter, it is in phase with the base voltage, so there is no
inversion from input to output. Because there is no inversion and because the voltage gain
is approximately 1, the output voltage closely follows the input voltage in both phase and
amplitude; thus the term emitter-follower.
▶ FIGURE 6–26
Emitter-follower model for voltage
gain derivation. a I
ac e Transistor
equivalent
B
r9
e
E
V = I(r9 + R)
in e e e
R
e
= R
E
|| R
L
V = I R
out e e
I
e
Input Resistance
The emitter-follower is characterized by a high input resistance and low output resistance;
this is what makes it a useful circuit. Because of the high input resistance, it can be used
as a buffer to minimize loading effects when a circuit is driving a low-resistance load. The

The Common-Collector Amplifier  ◆  277
derivation of the input resistance, looking in at the base of the common-collector amplifier,
is similar to that for the common-emitter amplifier. In a common-collector circuit, how-
ever, the emitter resistor is never bypassed because the output is taken across R, which is
e
R  in parallel with R .
E L
| V          | V I (r 9 | + R ) |     |
| ---------- | -------- | ----- | --- |
| R in       | b e e    | e     |     |
| in(base) = | = =      |       |     |
I I I
in b b
Since I > I b I ,
e c = ac b
b I (r 9+ R )
| R > | ac b e | e   |     |
| --- | ------ | --- | --- |
in(base)
I
b
The I  terms cancel; therefore,
b
| R        | > b (r 9+ R | )   |     |
| -------- | ----------- | --- | --- |
| in(base) | ac e        | e   |     |
If R r 9, then the input resistance at the base is simplified to
e W e
| R        |  @ B R |     | Equation 6–13 |
| -------- | ------ | --- | ------------- |
| in(base) | ac e   |     |               |
The bias resistors in Figure 6–25 appear in parallel with R , looking from the input
in(base)
source; and just as in the common-emitter circuit, the total input resistance is
| R =     | R    R    R  |     |     |
| ------- | ------------ | --- | --- |
| in(tot) | 1 2 in(base) |     |     |
Output Resistance 7 7
With the load removed, the output resistance, looking into the emitter of the emitter-
follower, is approximated as follows:
R
s
| R  @  |  R  |     | Equation 6–14 |
| ----- | --- | --- | ------------- |
| out   | B E |     |               |
ac
a b7
R is the resistance of the input source. The derivation of Equation 6–14, found in
s
“Derivations of Selected Equations” at www.pearsonhighered.com/floyd, is relatively in-
volved and several assumptions have been made. The output resistance is very low, making
the emitter-follower useful for driving low-resistance loads.
Current Gain
Although the voltage gain is less than 1, the current gain is not. The current gain for the
emitter-follower in Figure 6–25 is
I e
| A   | 5   |     | Equation 6–15 |
| --- | --- | --- | ------------- |
i I
in
where I = V R .
in in in(tot)
Notice that I in Equation 6–15 includes both emitter and load currents. If you want
e
only the curren>t gain to the load, you can apply the current divider rule.
Power Gain
The common-collector power gain is the product of the voltage gain and the current gain.
For the emitter-follower, the power gain is approximately equal to the current gain because
the voltage gain is approximately 1.
A = A A
p v i
Since A 1, the total power gain is
v >
| A   |  @ A |     | Equation 6–16 |
| --- | ---- | --- | ------------- |
p i
The power gain to the load is approximately equal to the current gain to the load; use the
current divider rule to determine the load current.

278  ◆  BJT Amplifiers
EXAMPLE 6–10 Determine the total input resistance of the emitter-follower in Figure 6–27. Also find
the voltage gain, current gain, and power gain in terms of power delivered to the load,
| R . Assume b |      | 175 and that the capacitive reactances are negligible at the fre- |     |     |     |     |     |
| ------------ | ---- | ----------------------------------------------------------------- | --- | --- | --- | --- | --- |
| L            | ac = |                                                                   |     |     |     |     |     |
quency of operation.
▶ FIGURE 6–27
V
CC
+10 V
R
1
18 kV
C 1
V in
2N3904
3 V rms
|     | 1 m  F |     |     | C   |     |     |     |
| --- | ------ | --- | --- | --- | --- | --- | --- |
|     |        |     |     | 2 V |     |     |     |
out
R 2
10 m  F
|     |     | 51 kV |     | R     | R     |     |     |
| --- | --- | ----- | --- | ----- | ----- | --- | --- |
|     |     |       |     | E     | L     |     |     |
|     |     |       |     | 470 V | 470 V |     |     |
Solution The ac emitter resistance external to the transistor is
|                                                        |     | R        | R   |    R 470 V         |  470 V |     | 235 V   |
| ------------------------------------------------------ | --- | -------- | --- | ------------------ | ------ | --- | ------- |
|                                                        |     |          | e = | E L =              |        | =   |         |
| The approximate resistance, looking in at the base, is |     |          |     | 7                  | 7      |     |         |
|                                                        |     | R        | >   | b R = (175)(235 V) |        | =   | 41.1 kV |
|                                                        |     | in(base) |     | ac e               |        |     |         |
The total input resistance is
|                       | R       | = R   |  R    R                                                      | = 18 kV  |  51 kV  |  41.1 kV | = 10.1 kV |
| --------------------- | ------- | ----- | ------------------------------------------------------------ | -------- | ------- | -------- | --------- |
|                       | in(tot) | 1     | 2 in(base)                                                   |          |         |          |           |
| The voltage gain is A |         |       | > 1. By using r9, you can determine a more precise value of  |          |         |          |           |
|                       |         | v7    | 7                                                            | e        | 7       | 7        |           |
A if necessary. v
|     |     | R               |     |                  | 51 kV |         |            |
| --- | --- | --------------- | --- | ---------------- | ----- | ------- | ---------- |
|     |  V  | 2               | V   | V                |       |         | 10 V 0.7 V |
|     | E = |                 | CC  | - BE =           |       |         | -          |
|     |     | R +             | R   |                  | 18 kV | + 51 kV |            |
|     |     | 1               | 2   |                  |       |         |            |
|     |  =  | a(0.739)(10b V) |     | - 0.7 V =a6.69 V |       |         | b          |
Therefore,
|     |     |     |     | V 6.69 V |     |     |     |
| --- | --- | --- | --- | -------- | --- | --- | --- |
E
|     |     |     | I   | = =     | =   | 14.2 mA |     |
| --- | --- | --- | --- | ------- | --- | ------- | --- |
|     |     |     | E   | R 470 V |     |         |     |
E
and
|     |     |     |       | 25 mV | 25 mV   |        |     |
| --- | --- | --- | ----- | ----- | ------- | ------ | --- |
|     |     |     | r 9 > |       |         | 1.76 V |     |
|     |     |     | e     | =     |         | =      |     |
|     |     |     |       | I     | 14.2 mA |        |     |
E
So,
|     |     |     |     | R e    | 235 V |         |     |
| --- | --- | --- | --- | ------ | ----- | ------- | --- |
|     |     |     | A   | =      | =     | = 0.992 |     |
|     |     |     | v   | r 9+ R | 237 V |         |     |
|     |     |     |     | e e    |       |         |     |
The small difference in A as a result of considering r9 is insignificant in most cases.
|                             |     |      | v   |                                        |        | e      |         |
| --------------------------- | --- | ---- | --- | -------------------------------------- | ------ | ------ | ------- |
| The total current gain is A |     |      |     | I I . The calculations are as follows: |        |        |         |
|                             |     |      | i = | e in                                   |        |        |         |
|                             |     | V    | AV  | > (0.992)(3 V)                         |        | 2.98 V |         |
|                             |     |  I e | v   | b >                                    |        |        | 12.7 mA |
|                             |     | e =  | =   |                                        |        | =      | =       |
|                             |     | R e  | R e | 235 V                                  |        | 235 V  |         |
|                             |     | V    | in  | 3 V                                    |        |        |         |
|                             |  I  | =    | =   | =                                      | 297 mA |        |         |
|                             |     | in R |     | 10.1 kV                                |        |        |         |
in(tot)
I 12.7 mA
e
|     |     |  A = | =      | = 42.8 |     |     |     |
| --- | --- | ---- | ------ | ------ | --- | --- | --- |
|     |     | i I  | 297 mA |        |     |     |     |
in

The Common-Collector Amplifier  ◆  279
The total power gain is
A > A = 42.8
p i
Since R R , one-half of the power is dissipated in R  and one-half in R . Therefore,
|     |     | L = | E   | E   | L   |
| --- | --- | --- | --- | --- | --- |
in terms of power to the load, the power gain is
A p 42.8
A 21.4
p(load) = = =
2 2
If R  is not equal to R , apply the current divider rule to find the current in the load resistor.
|     |     | E   | L   |     |     |
| --- | --- | --- | --- | --- | --- |
Related Problem If R  in Figure 6–27 is decreased in value, does power gain to the load increase or
L
decrease?
Open the Multisim file EXM06-10 or the LT Spice file EXS06-10 in the Examples
folder on the website. Measure the voltage gain and compare with the calculated value.
The darlington Pair
As you have seen, b  is a major factor in determining the input resistance of an amplifier.
ac
The b  of the transistor limits the maximum achievable input resistance you can get from
ac
a given emitter-follower circuit.
One way to boost input resistance is to use a Darlington pair, as shown in Figure 6–28.
The collectors of two transistors are connected, and the emitter of the first drives the base
of the second. This configuration achieves b  multiplication as shown in the following
ac
steps. The emitter current of the first transistor is
|     |     | I > b | I      |     |     |
| --- | --- | ----- | ------ | --- | --- |
|     |     | e1    | ac1 b1 |     |     |
This emitter current becomes the base current for the second transistor, producing a
second emitter current of
|     |     | I b I         | b b I      |     |     |
| --- | --- | ------------- | ---------- | --- | --- |
|     |     | e2 > ac2 e1 = | ac1 ac2 b1 |     |     |
Therefore, the effective current gain of the Darlington pair is
|              |                                               | b b      | b                         |     |     |
| ------------ | --------------------------------------------- | -------- | ------------------------- | --- | --- |
|              |                                               | ac = ac1 | ac2                       |     |     |
| Neglecting r | e9 by assuming that it is much smaller than R |          | , the input resistance is |     |     |
E
|     |     | R 5 B  | B R           | Equation 6–17 |     |
| --- | --- | ------ | ------------- | ------------- | --- |
|     |     | in ac1 | ac2 E         |               |     |
|     |     | +V     | ◀ FIGURE 6–28 |               |     |
CC
|     |     |     | A Darlington pair multiplies b , thus  |     |     |
| --- | --- | --- | -------------------------------------- | --- | --- |
ac
increasing the input resistance.
|     | V   | b   |     |     |     |
| --- | --- | --- | --- | --- | --- |
|     | in  | ac1 |     |     |     |
I
b1
b ac2
|     | I  ù b | I        |            |     |     |
| --- | ------ | -------- | ---------- | --- | --- |
|     | e1 ac1 | b1 I  ùb | b I        |     |     |
|     |        | e2       | ac1 ac2 b1 |     |     |
R
E
An Application  The emitter-follower is often used as an interface between a circuit with
a high output resistance and a low-resistance load. In such an application, the emitter-
follower is called a buffer.

280 ◆ BJT Amplifiers
Suppose a common-emitter amplifier with a 1.0 kV collector resistance must drive a
low-resistance load such as an 8 V low-power speaker. If the speaker is capacitively cou-
pled to the output of the amplifier, the 8 V load appears—to the ac signal—in parallel with
the 1.0 kV collector resistor. This results in an ac collector resistance of
R c = R C R L = 1.0 kV 8 V = 7.94 V
Obviously, this is not acceptable b 7 ecause most of 7 the voltage gain is lost (A v = R c r e 9). For
example, if r
e
9= 5 V, the voltage gain is reduced from
>
R 1.0 kV
A v = r9 C = 5 V = 200
e
with no load to
F Y I
R 7.94 V
The circuit arrangement in Figure A v = r9 c = 5 V = 1.59
e
6–29 is useful for low-power
with an 8 V speaker load.
applications (*1 W load power)
An emitter-follower using a Darlington pair can be used to interface the amplifier and
but is inefficient and wasteful for
the speaker, as shown in Figure 6–29. This circuit is discussed further in Section 7–1 with
higher power requirements.
power amplifiers, but it serves as a good example of the application of a CC amplifier.
▶ FIGURE 6–29 V
CC
V
A Darlington emitter-follower used CC
as a buffer between a common emitter
amplifier and a low resistance load R
1
such as a speaker. R C C 1
V in Q 1
Q
2 C
2 V
out
R
2
R E R L
Partial diagram of common- Darlington emitter-follower Load
emitter amplifier
EXAMPLE 6–11 In Figure 6–29 for the common-emitter amplifier, V CC = 10 V, R C = 1.0 kV and
r e 9= 5 V. For the Darlington emitter-follower, R 1 = 10 kV, R 2 = 22 kV, R E =
22 V, R L = 8 V, V CC = 10 V, and b DC = b ac = 100 for each transistor. Neglect
R of the Darlington.
IN(BASE)
(a) Determine the voltage gain of the common-emitter amplifier.
(b) Determine the voltage gain of the Darlington emitter-follower.
(c) Determine the overall voltage gain and compare to the gain of the common-emitter
amplifier driving the speaker directly without the Darlington emitter-follower.
Solution (a) To determine A for the common-emitter amplifier, first find r9 for the Darlington
v e
emitter-follower.
R 22 kV
V B = R 1 + 2 R 2 V CC = 32 kV 10 V = 6.88 V
I E = a R V E = V B -b R 2V BE = a6.88 V 22 b - V 1.4 V = 5 2 .4 2 8 V V = 250 mA
E E
25 mV 25 mV
r e 9= I = 250 mA = 100 mV
E

The Common-Collector Amplifier  ◆  281
Note that R  must dissipate a power of
E
|     | P    | I2 R | (250 mA)2(22 V) |     | 1.38 W |     |
| --- | ---- | ---- | --------------- | --- | ------ | --- |
|     | RE = | E E  | =               |     | =      |     |
and transistor Q  must dissipate
2
|     | P = (V | - V | )I = (4.52 V)(250 mA) |     | =   | 1.13 W |
| --- | ------ | --- | --------------------- | --- | --- | ------ |
|     | Q2 CC  | E   | E                     |     |     |        |
Next, the ac emitter resistance of the Darlington emitter-follower is
|     | R   | R   |  R 22 V   8 V |     | 5.87 V |     |
| --- | --- | --- | ------------- | --- | ------ | --- |
|     | e   | = E | L =           | =   |        |     |
The total input resistance of the Da7rlington emit7ter-follower is
|  R      | = R    R  |    b2 (r | 9+ R )       |     |         |           |
| ------- | --------- | -------- | ------------ | --- | ------- | --------- |
| in(tot) | 1 2       | ac       | e e          |     |         |           |
|         |  = 10 kV  |  22 kV   |  1002(100 mV | +   | 5.87 V) | = 6.16 kV |
7 7
The effective ac collector resis7tance of7 the common-emitter amplifier is
|     | R c = R | C    R in(tot) | = 1.0 kV  |  6.16 kV | = 860 V |     |
| --- | ------- | -------------- | --------- | -------- | ------- | --- |
The voltage gain of the commo7n-emitter amplifie7r is
|     |     |     | R 860 V |     |     |     |
| --- | --- | --- | ------- | --- | --- | --- |
c
|     |     | A v | = =    | = 172 |     |     |
| --- | --- | --- | ------ | ----- | --- | --- |
|     |     |     | r9 5 V |       |     |     |
e
(b)  The effective ac emitter resistance was found in part (a) to be 5.87 V. The voltage
gain for the Darlington emitter-follower is
|     |     | R      | 5.87 V   |        |      |     |
| --- | --- | ------ | -------- | ------ | ---- | --- |
|     | A   | e      |          |        | 0.99 |     |
|     | v = |        | =        |        | =    |     |
|     |     | r 9+ R | 100 mV + | 5.87 V |      |     |
|     |     | e      | e        |        |      |     |
(c) The overall voltage gain is
|     | A 9= | A     | A (0.99)(172) |     | 170 |     |
| --- | ---- | ----- | ------------- | --- | --- | --- |
|     | v    | v(EF) | v(CE) =       |     | =   |     |
If the common-emitter amplifier drives the speaker directly, the gain is 1.59 as we
previously calculated.
Related Problem Using the same circuit values, determine the voltage gain of the common-emitter
amplifier in Figure 6–29 if a single transistor is used in the emitter-follower in place
of the Darlington pair. Assume b DC = b ac = 100. Explain the difference in the voltage
gain without the Darlington pair.
+V
CC
| The Sziklai Pair |     |     |     |     |     | b ac1b I |
| ---------------- | --- | --- | --- | --- | --- | -------- |
The Sziklai pair, shown in Figure 6–30, is similar to the Darlington pair except that it
consists of two types of transistors, an npn and a pnp. This configuration is sometimes  Q
1
known as a complementary Darlington or a compound transistor. The current gain is  I
b
Q
about the same as in the Darlington pair, as illustrated. The difference is that the Q 2
|     |     |     |     | 2   |     | b I |
| --- | --- | --- | --- | --- | --- | --- |
base current is the Q  collector current instead of emitter current, as in the Darlington  ac1b
1
arrangement.
|     |     |     |     |     |     | b b I R |
| --- | --- | --- | --- | --- | --- | ------- |
An advantage of the Sziklai pair, compared to the Darlington, is that it takes less  ac1 ac2 b E
voltage to turn it on because only one barrier potential has to be overcome. A Sziklai
pair is sometimes used in conjunction with a Darlington pair as the output stage of power
amplifiers. This makes it easier to obtain exact matches of the output transistors, resulting  ▲ FIGURE 6–30
in improved thermal stability and better sound quality in audio applications. The Sziklai pair.

282  ◆  BJT Amplifiers
| SECTION 6–4  | 1.  What is a common-collector amplifier called? |     |     |     |     |     |
| ------------ | ------------------------------------------------ | --- | --- | --- | --- | --- |
CHECKUP
2.  What is the ideal maximum voltage gain of a common-collector amplifier?
3.  What characteristic of the common-collector amplifier makes it a useful circuit?
4.  What is a Darlington pair?
5.  How does a Darlington pair differ from a Sziklai pair?
6–5   The COmmOn-BAse Amplifier
The common-base (CB) amplifier provides high voltage gain with a maximum current
gain of 1. Since it has a low input resistance, the CB amplifier is the most appropriate
type for certain applications where sources tend to have very low-resistance outputs.
After completing this section, you should be able to
❑  Describe and analyze the operation of common-base amplifiers
❑  Determine the voltage gain
◆ Explain why there is no phase inversion
❑  Discuss and calculate input resistance
❑  Determine output resistance
❑  Determine current gain
❑  Determine power gain
A typical common-base amplifier is shown in Figure 6–31. The base is the common
F Y I
terminal and is at ac ground because of capacitor C . The input signal is capacitively cou-
2
The CB amplifier is useful at high  pled to the emitter. The output is capacitively coupled from the collector to a load resistor.
frequencies when impedance
| matching is required because input  | Voltage Gain |     |     |     |     |     |
| ----------------------------------- | ------------ | --- | --- | --- | --- | --- |
impedance can be controlled and
The voltage gain from emitter to collector is developed as follows (V = V , V = V ).
| because noninverting amps have  |     |     |     |     | in e out | c   |
| ------------------------------- | --- | --- | --- | --- | -------- | --- |
better frequency response than
|                 |     | V out | V c I c R    | c I e R c            |     |     |
| --------------- | --- | ----- | ------------ | -------------------- | --- | --- |
|                 |     | A = = | =            | >                    |     |     |
| inverting amps. |     | v V   | V            |                      |     |     |
|                 |     | in    | e I(r9 e e   |  R E ) I(r9 e e    R | E ) |     |
|                 |     |       | 7            | 7                    |     |     |
+V
CC
R C C
|     | R   | 3   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
1 I
|     | C   | V out |     |     | c   |     |
| --- | --- | ----- | --- | --- | --- | --- |
2
|     |     |     |     |     | B   | R c  = R C || R L |
| --- | --- | --- | --- | --- | --- | ----------------- |
R
|                                | C   | L   |     |                         | r 9 |     |
| ------------------------------ | --- | --- | --- | ----------------------- | --- | --- |
|                                | 1   |     |     |                         | e   |     |
| V                              |     |     |     | V                       | E   |     |
| in                             |     |     |     | in                      |     |     |
|                                | R R |     |     |                         | R   |     |
|                                | 2 E |     |     |                         | E   |     |
| (a) Complete circuit with load |     |     |     | (b) AC equivalent model |     |     |
▲ FIGURE 6–31
Common-base amplifier with voltage-divider bias.

The Common-Base Amplifier  ◆  283
If R r 9, then
E W e
R
|     |     | A   |  @  c |     |     |     |     |     |     | Equation 6–18 |
| --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | ------------- |
v
r9 e
where R c = R C    R L . Notice that the gain expression is the same as for the common-emitter
amplifier. However, there is no phase inversion from emitter to collector.
7
Input Resistance
The resistance, looking in at the emitter, is
|     |             | V in | V e | I(r9  e e |  R E ) |     |     |     |     |     |
| --- | ----------- | ---- | --- | --------- | ------ | --- | --- | --- | --- | --- |
|     | R           | =    | =   | =         |        |     |     |     |     |     |
|     | in(emitter) | I    | I   | I         |        |     |     |     |     |     |
|     |             | in   | e   | e         |        |     |     |     |     |     |
7
If R W r 9, then
E e
|     |     | R in(emitter) |  @ r | e 9 |     |     |     |     |     | Equation 6–19 |
| --- | --- | ------------- | ---- | --- | --- | --- | --- | --- | --- | ------------- |
R  is typically much greater than r9, so the assumption that r9   R r9 is usually valid.
| E   |     | e   |     |     | e   | E > | e   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
The input resistance can be set to a desired value within limits by using a swamping resis-
tor. This is useful in communication systems and other applic7ations where you need to
match a source impedance to prevent a reflected signal.
Output Resistance
Looking into the collector, the ac collector resistance, r9, appears in parallel with R c . As
C
you have previously seen in connection with the CE amplifier, r9 is typically much larger
c
than R , so a good approximation for the output resistance is
C
|     |     | R   |  @ R |     |     |     |     |     |     | Equation 6–20 |
| --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | ------------- |
|     |     | out | C    |     |     |     |     |     |     |               |
Current Gain
| The current gain is the output current divided by the input current. I is the ac output cur- |     |     |     |     |     | c   |     |     |     |     |
| -------------------------------------------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
rent, and I is the ac input current. Since I > I, the current gain is approximately 1.
| e   |     | c   | e      |     |     |     |     |     |     |               |
| --- | --- | --- | ------ | --- | --- | --- | --- | --- | --- | ------------- |
|     |     | A   | i  @ 1 |     |     |     |     |     |     | Equation 6–21 |
Power Gain
The CB amplifier is primarily a voltage amplifier, so power gain is not too important. Since
the current gain is approximately 1 for the common-base amplifier and A p = A v  A i , the total
power gain is approximately equal to the voltage gain.
|     |     | A   | P  @ A v |     |     |     |     |     |     | Equation 6–22 |
| --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | ------------- |
This power gain includes power to the collector resistor and to the load resistor. If you
want the power gain only to the load, then divide V2
out R L  by the input power.
>
EXAMPLE 6–12 Find the input resistance, voltage gain, current gain, and power gain for the amplifier
|     |     | in Figure 6–32. b |     | =   | 250. |     |     |     |     |     |
| --- | --- | ----------------- | --- | --- | ---- | --- | --- | --- | --- | --- |
DC
|     | Solution | First, find I |  so that you can determine r9. Then R |      |         |                |            | >       | r9.   |          |
| --- | -------- | ------------- | ------------------------------------- | ---- | ------- | -------------- | ---------- | ------- | ----- | -------- |
|     |          |               | E                                     |      |         |                | e          | in      | e     |          |
|     |          |               |                                       |      | R R     | (56 kV)(12 kV) |            |         |       |          |
|     |          |               |                                       |  R   | 1 2     |                |            | 9.88 kV |       |          |
|     |          |               |                                       | TH = |         | =              |            | =       |       |          |
|     |          |               |                                       |      | R 1 + R | 2 56 kV        | + 12 kV    |         |       |          |
|     |          |               |                                       |      | R       | 2              |            | 12 kV   |       |          |
|     |          |               |                                       |  V = |         | V              | =          |         | 10 V  | = 1.76 V |
|     |          |               |                                       | TH   | R       | R CC           | 56 kV      | 12 kV   |       |          |
|     |          |               |                                       |      | 1 +     | 2              |            | +       |       |          |
|     |          |               |                                       |      | a V     | Vb             | a1 .7 6  V | 0 .7    |   V b |          |
|     |          |               |                                       |      | TH      | - B E          |            | -       |       |          |
|     |          |               |                                       |  I = |         |                | =          |         | =     | 1.02 mA  |
|     |          |               |                                       | E    | R       | R b            | 1 .0  k V  | 3 9 .5  |   V   |          |
|     |          |               |                                       |      | E +     | TH DC          |            | +       |       |          |
>

284  ◆  BJT Amplifiers
|     | ▶ FIGURE 6–32 |     |     | V   |
| --- | ------------- | --- | --- | --- |
CC
+10 V
R C
R C 3
1 2.2 kV V
56 kV out
C 2 1 m  F
2N3904
R
1 m  F L
10 kV
C
1
V
in
R R
|     |     |     | 100 m  F | 2 E |
| --- | --- | --- | -------- | --- |
12 kV 1.0 kV
Therefore,
|     |     |               | 25 mV 25 mV |          |
| --- | --- | ------------- | ----------- | -------- |
|     |     | R in > r e 9= | =           | = 24.5 V |
I 1.02 mA
E
Calculate the voltage gain as follows:
|                 |                             |  R = R      |  R = 2.2 kV   10 kV | = 1.8 kV |
| --------------- | --------------------------- | ----------- | ------------------- | -------- |
|                 |                             | c C         | L                   |          |
|                 |                             | R           | 1.8 kV              |          |
|                 |                             |  A c        | 7= 737.5            |          |
|                 |                             | v =         | =                   |          |
|                 |                             | r9 e        | 24.5 V              |          |
|                 | Also, A > 1 and A           | > A = 73.5. |                     |          |
|                 | i                           | p v         |                     |          |
| Related Problem | Find A  in Figure 6–32 if b | =           | 50.                 |          |
|                 | v                           | DC          |                     |          |
Open the Multisim file EXM06-12 or the LT Spice file EXS06-12 in the Examples
folder on the website. Measure the voltage gain and compare with the calculated value.
SECTION 6–5  1. Can the same voltage gain be achieved with a common-base as with a common-
CHECKUP emitter amplifier?
2.  Does the common-base amplifier have a low or a high input resistance?
3.  What is the maximum current gain in a common-base amplifier?
4.  Does a common-base amplifier invert the input signal?
6–6   mulTisTAge Amplifiers
Two or more amplifiers can be connected in a cascaded arrangement with the output
of one amplifier driving the input of the next. Each amplifier in a cascaded arrange-
ment is known as a stage. The basic purpose of a multistage arrangement is to increase
the overall voltage gain. Although discrete multistage amplifiers are not as common as
they once were, a familiarization with this area provides insight into how circuits
affect each other when they are connected together.

Multistage Amplifiers  ◆  285
After completing this section, you should be able to
❑  Describe and analyze the operation of multistage amplifiers
❑  Determine the overall voltage gain of multistage amplifiers
◆ Express the voltage gain in decibels (dB)
❑  Discuss and analyze capacitively-coupled multistage amplifiers
◆ Describe loading effects  ◆ Determine the voltage gain of each stage in
a two-stage amplifier  ◆ Determine the overall voltage gain  ◆ Determine
the dc voltages
❑  Describe direct-coupled multistage amplifiers
Multistage Voltage Gain
The overall voltage gain, A9, of cascaded amplifiers, as shown in Figure 6–33, is the prod-
v
uct of the individual voltage gains.
|     |     |     | A9  | 5 A | A A v3NA |     |     |     |     |     | Equation 6–23 |
| --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- | ------------- |
|     |     |     |     | v   | v1 v2    | vn  |     |     |     |     |               |
where n is the number of stages.
V CC
| Input | A   | A   |     |     | A   |     |     | A   | Output |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- |
|       | v1  |     | v2  |     | v3  |     |     | vn  |        |     |     |
▲ FIGURE 6–33
Cascaded amplifiers. Each triangular symbol represents a separate amplifier.
Amplifier voltage gain is often expressed in decibels (dB) as follows:
|     |     |     |     | A     | 20 log A |     |     |     |     |     |               |
| --- | --- | --- | --- | ----- | -------- | --- | --- | --- | --- | --- | ------------- |
|     |     |     |     | v(dB) | 5        | v   |     |     |     |     | Equation 6–24 |
This is particularly useful in multistage systems because the overall voltage gain in dB is
the sum of the individual voltage gains in dB.
|     |     | A9    | = A |        | + A v2(dB) + | p   | +  A   |     |     |     |     |
| --- | --- | ----- | --- | ------ | ------------ | --- | ------ | --- | --- | --- | --- |
|     |     | v(dB) |     | v1(dB) |              |     | vn(dB) |     |     |     |     |
EXAMPLE 6–13 A certain cascaded amplifier arrangement has the following voltage gains: A 10,
v1 =
|     |     |     |     | A v2 = | 15, and A | v3 = | 20. What is the overall voltage gain? Also express each gain in  |     |     |     |     |
| --- | --- | --- | --- | ------ | --------- | ---- | ---------------------------------------------------------------- | --- | --- | --- | --- |
decibels (dB) and determine the total voltage gain in dB.
|     |     | Solution  |     |     |     |     |  A9 A      | A A (10)(15)(20) |     | 3000 |     |
| --- | --- | --------- | --- | --- | --- | --- | ---------- | ---------------- | --- | ---- | --- |
|     |     |           |     |     |     |     | v =        | v1 v2 v3 =       |     | =    |     |
|     |     |           |     |     |     |  A  | = 20 log10 | = 20.0 dB        |     |      |     |
v1(dB)
|     |     |     |     |     |     |  A  | 20 log15   | 23.5 dB   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---------- | --------- | --- | --- | --- |
|     |     |     |     |     |     |     | v2(dB) =   | =         |     |     |     |
|     |     |     |     |     |     |  A  | = 20 log20 | = 26.0 dB |     |     |     |
v3(dB)
|     |     |     |     |     |     |     |  A9 v(dB) = 20.0 dB | + 23.5 dB | + 26.0 dB | =   | 69.5 dB |
| --- | --- | --- | --- | --- | --- | --- | ------------------- | --------- | --------- | --- | ------- |

286  ◆  BJT Amplifiers
In a certain multistage amplifier, the individual stages have the following voltage
Related Problem
gains: A = 25, A = 5, and A = 12. What is the overall gain? Express each gain in
|     | v1  | v2  |     | v3  |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
dB and determine the total voltage gain in dB.
Capacitively Coupled Multistage Amplifier
For purposes of illustration, we will use the two-stage capacitively coupled amplifier in
Figure 6–34. Notice that both stages are identical common-emitter amplifiers with the
output of the first stage capacitively coupled to the input of the second stage. Capacitive
coupling prevents the dc bias of one stage from affecting that of the other but allows the
ac signal to pass without attenuation because X > 0 V at the frequency of operation.
C
| Notice, also, that the transistors are labeled Q |     |     |     |     |     |  and Q | .   |     |     |     |
| ------------------------------------------------ | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
1 2
V
CC
+10 V
|     |     | 1st stage |        |     |     |       | 2nd stage |     |     |     |
| --- | --- | --------- | ------ | --- | --- | ----- | --------- | --- | --- | --- |
|     |     | R         | R      |     |     | R     | R         |     |     |     |
|     |     | 1         | 3      |     |     |       | 5 7       |     |     |     |
|     |     | 47 kV     | 4.7 kV |     |     | 47 kV | 4.7 kV    |     |     |     |
C
5
V
|     | C   |     |     |     | C   |     |     |     |     | out |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | 1   |     |     |     | 3   |     |     |     |     |     |
1 m  F
| V   |        |       | Q      |                                                                                                        |              |        | Q   |     |     |     |
| --- | ------ | ----- | ------ | ------------------------------------------------------------------------------------------------------ | ------------ | ------ | --- | --- | --- | --- |
| in  |        |       | 1      |                                                                                                        |              |        | 2   |     |     |     |
|     | 1 m  F |       |        |                                                                                                        | 1 m  F       |        |     |     |     |     |
|     |        | R     | R      | C                                                                                                      |              | R      | R   |     | C   |     |
|     |        | 2     | 4      | 2                                                                                                      |              |        | 6 8 |     | 4   |     |
|     |        | 10 kV | 1.0 kV | 100 m   F                         1  0    k  V             1  . 0    k  V               1  0  0   m  F |              |        |     |     |     |     |
|     |        |       |        | b  = b                                                                                                 |  = 150 for Q |  and Q |     |     |     |     |
|     |        |       |        | DC ac                                                                                                  |              | 1      | 2   |     |     |     |
▲ FIGURE 6–34
A two-stage common-emitter amplifier.
Loading Effects  In determining the voltage gain of the first stage, you must consider the
loading effect of the second stage. Because the coupling capacitor C  effectively appears
3
as a short at the signal frequency, the total input resistance of the second stage presents an
ac load to the first stage.
Looking from the collector of Q , the two biasing resistors in the second stage, R  and
|     |     |     |     | 1   |     |     |     |     |     | 5   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
R 6 , appear in parallel with the input resistance at the base of Q 2 . In other words, the signal
at the collector of Q  “sees” R , R , R , and R  of the second stage all in parallel to ac
|     |     |     | 1   | 3 5 6 | in(base2) |     |     |     |     |     |
| --- | --- | --- | --- | ----- | --------- | --- | --- | --- | --- | --- |
ground. Thus, the effective ac collector resistance of Q  is the total of all these resistances
1
in parallel, as Figure 6–35 illustrates. The voltage gain of the first stage is reduced by the
loading of the second stage because the effective ac collector resistance of the first stage is
| less than the actual value of its collector resistor, R |     |     |     |                                              |     | 3 . Remember that A |     | v   | = R c r e 9. |     |
| ------------------------------------------------------- | --- | --- | --- | -------------------------------------------- | --- | ------------------- | --- | --- | ------------ | --- |
| Voltage Gain of the First Stage                         |     |     |     | The ac collector resistance of the first sta |     |                     |     |     | ge is        |     |
>
|     |     |     |     | R = R |    R   |  R    R     |     |     |     |     |
| --- | --- | --- | --- | ----- | ------ | ----------- | --- | --- | --- | --- |
|     |     |     |     | c1    | 3 5    | 6 in(base2) |     |     |     |     |
Remember that lowercase italic subscripts denote ac quantities such as for R.
|     |     |     |     |     | 7 7 | 7   |     |     | c   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
You can verify that I = 1.05 mA, r 9= 23.8V, and R = 3.57 kV. The effective
|     |     |     | E   |     | e   |     | in(base2) |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- | --- |
ac collector resistance of the first stage is as follows:
|     |     | R   | = 4.7 kV  |  47 kV  |  10 kV  |  3.57 kV | = 1.63 kV |     |     |     |
| --- | --- | --- | --------- | ------- | ------- | -------- | --------- | --- | --- | --- |
c1
|     |     |     |     | 7   | 7   | 7   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Multistage Amplifiers  ◆  287
◀ FIGURE 6–35
Input resistance of second stage
AC equivalent of first stage in Figure
|     | V   |     | Q   |     | 6–34, showing loading from second  |
| --- | --- | --- | --- | --- | ---------------------------------- |
|     | in  |     | 1   |     |                                    |
stage input resistance.
|     |     |     | R R          | R     | R          |
| --- | --- | --- | ------------ | ----- | ---------- |
|     |     |     | 3            | 5 6   | in(base 2) |
|     |     |     | 4.7 kV 47 kV | 10 kV | 3.57 kV    |
Therefore, the base-to-collector voltage gain of the first stage is
R 1.63 kV
c 1
|     | A = | =   | = 68.5 |     |     |
| --- | --- | --- | ------ | --- | --- |
|     | v1  | r 9 | 23.8 V |     |     |
e
This can also be expressed as A = 36.7 dB
v1
Voltage Gain of the Second Stage  The second stage has no load resistor, so the ac col-
lector resistance is R , and the gain is
7
R 4.7 kV
7
|     | A = | =   | = 197  |     |     |
| --- | --- | --- | ------ | --- | --- |
|     | v2  | r9  | 23.8 V |     |     |
e
In dB, this is expressed as A  = 45.9 dB.
v2
Compare this to the gain of the first stage, and notice how much the loading from the
second stage reduced the gain.
Overall Voltage Gain  The overall amplifier gain with no load on the output is
|     | A9 = A A | = (68.5)(197) | > 13,495 |     |     |
| --- | -------- | ------------- | -------- | --- | --- |
|     | v v1     | v2            |          |     |     |
If an input signal of 100 mV, for example, is applied to the first stage and if there is no
attenuation in the input base circuit due to the source resistance, an output from the sec-
ond stage of (100 mV)(13,495) > 1.35 V will result. The overall voltage gain can be ex-
pressed in dB as follows:
|     | A9 = 20 log (13,495) |     | = 82.6 dB |     |     |
| --- | -------------------- | --- | --------- | --- | --- |
v(dB)
Notice that the overall gain is also the sum of the two stages: 36.7 dB + 45.9 dB = 82.6 dB.
You can also view the amplifier as two identical gain stages separated by an attenuation
network composed of a resistive divider. The unloaded gain of each stage (197) is used for
the amplifiers and loading effects between stages are treated separately; these resistances
form a voltage divider. The divider resistances are the source resistance of Q  which is the
1
collector resistor (R ) and the input resistance of Q , which is composed of R    R    R .
| 3   |     |     | 2   | 5 6 | in(base) |
| --- | --- | --- | --- | --- | -------- |
A simplified view of the amplifier is drawn in Figure 6–36.
|     |     |     |     | 7 7 |     |
| --- | --- | --- | --- | --- | --- |
Applying the voltage divider rule to the attenuation network:
2.49 kV
|     | Gain =  |     | = 0.346  |     |     |
| --- | ------- | --- | -------- | --- | --- |
|     | 2.49 kV |     | + 4.7 kV |     |     |
Expressed in dB, the attenuation network has a gain of –9.22 dB.
|     |           |     | Attenuation network |           | ◀ FIGURE 6–36                        |
| --- | --------- | --- | ------------------- | --------- | ------------------------------------ |
|     | A         |     |                     | A         |                                      |
|     | v1= 197   |     | A = –9.22 dB        | v2= 197   |                                      |
|     | = 45.9 dB |     |                     | = 45.9 dB | Simplifying the two-stage amplifier  |
|     |           |     | R                   |           | shown in Figure 6–34.                |
3
| V   | Q   |     |     | Q   | V   |
| --- | --- | --- | --- | --- | --- |
| in  | 1   |     |     | 2   | out |
4.7 kV
|     |     |     | R  ||R 5 6 ||R in(bace2) |     |     |
| --- | --- | --- | ------------------------ | --- | --- |
2.49 kV

288  ◆  BJT Amplifiers
Thus the overall gain is (197)(0.346)(197) = 13,428 (difference is due to round off).
Expressed in dB, the overall gain is the sum of the three parts: 45.9 dB - 9.22 dB +
45.9 dB = 82.6 dB.
DC Voltages in the Capacitively Coupled Multistage Amplifier  Since both stages in
Figure 6–34 are identical, the dc voltages for Q  and Q  are the same. Since b R W R
|         |                               |       | 1      | 2    | DC 4 2 |
| ------- | ----------------------------- | ----- | ------ | ---- | ------ |
| and b R | R , the dc base voltage for Q |       |  and Q |  is  |        |
| DC 8    | W 6                           |       | 1      | 2    |        |
|         |                               | R     | 10 kV  |      |        |
|         | V                             | 2     | V      | 10 V | 1.75 V |
|         | B >                           |       | CC =   |      | =      |
|         |                               | R + R | 57 kV  |      |        |
1 2
|     |     | a   | b a | b   |     |
| --- | --- | --- | --- | --- | --- |
The dc emitter and collector voltages are as follows:
|     |  V = V | - 0.7 V = | 1.05 V |     |     |
| --- | ------ | --------- | ------ | --- | --- |
E B
|     | V           | 1.05 V      |                          |     |          |
| --- | ----------- | ----------- | ------------------------ | --- | -------- |
|     |  I E        |             | 1.05 mA                  |     |          |
|     | E =         | =           | =                        |     |          |
|     | R 4         | 1.0 kV      |                          |     |          |
|     |  I C > I E  | = 1.05 mA   |                          |     |          |
|     |  V C = V CC | - I C R 3 = | 10 V - (1.05 mA)(4.7 kV) |     | = 5.07 V |
direct-Coupled Multistage Amplifiers
A basic two-stage, direct-coupled amplifier is shown in Figure 6–37. Notice that there are
no coupling or bypass capacitors in this circuit. The dc collector voltage of the first stage
provides the base-bias voltage for the second stage. Because of the direct coupling, this
type of amplifier has a better low-frequency response than the capacitively coupled type
in which the reactance of coupling and bypass capacitors at very low frequencies may be-
come excessive. The increased reactance of capacitors at lower frequencies produces gain
reduction in capacitively coupled amplifiers.
Direct-coupled amplifiers can be used to amplify low frequencies all the way down to dc
(0 Hz) without loss of voltage gain because there are no capacitive reactances in the circuit.
The disadvantage of direct-coupled amplifiers, on the other hand, is that small changes in the
dc bias voltages from temperature effects or power-supply variation are amplified by the suc-
ceeding stages, which can result in a significant drift in the dc levels throughout the circuit.
| ▶ FIGURE 6–37 |     |     |     | +V  |     |
| ------------- | --- | --- | --- | --- | --- |
CC
A basic two-stage direct-coupled
amplifier.
|     |     |     | R   | R   | R   |
| --- | --- | --- | --- | --- | --- |
|     |     |     | 1   | 3   | 5   |
V
out
|     |     |     | V in | Q 1 | Q 2 |
| --- | --- | --- | ---- | --- | --- |
|     |     |     | R    | R   | R   |
|     |     |     | 2    | 4   | 6   |
SECTION 6–6  1.  What does the term stage mean?
CHECKUP 2.  How is the overall voltage gain of a multistage amplifier determined?
3.  Express a voltage gain of 500 in dB.
4.  Discuss a disadvantage of a capacitively coupled amplifier.

The Differential Amplifier ◆ 289
6–7 The differenTiAl Amplifier
A differential amplifier is an amplifier that produces outputs that are a function of the
difference between two input voltages. The differential amplifier has two basic modes
of operation: differential (in which the two inputs are different) and common mode (in
which the two inputs are the same). The differential amplifier is important in opera-
tional amplifiers, which are covered beginning in Chapter 12.
After completing this section, you should be able to
❑ Describe the differential amplifier and its operation
❑ Discuss the basic operation
◆ Calculate dc currents and voltages
❑ Discuss the modes of signal operation
◆ Describe single-ended differential input operation ◆ Describe double-ended
differential input operation ◆ Determine common-mode operation
❑ Define and determine the common-mode rejection ratio (CMRR)
Basic Operation
A basic differential amplifier (diff-amp) circuit is shown in Figure 6–38. Notice that the
differential amplifier has two inputs and two outputs.
+V ◀ FIGURE 6–38
CC
Basic differential amplifier.
R R
C1 C2
Output 1 Output 2
Input 1 Input 2
Q Q
1 2
R
E
–V
EE
The following discussion is in relation to Figure 6–39 and consists of a basic dc analysis
of the diff-amp’s operation. First, when both inputs are grounded (0 V), the emitters are
at -0.7 V, as indicated in Figure 6–39(a). It is assumed that the transistors are identically
matched by careful process control during manufacturing so that their dc emitter currents
are the same when there is no input signal. Thus,
I E1 = I E2
Since both emitter currents combine through R ,
E
I
I E1 = I E2 = 2
RE
where
I RE = V E - R V EE
E

290  ◆  BJT Amplifiers
|     |     | Based on the approximation that I |     |     | > I , |     |     |     |     |
| --- | --- | --------------------------------- | --- | --- | ----- | --- | --- | --- | --- |
C E
I
RE
I = I >
C1 C2
2
Since both collector currents and both collector resistors are equal (when the input voltage
is zero),
|     |     |     |     | V   | = V = | V - I | R   |     |     |
| --- | --- | --- | --- | --- | ----- | ----- | --- | --- | --- |
|     |     |     |     | C1  | C2    | CC C1 | C1  |     |     |
This condition is illustrated in Figure 6–39(a).
Next, input 2 is left grounded, and a positive bias voltage is applied to input 1, as shown
in Figure 6–39(b). The positive voltage on the base of Q  increases I  and raises the emit-
|     |     |     |     |     |     |     | 1 C1 |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- |
ter voltage to
V = V - 0.7 V
E B
This action reduces the forward bias (V ) of Q  because its base is held at 0 V (ground),
BE 2
thus causing I  to decrease. The net result is that the increase in I  causes a decrease in
|     |     |                           | C2  |                          |     |                | C1  |     |     |
| --- | --- | ------------------------- | --- | ------------------------ | --- | -------------- | --- | --- | --- |
|     |     | V , and the decrease in I |     |  causes an increase in V |     |                |     |     |     |
|     |     | C1                        |     | C2                       |     | C2 , as shown. |     |     |     |
Finally, input 1 is grounded and a positive bias voltage is applied to input 2, as shown in
Figure 6–39(c). The positive bias voltage causes Q  to conduct more, thus increasing I .
|      |      |           |      |      |      | 2    |           |     | C2   |
| ---- | ---- | --------- | ---- | ---- | ---- | ---- | --------- | --- | ---- |
|      |      | +V        |      |      |      |      | +V        |     |      |
|      |      | CC        |      |      |      |      | CC        |     |      |
|      |      | I C1 I C2 |      |      |      |      | I C1 I C2 |     |      |
|      |      | R         | R    |      |      |      | R         | R   |      |
| V C1 |      | C1        | C2   | V C2 | V C1 |      | C1        | C2  | V C2 |
| –    | + 1  |           | 2    | + –  | –    | + 1  |           | 2   | + –  |
|      |      | Q 1 Q     | 2    |      |      | +V B | Q 1 Q 2   |     |      |
|      | 1    |           | 2    |      |      | 1    |           | 2   |      |
|      |      |           |      |      |      |      | V – 0.7 V |     |      |
|      |      | –0.7 V    |      |      |      |      | B         |     |      |
|      | I E1 |           | I E2 |      |      |      |           |     |      |
|      |      | R         |      |      |      |      | R         |     |      |
|      |      |           | E    |      |      |      | E         |     |      |
|      |      | –V        |      |      |      |      | –V        |     |      |
|      |      | EE        |      |      |      |      | EE        |     |      |
(a) Both inputs grounded (b) Bias voltage on input 1 with input 2 grounded
+V
CC
|     |     |     |     | I I   |     |     |     |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
|     |     |     |     | C1 C2 |     |     |     |     |     |
|     |     |     |     | R     | R   |     |     |     |     |
|     |     |     | V   | C1    | C2  | V   |     |     |     |
|     |     |     | C1  |       |     | C2  |     |     |     |
|     |     |     | – + |       |     | +   | –   |     |     |
|     |     |     |     | 1     |     | 2   |     |     |     |
|     |     |     |     | Q Q   |     | +V  |     |     |     |
|     |     |     |     | 1 2   |     | B   |     |     |     |
|     |     |     |     | 1     |     | 2   |     |     |     |
V – 0.7 V
B
R
E
–V
EE
(c) Bias voltage on input 2 with input 1 grounded
▲ FIGURE 6–39
Basic operation of a differential amplifier (ground is zero volts) showing relative changes in voltages.

The Differential Amplifier ◆ 291
Also, the emitter voltage is raised. This reduces the forward bias of Q , since its base is
1
held at ground, and causes I to decrease. The result is that the increase in I produces a
C1 C2
decrease in V , and the decrease in I causes V to increase, as shown.
C2 C1 C1
Modes of Signal Operation
Single-Ended Differential Input When a diff-amp is operated with this input configura-
tion, one input is grounded and the signal voltage is applied only to the other input, as shown
in Figure 6–40. In the case where the signal voltage is applied to input 1 as in part (a), an
inverted, amplified signal voltage appears at output 1 as shown. Also, a signal voltage appears
in phase at the emitter of Q . Since the emitters of Q and Q are common, the emitter signal
1 1 2
becomes an input to Q , which functions as a common-base amplifier. The signal is amplified
2
by Q and appears, noninverted, at output 2. This action is illustrated in part (a).
2
+V ◀ FIGURE 6–40
CC
Single-ended differential input
operation.
R R
C1 C2
1 2
V V
out1 out2
Q Q
1 2
1 2
V
in1
R
E
–V EE V e
(a)
+V
CC
R R
C1 C2
1 2
V V
out1 out2
Q Q
1 2
1 2
V
in2
R
E
V e –V EE
(b)
In the case where the signal is applied to input 2 with input 1 grounded, as in Figure
6–40(b), an inverted, amplified signal voltage appears at output 2. In this situation, Q acts
1
as a common-base amplifier, and a noninverted, amplified signal appears at output 1.
Double-Ended Differential Inputs In this input configuration, two opposite-polarity
(out-of-phase) signals are applied to the inputs, as shown in Figure 6–41(a). Each input
affects the outputs, as you will see in the following discussion.
Figure 6–41(b) shows the output signals due to the signal on input 1 acting alone as a
single-ended input. Figure 6–41(c) on page 292 shows the output signals due to the signal
on input 2 acting alone as a single-ended input. Notice in parts (b) and (c) that the signals
on output 1 are of the same polarity. The same is also true for output 2. By applying the
superposition theorem and summing both output 1 signals and both output 2 signals, you
get the total output signals, as shown in Figure 6–41(d).

292  ◆  BJT Amplifiers
|                                           |     |      | +V  |      |     |                      |      |        | +V    |     |      |
| ----------------------------------------- | --- | ---- | --- | ---- | --- | -------------------- | ---- | ------ | ----- | --- | ---- |
|                                           |     |      | CC  |      |     |                      |      |        | CC    |     |      |
|                                           |     |      |     |      |     |                      | V    |        |       |     | V    |
|                                           |     |      | R   | R    |     |                      | p    |        | R     | R   | p    |
|                                           |     |      | C1  | C2   |     |                      |      |        | C1    | C2  |      |
|                                           |     | 1    |     | 2    |     |                      |      | 1      |       | 2   |      |
|                                           |     |      |     |      |     |                      |      | V      |       | V   |      |
|                                           |     |      |     |      |     |                      |      | out1   |       |     | out2 |
|                                           |     |      | Q Q |      |     |                      |      |        | Q Q   |     |      |
|                                           |     | 1    | 1   | 2 2  |     |                      |      | 1      | 1     | 2 2 |      |
|                                           |     | V    |     | V    |     |                      |      | V      |       |     |      |
|                                           |     | in1  |     | in2  |     |                      |      | in1    |       |     |      |
|                                           |     |      |     | R E  |     |                      |      |        | R     | E   |      |
|                                           |     |      | –V  |      |     |                      |      |        | –V    |     |      |
|                                           |     |      | EE  |      |     |                      |      |        | EE    |     |      |
| (a) Di�erential inputs (180 out of phase) |     |      |     |      |     | (b) Outputs due to V |      | in1    |       |     |      |
|                                           |     |      | +V  |      |     |                      |      |        | +V    |     |      |
|                                           |     |      | CC  |      |     |                      | 2V p |        | CC    |     | 2V p |
|                                           | V   |      |     |      | V   |                      |      |        |       |     |      |
|                                           | p   |      | R   | R    | p   |                      |      |        | R     | R   |      |
|                                           |     |      | C1  | C2   |     |                      |      |        | C1    | C2  |      |
|                                           |     |      |     |      |     |                      |      | V      |       | V   |      |
|                                           |     | 1    |     | 2    |     |                      |      | out1 1 |       | 2   | out2 |
|                                           |     | V    |     | V    |     |                      |      |        |       |     |      |
|                                           |     | out1 |     | out2 |     |                      |      |        |       |     |      |
|                                           |     |      | Q 1 | Q 2  |     |                      |      |        | Q 1 Q | 2   |      |
|                                           |     | 1    |     | 2    |     |                      |      | 1      |       | 2   |      |
|                                           |     |      |     | V    |     |                      |      | V      |       | V   |      |
|                                           |     |      |     | in2  |     |                      |      |        | in1   | in2 |      |
|                                           |     |      |     | R    |     |                      |      |        |       | R   |      |
|                                           |     |      |     | E    |     |                      |      |        |       | E   |      |
|                                           |     |      | –V  |      |     |                      |      |        | –V    |     |      |
|                                           |     |      | EE  |      |     |                      |      |        | EE    |     |      |
| (c) Outputs due to V                      |     |      |     |      |     | (d) Total outputs    |      |        |       |     |      |
in2
▲ FIGURE 6–41
Double-ended differential operation.
Common-Mode Inputs  One of the most important aspects of the operation of a diff-amp
can be seen by considering the common-mode condition where two signal voltages of the
same phase, frequency, and amplitude are applied to the two inputs, as shown in Figure
6–42(a). Again, by considering each input signal as acting alone, you can understand the
basic operation.
Figure 6–42(b) shows the output signals due to the signal on only input 1, and Figure
6–42(c) shows the output signals due to the signal on only input 2. Notice that the corre-
sponding signals on output 1 are of the opposite polarity, and so are the ones on output 2.
When the input signals are applied to both inputs, the outputs are superimposed and they
cancel, resulting in a zero output voltage, as shown in Figure 6–42(d).
This action is called common-mode rejection. Its importance lies in the situation where
an unwanted signal appears commonly on both diff-amp inputs. Common-mode rejec-
tion means that this unwanted signal will not appear on the outputs and distort the desired
signal. Common-mode signals (noise) generally are the result of the pick-up of radiated
energy on the input lines from adjacent lines, the 60 Hz power line, or other sources.
Common-Mode Rejection Ratio
Desired signals appear on only one input or with opposite polarities on both input lines.
These desired signals are amplified and appear on the outputs as previously discussed.
Unwanted signals (noise) appearing with the same polarity on both input lines are essen-
tially cancelled by the diff-amp and do not appear on the outputs. The measure of an ampli-
fier’s ability to reject common-mode signals is a parameter called the CMRR (common-
mode rejection ratio).

The Differential Amplifier  ◆  293
|     |     | +V    |     |     | +V    |
| --- | --- | ----- | --- | --- | ----- |
|     |     | CC    |     |     | CC    |
|     | R   | R     |     | R   | R     |
|     |     | C1 C2 |     |     | C1 C2 |
|     | 1   | 2     |     | 1   | 2     |
|     |     |       |     | V   | V     |
out1 out2
|     |     | Q Q   |     |     | Q Q   |
| --- | --- | ----- | --- | --- | ----- |
|     | 1   | 1 2 2 |     | 1   | 1 2 2 |
V
|                                   | V      | V       |                      | in1    |         |
| --------------------------------- | ------ | ------- | -------------------- | ------ | ------- |
|                                   | in1    | in2     |                      |        |         |
|                                   |        | R E     |                      |        | R E     |
|                                   |        | –V      |                      |        | –V      |
|                                   |        | EE      |                      |        | EE      |
| (a) Common-mode inputs (in phase) |        |         | (b) Outputs due to V | in1    |         |
|                                   |        | +V CC   |                      |        | +V CC   |
|                                   | R      | C1 R C2 |                      | R      | C1 R C2 |
|                                   | 1      | 2       |                      | 1      | 2       |
|                                   | V out1 | V out2  |                      | V out1 | V out2  |
|                                   | Q      | Q       |                      | Q      | Q       |
|                                   |        | 1 2     |                      |        | 1 2     |
|                                   | 1      | 2       |                      | 1      | 2       |
|                                   |        | V       |                      | V in1  | V in2   |
in2
|     |     | R   |     |     | R   |
| --- | --- | --- | --- | --- | --- |
|     |     | E   |     |     | E   |
|     |     | –V  |     |     | –V  |
|     |     | EE  |     |     | EE  |
(c) Outputs due to V (d) Outputs due to V  and V  cancel because they are equal in amplitude but
|     | in2 |     |     | in1 in2 |     |
| --- | --- | --- | --- | ------- | --- |
      opposite in phase. The resulting outputs are 0 V ac.
▲ FIGURE 6–42
Common-mode operation of a differential amplifier.
Ideally, a diff-amp provides a very high gain for desired signals (single-ended or differ-
ential) and zero gain for common-mode signals. Practical diff-amps, however, do exhibit a
very small common-mode gain (usually much less than 1), while providing a high differen-
tial voltage gain (usually several thousand). The higher the differential gain with respect to
the common-mode gain, the better the performance of the diff-amp in terms of rejection of
common-mode signals. This suggests that a good measure of the diff-amp’s performance in
rejecting unwanted common-mode signals is the ratio of the differential voltage gain A  to
v(d)
| the common-mode gain, A |     | . This ratio is the common-mode rejection ratio, CMRR. |     |     |     |
| ----------------------- | --- | ------------------------------------------------------ | --- | --- | --- |
cm
A
v(d)
|     |     | CMRR 5 |     |     | Equation 6–25 |
| --- | --- | ------ | --- | --- | ------------- |
A
cm
The higher the CMRR, the better. A very high value of CMRR means that the differen-
| tial gain A |  is high and the common-mode gain A |     |  is low. |     |     |
| ----------- | ----------------------------------- | --- | -------- | --- | --- |
|             | v(d)                                |     | cm       |     |     |
The CMRR is often expressed in decibels (dB) as
A
v(d)
|     |     | CMRR 5 20 log |     |     | Equation 6–26 |
| --- | --- | ------------- | --- | --- | ------------- |
A
cm
a b
EXAMPLE 6–14 A certain diff-amp has a differential voltage gain of 2000 and a common-mode gain of
0.2. Determine the CMRR and express it in decibels.

294 ◆ BJT Amplifiers
Solution A v(d) = 2000, and A cm = 0.2. Therefore,
A v(d) 2000
CMRR = = = 10,000
A 0.2
cm
Expressed in decibels,
CMRR = 20 log (10,000) = 80 dB
Related Problem Determine the CMRR and express it in decibels for an amplifier with a differential
voltage gain of 8500 and a common-mode gain of 0.25.
A CMRR of 10,000 means that the desired input signal (differential) is amplified 10,000
times more than the unwanted noise (common-mode). For example, if the amplitudes of
the differential input signal and the common-mode noise are equal, the desired signal will
appear on the output 10,000 times greater in amplitude than the noise. Thus, the noise or
interference has been essentially eliminated.
SECTION 6–7 1. Distinguish between double-ended and single-ended differential inputs.
CHECKUP
2. Define common-mode rejection.
3. For a given value of differential gain, does a higher CMRR result in a higher or lower
common-mode gain?
4. What is the difference between a common-mode signal and a differential signal?
6–8 TrOuBleshOOTing
In working with any circuit, you must first know how it is supposed to work before
you can troubleshoot it for a failure. The two-stage capacitively coupled amplifier dis-
cussed in Section 6–6 is used to illustrate a typical troubleshooting procedure.
After completing this section, you should be able to
❑ Troubleshoot amplifier circuits
❑ Discuss a troubleshooting procedure
◆ Describe the analysis phase ◆ Describe the planning phase ◆ Describe the
measurement phase
When you are faced with having to troubleshoot a circuit, the first thing you need is a
schematic with the proper dc and signal voltages labeled. You must know what the correct
voltages in the circuit should be before you can identify an incorrect voltage. Schematics
of some circuits are available with voltages indicated at certain points. If this is not the
case, you must use your knowledge of the circuit operation to determine the correct volt-
ages. Figure 6–43 is the schematic for the two-stage amplifier that was analyzed in Section
6–6. The correct voltages are indicated at each point.
Troubleshooting Procedure
The analysis, planning, and measurement approach to troubleshooting, discussed in
Chapter 2, will be used.

Troubleshooting  ◆  295
100 m  V rms 100  m V rms 6.85 mV rms 6.85 mV rms 1.35 V rms 1.35 V rms
| 0 V dc |     | 1.75 V dc | 5.07 V dc |     |     | 1.75 V dc |     | 5.07 V dc | 0 V dc |     |
| ------ | --- | --------- | --------- | --- | --- | --------- | --- | --------- | ------ | --- |
+10 V
|     |     | R 1   | R 3    |     |     | R 5   | R 7    |     |     |     |
| --- | --- | ----- | ------ | --- | --- | ----- | ------ | --- | --- | --- |
|     |     | 47 kV | 4.7 kV |     |     | 47 kV | 4.7 kV |     |     |     |
C
5
V
|      | C 1    |       |        |                                                                                                       | C 3    |     |     |     |        | out |
| ---- | ------ | ----- | ------ | ----------------------------------------------------------------------------------------------------- | ------ | --- | --- | --- | ------ | --- |
|      |        |       | Q      |                                                                                                       |        |     | Q   |     | 1 m  F |     |
| V in |        |       | 1      |                                                                                                       |        |     | 2   |     |        |     |
|      | 1 m  F |       |        |                                                                                                       | 1 m  F |     |     |     |        |     |
|      |        | R     | R      | C                                                                                                     |        | R   | R   | C   |        |     |
|      |        | 2     | 4      | 2                                                                                                     |        | 6   | 8   | 4   |        |     |
|      |        | 10 kV | 1.0 kV | 100 m   F                      1  0    k  V             1  . 0     k  V               1  0  0     m F |        |     |     |     |        |     |
▲ FIGURE 6–43
A two-stage common-emitter amplifier with correct voltages indicated. Both transistors have dc and
ac betas of 150. Different values of b will produce slightly different results.
Analysis It has been found that there is no output voltage, V . You have also determined
out
that the circuit did work properly and then failed. A visual check of the circuit board or
assembly for obvious problems such as broken or poor connections, solder splashes, wire
clippings, or burned components turns up nothing. You conclude that the problem is most
likely a faulty component in the amplifier circuit or an open connection. Also, the dc supply
voltage may not be correct or may be missing.
Planning You decide to use a DMM to check the dc levels and an oscilloscope to check
the ac signals at certain test points. A function generator with the signal attenuated by a
voltage divider to 100 (micro)V will be used to apply a test signal to the input. Also, you
decide to apply the half-splitting method to trace the voltages in the circuit and use an in-
circuit transistor tester if a transistor is suspected of being faulty.
To determine the faulty component in a multistage amplifier, use the gen-
Measurement
eral five-step troubleshooting procedure which is illustrated as follows.
Step 1: Perform a power check. Assume the dc supply voltage is correct as indicated
in Figure 6–44.
Step 2: Check the input and output voltages. Assume the measurements indicate that
the input signal voltage is correct. However, there is no output signal voltage
or the output signal voltage is much less than it should be, as shown by the
diagram in Figure 6–44.
|                      |     |     |     |     |                  |     |     | Much less than normal |     | ◀ FIGURE 6–44 |
| -------------------- | --- | --- | --- | --- | ---------------- | --- | --- | --------------------- | --- | ------------- |
| Input signal present |     |     |     |     | No output signal |     |     | signal voltage        |     |               |
Initial check of a faulty two-stage
Power is on
amplifier.
|     |     | V   |     | V   |     |     | or  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
CC
|     |     | Stage 1 |     | Stage 2 |     |     |     |     |     |     |
| --- | --- | ------- | --- | ------- | --- | --- | --- | --- | --- | --- |

296 ◆ BJT Amplifiers
Step 3: Apply the half-splitting method of signal tracing. Check the voltages at the out-
put of the first stage. No signal voltage or a much less than normal signal volt-
age indicates that the problem is probably in the first stage (an incorrect load
could be the problem). An incorrect dc voltage also indicates a first-stage prob-
lem. If the signal voltage and the dc voltage are correct at the output of the first
stage, the problem is in the second stage. After this check, you have narrowed
the problem to one of the two stages. This step is illustrated in Figure 6–45.
Correct signal
Screen indicates a
fault in Stage 2.
V
CC
Input signal present Stage 1 Stage 2
Either screen indicates
or
a fault in Stage 1.
No signal or incorrect Much less than normal
dc voltage signal voltage
▲ FIGURE 6–45
Half-splitting signal tracing isolates the faulty stage.
Step 4: Apply fault analysis. Focus on the faulty stage and determine the component
failure that can produce the incorrect output.
Symptom: DC voltages incorrect.
Likely faults: A failure of any resistor or the transistor will produce an incor-
rect dc bias voltage. A leaky bypass or coupling capacitor will also affect the
dc bias voltages. Further measurements in the stage are necessary to isolate the
faulty component.
Incorrect ac voltages and the most likely fault(s) are illustrated in Figure 6–46
as follows:
(a) Symptom 1: Signal voltage at output missing; dc voltage correct.
Symptom 2: Signal voltage at base missing; dc voltage correct.
Likely fault: Input coupling capacitor open. This prevents the signal from
getting to the base.
(b) Symptom: Correct signal at base but no output signal.
Likely fault: Transistor base open.
(c) Symptom: Signal voltage at output much less than normal; dc voltage
correct.
Likely fault: Bypass capacitor open.
Step 5: Replace or repair. With the power turned off, replace the defective component
or repair the defective connection. Turn on the power, and check for proper
operation.

Troubleshooting ◆ 297
No signal No signal Correct signal No signal
V V
CC CC
Verified signal Faulty Verified signal Faulty
present stage present stage
C OPEN DC voltages correct Base DC voltages correct
OPEN
(a) Coupling capacitor open (b) Transistor base open
Much less than normal
signal voltage
V
CC
Verified signal Faulty
present stage
Bypass C
OPEN
(c) Bypass capacitor open
▲ FIGURE 6–46
Troubleshooting a faulty stage.
EXAMPLE 6–15 The two-stage amplifier in Figure 6–43 has malfunctioned such that there is no output
signal with a verified input. Specify the step-by-step troubleshooting procedure for an
assumed fault.
Solution Assume there are no visual or other indications of a problem such as a charred resis-
tor, solder splash, wire clipping, broken connection, or extremely hot component. The
troubleshooting procedure for a certain fault scenario is as follows:
Step 1: There is power to the circuit as indicated by a correct V measurement.
CC
Step 2: There is a verified input signal voltage, but no output signal voltage is
measured.
Step 3: The signal voltage and the dc voltage at the collector of Q are correct. This
1
means that the problem is in the second stage or the coupling capacitor C
3
between the stages.
Step 4: The correct signal voltage and dc bias voltage are measured at the base of Q .
2
This eliminates the possibility of a fault in C or the second stage bias circuit.
3
The collector of Q is at 10 V and there is no signal voltage. This measure-
2
ment, made directly on the transistor collector, indicates that either the col-
lector is shorted to V or the transistor is internally open. It is unlikely that
CC
the collector resistor R is shorted but to verify, turn off the power and use an
7
ohmmeter to check.
The possibility of a short is eliminated by the ohmmeter check. The other
possible faults are (a) transistor Q internally open or (b) emitter resistor or
2

298 ◆ BJT Amplifiers
connection open. Use a transistor tester and/or ohmmeter to check each of
these possible faults with power off.
Step 5: Replace the faulty component or repair open connection and retest the circuit
for proper operation.
Related Problem Determine the possible fault(s) if, in Step 4, you find no signal voltage at the base of
Q but the dc voltage is correct.
2
Multisim Troubleshooting Exercises
These file circuits are in the Troubleshooting Exercises folder on the website. Open each
file and determine if the circuit is working properly. If it is not working properly, determine
the fault.
1. Multisim file TSM06-01
2. Multisim file TSM06-02
3. Multisim file TSM06-03
4. Multisim file TSM06-04
5. Multisim file TSM06-05
SECTION 6–8 1. If C in Figure 6–43 were open, how would the output signal be affected? How would
4
CHECKUP the dc level at the collector of Q be affected?
2
2. If R in Figure 6–43 were open, how would the output signal be affected?
5
3. If the coupling capacitor C in Figure 6–43 shorted out, would any of the dc voltages
3
in the amplifier be changed? If so, which ones?
Device Application: Audio Preamplifier for PA System
An audio preamplifier is to be developed for use in a small portable public address (PA)
system. The preamplifier will have a microphone input, and its output will drive a power
amplifier to be developed in Chapter 7. A block diagram of the complete PA system is
shown in Figure 6–47(a), and its physical configuration is shown in part (b). The dc sup-
ply voltages are provided by a battery pack or by an electronic power supply.
The Circuit
A two-stage audio voltage preamplifier is shown in Figure 6–48. The first stage is a
common-emitter pnp with voltage-divider bias, and the second stage is a common-emitter
npn with voltage-divider bias. It has been decided that the amplifier should operate from
30 V dc to get a large enough signal voltage swing to provide a maximum of 6 W to the
speaker. Because small IC regulators such as the 78xx and 79xx series are not available

Device Application: Audio Preamplifier for PA System  ◆  299
Microphone
DC power supply
Speaker
Audio preamp Power amplifier
(a) PA system block diagram (b) Physical configuration
▲ FIGURE 6–47
The public address system.
V
CC
+15 V
C
R 3 2
10   mF
33 kV R 8
| R        | R        |     |
| -------- | -------- | --- |
| 1        | 6 6.8 kV | C   |
| 330 kV R | 47 kV    | 5   |
4
1.0 kV V
| C   | C   | out     |
| --- | --- | ------- |
| 1   | 3   |         |
| Q 1 | Q 2 | 10 m  F |
V in
2N3906  2N3904
| 10   mF | 10   mF |     |
| ------- | ------- | --- |
R
9
| R        | R 130 V |     |
| -------- | ------- | --- |
| 2        | 7       |     |
| 330 kV R | 22 kV   |     |
5
22 kV R
10
5 kV C 4
100 mF
| V EE b DC |  = 200 |     |
| --------- | ------ | --- |
–15 V
▲ FIGURE 6–48
Two-stage voltage preamplifier.
above 24 V, dual {15 V dc supplies are used in this particular system instead of a single
supply. The operation is essentially the same as if a single +30 V dc source had been used.
The potentiometer at the output provides gain adjustment for volume control. The input
to the first stage is from the microphone, and the output of the second stage will drive a
power amplifier to be developed in Chapter 7. The power amplifier will drive the speaker.
The preamp is to operate with a peak input signal range of from 25 mV to 50 mV. The
minimum range of voltage gain adjustment is from 90 to 170.
1. Calculate the theoretical voltage gain of the first stage when the second stage is
set for maximum gain.
2. Calculate the theoretical maximum voltage gain of the second stage.
3. Determine the overall theoretical voltage gain.
4. Calculate the circuit power dissipation with no signal (quiescent).

300 ◆ BJT Amplifiers
Simulation
The preamp is simulated with a peak input signal of 45 mV using Multisim. The results
are shown in Figure 6–49.
5. Determine the voltage gain of the simulated circuit based on the voltage measure-
ments.
6. Compare the measured voltage gain with the calculated voltage gain.
(a) Circuit screen
(b) Input signal (yellow) and output signal (blue)
▲ FIGURE 6–49
Preamp input and output signals.

Device Application: Audio Preamplifier for PA System ◆ 301
Simulate the preamp circuit using your Multisim or LT Spice software. Observe the
operation with the virtual oscilloscope.
Prototyping and Testing*
Now that the circuit has been simulated, the prototype circuit is constructed and tested.
After the circuit is successfully tested on a protoboard, it is ready to be finalized on a
printed circuit board.
Lab Experiment
To build and test a similar circuit, go to Experiment 6 in your lab manual (Laboratory
Exercises for Electronic Devices by David Buchla and Steven Wetterling).
Circuit Board
The preamp is implemented on a printed circuit board as shown in Figure 6–50.
7. Check the printed circuit board and verify that it agrees with the schematic in
Figure 6–48. The volume control potentiometer is mounted off the PC board for
easy access.
8. Label each input and output pin according to function.
▲ FIGURE 6–50
Preamp circuit board.
Troubleshooting
Two preamp circuit boards have failed the production test. You will troubleshoot the
boards based on the scope measurements shown in Figure 6–51.
9. List possible faults for board 1.
10. List possible faults for board 2.
* An example of a combined software/hardware approach to simulating and prototyping a circuit is NI
ELVIS (National Instrument Educational Laboratory Virtual Instrumentation Suite), which combines
Multisim software with actual prototyping hardware.

302 ◆ BJT Amplifiers
–15 V +15 V
45 mV peak
input signal
Gain
adjustment
potentiometer
(a) Test result for board 1
–15 V +15 V
45 mV peak
input signal
Gain
adjustment
potentiometer
(b) Test result for board 2
▲ FIGURE 6–51
Test of two faulty preamp boards.

Summary of the Common-Emitter Amplifier  ◆  303
SUMMARY OF THE COMMON-EMITTER AMPLIFIER
CIRCUIT WITH VOLTAGE-DIVIDER BIAS
|     | +V  |     | ■◆ Input is at the base. Output is at the collector. |     |
| --- | --- | --- | ---------------------------------------------------- | --- |
CC
■◆ There is a phase inversion from input to output.
R 1 R C C 3 ■◆ C  and C  are coupling capacitors for the input and output signals.
1 3
V
|     |     | out | C  is the emitter-bypass capacitor. |     |
| --- | --- | --- | ----------------------------------- | --- |
| C   |     |     | ■◆ 2                                |     |
1
V in ■◆ All capacitors must have a negligible reactance at the frequency of
operation, so they appear as shorts.
■◆ Emitter is at ac ground due to the bypass capacitor.
|     | R R | C   |     |     |
| --- | --- | --- | --- | --- |
|     | 2 E | 2   |     |     |
EQUIVALENT CIRCUITS AND FORMULAS
|     | ■◆  | DC formulas: |     |     |
| --- | --- | ------------ | --- | --- |
+V
CC
R 1 R 2
 R =
TH R R
|     |     | 1 + | 2   |     |
| --- | --- | --- | --- | --- |
| R 1 | R C | R   |     |     |
2
|     |     |  V TH =  | V CC |     |
| --- | --- | -------- | ---- | --- |
|     |     | R +      | R    |     |
|     |     | 1        | 2    |     |
|     |     | a V -    | Vb   |     |
|     |     |  I = T H | B E  |     |
E
|     |     | R E + R | TH b DC |     |
| --- | --- | ------- | ------- | --- |
 V I R
| R 2 | R E | E = E E |     |     |
| --- | --- | ------- | --- | --- |
>
 V = V + V
|     |     | B E BE     |     |     |
| --- | --- | ---------- | --- | --- |
|     |     |  V = V - I | R   |     |
|     |     | C CC       | C C |     |
DC equivalent circuit
|     | V   | out | ■◆ AC formulas: |     |
| --- | --- | --- | --------------- | --- |
25 mV
| V in |     |     |  r e 9= |     |
| ---- | --- | --- | ------- | --- |
I
| I   |     |     |     | E   |
| --- | --- | --- | --- | --- |
in
|     |     | R   |  R in(base) = | b ac r e 9 |
| --- | --- | --- | ------------- | ---------- |
C
|     | R 1 || R |     |  R out > | R C |
| --- | -------- | --- | -------- | --- |
2
R
|     |     |     |  A  | C   |
| --- | --- | --- | --- | --- |
v =
r9
e
I
c
| AC equivalent circuit |     |     |  A = |     |
| --------------------- | --- | --- | ---- | --- |
|                       |     |     | i    | I   |
in
|     |     |     |  A = | A 9A |
| --- | --- | --- | ---- | ---- |
|     |     |     | p    | v i  |

304 ◆ BJT Amplifiers
SWAMPED AMPLIFIER WITH RESISTIVE LOAD
+V ■◆ AC formulas:
CC
R
A > c
v R
R 1 R C C 3 V E1
out
C where R c = R C R L
1
V in R in(base) = b ac (r e 9 7+ R E1 )
R E1 R L ■◆ Swamping stabilizes gain by minimizing the effect of r e 9.
R 2 ■◆ Swamping reduces the voltage gain from its unswamped
R E2 C 2 value.
■◆ Swamping increases input resistance.
Swamping resistor
■◆ The load resistance reduces the voltage gain. The smaller the
load resistance, the less the gain.
V
out
V
in
R
c
= R
C
|| R
L
R
1
|| R
2
R
E1
AC equivalent circuit
SUMMARY OF THE COMMON-COLLECTOR AMPLIFIER
CIRCUIT WITH VOLTAGE-DIVIDER BIAS
+V ■◆ Input is at the base. Output is at the emitter.
CC
■◆ There is no phase inversion from input to output.
■◆ Input resistance is high. Output resistance is low.
R
1
C
1 ■◆ Maximum theoretical voltage gain is 1. Actual voltage gain is
V in C nearly 1.
2 V
out
■◆ Collector is at ac ground.
R R R ■◆ Coupling capacitors must have a negligible reactance at the fre-
2 E L
quency of operation.
■◆ A < A
p i

Summary of Common-Base Amplifier  ◆  305
EQUIVALENT CIRCUITS AND FORMULAS
DC formulas:
| +V ■◆ |     |     |     |     |     |
| ----- | --- | --- | --- | --- | --- |
CC
R R
 R 1 2
TH =
|     | R    | 1 + R 2     |     |     |     |
| --- | ---- | ----------- | --- | --- | --- |
| R   |      | R           |     |     |     |
| 1   |      | 2           |     |     |     |
|     |  V = |             | V   |     |     |
|     | TH   | R R         | CC  |     |     |
|     |      | 1 + 2       |     |     |     |
|     | a    | V T H - VbB | E   |     |     |
 I =
|     | E R   | R      | b   |     |     |
| --- | ----- | ------ | --- | --- | --- |
|     |       | E + TH | DC  |     |     |
| R R |  V I  | R      |     |     |     |
| 2 E | E = E | E      |     |     |     |
>
 V V V
|     | B = E | + BE |     |     |     |
| --- | ----- | ---- | --- | --- | --- |
 V V
| DC equivalent circuit | C = CC |     |     |     |     |
| --------------------- | ------ | --- | --- | --- | --- |
■◆ AC formulas:
| V in |     |     | 25 mV |     |     |
| ---- | --- | --- | ----- | --- | --- |
 r 9=
| I   |     |     | e   |     |     |
| --- | --- | --- | --- | --- | --- |
| in  |     |     | I E |     |     |
V
|                   | out |  R       | b (r | 9+ R ) | b R    |
| ----------------- | --- | -------- | ---- | ------ | ------ |
|                   |     | in(base) | = ac | e e    | > ac e |
| R 1 || R R E || R |     |          |      |        |        |
| 2                 | L   |          | R    |        |        |
|                   |     |       R  |      | s    R |        |
|                   |     | out      | =    | E      |        |
b
ac
|                       |     |     | a R    | e b 7 |     |
| --------------------- | --- | --- | ------ | ----- | --- |
| AC equivalent circuit |     |  A  | =      | > 1   |     |
|                       |     |     | v r 9+ | R     |     |
|                       |     |     | e      | e     |     |
I
e
 A i =
I
in
 A > A
|     |     |     | p i |     |     |
| --- | --- | --- | --- | --- | --- |
SUMMARY OF COMMON-BASE AMPLIFIER
CIRCUIT WITH VOLTAGE-DIVIDER BIAS
Input is at the emitter. Output is at the collector.
| +V  |     |     | ■◆  |     |     |
| --- | --- | --- | --- | --- | --- |
CC
■◆ There is no phase inversion from input to output.
R C
|     | C 3 |     | ■◆ Input resistance is low. Output resistance is high. |     |     |
| --- | --- | --- | ------------------------------------------------------ | --- | --- |
R V out
1
C 2 Maximum theoretical current gain is 1. Actual current gain is
■◆
nearly 1.
R
| C   |     | L   | Base is at ac ground. |     |     |
| --- | --- | --- | --------------------- | --- | --- |
| 1   |     |     | ■◆                    |     |     |
V in
■◆ Capacitors must have a negligible reactance at the frequency
| R R |     |     | of operation. |     |     |
| --- | --- | --- | ------------- | --- | --- |
2 E

306  ◆  BJT Amplifiers
EQUIVALENT CIRCUITS AND FORMULAS
DC formulas:
|     | +V  | ■◆  |     |     |
| --- | --- | --- | --- | --- |
CC
|     |     |     | R R |     |
| --- | --- | --- | --- | --- |
|     |     |  R  | 1 2 |     |
TH =
|     |     |     | R 1 + R | 2     |
| --- | --- | --- | ------- | ----- |
|     | R   |     | R       |       |
| R   | C   |     | 2       |       |
| 1   |     |  V  | =       | V     |
|     |     | TH  | R       | R CC  |
|     |     |     | 1 +     | 2     |
|     |     |     | a V     | - VbB |
|     |     |  I  | TH      | E     |
E =
|     |     |     | R E + R | TH b DC |
| --- | --- | --- | ------- | ------- |
 V I R
| R 2 | R E |     | E = E E |     |
| --- | --- | --- | ------- | --- |
>
|     |     |  V  | V V    |     |
| --- | --- | --- | ------ | --- |
|     |     | B   | = E +  | BE  |
|     |     |  V  | V      | I R |
|     |     | C   | = CC - | C C |
DC equivalent circuit
|     |     |     | ■◆ AC formulas: |     |
| --- | --- | --- | --------------- | --- |
V
out
25 mV
 r 9=
|     | R   | C || R |             | e I    |
| --- | --- | ------ | ----------- | ------ |
|     |     | L      |             | E      |
|     |     |        |  R          | > r9   |
|     |     |        | in(emitter) | e      |
| V   |     |        |             |  R > R |
| in  |     |        |             | out C  |
R
|     | R   |     |     |  A c |
| --- | --- | --- | --- | ---- |
|     | E   |     |     | v >  |
r9
e
|     |     |     |     |  A 1 |
| --- | --- | --- | --- | ---- |
i >
| AC equivalent circuit |     |     |     |  A A |
| --------------------- | --- | --- | --- | ---- |
p > v
SUMMARY OF DIFFERENTIAL AMPLIFIER
CIRCUIT WITH DIFFERENTIAL INPUTS
■◆ Double-ended differential inputs (shown)
+V
CC
Signal on both inputs
|      | R   | R   |      | Input signals are out of phase                  |
| ---- | --- | --- | ---- | ----------------------------------------------- |
|      | C1  | C2  |      |                                                 |
| V    |     |     | V    | ■◆ Single-ended differential inputs (not shown) |
| out1 |     |     | out2 |                                                 |
Signal on one input only
Q Q
1 2
One input connected to ground
| V   |     |     | V   |     |
| --- | --- | --- | --- | --- |
| in1 |     |     |     | in2 |
R E
–V EE

Summary ◆ 307
CIRCUIT WITH COMMON-MODE INPUTS
■◆ Both input signals are the same phase, frequency, and
+V
CC amplitude.
■◆ Common-mode rejection ratio:
R R
C1 C2 A
v(d)
V out1 V out2 CMRR = A
cm
A
Q Q v(d)
1 2 CMRR = 20 log
A
cm
V V
in1 in2 a b
R
E
–V
EE
SUMMARY
Section 6–1 ◆ A small-signal amplifier uses only a small portion of its load line under signal conditions.
◆ The ac load line differs from the dc load line because the effective ac output resistance is less
than the dc output resistance.
Section 6–2 ◆ r parameters are easily identifiable and applicable with a transistor’s circuit operation.
◆ h parameters are important because manufacturers’ datasheets specify transistors using
h parameters.
Section 6–3 ◆ A common-emitter amplifier has high voltage, current, and power gains, but a relatively low
input resistance.
◆ Swamping is a method of stabilizing the voltage gain.
Section 6–4 ◆ A common-collector amplifier has high input resistance and high current gain, but its voltage
gain is approximately 1.
◆ A Darlington pair provides beta multiplication for increased input resistance.
◆ A common-collector amplifier is known as an emitter-follower.
Section 6–5 ◆ The common-base amplifier has a high voltage gain, but it has a very low input resistance and
its current gain is approximately 1.
◆ Equations for basic configurations of common-emitter, common-collector, and common-base
amplifiers are given in the Key Formula list.
Section 6–6 ◆ The total gain of a multistage amplifier is the product of the individual gains (sum of the indi-
vidual dB gains).
◆ Single-stage amplifiers can be connected in sequence with capacitively-coupling and direct cou-
pling methods to form multistage amplifiers.
Section 6–7 ◆ A differential input voltage appears between the inverting and noninverting inputs of a differen-
tial amplifier.
◆ In the differential mode, a diff-amp can be operated with single-ended or double-ended inputs.
◆ In single-ended operation, there is a signal on one input and the other input is grounded.
◆ In double-ended operation, two signals that are 180° out of phase are on the inputs.
◆ Common-mode occurs when equal in-phase voltages are applied to both input terminals.

308  ◆  BJT Amplifiers
KEY TERMS  Key terms and other bold terms in the chapter are defined in the end-of-book glossary.
| ac ground         | A point in a circuit that appears as ground to ac signals only. |     |     |
| ----------------- | --------------------------------------------------------------- | --- | --- |
| Attenuation       | The reduction in the level of power, current, or voltage.       |     |     |
| Bypass capacitor  | A capacitor placed across the emitter resistor of an amplifier. |     |     |
CMRR (common-mode rejection ratio)  A measure of a differential amplifier’s ability to reject
common-mode signals.
Common-base (CB)  A BJT amplifier configuration in which the base is the common terminal to
an ac signal or ground.
Common-collector (CC)  A BJT amplifier configuration in which the collector is the common
terminal to an ac signal or ground.
Common-emitter (CE)  A BJT amplifier configuration in which the emitter is the common termi-
nal to an ac signal or ground.
Common mode  A condition where two signals applied to differential inputs are of the same phase,
frequency, and amplitude.
Decibel  A logarithmic measure of the ratio of one voltage to another or one power to another.
Differential amplifier  An amplifier in which the output is a function of the difference between two
input voltages.
| Emitter-follower  | A popular term for a common-collector amplifier. |     |     |
| ----------------- | ------------------------------------------------ | --- | --- |
Input resistance  The resistance seen by an ac source connected to the input of an amplifier.
| Output resistance  | The ac resistance looking in at the output of an amplifier. |     |     |
| ------------------ | ----------------------------------------------------------- | --- | --- |
r parameter  One of a set of BJT characteristic parameters that include a ac , b ac , r9, r9, and r9. e b c
KEY FORMULAS
25 mV
| 6–1  | r 9 @    |     | Internal ac emitter resistance |
| ---- | -------- | --- | ------------------------------ |
e I
E
Common-Emitter
6–2  R 5 R R R   Total amplifier input resistance, voltage-divider bias
|      | in(tot) 1          | 2 in(base) |                          |
| ---- | ------------------ | ---------- | ------------------------ |
| 6–3  | R in(base) 5 B 7ac | r9  e7     | Input resistance at base |
| 6–4  | R  @ R             |            | Output resistance        |
out C
R
| 6–5  | A 5 C  |     | Voltage gain, base-to-collector, unloaded |
| ---- | ------ | --- | ----------------------------------------- |
v
r9 e
R
C
| 6–6  | A v 5 |     | Voltage gain without bypass capacitor |
| ---- | ----- | --- | ------------------------------------- |
r91 R
e E
R
| 6–7  | A 5 c  |     | Voltage gain, base-to-collector, loaded, bypassed R |
| ---- | ------ | --- | --------------------------------------------------- |
v r9 E
e
R
| 6–8  | A  @  C   |     | Voltage gain, swamped amplifier |
| ---- | --------- | --- | ------------------------------- |
v
R E1
| 6–9  | R B           | (r91 R )  | Input resistance at base, swamped amplifier |
| ---- | ------------- | --------- | ------------------------------------------- |
|      | in(base) 5 ac | e E1      |                                             |
I
c
| 6–10 | A i 5 |     | Current gain, input source to collector |
| ---- | ----- | --- | --------------------------------------- |
I
s
| 6–11  | A p 5 A9A  v i |     | Power gain |
| ----- | -------------- | --- | ---------- |
Common-Collector (Emitter-Follower)
| 6–12 | A v  @ 1    |     | Voltage gain, base-to-emitter    |
| ---- | ----------- | --- | -------------------------------- |
| 6–13 | R  @ B      | R   | Input resistance at base, loaded |
|      | in(base) ac | e   |                                  |
R
| 6–14 | R  @  s |    R   | Output resistance |
| ---- | ------- | ------ | ----------------- |
|      | out     | E      |                   |
B ac
|     | a b | 7   |     |
| --- | --- | --- | --- |

Circuit-Action Quiz ◆  309
I
| 6–15 | A 5 e   | Current gain |     |
| ---- | ------- | ------------ | --- |
i
I in
| 6–16  | A  @ A   | Power gain |     |
| ----- | -------- | ---------- | --- |
p i
| 6–17  | R 5 B B R    | Input resistance, Darlington pair |     |
| ----- | ------------ | --------------------------------- | --- |
|       | in ac1 ac2 E |                                   |     |
Common-Base
R
c
| 6–18  | A v  @  | Voltage gain, emitter-to-collector |     |
| ----- | ------- | ---------------------------------- | --- |
r9
e
| 6–19 | R  @ r9   | Input resistance at emitter |     |
| ---- | --------- | --------------------------- | --- |
in(emitter) e
| 6–20  | R out  @ R C   | Output resistance |     |
| ----- | -------------- | ----------------- | --- |
| 6–21  | A  @ 1         | Current gain      |     |
i
| 6–22  | A  @ A   | Power gain |     |
| ----- | -------- | ---------- | --- |
p v
Multistage Amplifier
| 6–23  | A9 5 A A A v3NA |   Overall voltage gain       |     |
| ----- | --------------- | ---------------------------- | --- |
|       | v v1 v2         | vn                           |     |
| 6–24  | A 5 20 log A    | Voltage gain expressed in dB |     |
|       | v(dB) v         |                              |     |
Differential Amplifier
A
v(d)
| 6–25  | CMRR 5   | Common-mode rejection ratio |     |
| ----- | -------- | --------------------------- | --- |
A
cm
A
v(d)
| 6–26 | CMRR 5 20 log  |   Common mode rejection ratio in dB |     |
| ---- | -------------- | ----------------------------------- | --- |
A
cm
a b
TRUE/FALSE QUIZ
Answers can be found at www.pearsonhighered.com/floyd.
1. In an amplifier, a coupling capacitor should appear ideally as a short to the signal.
| 2. r parameters include b |  and r9. |     |     |
| ------------------------- | -------- | --- | --- |
ac e
3. h parameters are never specified on a datasheet.
| 4. The r parameter b |  is the same as the h parameter h |     | .   |
| -------------------- | --------------------------------- | --- | --- |
|                      | ac                                |     | fe  |
5. A bypass capacitor in a CE amplifier decreases the voltage gain.
6. If R  in a CE amplifier is increased, the voltage gain is reduced.
C
7. The load is the amount of current drawn from the output of an amplifier.
8. In a CE amplifier, the gain can be stabilized by using a swamping resistor.
9. An emitter-follower is a CC amplifier.
10. A CC amplifier has high voltage gain.
11. A Darlington pair consists essentially of two CC amplifiers.
12. A CB amplifier has high current gain.
13. The overall voltage gain of a multistage amplifier is the product of the gains of each stage.
14. A differential amplifier amplifies the difference of two input signals.
15. CMRR is the common-mode resistance ratio.
CIRCUIT-ACTION QUIZ  Answers can be found at www.pearsonhighered.com/floyd.
    1. If the transistor in Figure 6–8 is exchanged for one with higher betas, V  will
out
(a) increase    (b) decrease    (c) not change
    2. If C is removed from the circuit in Figure 6–8, V 2 out  will
(a) increase    (b) decrease    (c) not change

310 ◆ BJT Amplifiers
3. If the value of R in Figure 6–8 is increased, V will
C out
(a) increase (b) decrease (c) not change
4. If the amplitude of V in Figure 6–8 is decreased, V will
in out
(a) increase (b) decrease (c) not change
5. If C in Figure 6–27 is shorted, the average value of the output voltage will
2
(a) increase (b) decrease (c) not change
6. If the value of R in Figure 6–27 is increased, the voltage gain will
E
(a) increase (b) decrease (c) not change
7. If the value of C in Figure 6–27 is increased, V will
1 out
(a) increase (b) decrease (c) not change
8. If the value of R in Figure 6–32 is increased, the current gain will
C
(a) increase (b) decrease (c) not change
9. If C and C in Figure 6–34 are increased in value, V will
2 4 out
(a) increase (b) decrease (c) not change
10. If the value of R in Figure 6–34 is reduced, the overall voltage gain will
4
(a) increase (b) decrease (c) not change
SELF-TEST Answers can be found at www.pearsonhighered.com/floyd.
Section 6–1 1. A small-signal amplifier
(a) uses only a small portion of its load line
(b) always has an output signal in the mV range
(c) goes into saturation once on each input cycle
(d) is always a common-emitter amplifier
Section 6–2 2. The parameter h corresponds to
fe
(a) b (b) b (c) r9 (d) r9
DC ac e c
3. If the dc emitter current in a certain transistor amplifier is 3 mA, the approximate value
of r9 is
e
(a) 3 kV (b) 3 V (c) 8.33 V (d) 0.33 kV
Section 6–3 4. A certain common-emitter amplifier has a voltage gain of 100. If the emitter bypass capacitor
is removed,
(a) the circuit will become unstable (b) the voltage gain will decrease
(c) the voltage gain will increase (d) the Q-point will shift
5. For a common-emitter amplifier, R C = 1.0 kV, R E = 390 V, r9 e = 15 V, and b ac = 75.
Assuming that R is completely bypassed at the operating frequency, the voltage gain is
E
(a) 66.7 (b) 2.56 (c) 2.47 (d) 75
6. In the circuit of Question 5, if the frequency is reduced to the point where X C(bypass) = R E , the
voltage gain
(a) remains the same (b) is less (c) is greater
7. In a common-emitter amplifier with voltage-divider bias, R in(base) = 68 kV, R 1 = 33 kV,
and R 2 = 15 kV. The total ac input resistance is
(a) 68 kV (b) 8.95 kV (c) 22.2 kV (d) 12.3 kV
8. A CE amplifier is driving a 10 kV load. If R C = 2.2 kV and r e 9= 10 V, the voltage gain is
approximately
(a) 220 (b) 1000 (c) 10 (d) 180
Section 6–4 9. For a common-collector amplifier, R E = 100 V, r9 e = 10 V, and b ac = 150. The ac input resist-
ance at the base is
(a) 1500 V (b) 15 kV (c) 110 V (d) 16.5 kV

Problems ◆ 311
10. If a 10 mV signal is applied to the base of the emitter-follower circuit in Question 9, the output
signal is approximately
(a) 100 mV (b) 150 mV (c) 1.5 V (d) 10 mV
11. In a certain emitter-follower circuit, the current gain is 50. The power gain is approximately
(a) 50A (b) 50 (c) 1 (d) answers (a) and (b)
v
12. In a Darlington pair configuration, each transistor has an ac beta of 125. If R is 560 V, the
E
input resistance is
(a) 560 V (b) 70 kV (c) 8.75 MV (d) 140 kV
Section 6–5 13. The input resistance of a common-base amplifier is
(a) very low (b) very high
(c) the same as a CE (d) the same as a CC
Section 6–6 14. Each stage of a four-stage amplifier has a voltage gain of 15. The overall voltage gain is
(a) 60 (b) 15 (c) 50,625 (d) 3078
15. The overall gain found in Question 14 can be expressed in decibels as
(a) 94.1 dB (b) 47.0 dB (c) 35.6 dB (d) 69.8 dB
Section 6–7 16. A differential amplifier
(a) is used in op-amps (b) has one input and one output
(c) has two outputs (d) answers (a) and (c)
17. When a differential amplifier is operated single-ended,
(a) the output is grounded
(b) one input is grounded and a signal is applied to the other
(c) both inputs are connected together
(d) the output is not inverted
18. In the double-ended differential mode,
(a) opposite polarity signals are applied to the inputs
(b) the gain is 1
(c) the outputs are different amplitudes
(d) only one supply voltage is used
19. In the common mode,
(a) both inputs are grounded
(b) the outputs are connected together
(c) an identical signal appears on both inputs
(d) the output signals are in-phase
PROBLEMS Answers to all odd-numbered problems are at the end of the book.
BASIC PROBLEMS
Section 6–1 Amplifier Operation
1. What is the lowest value of dc collector current to which a transistor having the characteristic
curves in Figure 6–4 can be biased and still retain linear operation with a peak-to-peak base
current swing of 20 mA?
2. What is the highest value of I under the conditions described in Problem 1?
C
3. Describe the end points on an ac load line.
Section 6–2 Transistor AC Models
4. Define all of the r parameters and all of the h parameters.
5. If the dc emitter current in a transistor is 3 mA, what is the value of r9?
e
6. If the h of a transistor is specified as 200, determine b .
fe ac

312  ◆  BJT Amplifiers
|     |     |     |  7. A certain transistor has a dc beta (h |     |     | ) of 130. If the dc base current is 10 mA, determine  |     |     |     |
| --- | --- | --- | ----------------------------------------- | --- | --- | ----------------------------------------------------- | --- | --- | --- |
FE
|     |     |     | r9 . a 0.99. |     |     |     |     |     |     |
| --- | --- | --- | ------------ | --- | --- | --- | --- | --- | --- |
e DC =
8. At the dc bias point of a certain transistor circuit, I = 15 mA and I = 2 mA. Also, a varia-
|     |               |     |                                                                |              |     |     | B   |                                 | C   |
| --- | ------------- | --- | -------------------------------------------------------------- | ------------ | --- | --- | --- | ------------------------------- | --- |
|     |               |     | tion in I  of 3 mA about the Q-point produces a variation in I |              |     |     |     |  of 0.35 mA about the Q-point.  |     |
|     |               |     | B                                                              |              |     |     |     | C                               |     |
|     |               |     | Determine b                                                    | DC  and b ac | .   |     |     |                                 |     |
|     | Section 6–3   |     | The Common-Emitter Amplifier                                   |              |     |     |     |                                 |     |
9. Draw the dc equivalent circuit and the ac equivalent circuit for the unloaded amplifier in Figure
6–52.
 10. Determine the following dc values for the amplifier in Figure 6–52.
|     |     |     | (a) V B     (b) V | E     (c) I | E     (d) I | C   |     (e) V C |     |     |
| --- | --- | --- | ----------------- | ----------- | ----------- | --- | ----------- | --- | --- |
11. Calculate the quiescent power dissipation in Figure 6–52.
12. Determine the following values for the amplifier in Figure 6–52.
|     |     |     | (a) R     (b) R                         |         |     (c) A |                                         |     |     |     |
| --- | --- | --- | --------------------------------------- | ------- | --------- | --------------------------------------- | --- | --- | --- |
|     |     |     | in(base)                                | in(tot) |           | v                                       |     |     |     |
|     |     |     | 13. Connect a bypass capacitor across R |         |           |  in Figure 6–52, and repeat Problem 12. |     |     |     |
E
 14. Connect a 10 kV load resistor to the output in Figure 6–52, and repeat Problem 13.
 15. Determine the following dc values for the amplifier in Figure 6–53.
|        |       |         | (a) I     (b) V |     (c) V |     (d) I |         |     (e) V     (f) V |         |           |
| ------ | ----- | ------- | --------------- | --------- | --------- | ------- | ------------------- | ------- | --------- |
|        |       |         | E               | E         | B         | C       | C                   | CE      |           |
|        |       | V       |                 |           |           |         |                     | V       |           |
|        |       | CC      |                 |           |           |         |                     | CC      |           |
|        | +15 V |         |                 |           |           |         |                     | +18 V   |           |
|        |       | R       |                 |           |           |         |                     | R       |           |
|        |       | C       | C               |           |           |         |                     | C       |           |
|        | R     | 2. 2 kV | 2               |           |           |         |                     | 3. 3 kV | C 3       |
|        | 1     |         | V               |           |           |         | R 1                 |         | V out     |
|        | 22 kV |         | out             |           |           |         |                     |         |           |
| C      |       |         |                 |           |           |         | 47  kV              |         |           |
| 1      |       |         | 1 m  F          |           |           | C       |                     |         |           |
|        |       |         |                 |           |           | 1       |                     |         | 10 m  F   |
| V in   |       |         |                 |           |           |         |                     |         | b  =  7 5 |
|        |       | b  =    |  9 0            |           | V in      |         |                     |         | D C       |
| 1 m  F |       | D C     |                 |           |           |         |                     |         | b  =  7 0 |
|        |       | b  =    |  1 0 0          |           |           | 10 m  F |                     |         | ac        |
a c
R
L
|     | R      | R      |     |     |     |     |       |        | 10 kV   |
| --- | ------ | ------ | --- | --- | --- | --- | ----- | ------ | ------- |
|     | 2      | E      |     |     |     |     |       |        |         |
|     | 4.7 kV | 1.0 kV |     |     |     |     | R     | R      | C       |
|     |        |        |     |     |     |     | 2     | E      | 2       |
|     |        |        |     |     |     |     | 12 kV | 1.0 kV | 10 m  F |
▲ FIGURE 6–52
▲ FIGURE 6–53
Multisim file circuits and LT Spice file circuits are identi-
fied with a logo and are in the Problems folder on the
website. Filenames correspond to figure numbers (e.g.,
FGM06-52 or FGS06-52).
16. Determine the following ac values for the amplifier in Figure 6–53.
|     |     |     | (a) R     (b) R |     |     (c) A    (d) A    (e) A |     |     |     |     |
| --- | --- | --- | --------------- | --- | --------------------------- | --- | --- | --- | --- |
|     |     |     | in(base)        | in  |                             | v   | i   | p   |     |
17. Assume that a 600 V, 12 mV rms voltage source is driving the amplifier in Figure 6–53.
Determine the overall voltage gain by taking into account the attenuation in the base circuit,
and find the total output voltage (ac and dc). What is the phase relationship of the collector sig-
nal voltage to the base signal voltage?
 18. The amplifier in Figure 6–54 has a variable gain control, using a 100 V potentiometer for R
E
|     |     |     | with the wiper ac-grounded. As the potentiometer is adjusted, more or less of R |     |     |     |                                                   |     | E  is bypassed  |
| --- | --- | --- | ------------------------------------------------------------------------------- | --- | --- | --- | ------------------------------------------------- | --- | --------------- |
|     |     |     | to ground, thus varying the gain. The total R                                   |     |     |     |  remains constant to dc, keeping the bias fixed.  |     |                 |
E
Determine the maximum and minimum gains for this unloaded amplifier.
19. If a load resistance of 600 V is placed on the output of the amplifier in Figure 6–54, what are
the maximum and minimum gains?

Problems ◆ 313
▶ FIGURE 6–54 V
CC
+8 V
R
C C
R 330 V 3
1
12 kV V out
C
1
10 m F
V
in
10 m F b DC = b ac = 150
R
R E
2
3.3 kV 100 V
C
2
100 m F
20. Find the overall maximum voltage gain for the amplifier in Figure 6–54 with a 1.0 kV load if it
is being driven by a 300 kV source.
21. Modify the schematic to show how you would “swamp out” the temperature effects of r9 in
e
Figure 6–53 by making R at least ten times larger than r9. Keep the same total R . How does
e e E
this affect the voltage gain?
Section 6–4 The Common-Collector Amplifier
22. Determine the exact voltage gain for the unloaded emitter-follower in Figure 6–55.
23. What is the total input resistance in Figure 6–55? What is the dc output voltage?
24. A load resistance is capacitively coupled to the emitter in Figure 6–55. In terms of signal op-
eration, the load appears in parallel with R and reduces the effective emitter resistance. How
E
does this affect the voltage gain?
▶ FIGURE 6–55 V
CC
+5.5 V
R
1
10 kV
C
V in b ac = 100
b = 90
10 m F DC
V
out
R R
2 E
4.7 kV 1.0 kV
25. In Problem 24, what value of R will cause the voltage gain to drop to 0.9?
L
26. For the circuit in Figure 6–56, determine the following:
(a) Q and Q dc terminal voltages
1 2
(b) overall b
ac
(c) r9 for each transistor
e
(d) total input resistance

314  ◆  BJT Amplifiers
 27.  Find the overall current gain A in Figure 6–56.
i
▶ FIGURE 6–56
V CC
+10 V
R
1
33 kV
C
| V       |     |     | b  = b  = 150 |
| ------- | --- | --- | ------------- |
| in      |     | Q   | DC1 ac1       |
| 1 V rms |     | 1   | b  = b  = 100 |
DC2 ac2
10 mF
|     |     |     | Q 2 |
| --- | --- | --- | --- |
R
2
22 kV
V out
|     |     |     | R E |
| --- | --- | --- | --- |
1.5 kV
Section 6–5
The Common-Base Amplifier
28. What is the main disadvantage of the common-base amplifier compared to the common-emitter
and the emitter-follower amplifiers?
| 29. Find R , A, A, and A for the unloaded amplifier in Figure 6–57. |     |     |     |
| ------------------------------------------------------------------- | --- | --- | --- |
in(emitter) v i p
 30. Match the following generalized characteristics with the appropriate amplifier configuration.
(a) Unity current gain, high voltage gain, very low input resistance
(b) High current gain, high voltage gain, low input resistance
(c) High current gain, unity voltage gain, high input resistance
▶ FIGURE 6–57
| C 1 | b  = 200 |     | C 3 |
| --- | -------- | --- | --- |
ac
| V       |     |     | V       |
| ------- | --- | --- | ------- |
| in      |     |     | out     |
| 10 m  F |     |     | 10 m  F |
R
|     | E   |     | R C |
| --- | --- | --- | --- |
620 V
1.2 kV
R R
|     | 2   | 1   | V   |
| --- | --- | --- | --- |
CC
+24 V
10 kV 22 kV
C 2
10 m  F
Section 6–6   Multistage Amplifiers
| 31. Each of two cascaded amplifier stages has an A |     |     | = 20. What is the overall gain? |
| -------------------------------------------------- | --- | --- | ------------------------------- |
v
 32. Each of three cascaded amplifier stages has a dB voltage gain of 10 dB. What is the overall
voltage gain in dB? What is the actual overall voltage gain?
 33. For the two-stage, capacitively coupled amplifier in Figure 6–58, find the following values:
(a) voltage gain of each stage
(b) overall voltage gain
(c) Express the gains found in (a) and (b) in dB.
 34. If the multistage amplifier in Figure 6–58 is driven by a 75 V, 50 mV source and the second
| stage is loaded with an R |     | 18 kV, determine |     |
| ------------------------- | --- | ---------------- | --- |
L =
(a) voltage gain of each stage
(b) overall voltage gain
(c) Express the gains found in (a) and (b) in dB.

Problems  ◆  315
V
CC
+15 V
|     |     |     |     | R     | R      |     | R     | R      |     |
| --- | --- | --- | --- | ----- | ------ | --- | ----- | ------ | --- |
|     |     |     |     | 1     | 3      |     | 5     | 7      |     |
|     |     |     |     | 33 kV | 3.3 kV |     | 33 kV | 3.3 kV |     |
|     |     |     |     |       |        | C   |       | C      |     |
|     |     |     |     |       |        | 3   |       | 5      |     |
V
|     |     |      | C 1 |     |           |     |     |           | out |
| --- | --- | ---- | --- | --- | --------- | --- | --- | --------- | --- |
|     |     |      |     |     | Q 10 m  F |     |     | Q 10 m  F |     |
|     |     | V in |     |     | 1         |     |     | 2         |     |
10 m  F
|     |     |     |     | R      | R      | C        | R      | R C             |     |
| --- | --- | --- | --- | ------ | ------ | -------- | ------ | --------------- | --- |
|     |     |     |     | 2      | 4      | 2        | 6      | 8 4             |     |
|     |     |     |     | 8.2 kV | 1.0 kV | 100 m  F | 8.2 kV | 1.0 kV 100 m  F |     |
b  = b  = 175
ac DC
▲ FIGURE 6–58
35. Figure 6–59 shows a direct-coupled (that is, with no coupling capacitors between stages)
two-stage amplifier. The dc bias of the first stage sets the dc bias of the second. Determine all
dc voltages for both stages and the overall ac voltage gain.
V CC  = +12 V
|     |     |     |     | R 1    | R 3   |     | R 5   |     |     |
| --- | --- | --- | --- | ------ | ----- | --- | ----- | --- | --- |
|     |     |     |     | 100 kV | 22 kV |     | 10 kV |     |     |
V
out
|     |     |     | V in |       | Q 1    |         | Q 2   |               |     |
| --- | --- | --- | ---- | ----- | ------ | ------- | ----- | ------------- | --- |
|     |     |     |      | R     | R      | C       | R     | C             |     |
|     |     |     |      | 2     | 4      | 1       | 6     | 2             |     |
|     |     |     |      | 22 kV | 4.7 kV | 10 m  F | 10 kV | 10 m  F       |     |
|     |     |     |      |       |        |         |       | b  = b  = 125 |     |
ac DC
▲ FIGURE 6–59
36. Express the following voltage gains in dB:
(a) 12    (b) 50    (c) 100    (d) 2500
 37. Express the following voltage gains in dB as standard voltage gains:
(a) 3 dB    (b) 6 dB    (c) 10 dB    (d) 20 dB    (e) 40 dB
|     | Section 6–7   | The differential Amplifier |     |     |     |     |     |     |     |
| --- | ------------- | -------------------------- | --- | --- | --- | --- | --- | --- | --- |
 38. The dc base voltages in Figure 6–60 are zero. Using your knowledge of transistor analysis,
|     |     | determine the dc differential output voltage. Assume that Q |     |     |     |     |     |  has an a = 0.980 and Q |  has an  |
| --- | --- | ----------------------------------------------------------- | --- | --- | --- | --- | --- | ----------------------- | -------- |
|     |     |                                                             |     |     |     |     |     | 1                       | 2        |
a = 0.975.

316  ◆  BJT Amplifiers
|     |     |     | ▶ FIGURE 6–60 |     |     |     |     |     | +15 V  |        |     |     |
| --- | --- | --- | ------------- | --- | --- | --- | --- | --- | ------ | ------ | --- | --- |
|     |     |     |               |     |     |     |     |     | R      | R      |     |     |
|     |     |     |               |     |     |     |     |     | C1     | C2     |     |     |
|     |     |     |               |     |     |     |     |     | 3.3 kV | 3.3 kV |     |     |
V
OUT
|     |     |     |     |     |     |     |     | 0 V |     |     | 0 V |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     | Q   | 1   | Q 2 |     |     |
R
E
2.2 kV
–15 V
39. Identify the quantity being measured by each meter in Figure 6–61.
|     |     |     | ▶ FIGURE 6–61 |     |     |     |     |     | +V  |     |     |     |
| --- | --- | --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
CC
|     |     |     |     |     |     |     |     |     | R C1 |     | R C2 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | ---- | --- |
V
1
I
1
|     |     |     |     |     |     |     |     |     | Q 1 | Q 2 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
V
4
|     |     |     |     |     |     |     |     | V   |     |     |     | V   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     | 2   |     |     |     | 3   |
R
E
 40. A differential amplifier stage has collector resistors of 5.1 kV each. If I 1.35 mA and
C1 =
I 1.29 mA, what is the differential output voltage?
C2 =
 41. Identify the type of input and output configuration for each basic differential amplifier in
Figure 6–62.
|     |     | +V      |     |     | +V  |     |     |     | +V      |     |     | +V      |
| --- | --- | ------- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | ------- |
|     |     | R 1 R 2 |     |     | R 1 | R 2 |     |     | R 1 R 2 |     |     | R 1 R 2 |
|     |     | V       |     |     |     |     |     |     |         |     |     | V       |
|     |     | out     |     |     |     |     |     |     |         |     |     | out     |
|     |     |         |     |     |     | V   |     |     | V       |     |     |         |
|     |     |         |     |     |     | out |     |     | out     |     |     |         |
| V   |     |         | V   |     |     |     | V   |     |         | V   |     |         |
| in  |     |         | in  |     |     |     | in  |     |         | in  |     |         |
|     | Q   | Q       |     | Q   |     | Q   |     | Q   | Q       |     | Q   | Q       |
|     | 1   | 2       |     | 1   |     | 2   |     | 1   | 2       |     | 1   | 2       |
|     |     | R       |     |     | R   |     |     |     | R       |     |     | R       |
|     |     | 3       |     |     |     | 3   |     |     | 3       |     |     | 3       |
|     |     | –V      |     |     | –V  |     |     |     | –V      |     |     | –V      |
| (a) |     |         | (b) |     |     |     | (c) |     |         | (d) |     |         |
▲ FIGURE 6–62
|     |     | Section 6–8   | Troubleshooting                                                                                   |     |     |     |     |     |     |     |     |     |
| --- | --- | ------------- | ------------------------------------------------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |               | 42.  Assume that the coupling capacitor C is shorted in Figure 6–34. What dc voltage will appear  |     |     |     |     | 3   |     |     |     |     |
at the collector of Q?
1
|     |     |     |  43.  Assume that R opens in Figure 6–34. Will Q be in cutoff or in conduction? What dc voltage  |     | 5   |     |     | 2   |     |     |     |     |
| --- | --- | --- | ------------------------------------------------------------------------------------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
will you observe at the Q collector?
2

Problems  ◆  317
44. Refer to Figure 6–58 and determine the general effect of each of the following failures:
(a) C open
2
(b) C open
3
(c) C open 4
(d) C shorted
2
(e) base-collector junction of Q open
1
(f)  base-emitter junction of Q open
2
 45. Assume that you must troubleshoot the amplifier in Figure 6–58. Set up a table of test point
values, input, output, and all transistor terminals that include both dc and rms values that you
expect to observe when a 300 V test signal source with a 25 mV rms output is used.
dEVICE APPLICATION PROBLEMS
46. Refer to the public address system block diagram in Figure 6–47. You are asked to repair a sys-
tem that is not working. After a preliminary check, you find that there is no output signal from the
power amplifier or from the preamplifier. Based on this check and assuming that only one of the
blocks is faulty, which block can you eliminate as the faulty one? What would you check next?
47.  What effect would each of the following faults in the amplifier of Figure 6–63 have on the out-
put signal?
| (a) Open C    (b) Open C     (c) Open C    (d) Open C | 1   | 2   | 3   | 4   |     |
| ----------------------------------------------------- | --- | --- | --- | --- | --- |
(e) Q collector internally open    (f) Q emitter shorted to ground
| 1   |     |     | 2   |     |     |
| --- | --- | --- | --- | --- | --- |
▶ FIGURE 6–63 V
CC
+15 V
C
R 3 2
10 mF
|     |        | 33 kV | R        | 8   |     |
| --- | ------ | ----- | -------- | --- | --- |
|     | R      |       | R        |     |     |
|     | 1      |       | 6 6.8 kV | C   |     |
|     | 330 kV | R     | 47 kV    | 5   |     |
4
|     |     | 1.0 kV |     |           | V   |
| --- | --- | ------ | --- | --------- | --- |
| C 1 |     | C 3    |     |           | out |
|     |     | Q 1    |     | Q 2 10 mF |     |
V in
|       |     | 2N3906  | 2N3904 |     |     |
| ----- | --- | ------- | ------ | --- | --- |
| 10 mF |     | 10 mF   |        |     |     |
R 9
|     | R      |     | R 130 V |     |     |
| --- | ------ | --- | ------- | --- | --- |
|     | 2      |     | 7       |     |     |
|     | 330 kV | R   | 22 kV   |     |     |
5
|     |     | 22 kV | R    |     |     |
| --- | --- | ----- | ---- | --- | --- |
|     |     |       | 10   | C   |     |
|     |     |       | 5 kV | 4   |     |
100 mF
V EE
–15 V
48. Suppose a 220 V resistor is incorrectly installed in the R position of the amplifier in Figure
7
6–63. What effect does this have on the circuit?
49. The connection from R to the supply voltage V in Figure 6–63 has opened.
|     | 1   |     | 1   |     |     |
| --- | --- | --- | --- | --- | --- |
(a) What happens to Q?
1
(b) What is the dc voltage at the Q collector?
1
(c) What is the dc voltage at the Q collector?
2
dATASHEET PROBLEMS
50. Refer to the 2N3946/2N3947 partial datasheet in Figure 6–64 on page 318. Determine the
minimum value for each of the following r parameters:
(a) b     (b) r9    (c) r9
| ac  | e   | c   |     |     |     |
| --- | --- | --- | --- | --- | --- |
51. Repeat Problem 50 for maximum values.
52. Should you use a 2N3946 or a 2N3947 transistor in a certain application if the criterion is
maximum current gain?

318  ◆  BJT Amplifiers
| Electrical Characteristics (T |     |  = 25˚C unless otherwise noted.) |     |     |     |     |
| ----------------------------- | --- | -------------------------------- | --- | --- | --- | --- |
A
|                           |                       | Characteristic |        | Symbol | Min Max | Unit    |
| ------------------------- | --------------------- | -------------- | ------ | ------ | ------- | ------- |
| Input capacitance         |                       |                |        | C ibo  | – 8.0   | pF      |
|      (V EB  = 1.0 V dc, I | C  = 0, f = 1.0 MHz)  |                |        |        |         |         |
| Input impedance           |                       |                |        | h      |         | kohms   |
|      (I  = 1.0 mA, V      |  = 10 V, f = 1.0 kHz) |                | 2N3946 | ie     | 0.5 6.0 |         |
| C                         | CE                    |                |        |        |         |         |
|                           |                       |                | 2N3947 |        | 2.0 12  |         |
| Voltage feedback ratio    |                       |                |        | h      |         | 3 10– 4 |
|      (I  = 1.0 mA, V      |  = 10 V, f = 1.0 kHz) |                | 2N3946 | re     | – 10    |         |
| C                         | CE                    |                | 2N3947 |        | – 20    |         |
| Small-signal current gain |                       |                |        | h      |         | –       |
fe
     (I C  = 1.0 mA, V CE  = 10 V, f = 1.0 kHz) 2N3946 50 250
|                              |                        |            | 2N3947 |        | 100 700 |         |
| ---------------------------- | ---------------------- | ---------- | ------ | ------ | ------- | ------- |
| Output admittance            |                        |            |        | h      |         | m  mhos |
|      (I  = 1.0 mA, V         |  = 10 V, f = 1.0 kHz)  |            | 2N3946 | oe     | 1.0 30  |         |
| C                            | CE                     |            |        |        |         |         |
|                              |                        |            | 2N3947 |        | 5.0 50  |         |
| Collector base time constant |                        |            |        | rb9C c | – 200   | ps      |
|      (I  = 10 mA, V          |  = 20 V, f = 31.8 MHz) |            |        |        |         |         |
| C                            | CE                     |            |        |        |         |         |
| Noise figure                 |                        |            |        | NF     | – 5.0   | dB      |
|      (I  = 100 m  A, V       |  = 5.0 V, R            |  = 1.0 kV, |        |        |         |         |
| C                            | CE                     | G          |        |        |         |         |
      f = 1.0 kHz)
Switching Characteristics
| Delay time   |     | V  = 3.0 V dc, V  = 0.5 V dc, |        | t   | – 35  | ns  |
| ------------ | --- | ----------------------------- | ------ | --- | ----- | --- |
|              |     | CC OB                         |        | d   |       |     |
| Rise time    |     | I  = 10 mA dc, I  = 1.0 mA    |        | t   |       |     |
|              |     | C B1                          |        | r   | – 35  | ns  |
| Storage time |     | V  = 3.0 V, I  = 10 mA,       | 2N3946 | t   | – 300 | ns  |
|              |     | CC C                          | 2N3947 | s   |       |     |
– 375
| Fall time |     | I B1  = I B2  = 1.0 mA dc |     | t f | – 75 | ns  |
| --------- | --- | ------------------------- | --- | --- | ---- | --- |
(1) Pulse test: PW < 300 m  s, Duty Cycle < 2%.
▲ FIGURE 6–64
Partial datasheet for the 2N3946/2N3947.
AdVANCEd PROBLEMS
53. In an amplifier such as the one in Figure 6–63, explain the general effect that a leaky coupling
capacitor would have on circuit performance.
54. Draw the dc and ac equivalent circuits for the amplifier in Figure 6–63.
55. Modify the two-stage amplifier in Figure 6–63 to drive a load of 10 kV and maintain the same
voltage gain.
56. Design a single-stage common-emitter amplifier with a voltage gain of 40 dB that operates
from a dc supply voltage of +12 V. Use a 2N2222 transistor, voltage-divider bias, and a 330 V
swamping resistor. The maximum input signal is 25 mV rms.
57. Design an emitter-follower with a minimum input resistance of 50 kV using a 2N3904 npn
|     | transistor with a b                           | ac = 100. |     |      |     |     |
| --- | --------------------------------------------- | --------- | --- | ---- | --- | --- |
|     | 58. Repeat Problem 57 using a 2N3906 with a b |           |     | 100. |     |     |
ac =
59. Design a single-stage common-base amplifier for a voltage gain of 75. Use a 2N3904 with
emitter bias. The dc supply voltages are to be {6 V.
60. Refer to the amplifier in Figure 6–63 and determine the minimum value of coupling capacitors
necessary for the amplifier to produce the same output voltage at 100 Hz that it does at 5000 Hz.
61. Prove that for any unloaded common-emitter amplifier with a collector resistor R  and R  by-
C E
|     | passed, the voltage gain is A |     | 40 V . |     |     |     |
| --- | ----------------------------- | --- | ------ | --- | --- | --- |
v > RC
MULTISIM TROUBLESHOOTING PROBLEMS
These file circuits are in the Troubleshooting Problems folder on the website.
62. Open file TPM06-62 and determine the fault.
63. Open file TPM06-63 and determine the fault.
64. Open file TPM06-64 and determine the fault.
65. Open file TPM06-65 and determine the fault.
66. Open file TPM06-66 and determine the fault.
67. Open file TPM06-67 and determine the fault.

7
BJT P A
ower mPlifiers
CHAPTER OUTLINE DEVICE APPLICATION PREVIEw
7–1 The Class A Power Amplifier The Device Application in this chapter continues with the
7–2 The Class B and Class AB Push-Pull Amplifiers public address system started in Chapter 6. Recall that the
complete system includes the preamplifier, a power ampli-
7–3 The Class C Amplifier
fier, and a dc power supply. The focus will be on the power
7–4 Troubleshooting
amplifier in this chapter and the three component parts of
Device Application
the system will be combined.
CHAPTER OBJECTIVES VISIT THE wEBSITE
◆◆ Explain and analyze the operation of class A amplifiers Study aids and Multisim and LT Spice files for this chapter
◆◆ Explain and analyze the operation of class B and class AB are available at https://www.pearsonhighered.com
amplifiers /careersresources/
◆◆ Explain and analyze the operation of class C amplifiers
◆◆ Troubleshoot power amplifiers INTRODUCTION
Power amplifiers are those amplifiers that have the objective
of delivering power to a load. For this reason, they are large-
KEY TERMS
signal amplifiers. This generally means that a much larger
◆◆ Class A ◆◆ Push-pull portion of the load line is used during signal operation than
◆◆ Power gain ◆◆ Class AB in a small-signal amplifier. In this chapter, we will cover four
classes of BJT power amplifiers: class A, class B, class AB,
◆◆ Efficiency ◆◆ Class C
and class C. Another type of power amplifier, class D, will
◆◆ Class B
be covered in Chapter 9. These amplifier classifications are
based on the percentage of the input cycle for which the am-
plifier operates in its linear region. Each class has a unique
circuit configuration because of the way it must be operated.
The emphasis is on power amplification. Efficiency is an also
important consideration in power amplifiers and will be dis-
cussed in this chapter.
Power amplifiers are frequently used as the final stage of
a system such as a communications receiver or transmitter
to provide signal power to speakers or to a transmitting an-
tenna. BJTs are used to illustrate power amplifier principles.

320 ◆ BJT Power Amplifiers
7–1 The ClAss A Power AmPlifier
When an amplifier is biased such that it always operates in the linear region where the
output signal is an amplified replica of the input signal, it is a class A amplifier. The
discussion of amplifiers in the previous chapters apply to class A operation. Power
amplifiers are those amplifiers that have the objective of delivering power to a load.
This means that components must be considered in terms of their ability to dissipate
heat, and efficiency becomes an important consideration in the design.
After completing this section, you should be able to
❑ Explain and analyze the operation of class A amplifiers
❑ Discuss transistor heat dissipation
◆ Describe the purpose of a heat sink
❑ Discuss the importance of a centered Q-point
◆ Describe the relationship of the dc and ac load lines with the Q-point
◆ Describe the effects of a noncentered Q-point on the output waveform
❑ Determine power gain
❑ Define dc quiescent power
❑ Discuss and determine output signal power
❑ Define and determine the efficiency of a power amplifier
In a small-signal amplifier, the ac signal moves over a small percentage of the total ac
load line. When the output signal is larger and approaches the limits of the ac load line, the
amplifier is a large-signal type. Both large-signal and small-signal amplifiers are consid-
ered to be class A if they operate in the linear region at all times, as illustrated in Figure
7–1. Class A power amplifiers are large-signal amplifiers with the objective of providing
power (rather than voltage) to a load. As a rule of thumb, an amplifier may be considered
to be a power amplifier if it is rated for more than 1 W and it is necessary to consider the
problem of heat dissipation in components.
▶ FIGURE 7–1
Basic class A amplifier operation.
V V
in out
Output is shown 180° out of phase 0 A v 0
with the input (inverted).
Heat Dissipation
Power transistors (and other power devices) must dissipate a large amount of internally
generated heat. For BJT power transistors, the collector terminal is the critical junction; for
this reason, the transistor’s case is always connected to the collector terminal. The case of
all power transistors is designed to provide a large contact area between it and an external
heat sink. Heat from the transistor flows through the case to the heat sink and then dissi-
pates in the surrounding air. Heat sinks vary in size, number of fins, and type of material.
Their size depends on the heat dissipation requirement and the maximum ambient tem-
perature in which the transistor is to operate. In high-power applications (a few hundred
watts), a cooling fan may be necessary.
Centered Q-Point
Recall that the dc and ac load lines intersect at the Q-point. When the Q-point is at
the center of the ac load line, a maximum class A signal can be obtained. You can see this
concept by examining the graph of the load line for a given amplifier in Figure 7–2(a). This
graph shows the ac load line with the Q-point at its center. The collector current can vary

The Class A Power Amplifier  ◆  321
I
C
I c(sat)
AC load line
I
| C   |     |     |     |     |     |     | Q   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
I CQ
I
c(sat)
I
C(sat)
|     | AC load line |     |     |     | 0   |     |     |     | V   |
| --- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
CE
Q
I
CQ
DC load line
V
|     |       |     |            | CE   |     | 0   |       |              |     |
| --- | ----- | --- | ---------- | ---- | --- | --- | ----- | ------------ | --- |
| 0   | V CEQ | V   | ce(cutoff) | V CC |     |     | V CEQ | V ce(cutoff) |     |
| (a) |       |     |            |      | (b) |     |       |              |     |
▲ FIGURE 7–2
Maximum class A output occurs when the Q-point is centered on the ac load line.
from its Q-point value, I , up to its saturation value, I , and down to its cutoff value of
|     |     | CQ  |     |     | c(sat) |     |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
zero. Likewise, the collector-to-emitter voltage can swing from its Q-point value, V , up
CEQ
to its cutoff value, V , and down to its saturation value of near zero. This operation
ce(cutoff)
is indicated in Figure 7–2(b). The peak value of the collector current equals I , and the
CQ
peak value of the collector-to-emitter voltage equals V CEQ  in this case. This signal is the
maximum that can be obtained from the class A amplifier. Actually, the output cannot quite
reach saturation or cutoff, so the practical maximum is slightly less.
If the Q-point is not centered on the ac load line, the output signal is limited. Figure 7–3
shows an ac load line with the Q-point moved away from center toward cutoff. The output
variation is limited by cutoff in this case. The collector current can only swing down to near
zero and an equal amount above I . The collector-to-emitter voltage can only swing up to its
CQ
|                    | I                             |         |            |                                                | I   |         |            |     |     |
| ------------------ | ----------------------------- | ------- | ---------- | ---------------------------------------------- | --- | ------- | ---------- | --- | --- |
|                    | C                             |         |            |                                                | C   |         |            |     |     |
| I                  |                               | Q       |            | I                                              |     | Q       |            |     |     |
| CQ                 |                               |         |            | CQ                                             |     |         |            |     |     |
| 0                  |                               |         | V          | 0                                              |     |         | V          |     |     |
|                    |                               |         | CE         |                                                |     |         | CE         |     |     |
|                    |                               |         |            | Clipped                                        |     |         | Clipped    |     |     |
|                    |                               |         |            | at cutoff                                      |     |         | at cutoff  |     |     |
|                    | 0                             | V CEQ V | ce(cutoff) |                                                | 0   | V CEQ V | ce(cutoff) |     |     |
| (a) Amplitude of V | ce  and I limited by cutoff c |         |            | (b) Transistor driven into cutoff by a further |     |         |            |     |     |
     increase in input amplitude
▲ FIGURE 7–3
Q-point closer to cutoff.

322  ◆  BJT Power Amplifiers
cutoff value and an equal amount below V . This situation is illustrated in Figure 7–3(a). If
CEQ
the amplifier is driven any further than this, it will “clip” at cutoff, as shown in Figure 7–3(b).
Figure 7–4 shows an ac load line with the Q-point moved away from center toward satu-
ration. In this case, the output variation is limited by saturation. The collector current can
only swing up to near saturation and an equal amount below I CQ . The collector-to-emitter
voltage can only swing down to its saturation value and an equal amount above V . This
CEQ
situation is illustrated in Figure 7–4(a). If the amplifier is driven any further, it will “clip”
at saturation, as shown in Figure 7–4(b).
| ▶ FIGURE 7–4                  |          | I C |      |          | I C |     |      |
| ----------------------------- | -------- | --- | ---- | -------- | --- | --- | ---- |
| Q-point closer to saturation. |          |     |      | Clipped  |     |     |      |
|                               | I c(sat) |     |      | I c(sat) |     |     |      |
|                               | I        | Q   |      | I        |     | Q   |      |
|                               | CQ       |     |      | CQ       |     |     |      |
|                               | 0        |     | V CE | 0        |     |     | V CE |
Clipped
|     |     | 0 V |     |     | 0 V |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | CEQ |     |     | CEQ |     |     |
(a) Amplitude of V  and I limited by saturation (b) Transistor driven into saturation by a further
ce c
     increase in input amplitude
Power Gain
A power amplifier delivers power to a load. The power gain of an amplifier is the ratio of
the output power (power delivered to the load) to the input power. In general, power gain is
P
L
| Equation 7–1 |     |     | A   | 5   |     |     |     |
| ------------ | --- | --- | --- | --- | --- | --- | --- |
p P
in
where A  is the power gain, P  is signal power delivered to the load, and P  is signal power
|     | p   |     | L   |     |     | in  |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
delivered to the amplifier.
The power gain can be computed by any of several formulas, depending on what is
known. Frequently, the easiest way to obtain power gain is from input resistance, load
resistance, and voltage gain. To see how this is done, recall that power can be expressed in
terms of voltage and resistance as
V2
P =
R
For ac power, the voltage is expressed as rms. The output power delivered to the load is
V2
L
P L =
R
L
The input power delivered to the amplifier is
V2
P in
in =
R
in
By substituting into Equation 7–1, the following useful relationship is produced:
V2 R
|     |     |     | A =  | L  in |     |     |     |
| --- | --- | --- | ---- | ----- | --- | --- | --- |
|     |     |     | p V2 |       |     |     |     |
in R L
a b

The Class A Power Amplifier  ◆  323
Since V V A ,
L in = v
R
| >   |     | A 5 A2 | in  | Equation 7–2 |
| --- | --- | ------ | --- | ------------ |
p v
R L
|     |     |     | a b |     |
| --- | --- | --- | --- | --- |
Recall from Chapter 6 that for a voltage-divider biased amplifier,
|                                    |     | R = R      |  R    R    |     |
| ---------------------------------- | --- | ---------- | ---------- | --- |
|                                    |     | in(tot) 1  | 2 in(base) |     |
| and that for a CE or CC amplifier, |     |            | 7 7        |     |
|                                    |     | R          | = b R      |     |
|                                    |     | in(base)   | ac e       |     |
Equation 7–2 shows that the power gain of an amplifier is the voltage gain squared
times the ratio of the input resistance to the output load resistance. The formula can be
applied to any amplifier. For example, assume a common-collector (CC) amplifier has an
input resistance of 5 kV and a load resistance of 100 V. Since a CC amplifier has a voltage
gain of approximately 1, the power gain is
|     |       | R     | 5 kV  |     |
| --- | ----- | ----- | ----- | --- |
|     |       | A2 in | 12    |     |
|     | A p = | v   = | = 50  |     |
|     |       | R     | 100 V |     |
L
|     |     | a b | a b |     |
| --- | --- | --- | --- | --- |
For a CC amplifier, A  is just the ratio of the input resistance to the output load resistance.
p
DC Quiescent Power
The power dissipation of a transistor with no signal input is the product of its Q-point cur-
rent and voltage.
|     |     | P 5 | I V    | Equation 7–3 |
| --- | --- | --- | ------ | ------------ |
|     |     | DQ  | CQ CEQ |              |
The only way a class A power amplifier can supply power to a load is to maintain a
quiescent current that is at least as large as the peak current requirement for the load cur-
rent. A signal will not increase the power dissipated by the transistor but actually causes
less total power to be dissipated. The dc quiescent power, given in Equation 7–3, is the
maximum power that a class A amplifier must handle. The transistor’s power rating must
exceed this value.
Output Power
In general, the output signal power is the product of the rms load current and the rms load
voltage. The maximum unclipped ac signal occurs when the Q-point is centered on the ac
load line. For a CE amplifier with a centered Q-point, the maximum peak voltage swing is
|                         |     | V      | I R    |     |
| ----------------------- | --- | ------ | ------ | --- |
|                         |     | c(max) | = CQ c |     |
| The rms value is 0.707V | .   |        |        |     |
c(max)
The maximum peak current swing is
V
|     |     | I   | CEQ |     |
| --- | --- | --- | --- | --- |
c(max) =
R
c
| The rms value is 0.707I | .   |     |     |     |
| ----------------------- | --- | --- | --- | --- |
c(max)
To find the maximum signal power output, use the rms values of maximum current and
voltage. The maximum power out from a class A amplifier is
|     | P        | = (0.707I  | )(0.707V ) |              |
| --- | -------- | ---------- | ---------- | ------------ |
|     | out(max) |            | c c        |              |
|     |          | P          | 0.5I V     |              |
|     |          | out(max) 5 | CQ CEQ     | Equation 7–4 |

324  ◆  BJT Power Amplifiers
EXAMPLE 7–1 Determine the voltage gain and the power gain of the class A power amplifier in
|     |     | Figure 7–5. Assume b |     | = 200 for all transistors. |     |     |     |     |     |     |     |
| --- | --- | -------------------- | --- | -------------------------- | --- | --- | --- | --- | --- | --- | --- |
ac
|     |     |     |     |     |     | V CC |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
+12 V
|     |     | R     | R      |     | R      |     |     |     |     |     |     |
| --- | --- | ----- | ------ | --- | ------ | --- | --- | --- | --- | --- | --- |
|     |     | 1     | C      |     | 3      |     |     |     |     |     |     |
|     |     | 56 kV | 4.7 kV | C   | 5.6 kV |     |     |     |     |     |     |
3
Q
|     | C   |     |     |     |     |     | 2   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1 V
|     |     | in1 | Q   | 0.22 m  F |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
1
|     | 1.0 m  F |     |     |     |     |     |     | Q   |     |     |     |
| --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
3
R
|           |     |       | E1   |     |       |     |     |     | C   |       |     |
| --------- | --- | ----- | ---- | --- | ----- | --- | --- | --- | --- | ----- | --- |
|           | V   |       | 68 V |     |       |     |     |     |     | 4     |     |
|           | s   | R     |      |     | R     |     |     |     |     | V out |     |
| 100 mV pp |     | 2     |      |     | 4     |     |     |     |     |       |     |
|           |     | 10 kV |      |     | 22 kV |     |     |     |     |       |     |
1.0 kHz
|     |     |     | R     | C        |     |     | 33 V |     | 100 m  F |     | Speaker |
| --- | --- | --- | ----- | -------- | --- | --- | ---- | --- | -------- | --- | ------- |
|     |     |     | E2    | 2        |     |     |      | R   | E3       |     |         |
|     |     |     | 560 V | 100 m  F |     |     | 2 W  |     |          |     | 8 V     |
▲ FIGURE 7–5
Solution Notice that the first stage (Q ) is a voltage-divider biased common-emitter with a
1
|     |     | swamping resistor (R |     | ). The second stage (Q |     |  and Q |     | ) is a Darlington voltage- |     |     |     |
| --- | --- | -------------------- | --- | ---------------------- | --- | ------ | --- | -------------------------- | --- | --- | --- |
|     |     |                      |     | E1                     |     | 2      | 3   |                            |     |     |     |
follower configuration. The speaker is the load.
First stage: The ac collector resistance of the first stage is R  in parallel with the input
C
resistance to the second stage.
Start by finding R
in(tot)(Q2)
|     |     |                  |       | R                            |   =  R         |  R b2       | (r 9      | + R   | )   |     |     |
| --- | --- | ---------------- | ----- | ---------------------------- | -------------- | ----------- | --------- | ----- | --- | --- | --- |
|     |     |                  |       | in(tot)(Q2)                  | 1              | 2           | ac e (Q2) | e     |     |     |     |
|     |     | In this case, r9 |       |  is small enough to ignore.  |                |             |           |       |     |     |     |
|     |     |                  | e(Q2) |                              |                | 7 7         |           |       |     |     |     |
|     |     |                  |       |  = 5.6 kV                    |  22 kV         |  2002(33 V  |           |  8 V) |     |     |     |
|     |     |                  |       |  =  4.44 kV                  |                |             |           |       |     |     |     |
|     |     |                  |       |                              | 7              | 7           |           | 7     |     |     |     |
|     |     |                  |       | R  = R                       |  R             |             |           |       |     |     |     |
|     |     |                  |       | c                            | C  in(tot)(Q2) |             |           |       |     |     |     |
|     |     |                  |       |  = 4.7 kV                    |  4.44 kV       |             |           |       |     |     |     |
7
|     |     |     |     |  =  2.28 kV |     |     |     |     |     |     |     |
| --- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- |
7
The voltage gain of the first stage is the ac collector resistance, R , divided by the ac
c
emitter resistance, which is the sum of R + r9 . The approximate value of r9  is
|     |     |                               |     |     | E1  | e(Q1) |     |     |     |     | e(Q1) |
| --- | --- | ----------------------------- | --- | --- | --- | ----- | --- | --- | --- | --- | ----- |
|     |     | determined by first finding I |     |     | .   |       |     |     |     |     |       |
E
|     |     |     |     |         | R         |          | 10 kV  |      |          |     |     |
| --- | --- | --- | --- | ------- | --------- | -------- | ------ | ---- | -------- | --- | --- |
|     |     |     |     |  V >    | 2 V       | =        |        | 12 V | = 1.82 V |     |     |
|     |     |     |     | B       | CC        |          |        |      |          |     |     |
|     |     |     |     |         | R 1 + R 2 |          | 66 kV  |      |          |     |     |
|     |     |     |     | Va      | 0. 7  V b | 1.82a  V | 0.7b V |      |          |     |     |
|     |     |     |     |         | B -       |          | -      |      |          |     |     |
|     |     |     |     |  I =    | =         |          |        | =    | 1.78 mA  |     |     |
|     |     |     |     | E R     | + R       | 6        | 28  V  |      |          |     |     |
|     |     |     |     |         | E1 E 2    |          |        |      |          |     |     |
|     |     |     |     | 25 mV   | 25 mV     |          |        |      |          |     |     |
|     |     |     |     | r9      |           |          | 14 V   |      |          |     |     |
|     |     |     |     | e(Q1) = | =         |          | =      |      |          |     |     |
|     |     |     |     |         | I 1.78 mA |          |        |      |          |     |     |
E
Using the value of r9, determine the voltage gain of the first stage with the loading of
e
the second stage taken into account.
|     |     |     |     |        | R   | 2.28 kV |     |     |       |     |     |
| --- | --- | --- | --- | ------ | --- | ------- | --- | --- | ----- | --- | --- |
|     |     |     |     | A = -  | c = | -       |     | =   | -27.8 |     |     |
v1
|     |     |     |     | R   | E1 + r9 e(Q1) | 68 V | + 14 V |     |     |     |     |
| --- | --- | --- | --- | --- | ------------- | ---- | ------ | --- | --- | --- | --- |

The Class A Power Amplifier ◆ 325
The negative sign is for inversion.
The total input resistance of the first stage is equal to the bias resistors in parallel
with the ac input resistance at the base of Q .
1
R in(tot)1 = R 1 R 2 b ac(Q1) (R E1 + r9 e(Q1) )
= 56 kV 10 kV 200(68 V + 14 V) = 8.4 kV
7 7
Second stage: The voltage gain of the Darlington emitter-follower is approximately
7 7
equal to 1.
A > 1
v2
Overall amplifier: The overall voltage gain is the product of the first and second stage
voltage gains. Since the second stage has a gain of approximately 1, the overall gain is
approximately equal to the gain of the first stage.
A v(tot) = A v1 A v2 = (-27.8)(1) = -27.8
Power gain: The power gain of the amplifier can be calculated using Equation 7–2
and rounded to three significant figures.
R in(tot)1 8.4 kV
A p = A2 v(tot) R = (-27.8)2 8 V = 811,000
L
Related Problem* What happens to the powera gain if ab second 8 V aspeaker isb connected in parallel with
the first one?
* Answers can be found at www.pearsonhighered.com/floyd.
Efficiency
The efficiency of any amplifier is the ratio of the output signal power supplied to a load to
the total power from the dc supply. The maximum output signal power that can be obtained
is given by Equation 7–4. The average power supply current, I , is equal to I and the
CC CQ
supply voltage is at least 2V . Therefore, the total dc power is
CEQ
P DC = I CC V CC = 2I CQ V CEQ
The maximum efficiency, h , of a capacitively coupled class A amplifier is
max
h max = P P out = 0 2 .5 I I CQ V V CEQ = 0.25
DC CQ CEQ
The maximum efficiency of a capacitively coupled class A amplifier cannot be higher
than 0.25, or 25%, and, in practice, is usually considerably less (about 10%). Although
the efficiency can be made higher by transformer coupling the signal to the load, there are
drawbacks to transformer coupling. These drawbacks include the size and cost of trans-
formers as well as potential distortion problems when the transformer core begins to satu-
rate. In general, the low efficiency of class A amplifiers limits their usefulness to small
power applications that require usually less than 1 W.
EXAMPLE 7–2 Determine the efficiency of the power amplifier in Figure 7–5 (Example 7–1).
Solution The efficiency is the ratio of the signal power in the load to the power supplied by the
dc source. The input voltage is 100 mV peak-to-peak which is 35.4 mV rms. The input
power is, therefore,
V2 (35.4 mV)2
P in = R in = 8.4 kV = 149 nW
in

326 ◆ BJT Power Amplifiers
The output power is
P out = P in A p = (149 nW)(811,000) = 121 mW
Most of the power from the dc source is supplied to the output stage. The current in
the output stage can be computed from the dc emitter voltage of Q .
3
22 kV
V E(Q3) > 27.6 kV 12 V - 1.4 V = 8.2 V
a b
V E(Q3) 8.2 V
I E(Q3) = R = 33 V = 0.25 A
E
Neglecting the other transistor and bias currents, which are very small, the total dc
supply current is about 0.25 A. The power from the dc source is
P DC = I CC V CC = (0.25 A)(12 V) = 3 W
Therefore, the efficiency of the amplifier for this input is
P 121 mW
h = out = > 0.04
P 3 W
DC
This represents an efficiency of 4% and illustrates why class A is not a good choice
for a power amplifier.
Related Problem Explain what happens to the efficiency if R were replaced with the speaker. What
E3
problem does this have?
SECTION 7–1 1. What is the purpose of a heat sink?
CHECKUP
2. Which lead of a BJT is connected to the case?
Answers can be found at www
3. What are the two types of clipping with a class A power amplifier?
.pearsonhighered.com/floyd.
4. What is the maximum efficiency for a class A amplifier?
5. How can the power gain of a CC amplifier be expressed in terms of a ratio of
resistances?
7–2 The ClAss B And ClAss AB Push-Pull AmPlifiers
When an amplifier is biased at cutoff so that it operates in the linear region for 1808 of
the input cycle and is in cutoff for 1808, it is a class B amplifier. Class AB amplifiers
are biased to conduct for slightly more than 1808. The primary advantage of a class B
or class AB amplifier over a class A amplifier is that either one is more efficient than a
class A amplifier; you can get more output power for a given amount of input power.
A disadvantage of class B or class AB is that it is more difficult to implement the
circuit in order to get a linear reproduction of the input waveform. The term push-pull
refers to a common type of class B or class AB amplifier circuit in which two transis-
tors are used on alternating half-cycles to reproduce the input waveform at the output.
After completing this section, you should be able to
❑ Explain and analyze the operation of class B and class AB amplifiers
❑ Describe class B operation
◆ Discuss Q-point location

The Class B and Class AB Push-Pull Amplifiers ◆ 327
❑ Describe class B push-pull operation
◆ Discuss transformer coupling ◆ Explain complementary symmetry transistors
◆ Explain crossover distortion
❑ Bias a push-pull amplifier for class AB operation
◆ Define class AB ◆ Explain class AB ac signal operation
❑ Describe a single-supply push-pull amplifier
❑ Discuss class B/AB power
◆ Calculate maximum output power ◆ Calculate dc input power
◆ Determine efficiency
❑ Determine the ac input resistance of a push-pull amplifier
❑ Discuss the Darlington class AB amplifier
◆ Determine ac input resistance
❑ Describe the Darlington/complementary Darlington class AB amplifier
Class B Operation
The class B operation is illustrated in Figure 7–6, where the output waveform is shown
relative to the input in terms of time (t).
V V
in out
0 t t t A v 0 t t t
0 1 2 0 1 2
▲ FIGURE 7–6
Basic class B amplifier operation (noninverting).
The Q-Point Is at Cutoff The class B amplifier is biased at the cutoff point so that
I CQ = 0 and V CEQ = V CE(cutoff) . It is brought out of cutoff and operates in its linear region
when the input signal drives the transistor into conduction. This is illustrated in Figure 7–7
with an emitter-follower circuit where the output is not a replica of the input.
+V
CC
+0.7 V
Transistor conducts
V
out
V in 0 0
R
E
Transistor off
▲ FIGURE 7–7
Common-collector class B amplifier.
Class B Push-Pull Operation
As you can see, the circuit in Figure 7–7 only conducts for the positive half of the cycle. To
amplify the entire cycle, it is necessary to add a second class B amplifier that operates on
the negative half of the cycle. The combination of two class B amplifiers working together
is called push-pull operation.

328  ◆  BJT Power Amplifiers
There are two common approaches for using push-pull amplifiers to reproduce the
entire waveform. The first approach uses transformer coupling. The second uses two com-
plementary symmetry transistors; these are a matching pair of npn/pnp BJTs.
Transformer Coupling  Transformer coupling is illustrated in Figure 7–8. The input
transformer has a center-tapped secondary that is connected to ground, producing phase
inversion of one side with respect to the other. The input transformer thus converts the input
signal to two out-of-phase signals for the transistors. Notice that both transistors are npn
types. Because of the signal inversion, Q  will conduct on the positive part of the cycle
1
and Q
2  will conduct on the negative part. The output transformer combines the signals by
permitting current in both directions, even though one transistor is always cut off. The dc
power supply voltage, VCC, is connected to the center tap of the output transformer.
▶ FIGURE 7–8
| Transformer-coupled push-pull  |                       |                |             |     | Q   |     |             |     |     |
| ------------------------------ | --------------------- | -------------- | ----------- | --- | --- | --- | ----------- | --- | --- |
|                                |                       |                | Input       |     | 1   |     | Output      |     |     |
| amplifiers. Q                  |  conducts during the  |                |             |     | npn |     |             |     |     |
|                                | 1                     |                | transformer |     |     |     | transformer |     |     |
| positive half-cycle; Q         |                       |  conducts dur- |             |     |     |     |             |     |     |
2
ing the negative half-cycle. The two
| halves are combined by the output  |     |     | V   |     |     | V   |     | V   |     |
| ---------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|                                    |     |     | s   |     |     | CC  |     | out |     |
transformer.
Q
2
npn
Complementary Symmetry Transistors  Figure 7–9 shows one of the most popular
types of push-pull class B amplifiers using two emitter-followers and both positive and
negative power supplies. This is a complementary amplifier because one emitter-follower
uses an npn transistor and the other a pnp, which conduct on opposite alternations of the
input cycle. Notice that there is no dc base bias voltage (V = 0). Thus, only the signal
B
voltage drives the transistors into conduction. Transistor Q 1  conducts during the positive
|     |     |     | half of the input cycle, and Q |     |  conducts during the negative half. |     |     |     |     |
| --- | --- | --- | ------------------------------ | --- | ----------------------------------- | --- | --- | --- | --- |
2
|     |     |     | +V  |     |     |     |     | +V  |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | CC  |     |     |     |     | CC  |     |
Q
|     |      |     | 1          |       |      |     |     | Q OFF |       |
| --- | ---- | --- | ---------- | ----- | ---- | --- | --- | ----- | ----- |
|     |      |     | conducting |       |      |     |     | 1     |       |
|     | V in |     |            | V out | V in |     |     |       | V out |
|     | 0    |     |            | 0     | 0    |     |     |       | 0     |
Q
|     |     |     | Q OFF |     |     |     |     | 2          |     |
| --- | --- | --- | ----- | --- | --- | --- | --- | ---------- | --- |
|     |     | V   | 2     | R   |     | V   |     | conducting | R   |
|     |     | in  |       | L   |     | in  |     |            | L   |
|     |     |     | –V    |     |     |     |     | –V         |     |
|     |     |     | CC    |     |     |     |     | CC         |     |
(a) During a positive half-cycle (b) During a negative half-cycle
▲ FIGURE 7–9
Class B push-pull ac operation.

The Class B and Class AB Push-Pull Amplifiers ◆ 329
Crossover Distortion When the dc base voltage is zero, both transistors are off and the
input signal voltage must exceed V before a transistor conducts. Because of this, there
BE
is a time interval between the positive and negative alternations of the input when neither
transistor is conducting, as shown in Figure 7–10. The resulting distortion in the output
waveform is called crossover distortion.
◀ FIGURE 7–10
V Illustration of crossover distortion
BE
V in 0 in a class B push-pull amplifier. The
–V
BE transistors conduct only during por-
tions of the input indicated by the
shaded areas.
Q conducting
1
Q off
2
V
out
Both Q 1 and Q 2 off Q 1 off
(crossover distortion) Q conducting
2
Biasing the Push-Pull Amplifier for Class AB Operation
To overcome crossover distortion, the biasing is adjusted to just overcome the V of the
BE
transistors; this results in a modified form of operation called class AB. In class AB opera-
tion, the push-pull stages are biased into slight conduction, even when no input signal
is present. This can be done with a voltage-divider and diode arrangement, as shown in
Figure 7–11. When the diode characteristics of D and D are closely matched to the char-
1 2
acteristics of the transistor base-emitter junctions, the current in the diodes and the current
in the transistors are the same; this is called a current mirror. This current mirror pro-
duces the desired class AB operation and eliminates crossover distortion.
+V ◀ FIGURE 7–11
CC
Biasing the push-pull amplifier with
current-mirror diode bias to elimi-
nate crossover distortion. The transis-
R
1 tors form a complementary pair (one
Q
1 V CC npn and one pnp).
npn
D
1 V
out
A
D
2
Q
2 V
CC
pnp
V s R L
R
2
–V
CC
In the bias path of the circuit in Figure 7–11, R and R are of equal value, as are
1 2
the positive and negative supply voltages. This forces the voltage at point A (between the
diodes) to equal 0 V and eliminates the need for an input coupling capacitor (provided
there is no dc component to the input signal). The dc voltage on the output is also 0 V.
Ideally, both diodes and both complementary transistors should be identical. In this case,

330  ◆  BJT Power Amplifiers
the drop across D  equals the V  of Q , and the drop across D  equals the V  of Q .
|     |     | 1   | BE 1 | 2   | BE 2 |
| --- | --- | --- | ---- | --- | ---- |
Since they are matched, the diode current will be the same as I
CQ . The diode current and
|     | I  can be found by applying Ohm’s law to either R |     |  or R |  as follows: |     |
| --- | ------------------------------------------------- | --- | ----- | ------------ | --- |
|     | CQ                                                |     | 1     | 2            |     |
V 0.7 V
CC -
I =
CQ R
1
This small current required of class AB operation eliminates the crossover distortion
but has the potential for thermal instability if the transistor’s V  drops are not matched to
BE
the diode drops or if the diodes are not in thermal equilibrium with the transistors. Heat
in the power transistors decreases the base-emitter voltage and tends to increase current.
If the diodes are warmed the same amount, the current is stabilized; but if the diodes are
in a cooler environment, they cause I CQ  to increase even more. More heat is produced in
an unrestrained cycle known as thermal runaway. To keep this from happening, the diodes
should have the same thermal environment as the transistors. In some cases, a small resis-
tor in the emitter of each transistor can alleviate thermal runaway.
Crossover distortion also occurs in transformer-coupled amplifiers like the one shown
in Figure 7–8. To eliminate it in this case, 0.7 V is applied to the input transformer’s sec-
ondary that just biases both transistors into conduction. The bias voltage to produce this
drop can be derived from the power supply using a single diode as shown in Figure 7–12.
▶ FIGURE 7–12
| Eliminating crossover distortion in a  |     |     | Q   |     |     |
| -------------------------------------- | --- | --- | --- | --- | --- |
1
| transformer-coupled push-pull ampli- |     | +V  | npn |     |     |
| ------------------------------------ | --- | --- | --- | --- | --- |
CC
fier. The biased diode compensates
for the base-emitter drop of the
| transistors and produces class AB  | V   |     | V   | R V   |     |
| ---------------------------------- | --- | --- | --- | ----- | --- |
|                                    | s   |     | CC  | L out |     |
operation.
Q
2
npn
AC Operation  Consider the ac load line for Q  of the class AB amplifier in Figure 7–11.
1
The Q-point is slightly above cutoff. (In a true class B amplifier, the Q-point is at cutoff.)
The ac cutoff voltage for a two-supply operation is at V  with an I  as given earlier. The
CC CQ
ac saturation current for a two-supply operation with a push-pull amplifier is
V
| Equation 7–5 |     |     | I 5 CC |     |     |
| ------------ | --- | --- | ------ | --- | --- |
c(sat)
R L
The ac load line for the npn transistor is as shown in Figure 7–13. The dc load line can
be found by drawing a line that passes through V  and the dc saturation current, I .
CEQ C(sat)
However, the saturation current for dc is the current if the collector to emitter is shorted
▶ FIGURE 7–13 I
C
Load lines for a complementary sym-
|     | metry push-pull amplifier. Only the  |     | AC load line |     |     |
| --- | ------------------------------------ | --- | ------------ | --- | --- |
I
|     | load lines for the npn transistor are  |     | c(sat) |     |              |
| --- | -------------------------------------- | --- | ------ | --- | ------------ |
|     | shown.                                 |     |        |     | DC load line |
Q-point
I
|     |     |     | CQ  |     | V   |
| --- | --- | --- | --- | --- | --- |
CE
|     |     |     |     | V V    |     |
| --- | --- | --- | --- | ------ | --- |
|     |     |     |     | CEQ CC |     |

The Class B and Class AB Push-Pull Amplifiers ◆ 331
on both transistors! This assumed short across the power supplies obviously would cause
maximum current from the supplies and implies the dc load line passes almost vertically
through the cutoff as shown. Operation along the dc load line, such as caused by thermal
runaway, could produce such a high current that the transistors are destroyed.
Figure 7–14(a) illustrates the ac load line for Q of the class AB amplifier in Figure
1
7–14(b). In the case illustrated, a signal is applied that swings over the region of the ac load
line shown in bold. At the upper end of the ac load line, the voltage across the transistor
(V ) is a minimum, and the output voltage is maximum.
ce
V
CC
I
C R 1 Q 1 conducts during
the positive half-cycle
I AC load line Q 1 of the input signal
c(sat)
D
1
I c Q-point
D
I 2
CQ V
CE
Q
2
V CEQ V s R L
R
2
V
ce
–V
CC
(a) AC load line for Q (b) Circuit
1
▲ FIGURE 7–14
Under maximum conditions, transistors Q and Q are alternately driven from near cut-
1 2
off to near saturation. During the positive alternation of the input signal, the Q emitter is
1
driven from its Q-point value of 0 to nearly V , producing a positive peak voltage a little
CC
less than V . Likewise, during the negative alternation of the input signal, the Q emitter
CC 2
is driven from its Q-point value of 0 V, to near -V
CC
, producing a negative peak voltage
almost equal to -V
CC
. Although it is possible to operate close to the saturation current, this
type of operation results in clipping of the peaks of the output signal.
The ac saturation current (Equation 7–5) is also the peak output current. Each transistor
can operate over nearly all of its ac load line. Recall that in class A operation, the transis-
tor can also operate over the entire load line but with a significant difference. In class A
operation, the Q-point is near the middle and there is significant current in the transistors
even with no signal. In class B operation, when there is no signal, the transistors have only
a very small current and therefore dissipate very little power. Thus, the efficiency of a class
B amplifier can be much higher than a class A amplifier. It will be shown later that the
maximum ideal efficiency of a class B amplifier is 79%. In practice, this efficiency cannot
be obtained because of other losses in the circuit.
EXAMPLE 7–3 Determine the ideal maximum peak output voltage and current for the circuit shown in
Figure 7–15.
Solution The ideal maximum peak output voltage is
V out(peak) > V CEQ > V CC = 20 V

332  ◆  BJT Power Amplifiers
| ▶ FIGURE 7–15 |     |     | +20 V |     |     |
| ------------- | --- | --- | ----- | --- | --- |
R
1
430 V
Q
1
|     |     |     | D 1 | V   |     |
| --- | --- | --- | --- | --- | --- |
out
D
2
|     |     |     |     | Q 2 R |     |
| --- | --- | --- | --- | ----- | --- |
|     |     | V s |     |       | L   |
16 V
R
2
430 V
–20 V
The ideal maximum peak current is
|     |     |     | V 20 V |     |     |
| --- | --- | --- | ------ | --- | --- |
CC
|     | I out(peak) | > I c(sat) > | = = 1.25 A |     |     |
| --- | ----------- | ------------ | ---------- | --- | --- |
|     |             |              | R 16 V     |     |     |
L
The actual maximum values of voltage and current are smaller than these ideal values.
One factor in limiting the output is due to the inability of the circuit to supply bias cur-
rent to the transistors near the peaks of the signal; smaller bias resistors help, but dis-
sipate more power.
Related Problem What is the maximum peak output voltage and current if the supply voltages are
changed to +15 V and -15 V?
Open the Multisim file EXM07-03 or the LT Spice file EXS07-03 in the Examples
folder on the website. Measure the maximum peak-to-peak output voltage.
Single-Supply Push-Pull Amplifier
Push-pull amplifiers using complementary symmetry transistors can be operated from a
single voltage source as shown in Figure 7–16. The circuit operation is the same as that
described previously, except the bias is set to force the output dc emitter voltage to be V 2
CC
| ▶ FIGURE 7–16 |     |     |     | +V  | >   |
| ------------- | --- | --- | --- | --- | --- |
CC
Single-ended push-pull amplifier.
|     |     |     | C R 1 |     |     |
| --- | --- | --- | ----- | --- | --- |
1
V
Q CC
1 2
|     |     |     | D   | C 3 |     |
| --- | --- | --- | --- | --- | --- |
1
D
|     |     |     | C 2 2 |     |     |
| --- | --- | --- | ----- | --- | --- |
V
CC
|     |     | V   |     | Q 2 |     |
| --- | --- | --- | --- | --- | --- |
|     |     | s   |     | 2   | R L |
R 2

The Class B and Class AB Push-Pull Amplifiers ◆ 333
instead of zero volts used with two supplies. Because the output is not biased at zero volts,
capacitive coupling is added to the output to isolate the load resistor from dc. Ideally, the
output voltage can have a peak-to-peak voltage equal to V , but in practice it does not quite
CC
reach these ideal values.
EXAMPLE 7–4 Determine the maximum ideal peak values for the output voltage and current in
Figure 7–17.
▶ FIGURE 7–17 V
CC
+20 V
R
1
C 470 V
1
Q
1
22 m F
D 1 C 3 V
out
D
2 470 m F
C 2 R L
Q 50 V
V 2
in
22 m F
R
2
470 V
Solution The maximum peak output voltage is
V 20 V
V out(peak) > V CEQ = 2 CC = 2 = 10 V
The maximum peak output current is
V CEQ 10 V
I out(peak) > I c(sat) = R = 50 V = 200 mA
L
Related Problem Find the maximum peak values for the output voltage and current in Figure 7–17 if
V is lowered to 15 V and the load resistance is changed to 30 V.
CC
Open the Multisim file EXM07-04 or the LT Spice file EXS07-04 in the Examples
folder on the website. Measure the maximum peak-to-peak output voltage.
Class B/AB Power
Maximum Output Power You have seen that the ideal maximum peak output current
for both dual-supply and single-supply push-pull amplifiers is approximately I , and
c(sat)
the maximum peak output voltage is approximately V . Ideally, the maximum average
CEQ
output power is, therefore,
P out = I out(rms) V out(rms)
Since
I out(rms) = 0.707I out(peak) = 0.707I c(sat)

334  ◆  BJT Power Amplifiers
and
|     |     |     | V        | = 0.707V |           | = 0.707V |     |
| --- | --- | --- | -------- | -------- | --------- | -------- | --- |
|     |     |     | out(rms) |          | out(peak) |          | CEQ |
then
|              |                 |                                     |                                           | P   | = 0.5I  | V         |                |
| ------------ | --------------- | ----------------------------------- | ----------------------------------------- | --- | ------- | --------- | -------------- |
|              |                 |                                     |                                           | out | c(sat)  | CEQ       |                |
|              | Substituting V  | 2 for V                             |                                           |     |         |           |                |
|              |                 | CC                                  | CEQ , the maximum average output power is |     |         |           |                |
| Equation 7–6 |                 |                                     |                                           | P   | 5 0.25I | V         |                |
|              |                 | >                                   |                                           | out |         | c(sat) CC |                |
|              | DC Input Power  | The dc input power comes from the V |                                           |     |         |           |  supply and is |
CC
|     |     |     |     | P   | DC = I CC | V CC |     |
| --- | --- | --- | --- | --- | --------- | ---- | --- |
Since each transistor draws current for a half-cycle, the current is a half-wave signal with
an average value of
I
c(sat)
I CC =
p
So,
|     |     |     |     |     | I      | V   |     |
| --- | --- | --- | --- | --- | ------ | --- | --- |
|     |     |     |     |     | c(sat) | CC  |     |
P DC =
p
Efficiency  An advantage of push-pull class B and class AB amplifiers over class A is a
much higher efficiency. This advantage usually overrides the difficulty of biasing the class
AB push-pull amplifier to eliminate crossover distortion. Recall that efficiency, h is defined
as the ratio of ac output power to dc input power.
P
|     |     |     |     |     | h   | out |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
=
|     |     |     |     |     | P   | DC  |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
The maximum efficiency, h , for a class B amplifier (class AB is slightly less) is devel-
max
oped as follows, starting with Equation 7–6.
|     |     |     |  P  | 0.25I | V         |            |       |
| --- | --- | --- | --- | ----- | --------- | ---------- | ----- |
|     |     |     | out | =     | c(sat) CC |            |       |
|     |     |     |     | P     | 0 .25I    | V          |       |
|     |     |     |     | out   |           | c (sat) CC |       |
|     |     |     |  h  | =     | =         | =          | 0.25p |
|     |     |     | max | P     | I         | V p        |       |
|     |     |     |     | DC    | c(sat)    | CC         |       |
>
| Equation 7–7 |     |     |     | H   | 5   | 0.79 |     |
| ------------ | --- | --- | --- | --- | --- | ---- | --- |
max
or, as a percentage,
|     |     |     |     |     | h = | 79% |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
max
Recall that the maximum efficiency for class A is 0.25 (25%).
EXAMPLE 7–5 Find the ideal maximum ac output power and the dc input power of the amplifier in
Figure 7–18.
Solution The ideal maximum peak output voltage is
|     |     |     |           |     | V CC | 20 V |        |
| --- | --- | --- | --------- | --- | ---- | ---- | ------ |
|     |     |     | V         | > V | =    | =    | = 10 V |
|     |     |     | out(peak) | CEQ | 2    | 2    |        |
The ideal maximum peak output current is
|     |     |     |     |     | V   | 10 V |     |
| --- | --- | --- | --- | --- | --- | ---- | --- |
CEQ
|     |     | I   | >         | I      | =   | =   | = 1.25 A |
| --- | --- | --- | --------- | ------ | --- | --- | -------- |
|     |     |     | out(peak) | c(sat) | R   | 8 V |          |
L

The Class B and Class AB Push-Pull Amplifiers  ◆  335
|     |     |     | ▶ FIGURE 7–18 |     |     |     |     |     |     | V   |     |
| --- | --- | --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- |
CC
+20 V
R 1
C 1 470 V
Q
1
22 m  F
|     |     |     |     |     |     |     |     |     | D   |     | C   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     |     | 1   |     | 3 V |
out
D 2
1000 mF
|     |     |     |     |     |     |     |     | C 2 |     |     | R   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
L
|     |     |     |     |     |     |     |     |     |     |     | Q 8 V |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
|     |     |     |     |     |     |     | V   |     |     |     | 2     |
s
22 m  F
R
2
470 V
The ac output power and the dc input power are
|     |     |     |     |     |  P = | 0.25I    | V = 0.25(1.25 A)(20 V)  |     | =   | 6.25 W |     |
| --- | --- | --- | --- | --- | ---- | -------- | ----------------------- | --- | --- | ------ | --- |
|     |     |     |     |     | out  | c(sat)   | CC                      |     |     |        |     |
|     |     |     |     |     |  P = | P + P    | + P                     |     |     |        |     |
|     |     |     |     |     | DC   | R1 R2    | Q1Q2                    |     |     |        |     |
|     |     |     |     |     |      | V2 V2    | I c(sat) V CC           |     |     |        |     |
|     |     |     |     |     |  =   | R1       | R2                      |     |     |        |     |
|     |     |     |     |     |      | +        | +                       |     |     |        |     |
|     |     |     |     |     |      | R        | R p                     |     |     |        |     |
|     |     |     |     |     |      | 1        | 2                       |     |     |        |     |
|     |     |     |     |     |      | (9.3 V)2 | (9.3 V)2 (1.25 A)(20 V) |     |     |        |     |
|     |     |     |     |     |  =   |          |                         |     |     | 8.33 W |     |
|     |     |     |     |     |      |          | + +                     |     |     | =      |     |
|     |     |     |     |     |      | 470 V    | 470 V                   | p   |     |        |     |
Related Problem Determine the ideal maximum ac output power and the dc input power in Figure 7–18
|     |     | for V | =   | 15 V and R | =   | 16 V. |     |     |     |     |     |
| --- | --- | ----- | --- | ---------- | --- | ----- | --- | --- | --- | --- | --- |
|     |     |       | CC  |            | L   |       |     |     |     |     |     |
Input Resistance
The complementary push-pull configuration used in class B/class AB amplifiers is, in
effect, two emitter-followers. The input resistance for the emitter-follower, where R  and
1
R  are the bias resistors, is
2
|           |                        | R = b | (r9 + | R )   R |    R    |     |     |     |     |              |     |
| --------- | ---------------------- | ----- | ----- | ------- | ------- | --- | --- | --- | --- | ------------ | --- |
|           |                        | in ac | e     | E       | 1 2     |     |     |     |     |              |     |
| Since R E | = R L , the formula is |       |       | 7       | 7       |     |     |     |     |              |     |
|           |                        | R 5 B | (r9 1 | R )     |  R    R |     |     |     |     |              |     |
|           |                        | in ac | e     | L       | 1 2     |     |     |     |     | Equation 7–8 |     |
|           |                        |       |       | 7       | 7       |     |     |     |     |              |     |
EXAMPLE 7–6 Assume that a preamplifier stage with an output signal voltage of 3 V rms and an
output resistance of 50 V is driving the push-pull power amplifier in Figure 7–18
(Example 7–5). Q  and Q  in the power amplifier have a b  of 100 and an r9 of  1.6 V.
|     |     |     |     |     | 1   | 2   |     |     | ac  |     | e   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Determine the loading effect that the power amplifier has on the preamp stage.
Solution Looking from the input signal source, the bias resistors appear in parallel because both
go to ac ground and the ac resistance of the forward-biased diodes is very small and
can be ignored. The input resistance at the emitter of either transistor is b ac (r e 9+ R L ).
|     |     | So, the signal source sees R |     |     |     | , R | , and b (r 9+ R | ) all in parallel. |     |     |     |
| --- | --- | ---------------------------- | --- | --- | --- | --- | --------------- | ------------------ | --- | --- | --- |
|     |     |                              |     |     |     | 1 2 | ac e            | L                  |     |     |     |
The ac input resistance of the power amplifier is
|     |     |     | R   | = b | (r9 + | R )   R   |  R = 100(9.6 V)  |  470 V  |  470 V | =   | 188 V |
| --- | --- | --- | --- | --- | ----- | --------- | ---------------- | ------- | ------ | --- | ----- |
|     |     |     |     | in  | ac e  | L 1       | 2                |         |        |     |       |
|     |     |     |     |     |       | 7         | 7                | 7       | 7      |     |       |

336 ◆ BJT Power Amplifiers
Obviously, this will have an effect on the preamp driver stage. The output resistance
of the preamp stage and the input resistance of the power amp effectively form a volt-
age divider that reduces the output signal from the preamp. The actual signal at the
power amp is
R 188 V
V in = R s + in R in V s = 238 V 3 V = 2.37 V
a b a b
Related Problem What would be the effect of raising the bias resistors in the circuit?
Darlington Class AB Amplifier
In many applications where the push-pull configuration is used, the load resistance is rela-
tively small. For example, an 8 V speaker is a common load for a class AB push-pull
amplifier.
As you saw in the previous example, push-pull amplifiers can present a quite low input
resistance to the preceding amplifier that drives it. Depending on the output resistance
of the preceding amplifier, the low push-pull input resistance can load it severely and
significantly reduce the voltage gain. In certain applications with low-resistance loads, a
push-pull amplifier using Darlington transistors can be used to increase the input resistance
presented to the driving amplifier and avoid severely reducing the voltage gain. The overall
ac beta of a Darlington pair is generally in excess of a thousand. Also, the bias resistors
can be greater because less base current is required. For example, if each transistor in
Figure 7–18 were replaced with a Darlington pair with a b of 100, the input impedance
ac
would be 18.8 kΩ instead of 188 Ω. Instead of loading the driving amplifier to 2.37 V as
shown in Example 7–6, this would have almost no effect on the input (loading it to 2.99 V.)
A Darlington class AB push-pull amplifier is shown in Figure 7–19. Four diodes are
required in the bias circuit to match the four base-emitter junctions of the two Darlington pairs.
▶ FIGURE 7–19 +V
CC
A Darlington class AB push-pull
amplifier.
R
1
C
1
D 1 Q 1 Q
2 C
D 2 3 V out
V
in
D
3
R
L
C 2 D 4
Q
4
Q
3
R
2
Darlington/Complementary Darlington Class AB Amplifier
In many cases it is preferred to use two matching npn transistors or two matching pnp
transistors for the power devices. One way to accomplish this is by using a complementary
Darlington or Sziklai pair. Recall that the Sziklai pair was introduced in Chapter 6. It is

The Class C Amplifier ◆ 337
similar to the traditional Darlington pair except it uses complementary transistors (one npn
and one pnp). Figure 7–20 shows a class AB push-pull amplifier with two matching npn
output power transistors (Q and Q ). The upper part of the push-pull configuration is a
2 4
traditional Darlington, and the lower part is a complementary Darlington. These transistors
are available in a single integrated circuit, which is the most common configuration.
+V ◀ FIGURE 7–20
CC
A Darlington/complementary
Darlington class AB push-pull
R amplifier.
1
C
1 Q
1
Traditional
Darlington
Q
D 2
1
Input D 2 Output
D
3
Q
3
Complementary
Darlington
C2 Q
4
R
2
–V
CC
SECTION 7–2 1. Where is the Q-point for a class B amplifier?
CHECKUP
2. What causes crossover distortion?
3. What is the maximum efficiency of a push-pull class B amplifier?
4. Explain the purpose of the push-pull configuration for class B.
5. How does a class AB differ from a class B amplifier?
6. What is the advantage of using a Sziklai pair in a push-pull amplifier?
7–3 The ClAss C AmPlifier
Class C amplifiers are biased so that conduction occurs for much less than 1808. Class
C amplifiers are more efficient than either class A or push-pull class B and class AB,
which means that more output power can be obtained from class C operation. The
output amplitude is a nonlinear function of the input, so class C amplifiers are not used
for linear amplification. They are generally used in radio frequency (RF) applications,
including circuits, such as oscillators, that have a constant output amplitude, and mod-
ulators, where a high-frequency signal is controlled by a low-frequency signal.
After completing this section, you should be able to
❑ Explain and analyze the operation of class C amplifiers
❑ Describe basic class C operation
◆ Discuss the bias of the transistor
❑ Discuss class C power dissipation

338 ◆ BJT Power Amplifiers
❑ Explain tuned operation
❑ Determine maximum output power
❑ Explain clamper bias for a class C amplifier
Basic Class C Operation
The class C amplifier is a nonlinear amplifier because the output is not a replica of the
input. Although it is not used in linear applications, it finds application in high-frequency
sine wave generators and RF oscillators. For this reason, the load is a resonant circuit as
shown in Figure 7–21(a), in which a common-emitter amplifier is used. The transistor is
biased below cutoff with the negative V supply, which puts the Q-point outside the load
BB
line. The ac source voltage has a peak value that is slightly greater than uV BB u + V BE so
that the base voltage exceeds the barrier potential of the base-emitter junction for a short
time near the positive peak of each cycle, as illustrated in Figure 7–21(b). During this short
interval, the transistor is turned on. When nearly the entire ac load line is used, as shown
in Figure 7–21(c), the ideal maximum collector current is I , and the ideal minimum
c(sat)
collector voltage is V .
ce(sat)
Power Dissipation
The power dissipation of the transistor in a class C amplifier is low because it is on for only
a small percentage of the input cycle. Figure 7–22(a) shows the collector current pulses.
Transistor conducts when
V BB + V BE V in exceeds uV BBu + V BE
V 0
in
+V
CC
C L
2
I 0
c
V (b) Input voltage and output current waveforms
C out
R I
B C
V in load line
I
–V C(sat)
BB
I
(a) Basic class C amplifier circuit c V
CE
V CE(sat) V CC
Q point
Input
voltage
(c) Load line operation
▲ FIGURE 7–21
Basic class C operation.

The Class C Amplifier ◆ 339
The time between the pulses is the period (T) of the ac input voltage. The collector current
and the collector voltage during the on time of the transistor are shown in Figure 7–22(b).
To avoid complex mathematics, we will assume ideal pulse approximations. Using this
simplification, if the output swings over the entire load, the maximum current amplitude
is I and the minimum voltage amplitude is V during the time the transistor is on.
c(sat) ce(sat)
The power dissipation during the on time is, therefore,
P D(on) = I c(sat) V ce(sat)
The transistor is on for a short time, t , and off for the rest of the input cycle. Therefore,
on
assuming the entire load line is used, the power dissipation averaged over the entire
cycle is
t t
P D(avg) = T on P D(on) = T on I c(sat) V ce(sat)
a b a b
I
c(sat)
I
c
V
in 0
0
t
on
V
CC
I c V ce
0 V ce(sat)
T 0
(a) Collector current pulses (b) Ideal class C waveforms
▲ FIGURE 7–22
Class C waveforms.
EXAMPLE 7–7 A class C amplifier is driven by a 200 kHz signal. The transistor is on for 1 ms, and the
amplifier is operating over 100% of its load line. If I c(sat) = 100 mA and V ce(sat) = 0.2 V,
what is the average power dissipation of the transistor?
Solution The period is
1
T = = 5 ms
200kHz
Therefore,
t
P D(avg) = T on I c(sat) V ce(sat) = (0.2)(100 mA)(0.2 V) = 4 mW
a b
The low power dissipation of the transistor operated in class C is important because, as
you will see later, it leads to a very high efficiency when it is operated as a tuned class
C amplifier in which relatively high power is achieved in the resonant circuit.
Related Problem If the frequency is reduced from 200 kHz to 150 kHz with the same on time, what is
the average power dissipation of the transistor?

340 ◆ BJT Power Amplifiers
Tuned Operation
As mentioned previously, the most common load for a class C amplifier is a parallel reso-
nant circuit (tank), as shown in Figure 7–23(a). The resonant frequency of the tank circuit
is determined by the formula f r = 1 (2p LC). The short pulse of collector current on
each cycle of the input initiates and sustai2ns the oscillation of the tank circuit so that an
output sinusoidal voltage is produce>d, as illustrated in Figure 7–23(b). The tank circuit
has high impedance only near the resonant frequency, so the gain is large only at this
frequency.
+V
CC
C L
2
C
3
V
C out
1 I
c
R
B
V
in
–V BB V out
(a) Basic circuit (b) Output waveforms
▲ FIGURE 7–23
Tuned class C amplifier.
The current pulse charges the capacitor to approximately +V
CC
, as shown in Figure
7–24(a). After the pulse, the capacitor quickly discharges and builds the magnetic field
around the inductor. Then, after the capacitor completely discharges, the inductor’s mag-
netic field collapses and then quickly recharges C to near V in a direction opposite to
CC
the previous charge. This completes one half-cycle of the oscillation, as shown in parts
(b) and (c) of Figure 7–24. Next, the capacitor discharges again, increasing the inductor’s
magnetic field. The inductor then quickly recharges the capacitor back to a positive peak
slightly less than the previous one, due to energy loss in the winding resistance. This com-
pletes one full cycle, as shown in parts (d) and (e) of Figure 7–24. The peak-to-peak output
voltage is therefore approximately equal to 2V .
CC
The amplitude of each successive cycle of the oscillation will be less than that of the
previous cycle because of energy loss in the resistance of the tank circuit, as shown in
Figure 7–25(a), and the oscillation will eventually die out. However, the regular recur-
rences of the collector current pulse re-energizes the resonant circuit and sustains the oscil-
lations at a constant amplitude.
When the tank circuit is tuned to the frequency of the input signal (fundamental), reen-
ergizing occurs on each cycle of the tank voltage, V, as shown in Figure 7–25(b). When
r
the tank circuit is tuned to the second harmonic of the input signal, re-energizing occurs on
alternate cycles as shown in Figure 7–25(c). In this case, a class C amplifier operates as a
frequency multiplier (*2). By tuning the resonant tank circuit to higher harmonics, further
frequency multiplication factors are achieved.

The Class C Amplifier  ◆  341
+V
CC
+
C L
– 1
C
2
Transistor conducts
(approximates a short)
|     | (a) C 1  charges to +V CC  at the input peak |     |     |     |
| --- | -------------------------------------------- | --- | --- | --- |
     when transistor is conducting.
| +V  |     |     | +V  |     |
| --- | --- | --- | --- | --- |
| CC  |     |     | CC  |     |
+V CC
| +                                           |     | –   | –                      |     |
| ------------------------------------------- | --- | --- | ---------------------- | --- |
| C 1                                         | L   | C 1 |                        | L   |
| –                                           |     | +   | +                      |     |
|                                             | 0   |     |                        | 0   |
|                                             | –V  |     |                        | –V  |
|                                             | CC  |     |                        | CC  |
| C                                           |     |     | C                      |     |
|                                             | 2   |     | 2                      |     |
| Transistor turns off (approximates an open) |     |     | Transistor remains off |     |
(b) C 1 discharges to 0 volts. (c) L recharges C in opposite direction.
1
| +V  |     |     | +V  |     |
| --- | --- | --- | --- | --- |
| CC  |     |     | CC  |     |
+V +V
CC CC
| –   |     | +   | +   |     |
| --- | --- | --- | --- | --- |
| C 1 | L   | C 1 |     | L   |
| +   | 0   | –   | –   | 0   |
|     |  –V |     |     | –V  |
|     | CC  |     |     | CC  |
| C   |     |     | C   |     |
|     | 2   |     | 2   |     |
Transistor remains off Transistor is off just prior to conducting
again to start another cycle
| (d) C 1 discharges to 0 volts. |     | (e) L recharges C | 1 . |     |
| ------------------------------ | --- | ----------------- | --- | --- |
▲ FIGURE 7–24
Resonant circuit action.

342 ◆ BJT Power Amplifiers
▶ FIGURE 7–25
Tank circuit oscillations. V is the
r
voltage across the tank circuit. V 0
r
(a)An oscillation will gradually die out (decay) due to energy loss.
The rate of decay depends on the efficiency of the tank circuit.
I 0
c
V 0
r
(b)Oscillation at the fundamental frequency can be sustained by short
pulses of collector current.
I 0
c
V 0
r
(c) Oscillation at the second harmonic frequency
Maximum Output Power
Since the voltage developed across the tank circuit has a peak-to-peak value of approxi-
mately 2V , the maximum output power can be expressed as
CC
V2 (0.707V )2
P out = R rms = R CC
c c
0.5V2
CC
Equation 7–9 P 5
out R
c
R is the equivalent parallel resistance of the collector tank circuit at resonance and repre-
c
sents the parallel combination of the coil resistance and the load resistance. It usually has a
low value. The total power that must be supplied to the amplifier is
P T = P out + P D(avg)
Therefore, the efficiency is
P
Equation 7–10 H 5 out
P 1 P
out D(avg)
When P out 77 P D(avg) , the class C efficiency closely approaches 1 (100%).

The Class C Amplifier ◆ 343
EXAMPLE 7–8 Suppose the class C amplifier described in Example 7–7 has a V equal to 24 V and
CC
the R is 100 V. Determine the efficiency.
c
Solution From Example 7–7, P D(avg) = 4 mW.
0.5V2 0.5(24 V)2
P out = R CC = 100 V = 2.88 W
c
Therefore,
P 2.88 W
h = out = = 0.999
P out + P D(avg) 2.88 W + 4 mW
or, as a percentage, 99.9%.
Related Problem What happens to the efficiency of the amplifier if R is increased?
c
Clamper Bias for a Class C Amplifier
Figure 7–26 shows a class C amplifier with a base bias clamping circuit. The base-emitter
junction functions as a diode.
+V ◀ FIGURE 7–26
CC
Tuned class C amplifier with clamper
bias.
C L
2
V
out
V in Q
C 1 R 1
When the input signal goes positive, capacitor C is charged to the peak value with the
1
polarity shown in Figure 7–27(a). This action produces an average voltage at the base of
approximately -V
p
. This places the transistor in cutoff except at the positive peaks, when
the transistor conducts for a short interval. For good clamping action, the R C time con-
1 1
stant of the clamping circuit must be much greater than the period of the input signal. Parts
(b) through (f) of Figure 7–27 illustrate the bias clamping action in more detail. During
the time up to the positive peak of the input (t 0 to t 1 ), the capacitor charges to V p - 0.7 V
through the base-emitter diode, as shown in part (b). During the time from t to t , as
1 2
shown in part (c), the capacitor discharges very little because of the large RC time constant.
The capacitor, therefore, maintains an average charge slightly less than V p - 0.7 V.
Since the dc value of the input signal is zero (positive side of C ), the dc voltage at
1
the base (negative side of C 1 ) is slightly more positive than -(V p - 0.7 V), as indicated
in Figure 7–27(d). As shown in Figure 7–27(e), the capacitor couples the ac input signal
through to the base so that the voltage at the transistor’s base is the ac signal riding on a dc
level slightly more positive than -(V p - 0.7 V). Near the positive peaks of the input volt-
age, the base voltage goes slightly above 0.7 V and causes the transistor to conduct for a
short time, as shown in Figure 7–27(f).

344  ◆  BJT Power Amplifiers
+V
CC
Base-emitter diode
|     |     |     |     |     |     | C L |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2
|     |     |     |     |     |     |     |     |     |     | V  –0.7 V |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- |
p
|     |     |     | «V  | –0.7 V |     |     |     |     |     | + – | + – |
| --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
|     | V p |     |     | p      |     |     |     |     |     |     |     |
|     |     |     |     | + –    |     |     | V   | p   |     |     |     |
|     | 0   |     |     |        |     | Q   |     |     |     |     |     |
–V
|     | p          |            |     | C   | R   |     |     |     |     |     |     |
| --- | ---------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |            |            |     | 1   | 1   |     |     |     | V   |     | R   |
|     | Q conducts | Q conducts |     |     |     |     | 0   |     | in  |     | 1   |
t t
0 1
0.7 V
–V p
| (a) |     |     |     |         |     |     | (b) |     |     |     |                |
| --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | -------------- |
|     |     |     | «V  |  –0.7 V |     |     |     |     | 0 V |     | –(V p  –0.7 V) |
p
|     |     |     | +   | –   |     |     |     |     |     | + – |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
V
|     | V p |      |     |     |     |     | p   |     |     |     |     |
| --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | t V  |     |     |     |     |     |     | V   |     | R   |
| 0   |     | 2 in |     |     | R 1 |     | 0   |     | in  |     | 1   |
t t
0 1
–V
|     | –V  |     |     |     |     |     |     | p   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
p
| (c) |     |     |     |     |     |     | (d) |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
0 V
« –(V  –0.7 V)
p
V
|     |     |     |     |     |      | b   |     | +0.7 V |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | ------ | --- | --- | --- |
|     |     |     | +   | –   |      |     |     |        | 0 V |     |     |
|     |     |     |     |     | Base |     |     | V      |     |     |     |
b
C
1
|     |     | V   |     |     |     |     |     | «  –(V – 0.7 V) |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --------------- | --- | --- | --- |
| 0   |     | in  |     |     | R 1 |     |     | p               |     |     |     |
Q conducts
| (e) |     |     |     |     |     |     |     | (f) |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
▲ FIGURE 7–27
Clamper bias action.
EXAMPLE 7–9 Determine the voltage at the base of the transistor, the resonant frequency, and the
peak-to-peak value of the output signal voltage for the class C amplifier in Figure 7–28.
|     |     | Solution |     |     |     | V    | (1.414)(1 V) | >   | 1.4 V |     |     |
| --- | --- | -------- | --- | --- | --- | ---- | ------------ | --- | ----- | --- | --- |
|     |     |          |     |     |     | s(p) | =            |     |       |     |     |
The base is clamped at
|     |     |     |     |     |     | -(V | 0.7) | 20.7 V dc |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --------- | --- | --- | --- |
s(p) - =
The signal at the base has a positive peak of +0.7 V and a negative peak of
|     |     |     |     |     |     | -V (-0.7 V) | -1.4 V |     | 0.7 V 22.1 V |     |     |
| --- | --- | --- | --- | --- | --- | ----------- | ------ | --- | ------------ | --- | --- |
|     |     |     |     |     |     | s(p) +      | =      | -   | =            |     |     |