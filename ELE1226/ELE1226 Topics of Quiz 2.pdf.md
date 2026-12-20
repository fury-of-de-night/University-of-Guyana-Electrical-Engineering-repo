FM Generation and its Types

FM SIGNAL DEMODULATION
and Types of Demodulators
ABSTRACT
This document provides a comprehensive examination of Frequency Modulation (FM) signal
demodulation techniques. Demodulation is the critical process of extracting the original
information signal from a modulated carrier wave. This study explores the fundamental principles
of FM demodulation, the various types of demodulator circuits and systems, their operational
characteristics, advantages, and limitations. The document covers six major demodulator types:
Slope Detectors, Phase-Locked Loop (PLL) Demodulators, Foster-Seeley Discriminators, Ratio
Detectors, Quadrature Detectors, and Digital FM Demodulators. Each demodulator is analyzed in
terms of linearity, noise rejection, complexity, and practical applications. This comprehensive
review serves as a resource for students and professionals in electrical engineering,
telecommunications, and radio frequency (RF) engineering.

TABLE OF CONTENTS
 1. INTRODUCTION
 1.1 Background on Modulation
 1.2 What is Demodulation?
 1.3 Importance of FM Demodulation
 2. FUNDAMENTALS OF FM MODULATION AND DEMODULATION
 2.1 FM Modulation Principles
 2.2 Frequency Deviation and Modulation Index
 2.3 Bandwidth and Carson's Rule
 2.4 Demodulation Process Overview
 3. TYPES OF FM DEMODULATORS
 3.1 Slope Detector (Linear Detector)
 3.2 Phase-Locked Loop (PLL) Demodulator
 3.3 Foster-Seeley Discriminator
 3.4 Ratio Detector
 3.5 Quadrature Detector
 3.6 Digital FM Demodulators
 4. PERFORMANCE CHARACTERISTICS AND COMPARISON
 5. APPLICATIONS AND MODERN TRENDS
 6. REFERENCES

1. INTRODUCTION
1.1 Background on Modulation
Modulation is a fundamental technique in telecommunications and signal processing that allows
information to be transmitted efficiently over long distances. The process involves taking a low-
frequency information signal (baseband signal) and combining it with a high-frequency carrier
wave to create a modulated signal. There are three primary types of modulation:
 Amplitude Modulation (AM): Information is encoded by varying the amplitude of the carrier
wave.
 Frequency Modulation (FM): Information is encoded by varying the frequency of the carrier
wave.
 Phase Modulation (PM): Information is encoded by varying the phase of the carrier wave.
FM has become the standard modulation technique for VHF broadcasting, mobile communications,
and many other applications due to its superior noise immunity compared to AM.
1.2 What is Demodulation?
Demodulation (also called detection) is the reverse process of modulation. It is the technique used
at the receiver to extract the original information signal from the modulated carrier wave. Without
demodulation, the received signal would be useless—the information would remain 'locked' within
the high-frequency carrier and could not be heard, displayed, or processed. The demodulator circuit
must sense the changes in the carrier wave (in FM, these are frequency changes) and convert them
back into the original baseband signal.
1.3 Importance of FM Demodulation
FM demodulation is critical in modern communications because:
 It enables reception of FM radio broadcasts with high fidelity and low noise.
 It is essential in mobile phone systems, satellite communications, and television sound.
 Efficient demodulation improves signal-to-noise ratio (SNR) and overall system performance.
 Different applications require demodulators with specific characteristics—some prioritize
simplicity, others require high linearity or excellent noise rejection.
 Modern demodulators based on digital signal processing enable flexible, software-defined
implementations.

2. FUNDAMENTALS OF FM MODULATION AND DEMODULATION
2.1 FM Modulation Principles
In Frequency Modulation, the carrier frequency shifts above and below a center frequency in
proportion to the amplitude of the modulating signal. If we express the FM signal mathematically:
s(t) = Ac cos[ωc·t + Δω·∫m(t)dt]
where:
 Ac = Amplitude of the carrier
 ωc = Angular frequency of the unmodulated carrier
 Δω = Maximum frequency deviation
 m(t) = The modulating (information) signal
 t = Time
Unlike AM, the amplitude of an FM signal remains constant. Only the frequency varies, which gives
FM superior immunity to amplitude noise because amplitude variations are naturally rejected by
the limiter stage in the demodulator.
2.2 Frequency Deviation and Modulation Index
Two key parameters characterize FM signals:
Frequency Deviation (Δf): The maximum shift in frequency from the carrier frequency when the
modulating signal reaches its peak value. For example, in FM radio broadcasting, Δf = 75 kHz.
Modulation Index (β or m): Defined as β = Δf / fm, where fm is the frequency of the modulating
signal. The modulation index determines the bandwidth occupied by the FM signal and affects the
number of significant sidebands.
2.3 Bandwidth and Carson's Rule
The bandwidth of an FM signal is not simply 2·Δf as one might expect. Instead, it is given by
Carson's Rule:
BW = 2(Δf + fm) = 2·fm(β + 1)
Carson's Rule accounts for the fact that FM signals generate multiple sidebands. For narrowband
FM (NBFM), where β << 1, the bandwidth approaches 2·fm. For wideband FM (WBFM), where β >>
1, the bandwidth approaches 2·Δf.

2.4 Demodulation Process Overview
FM demodulation can be broadly divided into the following stages:
 Reception and Filtering: The FM signal is received and filtered to remove out-of-band noise.
 Limiting (optional): An amplitude limiter removes any amplitude variations, ensuring a
