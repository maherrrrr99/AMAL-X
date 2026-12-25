# Control and simulation

## ViREx implementation update

The supplied ViREx manuscript documents a MATLAB-Arduino/MCP2515-CAN controller and Unity/Meta Quest 3 interface, rather than the ROS 2 path described below. The embedded AK80-64 driver executes impedance-style action. Fourier hip/knee references use an 8 s cycle, 4 s bilateral offset and 4 s quintic startup transition; HAA is not included in automated gait. The measured motor-control mean rate is 39.02 Hz against a 40 Hz target in a 60 s non-worn test. Measured joint coordinates drive Unity over UDP at 29.8 Hz against a 30 Hz target. These are distinct from the earlier >=100 Hz poster claim. See the [paper summary](virex-paper.md) for source pages, physical tracking statistics, telemetry filtering and limitations.

MATLAB/Arduino/Unity source, calibration and raw logs are not present. The sections below retain the earlier capstone ROS 2/simulation narrative and must not be read as the tested ViREx software deployment.

## Described software stack

The materials describe ROS 2, ros2_control hardware abstraction, CAN actuator communication, MoveIt 2, Gazebo physics simulation, and RViz2 visualization. ROS 2 Humble is named in presentation slide 12. This repository records that project stack; it does not provide an installation or deployment guide because the implementation and dependency lockfiles were not supplied.

The intended high-level flow is sensing → gait/assistance planning → joint reference generation → CAN actuation → measured feedback. Low-level actuator field-oriented control is distinguished from the higher-level cascaded position/velocity/torque reference logic described in the report.

## Impedance concept

A common joint-space expression matching the design discussion is:

`tau_cmd = K * (q_ref - q) + D * (dq_ref - dq) + tau_feedforward`

Here angles are in radians, angular velocities in rad/s, and torque in N·m. This is an explanatory control relation, not recovered implementation code. Gains, saturation, compensation, loop timing, numerical stability, encoder conventions, and actuator mode must be established experimentally on a secured test fixture. No controller tuning values are inferred from the documents.

## Simulation scope

The presentation describes a URDF/ros2_control AMAL X model, Gazebo trajectory validation, and RViz2 state feedback. A reproducible simulation release needs:

- Robot description, meshes, inertial properties, coordinate frames, and joint limits.
- Controller and hardware-interface configurations.
- Launch files, world/contact parameters, and dependency versions.
- Reference trajectories and recorded expected behavior.
- Explicit separation of simulation and hardware backends.

## Timing and fault behavior

The report Fact Sheet specifies a ≥100 Hz loop and <50 ms emergency cutoff; the poster presents these as bench-level claims. Neither establishes complete system timing without traces. The next software release should record deadline misses, feedback age, command age, CAN utilization, and behavior during process failure, lost communication, sensor dropout, restart, and power interruption. Safe restart and fault reset behavior must be explicit.

No hardware launch command is included because no executable controller is present.

Sources: [presentation](../references/AMALX.pdf), slides 5 and 12; [poster](../references/AMALX-Poster.pdf); [report](../references/Capstone-2.docx), control-system and motor-integration sections.
