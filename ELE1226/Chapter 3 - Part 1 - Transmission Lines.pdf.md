Transmission Lines

Basic Principle
Transmission line is a current carrying
conductor
.

Transmission lines are used to transmit electric energy and
signals from one point to another, specifically from a
source(generator) to a load.
Examples include the connection between a transmitter and an
antenna, connection between computers in a network, or
connection between a hydroelectric generating plant and a
substation several hundreds miles away.
A Structure, which can guide electrical energy from one place to
another
is called Transmission Line.

Fundamentals of Transmission Line
• There are two types of commonly used transmission
lines.
Transmission Line
Co-axial cable Parallel wire
( Unbalanced) (Balanced)
• Balanced line is made of two parallel conductors
spaced from one another by a distance of 1/2 inch upto
several inches.
• Insulating spacers may be used in the wires to be
separated.
• Unbalanced line has one conductor at the center
and outer braided conductor which is grounded.
• Of the two types of transmission lines, co-axial is
most widely used

Co-axial Cable

Continued….
Frequency Range:
• Co-axial cables carries signals of higher-frequency
ranges from 100 kHz to 500 MHz.
Applications:
• Co-axial cable is used when unbalanced properties are
needed, as in interconnection of a broadcast transmitter
to its grounded antenna.
• It is also employed at UHF and microwave frequencies
to avoid risk of radiation from the transmission line itself.
1. Telephone cables.
2. Cable TV system (for cable connections).
3. Local Area Networks (LAN) for computers.

Continued….
Fig.
Connection between Dish Antenna and TV
:
Receiver

Comparison between Parallel Wire and Co-axial Cable

Equivalent Circuit Of Transmission Line
Fig. General Equivalent Circuit of Transmission Line

RF Equivalent Circuit
Fig. Transmission Line RF Equivalent Circuit

Primary Constants of Transmission Line
• Consider a long transmission line consisting of two
parallel uniform conductors carrying current, there is a
magnetic field around the conductors and voltage drop
along them.
• The existence of magnetic field indicates that the lines
have series inductance (L) and voltage drop indicates
the presence of series resistor (R).
Effect of Primary Constant on Transmission line:
• The primary constants take into account both the
forward and return lines.
• They are constant, in that they do not vary with voltage
or current, however, they are frequency dependent to
some extent.
• The series resistance R increases with frequency as a
result of skin effect.

Continued…
• The inductance is almost independent of frequency for open lines, but
tends to decrease with increasing frequency for screened cables.
• The capacitance C is almost independent of frequency whereas the
conductance G tends to increase with frequency because of increasing
dielectric loss with increase in frequency.
• Voltage applied across the conductor produces an electric field
between the conductor and charge them. This shows that lines have
Shunt capacitance (C) and Shunt conductance (G).
• The four constants R, G, L and C are called primary constants of
transmission line.
• When these constants are uniformly distributed along the line it is called
uniform transmission line shown in Fig.
Four primary constants:
R - Series resistance, ohms/unit length
L - Series inductance, heneries/unit length
C - Shunt capacitance, farads/unit length
G - Shunt conductance, susceptance/unit length

Secondary Constants of Transmission Line
• There are two secondary constants of
transmission line.
(i) Characteristic impedance (Z ) and
O
(ii) Propagation constant ().

Characteristic Impedance (Z )
O
•
Any circuit that consists of series and shunt
impedances must have an input impedance.
•
For the transmission line this input impedance
will depend on the type of line, its length and
termination at the far end.
Definition:
Characteristic impedance of a transmission
line, Z is the impedance measured at the
O
input of this line when its length is infinite.
•
Method of Calculation:
•
If a line has infinite length, all the power fed into
it will be absorbed, because the voltage drops
across the inductance and leakage current
through capacitance.

Continued…

Continued….

Continued….
Therefore,
Zo=√R+jwL / √G+jwc
•
Equation shows the characteristic impedance of
transmission line may be complex.
•
At radio frequencies, (or at high frequencies) the
resistive components are ignored.
•
L >> R, C >> G
•
 Z = √L/√c
O
•

•
. . L is measured in H/m and C in f/m.
.
•
At low frequencies
•
R >> L, G >> C
•
 Zo= √R/√G
•
The characteristic impedance Z for a telephone
O
line is between 200 to 600 .

Advantages/ Disadvantages of Transmission Line
Advantages
(i) Simple construction.
(ii) Flexible.
(iii) Higher mechanical strength.
(iv) Less expensive.
Disadvantages
(i) Increase in power loss with increase
in frequency.
(ii) Cannot handle high voltages.

Losses in Transmission Line
• There are three ways in which energy, applied to
a transmission line may be dissipated before
reaching the load are −
1. Radiation loss.
2. Conductor heating loss (or I2R loss).
3. Dielectric heating loss.

