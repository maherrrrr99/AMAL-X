# Companion application

> Historical capstone scope: this companion app is distinct from the Unity/Meta Quest 3 interface described in the [ViREx manuscript](virex-paper.md). The paper's physical-to-virtual tests do not establish integration of this React/Capacitor app.

The presentation describes a React + Capacitor application targeting Android, with a WebSocket link to the exoskeleton's ROS 2/Jetson side. This is a functional description; app source, bridge implementation, screenshots as separate originals, and a deployable build were not provided.

## Views and functions

| Feature | Description in the presentation |
| --- | --- |
| Therapist view | Detailed joint and rehabilitation telemetry |
| Patient view | Simplified session interface |
| Live feedback | Joint angles, gait phase, torque split, EMG, symmetry |
| Monitoring | Battery, temperature, fatigue/fall-risk indicators, spoken alerts |
| Session interaction | Tap-to-talk controls and spoken status queries |
| Rehabilitation score | Composite 0–100 score with longitudinal charts |
| Data source | Simulation-to-live telemetry through a WebSocket bridge |

The poster also shows passive, assist, and resistive training modes. Their actual controller implementations and permitted transitions must be confirmed from application/control source.

## Definitions needed for implementation

These are proposed integration requirements:

- Specify joint identifiers, units, timestamps, signal quality, and stale-data behavior.
- Separate requested, accepted, active, stopped, and faulted session states.
- Authenticate remote connections and authorize command sources.
- Acknowledge session commands and handle disconnect/reconnect without unintended motion.
- Define the rehabilitation score formula, input validity, and missing-data handling. Treat it as an engineering indicator until clinically validated.
- Keep app stop requests distinct from the independent physical emergency-stop circuit.
- Document consent, storage, retention, and export for any session or physiological data.

Source: [presentation](../references/AMALX.pdf), slide 20; [poster](../references/AMALX-Poster.pdf), mobile companion app panel.
