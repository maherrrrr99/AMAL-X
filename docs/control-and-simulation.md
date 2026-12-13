# Control and simulation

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