constant-amplitude signal.
 Demodulation/Detection: The core demodulation process converts frequency variations back
into voltage variations. Different demodulator types accomplish this in different ways.
 Low-Pass Filtering: A filter removes any high-frequency components, leaving only the baseband
signal.
 Amplification (optional): The signal may be amplified to a usable level.

3. TYPES OF FM DEMODULATORS
3.1 Slope Detector (Linear Detector)
Principle of Operation
The Slope Detector converts FM to AM by exploiting the frequency-dependent response of a tuned
circuit. It operates on the principle that frequency changes on the 'slope' of a resonance curve
produce proportional amplitude changes, which are then detected using a simple diode AM
detector.
Circuit Description
The circuit consists of:
 A tuned LC circuit with resonance frequency slightly offset from the carrier frequency (typically
0.5 to 1.0 times fm from fc)
 A diode detector (AM detector)
 An output filter
How It Works: As the FM signal's frequency moves above and below the carrier, it moves up and
down the slope of the tuned circuit's frequency response. When the frequency increases, more
signal passes through (moves toward resonance). When frequency decreases, less signal passes
through (moves away from resonance). This creates an AM signal that is then demodulated by a
diode detector.
Advantages:
 Extremely simple circuit design
 Low component count and cost
 No special components required
Disadvantages:
 Poor linearity over the operating range
 Significant distortion if deviation is large
 Noise at carrier amplitude is not well rejected
 Limited bandwidth
 Sensitive to component variations and aging
 Output amplitude is difficult to control
Typical Applications:
Simple AM/FM receivers, basic educational demonstrations, analog circuits where cost is the
primary concern.

3.2 Phase-Locked Loop (PLL) Demodulator
Principle of Operation
A Phase-Locked Loop (PLL) is a feedback control system that 'locks' a voltage-controlled oscillator
(VCO) to the frequency of an incoming signal. In FM demodulation, the PLL tracks the instantaneous
frequency of the FM signal, and the control voltage needed to maintain lock is directly proportional
to the frequency deviation—which is proportional to the original information signal.
Circuit Components
 Phase Comparator (Phase Detector): Compares the phase of the incoming FM signal with the
output of the VCO. Produces an error voltage proportional to the phase difference.
 Voltage-Controlled Oscillator (VCO): An oscillator whose frequency is controlled by an input
voltage. When the control voltage is zero, it oscillates at the center (free-running) frequency.
 Low-Pass Filter: Filters the phase comparator output to extract the control voltage.
 Feedback Path: Connects the VCO output back to the phase comparator.
How It Works:
1. The FM signal enters the phase comparator.
2. The VCO output also enters the phase comparator.
3. If the VCO frequency is slower than the FM signal's instantaneous frequency, the phase
comparator produces a positive error voltage.
4. This positive voltage increases the VCO frequency (bringing it closer to the FM frequency).
5. If the VCO is too fast, a negative error voltage decreases the VCO frequency.
6. The system reaches an equilibrium where the VCO frequency tracks the FM signal frequency.
7. The error voltage (control voltage) contains the demodulated information.
Advantages:
 Excellent linearity across a wide frequency range
 Exceptional noise immunity
 Can handle frequency drift in the received signal
 Lock range and capture range are design parameters that can be optimized
 Available as integrated circuits (ICs)
Disadvantages:
 More complex than simpler demodulators
 Requires careful design to avoid instability
 VCO tuning must be linear
 Lock-in time adds to receiver startup delay
 Susceptible to frequency drift if not well designed
Typical Applications:

Modern FM radio receivers, mobile phone systems, communication transceivers, frequency
synthesizers, satellite receivers. The PLL has become the dominant FM demodulation technique in
professional and consumer applications.
3.3 Foster-Seeley Discriminator
Principle of Operation
The Foster-Seeley Discriminator (also called a discriminator or frequency discriminator) converts
FM to AM using a transformer-based circuit. It exploits the frequency-dependent voltage division
created by the primary and secondary coils of a tuned transformer.
Circuit Description
 Primary Tuned Circuit: An LC circuit tuned to the carrier frequency fc
 Center-Tapped Secondary: The transformer's secondary coil is center-tapped
 Two Diodes: One diode in each branch of the center-tapped secondary
 Load Resistors: One across each half of the secondary
 Output Network: Capacitors and resistors to extract the demodulated signal
How It Works:
The primary and secondary coils of the transformer couple the FM signal. At the carrier frequency,
the impedance of the primary is maximum and the transformer provides equal voltage to both
halves of the secondary (by symmetry). Both diodes conduct equally, producing equal but opposite
output voltages that sum to zero.
When the FM signal frequency increases above the carrier frequency, the primary impedance
decreases (tuned circuit is inductive off-resonance), and more current flows. This causes the
voltage across the secondary to shift toward one half, causing one diode to conduct more than the
other. The imbalance produces a voltage proportional to the frequency deviation.
When frequency decreases, the opposite occurs. The output voltage is thus proportional to
frequency deviation.
Advantages:
 Better linearity than slope detector
 Relatively simple circuit
 Good frequency-to-voltage conversion
 Provides bilateral sensitivity (S-curve)
Disadvantages:
 Requires a balanced transformer
 Sensitive to transformer coupling coefficient
 Amplitude noise is not automatically rejected (requires a separate limiter stage)

 Less commonly used in modern designs due to transformer size and cost
