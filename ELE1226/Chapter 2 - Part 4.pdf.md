Satellite Link Design

• Design of the Satellite Links
• Link Budget and their Interpretation

Introduction
•
| A  satellite  |     |     | link       | is  defined  |     | as     | an  | Earth    |     |
| ------------- | --- | --- | ---------- | ------------ | --- | ------ | --- | -------- | --- |
| station       |     | -   | satellite  |              | -   | Earth  |     | station  |     |
connection.
| • The  | Earth  |     | station  | -   | satellite  |     | segment  |     | is  |
| ------ | ------ | --- | -------- | --- | ---------- | --- | -------- | --- | --- |
called the uplink
•
| The  | satellite  |     | -   | Earth  | station  |     | segment  |     | is  |
| ---- | ---------- | --- | --- | ------ | -------- | --- | -------- | --- | --- |
called the downlink

Introduction
The Earth station design consists of,
| The  | Transmission  |     |     | Link  | Design  | or  | the  | Link  |
| ----- | ------------- | --- | --- | ----- | ------- | --- | ---- | ----- |
Budget,
the Transmission System Design.
| • The   | Link  | Budget  |           | establishes  |     | the          | resources  |      |
| ------- | ----- | ------- | --------- | ------------ | --- | ------------ | ---------- | ---- |
| needed  |       | for     | a  given  | service      |     | to  achieve  |            | the  |
performance objectives

Design of the Satellite Link
| •   | The  |     | satellite  |     | link  |     | is  | probably  |     |     | the  |     | most  |     |
| --- | ---- | --- | ---------- | --- | ----- | --- | --- | --------- | --- | --- | ---- | --- | ----- | --- |
basic in microwave communications since
|     | a   | line-of-sight  |     |     |     |     | path  |     | typically  |     |     |     | exists  |     |
| --- | --- | -------------- | --- | --- | --- | --- | ----- | --- | ---------- | --- | --- | --- | ------- | --- |
between the Earth and space.
| •   | This       |     | means  |          |     | that     |     | an    | imaginary     |          |     |            | line  |      |
| --- | ---------- | --- | ------ | -------- | --- | -------- | --- | ----- | ------------- | -------- | --- | ---------- | ----- | ---- |
|     | extending  |     |        | between  |     |          |     | the   | transmitting  |          |     |            |       | or   |
|     | receiving  |     |        | Earth    |     | station  |     |       | and           | the      |     | satellite  |       |      |
|     | antenna    |     |        | passes   |     |          |     | only  |               | through  |     |            |       | the  |
atmosphere and not ground obstacles.

Design of the Satellite Link
|     | Free-space  |     |     |     | attenuation  |     |     |     | is  determined  |     |     |     |     | by  | the  |
| --- | ----------- | --- | --- | --- | ------------ | --- | --- | --- | --------------- | --- | --- | --- | --- | --- | ---- |
•
|     | inverse  |     | square  |     |     | law,  | which  |     | states  |     | that  |     | the  | power  |     |
| --- | -------- | --- | ------- | --- | --- | ----- | ------ | --- | ------- | --- | ----- | --- | ---- | ------ | --- |
received is inversely proportional to the square of
the distance.
• There are, however, a number of additional effects
|     | that  | produce  |     |     | a   | significant  |     |     | amount  |     | of  | degradation  |     |     |     |
| --- | ----- | -------- | --- | --- | --- | ------------ | --- | --- | ------- | --- | --- | ------------ | --- | --- | --- |
and time variation.
| •   | These       |     | include  |             |     | rain,  |      | terrain   |         | effects  |      |       | such      |     | as    |
| --- | ----------- | --- | -------- | ----------- | --- | ------ | ---- | --------- | ------- | -------- | ---- | ----- | --------- | --- | ----- |
|     | absorption  |     |          |             | by  | trees  | and  |           | walls,  |          | and  | some  |           |     | less- |
|     | obvious     |     |          | impairment  |     |        |      | produced  |         |          | by   |       | unstable  |     |       |
conditions of the air and ionosphere.

Design of the Satellite Link
•
It is the job of the communication engineer to
| identify     | all  of  | the  | significant  |       | contributions  |       | to   |
| ------------ | -------- | ---- | ------------ | ----- | -------------- | ----- | ---- |
| performance  |          | and  | make         | sure  | that           | they  | are  |
properly taken into account.
• The required factors include the performance
of the satellite itself,
| • The  | configuration  |     | and  | performance  |     | of  | the  |
| ------ | -------------- | --- | ---- | ------------ | --- | --- | ---- |
uplink and downlink Earth stations, and
• The impact of the propagation medium in the
frequency band of interest.

