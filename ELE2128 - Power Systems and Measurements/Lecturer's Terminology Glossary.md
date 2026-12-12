# ELE 2128 — Lecturer's Terminology Glossary

> **Purpose:** A listening and revision aid built from the lecture transcript files currently in this folder. It records the lecturer's recurring wording, common alternate wording, and terms that should **not** be treated as interchangeable.
>
> **How to read this:** “Lecturer wording” means wording repeatedly heard in the transcripts; it is not a claim that the lecturer formally forbids other terminology. Transcript spelling is imperfect, so obvious speech-to-text errors are identified separately.

## 1. Wording to recognise quickly

| Lecturer commonly says | Also written / heard as | Meaning in context |
|---|---|---|
| **amps** | amperes, A, current | The unit/value used when discussing current. “The current is 50 amps” means current magnitude is 50 A. |
| **volts** | V, voltage | The unit/value used when discussing potential difference. “415 volts” is a voltage value. |
| **bus bar** | busbar, bus | A common connection point that distributes electrical power to outgoing circuits/feeders. “Bar” in a distribution-board discussion may be shorthand for the busbar; do not assume every use of “bar” means this. |
| **breaker** | circuit breaker, CB | Short form for a circuit breaker. It opens a circuit under specified fault/overcurrent conditions and can also be operated manually. |
| **coil** | operating coil, relay coil, contactor coil | The electromagnetic winding that operates a relay or contactor. In machine discussions, “coil” may refer more generally to a winding. Check the component being discussed. |
| **contactor** | contactor (some transcripts spell it “contacttor”) | An electrically operated switching device, commonly used to switch motor or other power loads. “Contacttor” is a transcription spelling, not a separate device. |
| **live** | line, active (depending on local convention/context) | The energised supply conductor in the lecturer's wiring examples. “Live” is the wording used often in basic wiring explanations. |
| **neutral** | N | The circuit return/reference conductor in the AC supply arrangement. It is not the same thing as earth/ground. |
| **earth** | protective earth, PE, grounding | The protective connection intended to provide a low-impedance fault path and help protective devices disconnect the supply. The lecturer often says “earth” or “earthed”. |
| **supply** | source, incoming supply, utility supply | Where the electrical energy feeding a circuit or installation comes from. “Utility” usually refers to the electricity provider/network, not every possible source. |
| **load** | connected load, demand (related, not identical) | The equipment consuming electrical power. “Load demand” describes how much power/current the connected equipment is asking for at a particular time. |
| **rated** | nameplate rating, rated value | The value a device or machine is designed/specifed to operate at under stated conditions. It is not automatically the same as its actual operating value. |
| **energised** | live, powered (context-dependent) | A circuit/device has electrical energy applied to it. The lecturer also uses **de-energised** for the opposite state. |
| **trip** | trip out, protective operation | A protective device has operated and opened the circuit. A trip is not simply the same as someone manually switching a device off. |
| **run** | running, operating | The motor or system is in its operating state. In starter/control discussions, “start” and “run” can refer to different stages. |
| **star** | Y connection, wye | The three-phase star connection. “Star” is the common wording in these lectures. |
| **delta** | Δ connection | The three-phase delta connection. Often appears alongside star in star-delta motor starting discussions. |

## 2. Same idea, different wording — useful equivalences

These are safe equivalences when the surrounding context matches:

- **Amps ↔ amperes (A):** same unit. Current is the physical quantity; ampere is its unit.
- **Volts ↔ voltage value in V:** “volts” gives the unit/value; voltage is the quantity.
- **Bus bar ↔ busbar:** spelling variation only.
- **Breaker ↔ circuit breaker ↔ CB:** usually the same device in the lecturer's distribution and protection examples.
- **Contactor ↔ contactor (not “contacttor”):** the odd spelling in some transcript text is speech recognition.
- **Star ↔ wye:** two names for the same three-phase connection.
- **Earth ↔ ground:** often used for the protective grounding concept, but use **earth/PE** when following the lecturer's Guyana/IEC-style installation language. The exact earthing arrangement still matters.
- **De-energised ↔ not energised:** same basic state description.
- **Three-phase ↔ 3-phase:** same system description.

## 3. Similar words that are NOT interchangeable