Typical Applications:
Older FM radio receivers (1950s–1980s), some professional broadcast equipment. Less common in
modern consumer equipment.
3.4 Ratio Detector
Principle of Operation
The Ratio Detector is an improved version of the Foster-Seeley Discriminator. It retains the basic
discriminator structure but adds a series diode arrangement and a large capacitor across the output
to provide automatic gain control (AGC) and significantly better amplitude noise rejection.
Circuit Description
The circuit is similar to the Foster-Seeley Discriminator but with:
 Two diodes arranged in series (cathode-to-cathode or anode-to-anode)
 A large capacitor (typically 1-10 µF) connected across the output pair of diodes
 Slightly different load resistor configuration
 Center-tapped transformer
How It Works:
At the carrier frequency, both diodes conduct equally, and the sum of their forward voltages
remains constant due to the series arrangement. The large capacitor charges to this sum voltage
and holds it constant.
As frequency deviates, one diode conducts more and the other less, but their total conduction (and
thus total voltage drop) varies. However, the large capacitor provides negative feedback: if the total
conduction increases (total voltage drop increases), the capacitor acts to regulate the voltage,
effectively limiting the voltage change.
The output is taken across individual load resistors as before, producing a demodulated signal. The
series diode arrangement and the large capacitor together provide automatic gain control—the
demodulated signal amplitude remains relatively constant even if the input FM signal amplitude
changes.
Advantages:
 Excellent amplitude noise rejection—no separate limiter required
 Automatic gain control (AGC) built-in
 No lock-in delay
 Good temperature stability

 Symmetrical output characteristics
Disadvantages:
 More complex than slope detector
 Requires careful transformer design
 Larger capacitor values needed
 Less common in modern integrated circuit form
Typical Applications:
FM broadcast radio receivers (especially older models), high-quality analog receivers, some
professional broadcast equipment where tube-based circuits are preferred.

3.5 Quadrature Detector
Principle of Operation
The Quadrature Detector uses a 90-degree phase shift network to separate the in-phase (I) and
quadrature (Q) components of the FM signal. By combining these components in a multiplier
(mixer), the output is proportional to the frequency deviation.
Circuit Description
 Input FM Signal: The incoming FM signal is split into two paths
 Path 1 (I-channel): Direct path—the unmodified FM signal
 Path 2 (Q-channel): The FM signal is passed through a 90-degree phase shift network
 Product Detector (Mixer): Multiplies the I and Q signals together
 Low-Pass Filter: Removes high-frequency components, leaving the demodulated baseband
signal
How It Works:
For an FM signal of the form: s(t) = A·cos[ωc·t + Δω·∫m(t)dt]
The I-channel contains: cos[ωc·t + Δω·∫m(t)dt]
The Q-channel (90° shift) contains: sin[ωc·t + Δω·∫m(t)dt]
Multiplying these together yields (using trigonometric identities):
I(t) · Q(t) = 0.5·sin[2ωc·t + 2Δω·∫m(t)dt] + 0.5·sin[2Δω·∫m(t)dt]
The first term (at 2ωc) is removed by the low-pass filter, leaving:
Output ∝ sin[2Δω·∫m(t)dt] ≈ 2Δω·m(t) (for small deviations)
The output is proportional to the frequency deviation, which is proportional to the original
modulating signal.
Advantages:
 Good linearity over a wide range
 Excellent for integrated circuit implementation
 Flexible—phase shift network can be optimized
 Can operate at various frequency ranges
 Good noise performance
Disadvantages:
 Requires precise 90-degree phase shift
 Phase shift network must maintain constant phase shift over frequency range

 More complex than slope detector
Typical Applications:
Integrated circuit FM receivers, consumer FM tuners, digital signal processing demodulators,
software-defined radio (SDR).
3.6 Digital FM Demodulators
Overview
Digital FM demodulation involves sampling the FM signal at a rate higher than the highest
frequency component (Nyquist criterion) and processing the samples using digital signal
processing (DSP) algorithms. This approach offers unparalleled flexibility and performance.
Types of Digital Demodulators:
Zero-Crossing Detector
Counts the zero crossings of the FM signal. The rate of zero crossings is directly proportional to
frequency. Simple but requires clean signal with sharp transitions.
Arctangent Demodulator
Uses mathematical operations on the complex signal (I and Q components) to compute the
instantaneous frequency: f(t) = (1/2π)·d[atan2(Q,I)]/dt. Provides excellent linearity and noise
performance.
Phase-Locked Loop (Digital)
A digital implementation of the analog PLL using Z-transform theory. The VCO is replaced by a
numerically controlled oscillator (NCO), and the phase comparator is implemented digitally.
Frequency Discriminator (DSP)
Computes frequency as the rate of change of phase. Highly linear and flexible. Can adapt to signal
characteristics in real-time.
Advantages:
 Programmable—algorithms can be changed via software
 Excellent linearity and noise performance
 Can implement adaptive demodulation
 Can be used for multiple modulation schemes
 No component tolerance or aging issues
 Can include built-in signal conditioning and error correction
 Suitable for integration with other digital signal processing
Disadvantages:

 Requires analog-to-digital converter (ADC) with sufficient resolution and sampling rate
 Computationally intensive (though modern processors handle this easily)
 Requires knowledge of digital signal processing theory
 Adds cost due to ADC and processor
Typical Applications:
Software-defined radio (SDR), digital receivers, modern communications systems, satellite
receivers, advanced radar systems, test and measurement equipment.

4. PERFORMANCE CHARACTERISTICS AND COMPARISON
The following table summarizes the key performance characteristics and suitability of the six
demodulator types:

