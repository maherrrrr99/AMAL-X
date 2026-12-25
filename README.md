<div align="center">

# AMAL X
### Assistive Mobility and Actuation Lower-Limb Exoskeleton

**A modular rehabilitation robotics project from Abu Dhabi University**

Mechanical design · MATLAB/CAN control · Measured-state VR · Unity / Meta Quest 3 · Robotics research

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

This repository is a **documented engineering portfolio and project archive** assembled from the team's supplied report, presentation, poster, and ViREx manuscript. It contains technical documentation and the original capstone reference documents. Executable control software, native CAD, trained weights, raw experiments, and the app source were not supplied and are not included. The reported performance below has not been reproduced from this repository.

## ViREx: physical exoskeleton and VR integration

The supplied manuscript, **ViREx: Design and Experimental Validation of a VR-Integrated Lower-Limb Exoskeleton with Real-Time Motion Feedback**, documents a six-actuator prototype and a MATLAB-Arduino-CAN control path linked to Unity and Meta Quest 3. The virtual model follows **measured physical joint feedback**, rather than a prerecorded animation; Quest controller inputs provide independent manual interaction with the two legs.

| Manuscript result | Reported value | Scope |
| --- | --- | --- |
| Left hip tracking | RMSE 1.30 degrees; MAE 1.18 degrees; maximum error 2.76 degrees | Representative left-leg joint, non-worn physical test |
| Left knee tracking | RMSE 1.82 degrees; MAE 1.48 degrees; maximum error 9.60 degrees | Representative left-leg joint; approximately 50 ms estimated lag |
| Motor-control update rate | 39.02 Hz average, against a 40 Hz target | 60-second real-time test |
| MATLAB-Unity visualization | 29.8 Hz, against a 30 Hz target | Unity rendering limited to 72 FPS |
| Packet sequence gaps | None in the analyzed window (reported 0% loss) | Not a general reliability or end-to-end latency guarantee |

**Validation boundary:** experiments used a manually supported, non-worn configuration. Quantitative tracking covers the left hip and knee, not every joint. Samples exceeding an absolute joint angle of 180 degrees were excluded as nonphysical telemetry artifacts. HAA joints are present but not included in automated gait trajectories. No powered human-worn or clinical outcome is established.

Read the [ViREx technical summary](docs/virex-paper.md) for architecture, results, page references, authorship and unresolved differences. The manuscript names **Maher N. Abo Abed and Abdelrahman Hassan as co-first authors**. Acceptance, publication venue/date and DOI were not established by the supplied file. The PDF itself is not redistributed here.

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
| Mechanical concept | ViREx: six actuated DOF, three per leg (HAA, HFE, KFE); earlier capstone concepts described separately |
| Structure | ViREx reports Al 6182 and 3K T300 carbon fibre, 14 kg total, 150-200 cm height fit and 30-45 cm hip width |
| Actuation | ViREx: six CubeMars AK80-64 actuators; hip/knee gait control, HAA/back joints available for manual positioning |
| Control | ViREx: MATLAB, Arduino/MCP2515, MIT-protocol CAN and embedded impedance control; ROS 2/Gazebo is the earlier documented stack |
| VR interface | Unity measured-state model, UDP feedback, Meta Quest 3 PC-VR and independent left/right manual input |
| Perception | Intel RealSense D415 and a four-stage PCL terrain pipeline |
| AI | IMU gait-phase classification and EMG/IMU locomotion classification |
| Application | React + Capacitor Android companion app described in the presentation |
| Development stage | Non-worn physical tracking and integrated VR tests reported in ViREx; integrated SEA and powered clinical trials are not established |

## What makes AMAL X distinctive

- **Adjustable structure:** thigh/shank adjustment and a revised hip-width mechanism support alignment to the wearer.
- **Multiple safety layers:** mechanical hard-stops, compliant actuation design, electrical isolation/disconnection, and software limits.
- **Local fabrication:** CNC machining, milling, turning, welding, and carbon-fibre cutting with a local workshop.
- **Terrain-aware planning:** depth processing isolates candidate support regions for foot placement.
- **Complementary AI tasks:** gait phase estimates when assistance is needed; locomotion class estimates the activity being performed.
- **Rehabilitation interface:** therapist and patient views, telemetry, session controls, voice interaction, and a proposed composite rehabilitation score.

## Earlier capstone highlights

These values belong to the earlier capstone sources. They must not be substituted for ViREx's measured timing or combined with it into a single validated configuration. Terrain AI, the companion app and SEA are not established as part of the ViREx experimental loop.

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
| [ViREx manuscript summary](docs/virex-paper.md) | Six-DOF prototype, MATLAB/CAN/VR architecture, experimental metrics and limitations |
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
| Actuator control | ViREx reports physical left-hip/knee tracking and 39.02 Hz average motor-control rate | No MATLAB controller, Arduino firmware or raw logs |
| Physical-virtual integration | ViREx reports measured-state Unity/Quest 3 interaction at 29.8 Hz; earlier ROS 2/Gazebo work remains historical | No Unity project, MATLAB UDP bridge, URDF or calibration files |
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