Design of the Satellite Link
• The RF carrier in any microwave communications
| link  | begins  | at  the  | transmitting  |     | electronics  |     | and  |
| ----- | ------- | -------- | ------------- | --- | ------------ | --- | ---- |
propagates from the transmitting antenna through
| the         | medium  | of       | free       | space     | and  | absorptive  |         |
| ----------- | ------- | -------- | ---------- | --------- | ---- | ----------- | ------- |
| atmosphere  |         | to  the  | receiving  | antenna,  |      | where       | it  is  |
recovered by the receiving electronics.
The carrier is modulated by a baseband signal that
•
transfers information for the particular application.
• The first step in designing the microwave link is to
| identify  | the  | overall  | requirements  |     | and  | the  | critical  |
| --------- | ---- | -------- | ------------- | --- | ---- | ---- | --------- |
components that determine performance.
• For this purpose, we use the basic arrangement of
the link shown in Figure.

Design of the Satellite Link

Design of the Satellite Link
| • Bidirectional  |       | (duplex)     |               | communication  |       |
| ---------------- | ----- | ------------ | ------------- | -------------- | ----- |
| occurs           | with  | a  separate  | transmission  |                | from  |
each Earth station.
•
| Due  | to  the  | analog  | nature  | of  the  | radio  |
| ---- | -------- | ------- | ------- | -------- | ------ |
frequency link, each element contributes a
gain or loss to the link and may add noise
and interference as well.

Design of the Satellite Link
•
| The        | result  |     | in     | the    |       | overall  |              | performance  |              |          | is  |
| ---------- | ------- | --- | ------ | ------ | ----- | -------- | ------------ | ------------ | ------------ | -------- | --- |
| presented  |         |     | in     | terms  |       | of       | the          | ratio        | of           | carrier  |     |
| power      |         | to  | noise  |        | and,  |          | ultimately,  |              | information  |          |     |
quality
• Any uncertainty can be covered by providing
| an  appropriate  |              |      |        | amount  |          |      | of  link  | margin,       |     | which     |     |
| ---------------- | ------------ | ---- | ------ | ------- | -------- | ---- | --------- | ------------- | --- | --------- | --- |
| is  over         |              | and  | above  |         |          | the  | C/N       | needed        |     | to  deal  |     |
| with             | propagation  |      |        |         | effects  |      | and       | nonlinearity  |     |           | in  |
the Earth stations and satellite repeater.

Satellite Link Design
The four factors related to satellite system
design:
1.The weight of satellite
2.The choice frequency band
3.Atmospheric propagation effects
4.Multiple access technique
•
The major frequency bands are 6/4 GHz, 14/11
GHz and 30/20 GHz (Uplink/Downlink)
•
At geostationary orbit there is already satellites
using both 6/4 and 14/11 GHz every 2˚(minimum
space to avoid interference from uplink earth
stations)

Link Budget
The link budget determines the antenna size to deploy,
 Power requirements,
 link availability,
 bit error rate,
 overall customer satisfaction with the satellite
service.
• A link budget is a tabular method for evaluating the
power received and the noise ratio in a radio link .
• It simplifies C/N ratio calculations
• The link budget must be calculated for an individual
transponder, and must be recalculated for each of the
individual links

Link Budget
The satellite link is composed primarily
of three segments:
(i) the transmitting Earth station and the
uplink media;
(ii) the satellite; and
| (iii)  | the  | downlink  |     | media  |     | and  | the  | receiving  |
| ------ | ---- | --------- | --- | ------ | --- | ---- | ---- | ---------- |
Earth station.
•
The carrier level received at the end of the
| link    | is  | a    | straightforward  |     |     |      | addition  | of  the  |
| ------- | --- | ---- | ---------------- | --- | --- | ---- | --------- | -------- |
| losses  |     | and  | gains            |     | in  | the  | path      | between  |
transmitting and receiving Earth stations
.

Link Budget
•
| C/N  | ratio  | calculation  |     | is  | simplified  |     | by  | the  |
| ---- | ------ | ------------ | --- | --- | ----------- | --- | --- | ---- |
use of link budgets
•
| Evaluation  |     | of  | the  | received  |     | power  |     | and  |
| ----------- | --- | --- | ---- | --------- | --- | ------ | --- | ---- |
noise power in radio link
•
|   the  | link  | budget  | must  |     | be  | calculated  |     | for  |
| ------ | ----- | ------- | ----- | --- | --- | ----------- | --- | ---- |
individual transponder and for each link
•
 When a bent pipe transponder is used the
| uplink  | and  | down  | link  | C/N  |     | ratios  | must  | be  |
| ------- | ---- | ----- | ----- | ---- | --- | ------- | ----- | --- |
combined to give an overall C/N