Continued….
1 Radiation Loss
• Radiation losses occur because a transmission line
may act as an antenna if the separation between
conductors is an appreciable fraction of a wavelength.
• This occurs more to parallel-wire lines than co-axial
lines.
• Radiation losses increase with frequency for a given
transmission line.
2 Conductor Heating (or I2R) Loss
Conductor heating loss is proportional to the current
and therefore inversely proportional to the characteristic
impedance.It is also increased with frequency, because
of skin effect.

Continued….
3. Dielectric Heating Loss
• Dielectric heating is proportional to the voltage
across the dielectric and hence inversely
proportional to the characteristic impedance for
any power transmitted.
• This loss also increases with frequency for any
given dielectric medium.
• For air, dielectric heating remains negligible.
• For co-axial lines at 1 GHz, these losses vary
from as much as 200 dB/100 m for a solid-
dielectric, flexible 6 mm line.

Standing Waves
•
Definition:
•
The forward and reflected waves on the
incorrectly terminated transmission line produce
an interference pattern known as standing wave.
•
A standing wave is the unique distribution of voltage
and current along the transmission line that is not
terminated in its characteristic impedance.
•
The concept of standing wave can be best
understood by considering the two cases of
impedance mismatch at load or the antenna
end of the transmission line.
•
(i) An open circuit and (ii) A short
circuit

Shorted Load
Fig. Standing Waves on a Shorted
Transmission Line

Continued…..
The waveform below the transmission line shows the
voltage and current at each point on the line.
•We can measure these voltages and current at each
point with the help of multimeter.
•As shown the voltage is zero while the current is
maximum because short circuit means zero impedance.
•All the power is reflected back towards the source.
•The voltage and current variations distribute themselves
according to the wavelength of the signal.
•The pattern repeats for every one-half wavelength.
•The voltage and current levels at the source will be
dependent on the signal wavelength and actual line.

Open Load
Fig. Standing Waves on an Open-Circuit
Transmission Line

Open circuit means an infinite impedance, so
that voltage at the end of the line is maximum
and the current is zero.
• All the energy is reflected, thereby setting up
this stationary pattern of voltage and current
standing waves.
• Practically, transmission line won’t have a
short or open.
• Instead, the load impedance will not be
equal to the transmission line (characteristics)
impedance.

Mismatch in Load:
The antenna will have reactive component, either inductive
or capacitive as well as its resistance.
•The mismatch will produce standing waves, but with less
amplitude, their distribution is shown in Fig
Fig. Transmission Line with Mismatched Load with
resulting Standing Waves

Resonant Line
A line terminated in other than characteristic
impedance is called a resonant line.
Non-Resonant Line
•A line terminated in its characteristics
impedance is called a non-resonant or flat line

Reflection in Transmission Lines
Reflection of energy occurs when there is an impedance
irregularity i.e. when the primary constants of the line are
not uniform along the line or the terminated impedance at
the far end is different from Z .
O
•This reflection will be maximum when line is open
circuit (terminating impedance Z = ).
R
•This reflection will be negligible (or zero) when line
is short circuit
(i.e. Z = 0).
R
•This reflection normally is undesirable on transmission
line.
•If a line is terminated by its characteristic
impedance does not reflect power, such a line is
called non-resonant line. The reflection coefficient of
such line is zero. If Z Z
R O Zo = ZR- Z 0 / Z R+ Z 0

Standing Wave Ratio (SWR)
| If Z |   Z | , some of the power is absorbed in the  |
| ---- | ---- | --------------------------------------- |
|      | R    | O                                       |
load and rest is reflected back.

Fig. Standing Wave
|     | •   | Thus as shown in Fig, one set of  |
| --- | --- | --------------------------------- |
waves V and I travelling towards the load and the
reflected set is travelling back to source.

Continued…..
Definition of Standing Wave:
The two sets of travelling wave travelling
in opposite direction set-up an interference
pattern known as standing waves.
Standing Wave Ratio (SWR) - Definition:
The ratio of maximum and minimum
magnitudes of current or voltage on the line
having standing wave is called Standing Wave
Ratio (SWR).

The magnitude of standing waves on a
transmission line is determined by the ratio of the
maximum current to the minimum current along the line.
SWR = Vmax/Vmin
SWR = Imax/Imin =Vmax/Vmin
=Imax/Imin
•For a properly terminated transmission line,
Load impedance =
Characteristic impedance
i.e. Z =Z
L O
 No reflection takes place.
 V =V
max min
  For ideal case
SWR= 1

