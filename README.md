<div align="center">

# AMAL X / ViREx
### Lower-Limb Exoskeleton with Real-Time VR Interaction

**Mechanical design · Robotic actuation · MATLAB / CAN · Unity · Meta Quest 3**

[VR integration](#virtual-reality-integration) · [Results](#experimental-results) · [Photo gallery](docs/gallery.md) · [Technical details](docs/virex-paper.md)

</div>

## Experience the robot in VR

<table>
<tr><th>Meta Quest 3 operator interface</th><th>Unity virtual exoskeleton</th></tr>
<tr>
<td align="center"><img src="assets/virex/vr-operator.jpg" height="400" alt="Operator wearing a Meta Quest 3 headset and using controllers beside the supported physical exoskeleton"><br><sub>VR-headset and controller interaction with the physical prototype.</sub></td>
<td align="center"><img src="assets/virex/unity-virtual-exoskeleton.png" width="440" alt="Unity virtual environment showing the articulated exoskeleton and support frame"><br><sub>The virtual joints follow measured physical joint motion.</sub></td>
</tr>
</table>

AMAL X is an adjustable lower-limb robotics platform developed at **Abu Dhabi University**. Its ViREx configuration connects a **six-DOF physical exoskeleton** to an immersive Unity environment, combining gait control, measured-state visualization and independent left/right leg interaction through Meta Quest 3 controllers.

## Virtual reality integration

The physical robot and virtual model are connected in both directions:

- **Physical to virtual:** actuator feedback drives all six Unity joint coordinates in real time. The model follows the robot's measured motion, not a prerecorded animation.
- **Virtual to physical:** left and right Quest controller thumbsticks provide independent manual commands for the corresponding legs.
- **Shared control infrastructure:** automated gait and manual interaction use the same actuation, feedback and joint-limit infrastructure.
- **PC-VR interface:** Unity presents the articulated exoskeleton in a rehabilitation-themed environment through Meta Quest 3.

**Control path:** MATLAB → Arduino / MCP2515 → CAN → CubeMars actuators.<br>
**Visualization path:** actuator feedback → MATLAB → UDP → Unity / Meta Quest 3.

## Experimental results

| Metric | Result |
| --- | --- |
| Left hip tracking RMSE | **1.30°** |
| Left knee tracking RMSE | **1.82°** |
| Left hip / knee maximum absolute error | 2.76° / 9.60° |
| Average motor-control update rate | **39.02 Hz**, against a 40 Hz target |
| Average MATLAB–Unity update rate | **29.8 Hz**, against a 30 Hz target |
| Packet sequence gaps | **None during the analyzed communication window** |
| Real-time communication test | 60 seconds |

Testing used a **manually supported, non-worn configuration**. Tracking statistics cover the left hip and knee and exclude nonphysical telemetry samples exceeding an absolute joint angle of 180°. HAA joints are not yet included in automated gait. These are prototype tracking and VR-integration results, not clinical outcomes or powered human-worn gait validation.

## Mechanical design

| Feature | Specification |
| --- | --- |
| Powered degrees of freedom | **6 total: 3 per leg** |
| Joint arrangement | Hip abduction/adduction, hip flexion/extension and knee flexion/extension |
| Actuators | **6 × CubeMars AK80-64** |
| Structure | Aluminium 6182 and 3K T300 carbon-fibre tubes |
| System mass | **14 kg** |
| Adjustable user-height range | Approximately 150–200 cm |
| Hip-width adjustment | **30–45 cm**, bolt-and-slot mechanism |
| Limb adjustment | Sliding carbon-fibre tubes with T-clamp collars |
| Structural analysis | Minimum static FOS **5.9**; transient swing-phase stress **19.6 MPa**, for the evaluated 80 kg loading basis |

Mechanical hard stops constrain joint travel. Structural analysis results apply to the evaluated loading cases; they are not a certified user-load rating. Series-elastic actuation remains a separate development concept rather than a validated feature of this test configuration.

## Prototype and engineering gallery

<table>
<tr><th>Manufactured prototype</th><th>Mechanical CAD</th><th>Structural analysis</th></tr>
<tr>
<td align="center"><img src="assets/exoskeleton/prototype-lab-view.jpeg" width="260" alt="AMAL X physical exoskeleton in the laboratory"></td>
<td align="center"><img src="assets/exoskeleton/cad-concept-3.png" width="260" alt="Exoskeleton mechanical CAD concept"></td>
<td align="center"><img src="assets/exoskeleton/fea-von-mises.png" width="260" alt="Finite element stress analysis of the exoskeleton"></td>
</tr>
</table>

[Explore prototype, fitting, fabrication, CAD and FEA images →](docs/gallery.md)

## Robotics and control

- **Gait generation:** Fourier-based hip and knee trajectories, an 8-second cycle and a half-cycle bilateral offset.
- **Smooth startup:** a 4-second quintic transition from the measured initial joint position.
- **Actuation:** embedded impedance-style control with CAN commands and feedback.
- **Joint coordinates:** stored physical zero offsets and mirrored-joint direction corrections shared with Unity.
- **Communication:** 500 kbps MATLAB–Arduino serial link, 1 Mbps CAN and a 30 Hz target UDP visualization stream.
- **Current gait scope:** automated hip/knee trajectories; HAA/back joints available for manual positioning.

Earlier development also explored **ROS 2 / Gazebo**, depth-based terrain processing, IMU/EMG classification and an Android companion application. These are separate workstreams, not components validated by the current VR experiment.

## Explore the engineering

| Area | Details |
| --- | --- |
| [ViREx technical overview](docs/virex-paper.md) | Mechanical configuration, gait control, VR interaction and experimental analysis |
| [Mechanical design](docs/mechanical-design.md) | Adjustable frame, materials, manufacturing and FEA |
| [Control and simulation](docs/control-and-simulation.md) | MATLAB/CAN integration and earlier ROS 2 work |
| [Electrical and CAN](docs/electrical-and-can.md) | Communication architecture and electrical design |
| [Results and validation](docs/validation-and-results.md) | Tracking, timing, evaluation scope and next tests |
| [System architecture](docs/system-architecture.md) | Subsystems and interfaces |
| [AI models](docs/ai-models.md) | Offline gait-phase and locomotion classification |
| [Terrain perception](docs/terrain-perception.md) | Point-cloud processing and candidate foot-placement regions |
| [Companion application](docs/companion-application.md) | Android interface workstream |
| [Roadmap](ROADMAP.md) | Reproducibility, integration and future evaluation |

## Team

Developed at **Abu Dhabi University, College of Engineering**.

**AMAL X capstone team:** Maher N. Abo Abed, Abdelrahman Hassan, Helal S. Mandakar, Leen M. Shahrouri, Omar A. Alhammadi and Omar K. Yousef.<br>
**Project supervisor:** Prof. Mohammad Alkhedher.

**ViREx research authors:** Maher N. Abo Abed, Abdelrahman Hassan, Omar K. Yousef, Helal S. Mandakar, Mohammed Ghazal, Mohammad Alkhedher and Mohammad I. Awad.<br>
**Co-first authors:** Maher N. Abo Abed and Abdelrahman Hassan.

## Repository scope

This repository contains project documentation and visual assets. Executable controllers, Unity project files, native CAD, model weights and raw experiment logs are not included.

To check the documentation locally:

```bash
git clone https://github.com/maherrrrr99/AMAL-X.git
cd AMAL-X
python scripts/check_repository.py
```

This is a research prototype, not a patient-use manual or approved medical device. See [Safety](SAFETY.md), [Rights](NOTICE.md) and [Contributing](CONTRIBUTING.md).