Satellite Link Design
Methodology
| The            | design  |     | methodology  |       |      | for  | a           | one-way  |     | satellite  |      |
| -------------- | ------- | --- | ------------ | ----- | ---- | ---- | ----------- | -------- | --- | ---------- | ---- |
| communication  |         |     |              | link  | can  | be   | summarized  |          |     | into       | the  |
following steps.
The return link follows the same procedure.
• Step 1. Frequency band determination.
•
| Step            |     | 2.  |     | Satellite  |           | communication  |          |     | parameters  |          |     |
| --------------- | --- | --- | --- | ---------- | --------- | -------------- | -------- | --- | ----------- | -------- | --- |
| determination.  |     |     |     | Make       | informed  |                | guesses  |     | for         | unknown  |     |
values.
| • Step     | 3.  | Earth  |            | station  |     | parameter  |     | determination;  |     |     | both  |
| ---------- | --- | ------ | ---------- | -------- | --- | ---------- | --- | --------------- | --- | --- | ----- |
| uplink and |     |        | downlink.  |          |     |            |     |                 |     |     |       |
•
Step 4. Establish uplink budget and a transponder noise
power budget to find (C/N)up in the transponder
• Step  5.  Determine  transponder  output  power  from  its
gain or
output backoff.

Satellite Link Design
Methodology
•
Step 6. Establish a downlink power and noise
budget for the receiving earth station
•
Step 7. Calculate (C/N)down and (C/N)u for a
station at the outermost contour of the satellite
footprint.
•
Step 8. Calculate SNR/BER in the baseband
channel.
•
Step 9. Determine the link margin.
•
Step 10. Do a comparative analysis of the result vis-
à-vis the specification requirements.

Satellite Link Design
Methodology
• Step 11. Tweak system parameters to obtain acceptable
(C/N)0 /SNR/BER values.
• Step 12. Propagation condition determination.
• Step 13. Uplink and downlink unavailability estimation.
• Step 14. Redesign system by changing some parameters if
the link margins are inadequate.
• Step 15. Are gotten parameters reasonable? Is design
financially feasible?
• Step 16. If YES on both counts in step 15, then satellite link
design is successful – Stop.
• Step 17. If NO on either (or both) counts in step 15, then
satellite link design is unsuccessful – Go to step 1.

VSAT

VSAT
Introduction To
A Very Small Aperture Terminal (VSAT) is a device known as a small
private earth station - that is used to transmit & receive data signal
through a satellite.
VSAT stands for Very Small Aperture Terminal and refers to
receive/transmit terminals installed at dispersed sites connecting to a
central hub via satellite using small diameter antenna dishes (0.6 to
3.8 meter).
VSAT is used for both broadcast & interactive applications of
effective data, voice and video transfer.

VSAT Installation
Information is produced at the hub having a very large 15 to 36 foot
antenna. The hub controls and monitors the network through a
network management system (NMS). Information is sent up to the
communication satellite which receives, amplifies and beams it back
to earth for reception by the remote VSATs.

Why VSAT?
The dish is small, easily transportable and installation lead-time
is much shorter if compared to terrestrial links.
VSAT network allows rapid, low-cost network re-configuration
and expansion to meet new or unexpected business
requirements.
Cost effective transmission and network operations are made
possible by use of the Ex-C band satellite frequency and
frequency times division multiple access (FTDMA), Frequency
division multiple access (FDMA) or Time division multiple
access (TDMA) transmission techniques.

Advantages
There are many advantages that VSAT offers, some of them are as
follows:
Offer flexibility as adding a site is quick and easy.
Service charges depend on the bandwidth, which is allocated to
network in line with your requirements.
VSAT terminals prices are falling.
VSAT offers a wide of protocols and features, providing extraordinary
flexibility and virtually unlimited expansion capabilities. VSAT network
is typically engineered to achieve a minimum of 99.5% end-to-end
availability for all locations.
No last mile issues.
As it is mobile, so be used for short term or emergency
communications.
Excellent for broadcast transmission.

Applications
VSAT is an ideal satellite network that provides
communications support for a wide range of applications:
Distance Education
Retail Networks
• Point-of-Sale(PoS) transaction, banking, inventory, reservation
system.
Corporate Networks
• Internet/Intranet access, corporate voice, file transfer, video-
conferencing.
High-speed Internet access
• Browsing, E-mail, E-commerce .
Financial Management

TYPICAL USAGE

NETWORK ARCHITECTURE
VSAT network can be of following two types:
1. Hub type (VSAT StarNet with Star network topology)
2. Hubless type (VSAT DialNet and VSAT Direct with point-to-
point or meshed network topology)
Most VSAT networks use a star configuration, which composes a
single Hub communicating with remote VSATs. A VSAT Hub is
a huge earth station that is responsible for controlling &
monitoring all the activities of the geographical spread of VSATs.
In some cases all the remote VSATs communicate to one central
site, this central site is connected to the hub, as hub is the
switching element. This service supports transmission bandwidth
ranging from 9.6 kbps to 2 Mbps duplex.

VSAT HUB NETWORK