Demodulator  Linearity  Complexity  Cost  AM  Bandwidth  Applications
Rejection
Slope  Poor  Very Low  Very Low  Poor  Limited  Simple receivers
Detector
| PLL  | Excellent  | Medium  | Medium  | Good  | Wide  | Modern  |
| ---- | ---------- | ------- | ------- | ----- | ----- | ------- |
receivers
Discriminator  Good  Medium  Medium  Fair  Good  Older FM radios
|     | Excellent  | Medium- | Medium  | Excellent  | Good  | FM broadcast  |
| --- | ---------- | ------- | ------- | ---------- | ----- | ------------- |
Ratio
| Detector    |       | High    |      |       |       |                  |
| ----------- | ----- | ------- | ---- | ----- | ----- | ---------------- |
| Quadrature  | Good  | Low-    | Low  | Good  | Wide  | IC               |
|             |       | Medium  |      |       |       | implementations  |
Digital  Excellent  High  Variable  Excellent  Very Wide  SDR, modern
systems

Detailed Performance Parameters:

Linearity: Output voltage is proportional to input frequency deviation. Better linearity means less
distortion.
Complexity: Circuit or algorithmic complexity—simpler designs cost less and are easier to
implement.
Cost: Component cost and manufacturing complexity.
AM Rejection: Ability to ignore amplitude noise and variations in the received signal.
Bandwidth: Frequency range over which the demodulator maintains linear operation.
Applications: Typical use cases and industries where the demodulator is most suitable.
|     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |

5. APPLICATIONS AND MODERN TRENDS
5.1 Current Applications
FM Radio Broadcasting: Slope detectors and ratio detectors in older receivers; PLLs and
quadrature detectors in modern receivers.
Mobile Communications: Advanced digital demodulators for GSM, CDMA, LTE, and 5G systems.
Satellite Communications: Digital demodulators with adaptive algorithms for varying signal
conditions.
Television Audio: FM sound carriers in analog TV and PAL/NTSC systems.
Radar Systems: FM demodulation for frequency-modulated continuous-wave (FMCW) radar.
Wireless Microphones: PLL and digital demodulators for license-free wireless microphone
systems.
Telemetry and Remote Sensing: Digital demodulators for sensor data transmission.
5.2 Modern Trends
 Software-Defined Radio (SDR): Demodulation algorithms are implemented entirely in software,
allowing a single receiver to handle multiple modulation schemes.
 Digital Signal Processing: Modern demodulators exploit advanced DSP techniques including
filtering, equalization, and error correction.
 Integrated Circuits: Highly integrated receiver chips combine amplification, filtering, analog-to-
digital conversion, and demodulation on a single die.
 Adaptive Algorithms: Demodulators that automatically adjust parameters based on signal
quality.
 Wideband Reception: Modern receivers can handle signals across wide frequency ranges
simultaneously.
 Low Power Design: Emphasis on energy-efficient demodulation for battery-powered devices.
 Integration with Processing: Demodulation stages are tightly coupled with forward error
correction and channel decoding.

6. REFERENCES
1. Lathi, B. P. (2009). Modern Digital and Analog Communication Systems (4th ed.). Oxford
University Press.
2. Proakis, J. G., & Salehi, M. (2008). Digital Communications (5th ed.). McGraw-Hill.
3. Sklar, B. (2001). Digital Communications: Fundamentals and Applications (2nd ed.). Prentice
Hall.
4. Carlson, A. B., Crilly, P. B., & Rutledge, J. C. (2002). Communication Systems (4th ed.). McGraw-
Hill.
5. Freeman, R. L. (2004). Fundamentals of Telecommunications (2nd ed.). Wiley-Interscience.
6. Haykin, S. (2001). Communication Systems (4th ed.). John Wiley & Sons.
7. Kennedy, G., & Davis, B. (1993). Electronic Communication Systems (3rd ed.). McGraw-Hill.
8. Couch, L. W. (2013). Digital and Analog Communication Systems (8th ed.). Prentice Hall.
9. Oppenheim, A. V., Willsky, A. S., & Nawab, S. H. (1997). Signals and Systems (2nd ed.). Prentice
Hall.
10. Smith, S. W. (2002). Digital Signal Processing: A Practical Guide for Engineers and Scientists.
Newnes.
11. Rappaport, T. S. (2002). Wireless Communications: Principles and Practice (2nd ed.). Prentice
Hall.
12. IEEE Journal on Selected Areas in Communications (various issues on digital communications
and receivers).

--- End of Document ---

FM TRANSMITTERS
This report outlines the foundational concepts, historical context, technical operation, and
common applications of Frequency Modulation (FM) transmitters, based on the provided
presentation by Dheeraj Ghansham, Jit Sharma, Torian Quallis, Suraj Danraj, Ezikel
Williams, and Shemar Yarris.
History and Core Concepts
Edwin Howard Armstrong invented FM radio in 1933. The technology was developed to
eliminate static, resulting in a much clearer sound when compared to Amplitude
Modulation (AM).
Mathematically, the complete FM wave is defined by integrating the frequency deviation
over time. This mathematical wave formula is expressed as: $s(t) = A_c \cos(2\pi f_c t +
\int_0^t m(\tau) d\tau)$
Additionally, system performance is directly evaluated through the Modulation Index
($\beta$).
How an FM Transmitter Works
The operation of an FM transmitter is driven by a precise sequence of electronic stages,
turning an audio input into a stable radio frequency output.
Audio Input and Filtering
 Resistor R2 (4.7kΩ) provides necessary DC biasing to the internal FET of the electret
