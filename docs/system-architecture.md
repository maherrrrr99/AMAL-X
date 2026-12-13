# System architecture

The diagram summarizes the architecture described in the supplied materials. Arrows represent conceptual data/control flow; they are not a verified wiring diagram or an implemented ROS graph.

```mermaid
flowchart TD
    IMU[IMU measurements] --> Phase[Gait phase model]
    IMU --> Intent[Locomotion classifier]
    EMG[EMG measurements] --> Intent
    Camera[RealSense D415] --> PCL[Point cloud processing]
    PCL --> Terrain[Candidate foot support regions]
    Phase --> Planner[Gait and assistance planning]
    Intent --> Planner
    Terrain --> Planner
    Planner --> Control[ROS 2 joint control]
    Control --> CAN[CAN interface]
    CAN --> Actuators[AK80-64 actuators]
    Actuators --> Feedback[Joint feedback]
    Feedback --> Control
    Feedback --> Telemetry[Telemetry bridge]
    Telemetry --> App[Companion application]
    App --> Requests[Session requests]
    Requests --> Planner
    Stop[Independent hardware emergency stop] --> Isolation[Actuation power isolation]
    Isolation --> Actuators
```

## Subsystems and interfaces

| Subsystem | Inputs | Outputs | Release gap |
| --- | --- | --- | --- |
| Mechanical frame | Wearer loads and actuator torque | Joint motion and load transfer | Released CAD, fit envelope, assembly drawings |
| Actuation/control | Desired motion/assistance and feedback | Actuator references over CAN | Driver implementation, verified command limits, timing logs |
| Perception | Calibrated depth cloud and frame transforms | Support regions and candidate foot targets | Source code, extrinsics, reachability/clearance tests |
| Gait phase | 24-channel IMU windows | Stance/swing prediction | Model weights, preprocessing code, timestamp policy |
| Locomotion classifier | 56-channel EMG/IMU windows | Walking/jogging/stair classes | Synchronization, checkpoint, class mapping |
| Companion app | Telemetry and session state | User interface and session requests | Bridge schema, authentication, command acknowledgement |
| Safety layer | Emergency switch, faults, watchdogs | Defined safe response | Validated stop behavior and fault-handling state machine |

## Integration principles for the next release

These are proposed requirements, not statements about existing implementation:

- Use explicit units, coordinate frames, timestamps, and freshness limits on every interface.
- Define which controller owns actuator state and reject conflicting command sources.
- Require explicit activation and verified hardware readiness before accepting motion requests.
- Keep app/network latency outside the independent emergency-stop path.
- Validate perception and model outputs before they influence assistance.
- Record the exact hardware, firmware, software revision, and calibration with each experiment.

Sources: [presentation](../references/AMALX.pdf), slides 11–20; [report](../references/Capstone-2.docx), electrical architecture, control, and depth-perception sections.
