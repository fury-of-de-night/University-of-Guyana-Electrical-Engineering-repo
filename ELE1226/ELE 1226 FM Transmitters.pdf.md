FM Transmitters

What is FM ?

The Core Concept of Modulation
MODULATION: SUPERIMPOSING AN INFORMATION AM VS. FM: AM VARIES THE CARRIER WAVE'S FM FREQUENCY BEHAVIOR: POSITIVE VOLTAGE PEAKS
SIGNAL ONTO A CONSTANT CARRIER SINE WAVE TO AMPLITUDE (HEIGHT) WHILE KEEPING FREQUENCY COMPRESS THE WAVE (HIGHER FREQUENCY), WHILE
TRANSMIT DATA. CONSTANT; FM VARIES THE FREQUENCY NEGATIVE PEAKS STRETCH IT (LOWER FREQUENCY)
(TIMING/SPACING) WHILE KEEPING AMPLITUDE
CONSTANT.

Mathematical Definition of FM
• Mathematical Wave Formula: The complete FM wave is expressed by
integrating the frequency deviation over time:
𝑡
| 𝑠 𝑡 = | 𝐴 cos(2𝜋𝑓 | 𝑡 + ׬ | 𝑚 𝜏 | 𝑑𝜏) |
| ----- | --------- | ----- | --- | --- |
|       | 𝑐         | 𝑐     |     |     |
0

The Modulation Index (β) and System
Performance
Wideband FM Advantage: Unlike
Modulation Index (β): A unitless
AM (which distorts past a
ratio calculated as β = Δf / fm,
modulation index of 1.0), FM can
representing peak frequency
operate with a β much higher
deviation divided by the highest
than 1 to achieve superior noise
modulating signal frequency.
immunity and signal preservation.

The History Of
FM
The Inventor (1933): Edwin
Howard Armstrong invents FM
radio to eliminate static, offering
much clearer sound than AM.

How Does an FM Transmitter work

The Audio Input Stage
Biasing & Filtering
• R2 (4.7kΩ): Provides DC biasing
to the internal FET of the electret mic.
• C1 (0.001µF): Shunts high-frequency
RF noise to ground, preventing interference.
• Signal Path: Clean audio is delivered to
the base of transistor Q1.

The Active Engine: 2N3904
Dual-Purpose Design
The NPN transistor handles both
audio amplification and RF oscillation
simultaneously. This minimalism
ensures low power draw and circuit
efficiency.
Thermal Stability
R1 (470Ω) provides emitter
degeneration, stabilizing the DC
operating point against temperature
fluctuations and gain variations.

Resonant Frequency Control
The LC Tank Circuit
• Defined by Inductor L1 and
Variable Capacitor VC1. The
frequency is calculated using
the resonance formula:

Modulation Mechanism
• Junction Capacitance: Voice
voltage shifts the transistor’s
internal electrical capacitance.
• Frequency Deviation: This
capacitance shift alters the
speed (frequency) of the radio
wave.
• Audio Fidelity: The radio wave
frequency perfectly mirrors
the microphone's sound.
• Low Distortion: Proper setup
keeps the sound clear and
ungarbled.

The Feedback Loop
• Sustaining Oscillation
• C2 (4.7pF) provides the critical positive feedback from
collector to emitter. Without this link, the LC circuit
would ring briefly and then fall silent.
• This continuous re-injection of energy maintains a stable
carrier wave suitable for transmission across the FM
spectrum.

APPLICATIONS

• Radio Broadcasting
• Wireless Audio Systems
• Emergency Communication
• Two-Way Communication
• Television Audio Systems
• Educational Projects