microphone.
 Capacitor C1 (1pF) shunts high-frequency RF noise to ground to prevent
interference.
 This filtering ensures that a clean audio signal is delivered to the base of transistor
Q1.
The Active Engine
 The 2N3904 NPN transistor acts as the active engine, simultaneously handling
audio amplification and RF oscillation.
 This dual-purpose design is highly e(cid:431)icient and ensures a low power draw.
 Thermal stability against temperature fluctuations and gain variations is achieved
through emitter degeneration, provided by resistor R1 (470Ω).

Resonant Frequency Control
 The circuit utilizes an LC Tank Circuit defined by Inductor L1 and Variable Capacitor
VC1 to control the frequency.
 The resonant frequency is calculated using the specific formula: $f =
\frac{1}{2\pi\sqrt{L \cdot C}}$.
Modulation Mechanism
 Voice voltage introduced into the system shifts the internal electrical junction
capacitance of the transistor.
 This specific capacitance shift alters the speed or frequency of the radio wave.
 With a proper setup, the resulting radio wave frequency perfectly mirrors the
microphone's sound, maintaining low distortion and clear audio.
The Feedback Loop
 Capacitor C2 (4.7pF) is critical for sustaining oscillation by providing positive
feedback from the collector to the emitter.
 Without this vital feedback link, the LC circuit would ring only briefly and then fall
silent.
 The continuous re-injection of energy maintains a stable carrier wave that is
suitable for transmission across the FM spectrum.
Applications of FM Transmitters
The clear signal reproduction of FM technology allows it to be used across a variety of fields
and industries. Primary applications include:
 Radio Broadcasting
 Wireless Audio Systems
 Emergency Communication
 Two-Way Communication
 Television Audio Systems
 Educational Projects

AM TRANSMITTER
Table of Contents
Introduction &
Objectives………………………………..1
Concept of Amplitude Modulation………2-3
Modulation index and signals…………….4-5
Sideband and Bandwidth…………………6
Power distribution analysis……………….7
Carrier Variations………………………….8
Applications of AM………………………9
Conclusion ………………………………..10
References………………………………….11

Introduction
This presentation provides an introduction to the fundamentals of Amplitude
Modulation (AM), a foundational technique in electronic communications used to
send information such as voice, music, or data over long distances. It works by
takin high frequency radio wave, called the carrier and changing its amplitude to
match audio signal.
The core objectives are
-structural mechanics of an AM wave
- analyze how the modulation index (m) governs signal quality and prevents
destructive overmodulation,
-examine the spectral distribution of upper and lower sidebands that dictate
channel bandwidth (BW=2f m).
- Why AM wastes power sending a baseline signal that carries no actual
information and how upgraded systems like Double Sideband and Single Sideband
solve this problem to save power.

The second slide gives us a brief introduction on the core definition and the
concept of Amplitude Modulation
What is Amplitude Modulation
Amplitude Modulation is a way to hitch a sound signal, such as voice or music,
onto a stronger radio wave so it can travel long distances through the air. Since a
normal voice cannot travel far on its own, they use a high-frequency radio wave,
called a carrier wave, to do the heavy lifting. During this process, we keep the
speed of the radio wave the same, meaning its frequency stays strictly constant.
Instead, the wave's height or amplitude is adjusted, making it grow taller or shorter
to perfectly mirror the natural ups and downs of our sound signal.
Diagram representing amplitude Modulation transmitter. It shows the step by step
process of how an audio signal is combined with a radio wave and amplified so it
can be broadcast through an antenna.

The system relies on four basic elements:
- Carrier Signal: A high-frequency sinusoidal wave that serves as the long-
distance transmission vehicle.
-
- Modulating Signal: The baseband source material containing the data or
voice intelligence.
- Modulated Wave: The resulting composite output wave launched into the
channel.
- Envelope: The boundary line traced by the sequential voltage peaks of the
final AM wave, which precisely mirrors the geometric profile of the original
information signal.

Modulation index
Slide 3, this section explains that the modulation index, represented by the variable
m, is a simple number used to measure the depth or amount of modulation applied
to a carrier wave. It acts as a volume control or quality checkpoint, comparing the
strength of our sound signal against the strength of the baseline radio wave. It is
calculated using the formula:
(cid:3023)
(cid:3288)
m=
(cid:3023)
(cid:3278)
Where Vm is the peak voltage (maximum size) of the sound signal, and Vc is the
peak voltage of the radio carrier wave. Because it compares two voltages, it is a
dimensionless ratio, meaning it has no physical units like volts or inches.
The value of this number completely dictates the clarity and quality of the
communication signal, dividing it into two main zones:
- Normal / Undermodulation (m≤1): This is the safe, standard operating zone
for communication systems. Under this condition, the sound signal is not
overpowering the radio wave, leaving the outer boundary—or envelope—
completely intact. This allows simple, low-cost receiver circuits to extract
the original audio data cleanly and clearly.
- Overmodulation (m>1): This represents a destructive state that happens
when the information signal voltage exceeds the carrier wave voltage. This
excess strength forces the radio wave’s height to drop completely to zero and
break apart, clipping the envelope. Overmodulation leads to severe audio
distortion at the receiver end and generates “harmonic splatter”—which is

electronic noise that spills over and interferes with neighboring radio
channels. To prevent this, engineering systems utilize built-in volume limits
or dynamic compressors before the modulation stage.

