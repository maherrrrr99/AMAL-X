# Project overview

## ViREx manuscript update

The supplied ViREx manuscript documents a six-powered-DOF prototype with MATLAB/Arduino/CAN control and Unity/Meta Quest 3 measured-state VR integration. It adds non-worn physical left-hip/knee tracking results and a 60 s control/communication test. See the [ViREx technical summary](virex-paper.md). Earlier AMAL X goals and phases below remain historical context; they do not establish powered clinical testing or that all proposed AI/perception features were part of the paper's experiment.

## Motivation and intended users

AMAL X investigates an affordable, modular lower-limb rehabilitation platform for stroke-related gait impairment. Intended stakeholders include patients, physiotherapists, rehabilitation centres, and engineering researchers. The sources frame affordability, anatomical alignment, compliant assistance, and local manufacturability as central design goals. Epidemiological and commercial comparison figures in the original documents are background claims and have not been independently verified for this repository.

## Engineering objectives

1. Develop an adjustable load-bearing structure around lower-limb joint motion.
2. Select actuation capable of the modeled rehabilitation torque requirements.
3. Integrate hard-stops and compliant actuation concepts with electrical and software safeguards.
4. Exchange joint commands and feedback over CAN within a ROS 2 architecture.
5. Use depth information to identify candidate stepping surfaces.
6. Estimate gait phase and locomotion activity from wearable sensors.
7. Present understandable rehabilitation telemetry through a companion interface.

## Development phases

| Phase | Work described in the sources | Important boundary |
| --- | --- | --- |
| Earlier RehabX concept | Approximately 30 kg structure and more limited adjustment, according to presentation slide 22 | Comparative context, not a released baseline in this repository |
| Capstone I | CAD, finite element studies, actuator sizing, SEA concept, and ROS 2 architecture | The report still contains pre-fabrication language |
| Capstone II | Manufacture, frame assembly, supported fitting, motor configuration, AI results, and app description | Later presentation describes an assembled prototype but still lists ankle/SEA completion and powered clinical trials as future work |

## Boundaries

The sources establish a multidisciplinary student engineering project. They do not provide a complete reproducible software/hardware release, patient trial dataset, regulatory clearance, clinical efficacy study, or production manufacturing package. The presentation is treated as the later development narrative, while differences with the report and poster remain visible in the specification register.

Sources: [presentation](../references/AMALX.pdf), slides 1–10 and 21–23; [report](../references/Capstone-2.docx), Fact Sheet, Abstract, Executive Summary, and Conclusions.