Reflection Coefficient (K or R)
If a finite piece of line is terminated in an impedance
not equal to characteristic impedance (i.e. Z  Z )
R O
then some of the power will be absorbed by
termination and remaining power will be reflected
towards source.
If V is the incident voltage and V is the
i r
reflected voltage wave, then their ratio will tell us
what is happening along the line.
Definition:
The ratio of reflected voltage to incident
voltage is called reflection coefficient (K).
K= Vr/Vi or K= Ir/Ii

If the line is terminated in its characteristic
| impedance i.e. Z |     |  = Z | , then there is no reflected  |     |
| ---------------- | --- | ---- | ----------------------------- | --- |
|                  |     | L    | O                             |     |
voltage so that .K=0
If the line is open or shorted, the total reflection
| occurs. Z |   Z | . That is V |  and V |  are same. |
| --------- | ---- | ----------- | ------ | ---------- |
|           | L    | O           | r      | i          |
In this case   K=1

Voltage Standing Wave Ratio (VSWR)
The ratio of maximum voltage to minimum
voltage along a transmission line is called
VSWR.
Taking only r.m.s. values,
|     |     | V   |     | =   |        | |V | + |V | |   |
| --- | --- | --- | --- | --- | ------ | --------- | --- |
|     |     | max |     |     |        | i         | r   |
|     |     | V   | =   | |V  | | − |V | |         |     |
|     |     | min |     |     | i      | r         |     |
V   r.m.s. value of incident voltage
i
V  r.m.s. value of reflected voltage

r
By definition,
|                                                 | VSWR=|Vmax|= |V |     |     |     | | + |V | |      |     |
| ----------------------------------------------- | --------------- | --- | --- | --- | ------ | ------ | --- |
|                                                 |                 |     |     |     | i      | r      |     |
|                                     |Vmin|   |V |                 |     |     |     |        | | − |V | |   |
|                                                 |                 |     |     |     |        | i      | r   |

Continued….

Continued….

Impedance Matching
The best way to prevent a mismatch between the antenna
and transmission lines is correct design.
•But, practically mismatches occurs.
i.e. the antenna resistance may be other than the
characteristic impedance of the line or the antenna may be
inductive or capacitive.
•One solution is to tune the antenna, by adjusting its length.
•Also, we can insert impedance matching circuit or antenna
tuner between the transmitter and the transmission line.
•This can be balun (balance to unbalance transformer) or
LC, L, T or  network.
•These circuits will make the transmitter to behave properly
but will not reduce the SWR on the transmission line.

Stubs
It is possible to connect sections of open or short
circuited line known as stub or tuning stub in shunt
with the main line at a certain point to effect the
impedance matching.
• The matching with the help of tuning stub or
stub is called stub matching and it has following
advantages.
(i) Length (l) and characteristic
impedance (Z ) remains unchanged.
O
(ii) Mechanically, it is possible to
add adjustable susceptance in shunt with the line.
•A stub matching is of two types.
Stub Matching
Single Stub Matching Double Stub
Matching

Single Stub Matching
A type of transmission lines frequently employed for single stub
matching is shown in Fig.
Fig.: Single Stub Matching

Continued….
The main element of this transformer is a short circuited
section of line whose open end is connected to the main
line at a particular distance from the load end.
•Where the input conductance at that point is equal to
the characteristic conductance of the line, and the stub
length is adjusted to provide a susceptance equal in
value but opposite in sign, to the input susceptance of
the main line at that point.
•So that, the total susceptance of the main line at that
point is zero.
•The combination of stub and the line will thus present a
conductance which is equal to the characteristic
impedance of the line, i.e. the main length of the HF
transmission line will be matched.

Advantages &Demerits of Single Stub
Matching
Advantages of short circuited stub −
(i) Less power radiation and
(ii) Effective length variation is possible by
shorting bar, thus, a short circuited stub is invariably
used. For lossless short circuited stub V = 0.
R
Demerits of Single Stub Matching
•The single stub matching suffers from the two main
disadvantages as follows:
(i)The range of terminating impedances which can be
transferred is limited.
(ii)It is useful only for a fixed frequency because as
the frequency varies, the position of stub has to be
varied.

Double Stub Matching
The disadvantages of single stub matching
are overcome by using double stub
matching as shown in Fig.
Fig. Double Stub Matching

Balun
A Balun or a balance to unbalance
transformer, is a circuit element used to
connect a balanced line to unbalanced line. i.e. it
is used to connect an unbalanced (coaxial) line
to a balance antenna such as a dipole.
• As shown in Fig. here the windings
associated with the balanced
system is symmetrically arranged with respect to
a grounded electrostatic shield so that stray
capacitances inevitably present will not
introduce unbalance.

Continued…
Fig. Balanced to Unbalanced Transformation
With The Help of Tuned Transformer