Sidebands and Bandwidth
The fourth slide discusses sidebands and bandwidth; it explains that the modulation
process acts like a frequency mixer, pushing our low-frequency sound information
up into the radio frequency (RF) spectrum. This process generates two new,
symmetrical frequencies on both sides of our center carrier frequency (fc), which
are known as sidebands:
- Upper Sideband (USB): The frequency positioned right above the carrier,
calculated as fc +fm.
- Lower Sideband (LSB): The frequency positioned right below the carrier,
calculated as fc−fm.
Because of these two sidebands, the total channel Bandwidth (BW)or the amount
of space the radio station takes up on the airwaves is exactly double the highest
frequency of our sound signal (fm)
Bandwidth(BW)=2fm
For example, if you use a 5 kHz audio signal to modulate a carrier, it will create
sidebands on both sides, requiring a total channel bandwidth allocation of exactly
10 kHz to transmit the signal clearly without losing any data.

Power Distribution Analysis
In the presentation, we also talked about how the power is shared between the
carrier wave and two information sidebands, which is calculated using the formula:
(cid:2870)
𝑚
𝑃 = 𝑃 (cid:4678)1 + (cid:4679)
(cid:3047) (cid:3030)
2
When running at a perfect 100% Modulation index, a major design flaw is
revealed: the steady carrier wave(Pc) eats up exactly two-thirds of the total system
power, leaving only one-third for the actual upper and lower sidebands. Because
the carrier wave never changes and carries absolutely no voice or data itself,
conventional AM is highly power-inefficient. This means two-thirds of the
transmitter’s energy is completely wasted on a baseline reference signal, while the
real information is trapped inside the low-power sidebands.

Carrier Variations (Sidebands)
In the sixth slide the presentation introduces advanced types of AM designed to fix
the power and space waste of standard AM by getting rid of the carrier wave before
transmitting.
- Double Sideband Suppressed Carrier (DSB-SC): This method completely
removes the power-wasting center carrier wave, sending out only the upper
and lower sidebands. While this makes the system much more power-
efficient, it makes the receiver circuits a lot more complicated because the
radio must artificially recreate and line up a new carrier signal to read the
data.
- Single Sideband Suppressed Carrier (SSB-SC): This technique takes
efficiency a step further by removing the carrier and filtering out one entire
sideband, leaving only a single sideband (either USB or LSB) to carry the
information. By doing this, SSB cuts the required airwave space (bandwidth)
exactly in half, completely maximizes power efficiency, and cuts down on
background static noise. This makes it highly reliable for long-distance
communication.

Applications of AM
The presentation concludes by highlighting how amplitude modulation principles
are used across many everyday and advanced technologies. In the public sector,
conventional AM remains a staple for commercial AM radio stations and older
analog television broadcasting. For short-range wireless tasks, it serves as the
foundation for telemetry devices like automated garage door openers and remote
keyless entry keyfobs. It is also a critical tool for short-distance personal
communication through Citizens Band (CB) radios. In aviation and critical
logistics, the highly reliable nature of AM makes it the primary choice for clear
voice communication across commercial and military aircraft.

Conclusion
In conclusion, while standard AM wastes over two-thirds of its power on a blank
carrier wave, its low cost and simple design keep it vital for aviation and
broadcasting. Furthermore, fixing these classic power and bandwidth limitations
directly led to advanced radio systems and the high-speed wireless networks we
rely on today.

References
Principles of electronic communication systems 5th edition.pdf

SUPERHETERODYNE RECEVIER

LINEAR MULTIPLIERS AND ITS TYPES
Table of Contents
Introduction 1
Linear Multipliers 2
Basic Operation 2
Types 3
Applications 3
Advantages And Limitations 4
Advantages 4
Limitations 4
References 5

Introduction
What is a Multiplier?
A multiplier in electronics and communication systems is a circuit or device that produces an
output proportional to the product of two input signals. In simpler terms, it "multiplies" two signals
together.
There are two categories of multipliers:
● Analog Multiplier
● Digital Multiplier
Note: This handout focusses on Analog Multiplier.
Multipliers
Analog Digital
Double
Balanced Shift-and- Array Booth’s
Gilbert Cell IC Multipliers Balanced Wallace Tree
Modulators Add Multipliers Algorithm
Mixers
Diagram showing Multipliers and its sub-categories
1

Linear Multipliers
Analog multiplier, also known as Linear Multipliers, is a type of IC that performs mathematical
multiplication of two signals and can be used as a balanced modulator. It uses differential
amplifiers operating in a linear mode.
Linear multipliers have three main functions: modulation, mixing, and signal processing, together
these functions allow for signals to be transmitted, received and processed with efficiency and
precision.
1. Within modulation, a linear multiplier combines a carrier signal with an information signal to
create sidebands, enabling efficient transmission of data whilst removing the carrier to save
power and bandwidth.
2. During mixing, the multiplier changes the signal from one frequency to another, which is
necessary in receivers where the incoming radio frequencies are converted to intermediate
frequencies for easier filtering and amplification.
3. For signal processing, linear multipliers are used in phase detectors and analog computing
circuits that carry out signal operations.
Basic Operation
A linear multiplier is based on the principle that the output voltage is directly proportional to the
product of the two input voltages. This multiplication is carried out by the use of differential
amplifier stages that are biased to stay within their linear operation region.
The equation:
V ∝ V * V
out in1 in2
This allows for the multiplication for signals, and allow for creating sidebands for modulation,
shift frequencies for mixing and perform mathematical operation in signal processing.
2