| Words | Difference to preserve |
|---|---|
| **Current / amps** | Current is the electrical quantity; amps (A) are the unit. Saying “current” and “amps” casually may refer to the same measured value, but they are not technically the same kind of thing. |
| **Voltage / volts** | Voltage is the quantity; volts (V) are its unit. |
| **Wire / cable / conductor** | A conductor is the material/path that carries current. A wire is a single conductor or wire product. A cable is an assembly that may contain one or more insulated conductors and an outer sheath. The lecturer moves between these words conversationally, but a drawing/specification may require the precise one. |
| **Coil / winding** | A coil is a length of conductor wound into turns. A winding is the arranged set of turns forming part of a machine, transformer, relay, or contactor. They overlap in ordinary speech, but “winding” is often the more appropriate machine/transformer term. |
| **Relay / contactor** | Both use an electromagnetic operating coil and contacts, but they are not identical devices. A contactor is generally intended for frequent switching of power loads (such as motors); relays are commonly used in control, signalling, and lower-power switching. |
| **Contactor / motor starter** | A contactor is a switching component. A motor starter is a functional assembly/system that may include a contactor, overload protection, and other control/protection components. |
| **Switch / circuit breaker** | A switch provides manual or control switching. A circuit breaker is also a protective device designed to interrupt fault/overcurrent conditions within its rating. |
| **Breaker trips / breaker is switched off** | A trip is protective operation; switching off is a deliberate operating action. The final state may be open in both cases, but the cause is different. |
| **Live / neutral / earth** | These are different conductor roles. Live supplies the voltage, neutral is the normal return/reference path in the supply system, and protective earth is for safety/fault protection. Never treat neutral and earth as interchangeable conductors. |
| **Earth / neutral** | They may be bonded at a defined point in an installation/system, but they have different functions and must not be casually interchanged downstream. |
| **Line / phase** | In everyday three-phase discussion, “phase” may mean one of the phase conductors or one phase of the system. “Line voltage” can specifically mean voltage between line conductors. Check whether the lecturer means a conductor, phase winding, or line-to-line quantity. |
| **Supply / utility** | The supply is the source feeding the circuit; the utility is the electricity provider/network. A generator, inverter, or battery can also be a supply. |
| **Load / demand** | Load is the connected equipment or its electrical burden. Demand is the amount of power/current required at a given time. |
| **Rated current / actual current** | Rated current is a specified design/nameplate value. Actual current changes with the operating load and conditions. |
| **Capacity / demand** | Capacity is what a source, generator, cable, or device can provide/handle within its limits. Demand is what the connected loads require. |
| **Open circuit / de-energised** | Open circuit means the conducting path is broken. De-energised means the equipment/circuit is not supplied with electrical energy. An open circuit can still have voltage present across the open point. |
| **Short circuit / overload** | A short circuit is an unintended low-impedance connection between points at different potentials. An overload is excessive current drawn by a load/circuit over time. Both can cause protective operation, but they are different faults. |
| **Star / delta** | These are different winding/interconnection arrangements, not two names for the same connection. Star-delta starting changes the motor connection during starting and running. |
| **Rotor / stator** | Rotor is the rotating part of a machine; stator is the stationary part. They are not names for the rotor and stator windings themselves. |
| **Field / excitation** | The field is the magnetic field (or the field system/winding, depending on context). Excitation is the process/current used to establish that field, especially in synchronous generators. |
| **Sensor / transducer** | A sensor detects a physical quantity. A transducer converts one form of energy/physical quantity into another, often into an electrical signal. A sensor may be part of a transducer system, but the terms are not always synonyms. |
| **kW / kVA / kVAR** | kW is active/real power, kVA is apparent power, and kVAR is reactive power. They are related but not interchangeable. |
| **Active / reactive / apparent power** | Active power does useful net work; reactive power oscillates between source and reactive elements; apparent power is the combined volt-ampere loading represented by the power triangle. |
| **Motor / generator** | Both are electrical machines and may share construction principles, but a motor converts electrical energy to mechanical output; a generator converts mechanical input to electrical output. |

## 4. Control-circuit and motor-starter language

