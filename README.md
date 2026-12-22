<div align="center">

# AMAL X
### Assistive Mobility and Actuation Lower-Limb Exoskeleton

**A modular rehabilitation robotics project from Abu Dhabi University**

Mechanical design · Compliant actuation · ROS 2 · CAN · Terrain perception · Gait intelligence

[Photo gallery](docs/gallery.md) · [Project overview](docs/project-overview.md) · [Architecture](docs/system-architecture.md) · [Results](docs/validation-and-results.md) · [Roadmap](ROADMAP.md) · [Source documents](references/README.md)

</div>

<table>
<tr><th>Manufactured AMAL X prototype</th><th>Full exoskeleton CAD concept</th></tr>
<tr>
<td align="center"><img src="assets/exoskeleton/prototype-exhibition.jpeg" height="440" alt="Manufactured AMAL X exoskeleton on display"></td>
<td align="center"><img src="assets/exoskeleton/cad-concept-3.png" height="440" alt="AMAL X full-frame CAD Concept Design 3"></td>
</tr>
</table>

**[Explore 28 exoskeleton images →](docs/gallery.md)** — prototype photos, fitting closeups, workshop fabrication, CAD alternatives, joint mechanisms, and FEA views.

AMAL X explores an adjustable, powered lower-limb exoskeleton for supervised stroke gait rehabilitation. The project combines a modular metal/carbon-fibre frame, CubeMars AK80-64 actuation, a series-elastic actuation concept, ROS 2/CAN control, depth-based terrain analysis, gait-phase and locomotion-intent models, and a clinician/patient companion application.

This repository is a **documented engineering portfolio and project archive** assembled from the team's supplied report, presentation, and poster. It contains technical documentation and original reference documents. Executable control software, native CAD, trained weights, raw experiments, and the app source were not supplied and are not included. The reported performance below has not been reproduced from this repository.

## A closer look at the exoskeleton

| Laboratory prototype | Frame and joint detail | Supported fitting |
| --- | --- | --- |
| <img src="assets/exoskeleton/prototype-lab-view.jpeg" width="260" alt="AMAL X frame in the laboratory"> | <img src="assets/exoskeleton/prototype-frame-closeup.jpeg" width="260" alt="AMAL X frame and actuator closeup"> | <img src="assets/exoskeleton/fitting-full-frame.jpeg" width="260" alt="AMAL X full-frame fitting view"> |

| Hip joint concept | Ankle compliance concept | Structural model |
| --- | --- | --- |
| <img src="assets/exoskeleton/cad-hip-joint.png" width="260" alt="Two-DOF joint concept"> | <img src="assets/exoskeleton/cad-ankle-linear-springs.png" width="260" alt="Linear-spring ankle concept"> | <img src="assets/exoskeleton/fea-von-mises.png" width="260" alt="Exoskeleton structural stress visualization"> |

Photos are extracted from the Capstone II presentation; CAD/FEA images are extracted from the report. CAD alternatives and analysis views represent their documented design stages. [See all images and source captions](docs/gallery.md).

## Project at a glance

| Area | Documented project scope |
| --- | --- |
| Intended application | Supervised lower-limb mobility assistance and stroke gait rehabilitation |
| Mechanical concept | 8-DOF lower-limb architecture; final powered/passive joint map requires reconciliation |
| Structure | Adjustable aluminium and CFRP links; Al 6061-T6 design with Al 6182 fabrication substitution reported |
| Actuation | CubeMars AK80-64; six-actuator electrical design versus eight actuators in the presentation design summary |
| Control | ROS 2, ros2_control, CAN/SocketCAN, impedance control, simulation in Gazebo and RViz2 |
| Perception | Intel RealSense D415 and a four-stage PCL terrain pipeline |
| AI | IMU gait-phase classification and EMG/IMU locomotion classification |
| Application | React + Capacitor Android companion app described in the presentation |
| Development stage | Manufactured frame, fitting and bench/subsystem work reported; complete ankle/SEA integration and clinical powered trials remain future work |

## What makes AMAL X distinctive

- **Adjustable structure:** thigh/shank adjustment and a revised hip-width mechanism support alignment to the wearer.
- **Multiple safety layers:** mechanical hard-stops, compliant actuation design, electrical isolation/disconnection, and software limits.
- **Local fabrication:** CNC machining, milling, turning, welding, and carbon-fibre cutting with a local workshop.
- **Terrain-aware planning:** depth processing isolates candidate support regions for foot placement.
- **Complementary AI tasks:** gait phase estimates when assistance is needed; locomotion class estimates the activity being performed.
- **Rehabilitation interface:** therapist and patient views, telemetry, session controls, voice interaction, and a proposed composite rehabilitation score.

## Reported highlights

These are source-reported values, not independently verified measurements or clinical outcomes. See the [evidence table](docs/validation-and-results.md) and [specification differences](docs/specification-register.md).