Types
1. Balanced Modulators: these types eliminate the carrier and output only the sidebands, which
makes them ideal for efficient modulation.
2. Gilbert cell: They are widely used integrated circuits; they enable precise multiplication
through a transistor network and are common in mixer and modulators.
3. Analog IC multipliers: these are integrated chips that are specifically designed for
multiplication task, often used in signal processing
4. Double balanced mixers: specializes multipliers that provide exceptional isolation between
input singles, reducing unwanted interference in frequency conversion.
Applications
When it comes to linear multipliers, they are used over several areas in communication and signal
processing:
● Modulation systems: used within AM (Amplitude Modulation) and SSB (Signal Sideband)
transmitter to combine the carrier and information signals, allowing for efficient data
transmission. This makes it possible to send data efficiently while keeping bandwidth under
control.
● Mixers in Receivers: necessary for frequency conversion, translating incoming radio signals
to intermediate frequencies to simplify filtering and amplification.
● Phase Detectors: utilized in (PLLs) phase-locked loops to compare signal phases and maintain
synchronization in communications systems.
● Analog Computing circuits: use to perform mathematical operations such as multiplication,
division, or squaring in specialized analog processors. These applications show how flexible
the basic principle of multiplication can be when applied to different problems.
● Instrumentation: applied in measurement systems where signals must be multiplied for
compared, such as spectrum analyzers and modulators, it shows that they rely on them for
accurate readings.
3

Advantages And Limitations
Advantages
1. Their advantages are that they provide precise multiplication, which is essential in
modulation, mixing, and phase detection. This accuracy ensures that signals are processed
without losing critical information.
2. They are also highly versatile, appearing in modulators, mixers, phase detectors, and etc.
These are very efficient in systems such as single sideband (SSB), multipliers enable carrier
suppression and bandwidth savings.
3. Modern designs also benefit from integration; many multipliers are available as compact
integrated circuits, such as Gilbert cells, which improve reliability and reduce circuit size.
Limitations
1. Their design can be complex, especially in balanced or double-balanced configurations, which
require careful biasing and symmetry.
2. Practical devices may also suffer from nonlinearity, introducing distortion if not properly
designed or operated.
3. Cost can be a factor, since specialized IC multipliers are more expensive than simpler
alternatives.
4. Some multiplier circuits consume more power, which restricts their use in low-power or
portable systems.
4

References
Frenzel, L. E. (2015). Principles of electronic communication systems (5th ed.). McGraw‑Hill
Education.
5

MIXERS AND TYPES
Introduction
In the world of radio frequency (RF) engineering, mixers play a crucial role in signal
processing and communication systems. These versatile components are essential for
frequency conversion, modulation, and demodulation in various applications, ranging
from simple radio receivers to complex satellite communication systems. This
comprehensive article will delve into the function, types, and applications of mixers in
RF systems, providing a thorough understanding of their importance in modern
wireless technology.
What is an RF Mixer?
Definition and Basic Concept
An RF mixer, also known as a frequency mixer, is a three-port electronic device used
to combine two input signals to produce an output signal with a different frequency.
The primary function of a mixer is to perform frequency translation, which involves
shifting the frequency of an input signal to a higher or lower frequency.
Key Components of an RF Mixer
The three ports of an RF mixer typically consist of:
RF Input (Radio Frequency Input)
LO Input (Local Oscillator Input)

IF Output (Intermediate Frequency Output)
The Fundamental Function of Mixers in RF Systems
Frequency Conversion
The primary function of a mixer in RF systems is to perform frequency conversion.
This process involves multiplying two input signals in the time domain, which results
in the generation of new frequency components in the output signal.
Mathematical Representation
The mixing process can be represented mathematically as follows:
Let's consider two input signals:
1. RF signal: A * cos(ω1t)
2. LO signal: B * cos(ω2t)
The output of the mixer can be expressed as:
IF output = K A B * [cos((ω1 + ω2)t) + cos((ω1 - ω2)t)]
Where:
 K is the conversion gain of the mixer
 ω1 is the angular frequency of the RF signal
 ω2 is the angular frequency of the LO signal
This equation demonstrates that the output contains two new frequency components:
the sum (ω1 + ω2) and the difference (ω1 - ω2) of the input frequencies.

Upconversion and Downconversion
Mixers can perform two types of frequency conversion:
1. Upconversion: The process of shifting a signal to a higher frequency
2. Downconversion: The process of shifting a signal to a lower frequency
Table: Comparison of Upconversion and Downconversion
Types of RF Mixers
RF mixers can be classified based on various criteria, including their construction,
operating principle, and performance characteristics.
Active vs. Passive Mixers
Active Mixers
Active mixers use transistors or other active components to perform the mixing
function. They typically provide conversion gain and better isolation between ports.
Key characteristics of active mixers:
 Provide conversion gain
 Better port-to-port isolation
 Higher power consumption

 More complex circuitry
 Better performance at higher frequencies
Passive Mixers
Passive mixers use non-linear passive components, such as diodes, to perform the
mixing function. They are simpler in design but introduce conversion loss.
Key characteristics of passive mixers:
 Introduce conversion loss
 Simpler design
 Lower power consumption
 Better linearity
 Lower cost
Single-Balanced vs. Double-Balanced Mixers
Single-Balanced Mixers
Single-balanced mixers use two diodes or transistors in a balanced configuration.
They provide better isolation between the LO and RF ports compared to unbalanced
mixers.
Key characteristics of single-balanced mixers:
 Moderate LO-to-RF isolation
 Moderate LO-to-IF isolation
 Unbalanced IF port
 Simpler design compared to double-balanced mixers
Double-Balanced Mixers

