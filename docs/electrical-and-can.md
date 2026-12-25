# Electrical architecture and CAN communication

## ViREx communication update

The supplied manuscript identifies a MATLAB-Arduino serial link at 500 kbps and an Arduino/MCP2515 CAN interface at 1 Mbps, using the CubeMars MIT protocol for six AK80-64 actuators. Embedded motor drivers execute impedance-style action; MATLAB generates references and processes feedback. This supersedes an assumption that the paper's test uses SocketCAN or a Jetson/Raspberry Pi controller. See the [ViREx summary](virex-paper.md), Section II-B of the manuscript (PDF pp. 4-6).

The paper's reported 24-48 V actuator operating range does not resolve pack specification, fuse sizing, power distribution, runtime or independently validated stop behavior. Earlier electrical concepts and unresolved ratings below are retained as historical records, not an as-built ViREx schematic.

## Power domains described by the project

```mermaid
flowchart LR
    Battery[48 V battery concept] --> Disconnect[Service disconnect and main protection]
    Disconnect --> Contactor[Contactor and precharge]
    Contactor --> Branches[Fused actuator branches]
    Branches --> Motors[AK80-64 actuators]
    Contactor --> Converter[48 V to 12 V converter]
    Converter --> Compute[Compute and interface electronics]
    Converter --> Buck[12 V to 5 V converter]
    Buck --> Sensors[Depth camera and IMUs]
    Estop[Normally closed emergency switch] --> Contactor
```

This is a source-derived concept diagram. It is not a wiring instruction, released schematic, or approved component-sizing design.

The report describes precharge, fused branches, transient suppression, LC filtering, regenerative-energy handling, strain relief, and a star-ground concept. Isolation and grounding topology must be confirmed from actual schematics and measurements.

## Ratings that require reconciliation

- Main fuse: 60 A in the presentation versus 80 A in the report.
- Actuator branches: six outputs at 10–15 A in both electrical descriptions; other design slides describe eight actuators.
- 5 V converter: 3 A in the presentation versus 8 A in report prose.
- Compute: Jetson Orin, Xavier NX, and Raspberry Pi 4 appear in different contexts; the role and final board for each subsystem are unclear.
- Energy: 48 V / 120 Ah and 2–3 h runtime appear alongside 50–70 min runtime and lower average-power estimates.
- Distribution: the report itself limits XT30/PDB use to prototyping and calls for a more suitable distribution board.

Arithmetic checks expose additional inconsistencies: `48 V × 60 A = 2,880 W`, whereas `48 V × 96 A = 4,608 W`. The report labels 4,608 W with a 60 A expression. Similarly, `48 V × 80 A = 3,840 W`. A stated 48 V, 120 Ah pack represents 5,760 Wh nominal energy; the actual cell configuration, capacity, mass, BMS, and usable energy require confirmation. These checks are arithmetic only and do not validate a battery or fuse selection.

## CAN network

The report describes Classical CAN at 1 Mbps, standard 11-bit identifiers, a trunk topology, twisted pair, and 120-ohm termination at both ends. SocketCAN bridges Linux applications to the physical bus. UART/FTDI configuration is described for assigning unique motor IDs before shared-bus tests.

Do not infer command payloads, CAN IDs, byte ordering, torque scaling, encoder signs, or safe operating limits from these architectural descriptions. The exact motor/driver firmware and protocol must accompany any released driver. CAN arbitration does not by itself guarantee end-to-end deadlines.

## Required electrical release artifacts

1. As-built schematic, connector pinout, wire gauges, protective-earth/grounding design, and harness drawing.
2. Battery/BMS specification, usable energy, continuous/peak currents, charge procedure, and protection ratings.
3. Fuse coordination, cable/connector ratings, inrush measurements, regenerative-energy characterization, and thermal results.
4. Joint-to-actuator map, firmware versions, unique CAN IDs, and vendor protocol revision.
5. Measured bus utilization, latency, jitter, dropped-frame behavior, and communication-loss response.

Sources: [presentation](../references/AMALX.pdf), slides 6, 11, and 14; [report](../references/Capstone-2.docx), Electrical Architecture, Power and Electrical Calculations, CAN Bus Topology, and Experimental Testing.