| Lecturer's wording | What to picture |
|---|---|
| **Start / stop** | Pushbuttons or control commands that initiate or interrupt the control sequence. |
| **Normally open (NO)** | Contact is open in its normal, unoperated state; it closes when actuated. |
| **Normally closed (NC)** | Contact is closed in its normal, unoperated state; it opens when actuated. |
| **Energised / de-energised coil** | Whether the relay/contactor coil has its operating voltage applied. This determines the contact state for that device. |
| **Auxiliary contact** | An additional contact used in control logic, indication, or holding/interlocking circuits; it is not usually the main load-carrying contact. |
| **Timer** | A timing device/relay that changes a contact state after a set delay or according to a timing function. |
| **Interlock** | A control arrangement that prevents an unsafe or contradictory operation, such as star and delta contactors being closed together. |
| **Overload** | A protective function/device that responds to excessive motor current over time. It is distinct from the contactor that switches the motor. |
| **Direct-on-line (DOL)** | A motor starting method that connects the motor directly to the supply through its starter equipment. |
| **Star-delta starter** | A starter that initially connects the motor windings in star and later changes to delta, where the motor and supply are designed for that method. |

## 5. Power-system and machine language

| Lecturer's wording | Meaning / listening note |
|---|---|
| **Excitation** | The DC supply/current applied to a generator's field system to establish its magnetic field. |
| **Field current / excitation current** | Often used for the current producing the generator's field. In the generator context these are closely related descriptions. |
| **Rotor field** | The magnetic field system carried on or associated with the rotor in the synchronous-machine examples. |
| **Stator winding** | Stationary winding in the machine. |
| **Induced voltage / induced EMF** | Voltage produced by electromagnetic induction. “EMF” is the traditional term; in this context it describes an induced voltage. |
| **Busbar** | The common conductor/node distributing power among feeders or circuits. The lecturer often explains a distribution arrangement by tracing power to the busbar and then to outgoing circuits. |
| **Feeder** | A circuit/conductor carrying power from a source or busbar toward a distribution point/load area. |
| **Load centre** | A point/area where loads are grouped or supplied. |
| **Utility system** | The public electricity network/provider supply, as distinct from a local generator or other on-site source. |
| **Power factor** | Ratio of active power to apparent power; the lecturer discusses it alongside kW, kVA, and kVAR. |
| **Frequency (Hz)** | Number of AC cycles per second. The lecturer commonly gives system voltage together with frequency, e.g. a three-phase supply rating. |
| **Rated capacity** | The specified capability of equipment/source. Compare with actual load/demand before deciding whether it is adequate. |

## 6. Practical listening rules

1. If you hear **“amps”**, write the current value with **A**. If you hear **“volts”**, write the voltage value with **V**.
2. If the lecturer says **“bar”** while tracing a distribution board or feeder arrangement, check whether he is shortening **busbar**.
3. If he says **“coil”** while discussing a relay or contactor, think of the electromagnetic operating coil. If he is discussing a generator or motor, check whether he means a machine winding.
4. If he says **“breaker tripped”**, record that as a protective event, not merely a manual OFF command.
5. In wiring questions, keep **live, neutral, and earth** separate in both your notes and diagrams.
6. In motor-control diagrams, identify whether a symbol is a **main contact**, **auxiliary contact**, **NO contact**, **NC contact**, **coil**, **timer**, or **overload contact**. Do not call all of them “switches”.
7. When a term is unclear, use the lecturer's surrounding example and the circuit drawing to determine the intended meaning. Speech-to-text transcripts can miss technical spellings.

## 7. Transcript coverage and limitations

This glossary was compiled from the individual transcript files currently present in the ELE 2128 folder:

- Lectures **1–9**
- Lecture **11**
- Lectures **13–14**
- Lectures **16–20** (Lecture 19 is labelled “Test review”)

The folder also contains a merged transcript for Lectures 2–9 and 11. It was treated as a duplicate reference, **not counted as additional lecture evidence**, to avoid inflating term frequencies.

No individual transcript files labelled Lectures **10, 12, or 15** were present in the folder listing used for this glossary. If those recordings/transcripts are added later, this glossary should be checked and expanded.

**Important:** This is a lecturer-language guide, not a replacement for formal definitions, wiring regulations, manufacturer specifications, or the exact wording required in an exam.