Double-balanced mixers use four diodes or transistors in a ring configuration. They
offer superior isolation between all ports and better suppression of unwanted mixing
products.
Key characteristics of double-balanced mixers:
 Excellent isolation between all ports
 Better suppression of even-order harmonics
 Balanced IF port
 More complex design
 Higher cost
Table: Comparison of Single-Balanced and Double-Balanced
Mixers
Key Performance Parameters of RF Mixers
Understanding the performance parameters of RF mixers is crucial for selecting the
appropriate mixer for a specific application. The following are some of the most
important parameters:

Conversion Loss/Gain
Conversion loss (for passive mixers) or conversion gain (for active mixers) is the ratio
of the desired IF output power to the RF input power, usually expressed in decibels
(dB).
Noise Figure
The noise figure is a measure of the degradation in signal-to-noise ratio (SNR) caused
by the mixer. It is typically expressed in dB and is an important parameter in receiver
design.
Linearity
Linearity is a measure of the mixer's ability to process signals without introducing
distortion. Key linearity parameters include:
1. 1 dB Compression Point (P1dB): The input power level at which the output power
deviates from the ideal linear response by 1 dB.
2. Third-Order Intercept Point (IP3): A measure of the mixer's ability to handle
strong interfering signals without generating inter-modulation products.
Isolation
Isolation refers to the ability of the mixer to prevent signal leakage between its ports.
Good isolation is essential for maintaining signal integrity and preventing unwanted
interactions between components.

Table: Typical Performance Parameters for Different Mixer
Types
Applications of RF Mixers
RF mixers find applications in various fields of electronics and communications.
Some of the most common applications include:
Superheterodyne Receivers
Superheterodyne receivers use mixers to down-convert the received RF signal to a
fixed intermediate frequency (IF) for easier amplification and filtering.
Transmitters
In transmitters, mixers are used to up convert the base-band or IF signal to the desired
RF frequency for transmission.
Frequency Synthesizers
Mixers play a crucial role in frequency synthesizers, which are used to generate
precise and stable frequencies for various applications.
Modulation and Demodulation
Mixers are essential components in modulation and demodulation circuits for various
communication systems, including AM, FM, and digital modulation schemes.

Radar Systems
In radar systems, mixers are used for both transmit and receive functions, helping to
generate and process the radar signals.
Test and Measurement Equipment
Spectrum analyzers, network analyzers, and other RF test equipment use mixers for
frequency conversion and signal processing.
Design Considerations for RF Mixers
When designing or selecting an RF mixer for a specific application, several factors
need to be considered:
Frequency Range
The mixer must be capable of handling the desired input and output frequency ranges
for the application.
Power Handling Capability
The mixer should be able to handle the expected input power levels without saturating
or becoming damaged.
Spurious Response
Designers must consider the generation of unwanted mixing products and implement
appropriate filtering to remove them.
Impedance Matching
Proper impedance matching at all ports is crucial for optimal performance and
minimizing signal reflections.

Noise Performance
For receiver applications, the noise figure of the mixer is a critical parameter that
affects the overall system sensitivity.
Linearity Requirements
The mixer's linearity should be sufficient to handle the expected signal dynamics
without introducing significant distortion.
Size and Cost Constraints
Depending on the application, size and cost may be important factors in mixer
selection or design.
Advanced Mixer Architectures
As RF technology continues to evolve, new mixer architectures have been developed
to meet the demands of modern communication systems:
Image-Reject Mixers
Image-reject mixers are designed to suppress the image frequency, which is an
unwanted byproduct of the mixing process. These mixers use phase cancellation
techniques to eliminate the image response without requiring additional filtering.
Subharmonic Mixers
Subharmonic mixers use harmonics of the LO signal for mixing, allowing for the use
of a lower frequency LO. This can be advantageous in applications where high-
frequency LO generation is challenging or expensive.
Quadrature Mixers

Quadrature mixers generate in-phase (I) and quadrature (Q) outputs, which are 90
degrees out of phase with each other. These mixers are essential for modern digital
modulation schemes and direct conversion architectures.
Table: Comparison of Advanced Mixer Architectures
Challenges and Future Trends in RF Mixer Design
As wireless communication systems continue to evolve, RF mixer design faces
several challenges and opportunities:
Wide-band Operation
The demand for wide-band and multi-band systems requires mixers capable of
operating over increasingly broad frequency ranges.
Higher Frequencies
The push towards millimeter-wave and terahertz frequencies for 5G and beyond
presents challenges in mixer design and implementation.
Improved Linearity
As spectrum congestion increases, mixers with higher linearity are needed to handle
strong interfering signals.
Integration and Miniaturization

The trend towards highly integrated RF front-ends requires mixers that can be easily
integrated with other components on a single chip.
Energy Efficiency
Battery-powered devices and green communication initiatives drive the need for more
energy-efficient mixer designs.
Software-Defined Radio (SDR)
The flexibility required by SDR systems places new demands on mixer performance
and adaptability.
Conclusion
RF mixers are fundamental components in modern wireless communication systems,
playing a crucial role in frequency conversion, modulation, and demodulation.
Understanding the function, types, and performance parameters of RF mixers is
essential for engineers and designers working in the field of RF and microwave
engineering.
As technology continues to advance, mixers will need to evolve to meet the demands
of higher frequencies, wider bandwidths, and more complex modulation schemes. The
ongoing research and development in mixer design promise to deliver innovative
solutions that will shape the future of wireless communication systems.

SOFTWARE DEFINED RATIOS