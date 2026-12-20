Propagation in VLF/LF Frequency Band
• Very Low Frequency (VLF) - 3 kHz to 30 kHz
• Low Frequency (LF) - 30 kHz to 300 kHz
• These frequencies are primarily used for long-distance
communication, particularly in maritime and aviation
applications.

Surface Wave Propagation
• Surface waves generally consist of low frequencies which are about
several kilohertz to several megahertz, normally in the range of 3 kHz to
3 MHz.
• Surface wave propagation refers to the transmission of electromagnetic
waves along the surface of a medium, such as the Earth or water.
• Surface waves typically exhibit lower attenuation compared to other
wave types, allowing them to travel longer distances without significant
loss of signal strength.
• surface waves can penetrate conductive materials, such as seawater,
but are less effective in high-loss environments (e.g., urban areas with
buildings).

Surface Wave Propagation
Commonly used in maritime communication, navigation systems, and
other applications where long-distance, reliable communication is
required.
Capable of traveling beyond the horizon, overcoming obstacles, and
maintaining signal strength over large distances.
Performance can be influenced by environmental factors, such as terrain,
weather conditions, and changes in surface conductivity.

Free Space Loss (F.S.L.)
Free Space Loss (F.S.L.) refers to the reduction in power density of
an electromagnetic wave as it propagates through free space without
any obstacles.
Mathematical Expression:
F.S.L. is typically expressed in decibels (dB) using the formula:
FSL(dB) = 20log (d) + 20log (f) + 32.45
10 10
where d is the distance in kilometers and f is the frequency in
megahertz (MHz).
As the distance between the transmitter and receiver increases,
F.S.L. increases, leading to lower signal strength at the receiver.

Free Space Loss (F.S.L.)
• Higher frequencies experience greater F.S.L., making them
more susceptible to signal degradation over long distances.
• Used in the design and analysis of wireless communication
systems, including satellite communications and terrestrial links.
• In practical scenarios, F.S.L. must be combined with other loss
factors (e.g., reflection, absorption, and diffraction) for accurate
system modeling.
• Understanding F.S.L. is essential for effective communication
system design, ensuring reliable connectivity over intended
distances.

Fresnel Zone
• The Fresnel zone is the area of space between the two
antennas which the radio signal travels
• For clear Line of sight Fresnel zone should be clear of obstacles
• It depends on the distance and frequency

•
| there       |      | must       |       | be  |
| ----------- | ---- | ---------- | ----- | --- |
| sufficient  |      | clearance  |       |     |
| around      |      | the        | line  | of  |
| sight       | for  | the        | link  | to  |
perform correctly
•
This is known as “0.6
| x  1st  | Fresnel  |     | Zone”  |     |
| ------- | -------- | --- | ------ | --- |
clearance

Fading
Fading refers to the variation in signal strength over time
and space due to interference from various
environmental factors, such as weather, movement (e.g.,
vehicles), and urban density can influence the severity
and type of fading experienced.

Causes of Fading
Multipath Propagation: Signals arrive at the receiver from multiple paths,
causing constructive or destructive interference.
Reflection: Signals bounce off surfaces like buildings or terrain, altering
their phase and amplitude.
Diffraction: Signals bend around obstacles, resulting in varying signal
levels.
Scattering: Signals scatter due to small objects in the environment,
affecting signal strength.

Types of fading
• Slow Fading
• Fast Fading
• Rayleigh Fading
• Shadow Fading

Slow Fading
Gradual changes in signal strength due to large-scale obstacles.
Characteristics:
Changes occur over longer distances or time periods.
Caused by the movement of the transmitter, receiver, or
obstructions (e.g., buildings, hills)
Impact: Affects overall system performance but is usually
predictable and can be mitigated with planning.

Fast Fading
Rapid fluctuations in signal strength over short distances or time
intervals.
Characteristics:
Caused by small-scale variations, such as nearby objects or
multipath propagation.
Can occur within a single symbol period, leading to significant signal
degradation.
Impact: More challenging to manage; requires advanced
techniques like equalization and diversity.

Rayleigh Fading
A statistical model for multipath fading when there is no direct line-
of-sight (LOS) path.
Characteristics:
Common in urban environments where many reflections occur.
The amplitude of the received signal follows a Rayleigh distribution.
Impact: Predominantly affects mobile communication and requires
diversity techniques for mitigation.

Shadow Fading
Fading caused by large obstacles blocking the signal path,
leading to fluctuations in signal strength.
Characteristics:
Results from buildings, hills, or trees creating "shadows" that
reduce signal levels.
Changes can occur slowly as the user moves in or out of the
shadow.
Impact: Typically addressed through careful network planning
and site selection.

Fade Margin
• Fade margin is the additional signal strength incorporated into a
communication system to ensure reliable performance during fading
conditions.
• Helps to ensure that the received signal remains above the minimum
threshold necessary for proper demodulation and decoding, even
during worst-case fading scenarios.
• Fade margin is typically expressed in decibels (dB) and is calculated
as:
Fade Margin = Received Signal Strength−Minimum Required Signal Strength

Factors Influencing Fade Margin
• Environmental Conditions
Terrain: The presence of hills, buildings, and vegetation can
obstruct signals and contribute to fading.
Weather: Rain, fog, and humidity can absorb or scatter signals,
impacting signal strength and reliability.
• Frequency of Operation
Higher frequencies tend to experience greater free space loss
and increased susceptibility to fading due to atmospheric effects
and obstacles.

Factors Influencing Fade Margin
• Distance Between Transmitter and Receiver
Increased distance generally leads to higher free space
loss and greater potential for fading, necessitating a larger
fade margin.
• Multipath Propagation
The presence of multiple signal paths due to reflections and
diffraction can cause constructive and destructive
interference, affecting signal quality.
• Receiver Sensitivity
A more sensitive receiver can detect weaker signals,
potentially reducing the required fade margin.