| Result | Reported value | Evidence |
| --- | --- | --- |
| Gait-phase classification | 87.7% mean accuracy; 0.876 macro F1 | Presentation slides 15–17; 22-subject LOSO |
| Locomotion classification | 90.9% mean accuracy; 0.901 macro F1 | Presentation slides 15, 18–19; 9-subject LOSO |
| Structural safety factor | 5.9 in poster; 5.6 after material substitution in presentation | Different configurations; not a single certified minimum |
| Prototype mass | Approximately 13 kg, versus approximately 30 kg earlier concept | Presentation slide 22 |
| Workshop fabrication | AED 8,841 | Presentation slide 7; fabrication only |
| Overall prototype cost | Approximately AED 35,000 | Presentation slide 23; scope differs from earlier estimates |
| Control / emergency stop | ≥100 Hz and <50 ms | Poster-reported bench-level claims; raw timing traces absent |

## Explore the repository

| Document | Contents |
| --- | --- |
| [Exoskeleton gallery](docs/gallery.md) | 28 prototype, fitting, manufacturing, CAD, and FEA images |
| [Project overview](docs/project-overview.md) | Problem, objectives, development phases, and scope |
| [System architecture](docs/system-architecture.md) | Mechanical, control, perception, AI, and app interfaces |
| [Mechanical design](docs/mechanical-design.md) | Materials, fit, SEA concept, manufacturing changes, and FEA |
| [Electrical and CAN](docs/electrical-and-can.md) | Power domains, protection concept, communications, and unresolved ratings |
| [Control and simulation](docs/control-and-simulation.md) | ROS 2 architecture, impedance concept, and missing software artifacts |
| [Terrain perception](docs/terrain-perception.md) | Point-cloud preprocessing, regions, hulls, and candidate foot targets |
| [AI models](docs/ai-models.md) | Inputs, preprocessing, architectures, LOSO evaluation, and limitations |
| [Companion application](docs/companion-application.md) | Views, telemetry, commands, and integration requirements |
| [Validation and results](docs/validation-and-results.md) | Evidence levels, reported results, and proposed verification plan |
| [Specification register](docs/specification-register.md) | Conflicting values and evidence required to resolve them |
| [Hardware inventory](hardware/component-register.csv) | Source-derived component inventory; quantities needing confirmation |
| [Artifact inventory](docs/artifact-inventory.md) | Included materials and missing engineering deliverables |

## Getting started

```bash
git clone https://github.com/maherrrrr99/AMAL-X.git
cd AMAL-X
```

Open this README and follow the subsystem links. View the [presentation](references/AMALX.pdf), [poster](references/AMALX-Poster.pdf), and [full report](references/Capstone-2.docx) for the original material. The repository is publicly accessible on GitHub.

There is no build or hardware launch command in this documentation release. The [artifact inventory](docs/artifact-inventory.md) lists what is needed for a reproducible software release. A dependency-free documentation check is available:

```bash
python scripts/check_repository.py
```

## Development status

| Workstream | Source-reported status | Repository availability |
| --- | --- | --- |
| Mechanical design and FEA | Design/analysis completed in Capstone I | Report and presentation; native files absent |
| Fabrication and fitting | Frame manufacture, assembly, fitting, and corrections reported in Capstone II | Documentation and presentation figures |
| Actuator control | Configuration and CAN bench/subsystem tests reported | No driver or firmware source |
| Digital twin | ROS 2/Gazebo/RViz2 described | No URDF, meshes, launch files, or controller config |
| Perception | Terrain pipeline and testing described | No PCL source, recordings, or calibration |
| AI | Offline LOSO results reported | No training scripts, checkpoints, or fold predictions |
| Companion app | Features and integration described | No React/Capacitor source or deployable build |
| Clinical evaluation | Future work | No clinical efficacy results supplied |

## Team and acknowledgements

Developed at **Abu Dhabi University, College of Engineering**, as a Mechanical Engineering capstone project.

- Maher N. Abo Abed
- Abdel rahman Hassan
- Helal S. Mandakar
- Leen M. Shahrouri
- Omar A. Alhammadi
- Omar K. Yousef

The source documents use several name/transliteration variants. This list follows the report title page, with punctuation normalized. The supervisor is named as **Prof. Mohammad Alkhedher** in the presentation; the report and poster use alternate spellings.

The supplied project materials report Mubadala funding, recognition at the SEHA/Al Dhafra Health Forum, and participation or recognition at Make it in the Emirates 2026, URIC 2026, and the AURAK RAK award programme. They also describe engagement with Cleveland Clinic Abu Dhabi and fabrication at Ali Technical Engineering Workshop. These statements are attributed to the team materials; clinical approval, endorsement, and commercial readiness are not established here.

## Scope, rights, and contributions

This is a research prototype archive. Structural analysis, fitting, and bench tests do not establish safety or effectiveness for powered patient use. See [SAFETY.md](SAFETY.md).

No open-source license has been selected. The report includes an Abu Dhabi University copyright notice; authorship and institutional rights must be resolved before applying a reuse license. See [NOTICE.md](NOTICE.md) and [CONTRIBUTING.md](CONTRIBUTING.md).
