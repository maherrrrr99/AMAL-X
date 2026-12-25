# Artifact inventory and reproducibility status

## ViREx documentation addition

The [ViREx manuscript summary](virex-paper.md) adds source-attributed physical tracking and VR results. The supplied manuscript PDF is not redistributed. Its filename, page count and fingerprint are recorded in the [reference index](../references/README.md).

Reproduction additionally requires the paper-version MATLAB gait controller/UDP bridge, Arduino/MCP2515 firmware, Unity/Quest project, GLB and pivot hierarchy, actuator zero/sign/ID mapping, software/hardware versions, raw tracking and timing logs, telemetry exclusion counts and metric-analysis scripts. A narrative experimental result is not a released software or data artifact.

## Included

- Original presentation PDF, poster PDF, and Word report, renamed only for repository consistency.
- Source-derived technical documentation with explicit evidence limitations.
- Selected presentation page renders as visual previews.
- Component inventory, specification register, roadmap, contribution templates, and documentation validation script.
- SHA-256 checksums for the original reference documents.

## Not supplied

| Artifact | Needed for |
| --- | --- |
| Inventor/SolidWorks assemblies, neutral STEP, manufacturing drawings, BOM | Mechanical reproduction and assembly |
| ANSYS projects, mesh convergence, materials, loading/contact definitions | Structural result reproduction |
| Battery/BMS data, schematic, harness and fuse schedule | Electrical integration |
| ROS workspace, CAN drivers, firmware, protocol revision, calibration | Actuator bench reproduction |
| URDF/Xacro, meshes, Gazebo worlds, launch/controller configs | Digital twin reproduction |
| PCL source, camera calibration, depth recordings, thresholds | Terrain pipeline reproduction |
| Dataset citations/access, preprocessing, subject folds, training/eval code | AI metric reproduction |
| Trained checkpoints and ONNX/TensorRT artifacts | Inference/deployment reproduction |
| React/Capacitor app, bridge schema and server source | Companion app build |
| Raw bench logs, torque calibration, stop traces, fit protocol | Verification of reported hardware results |

The repository contains no invented controller, generated model weights, synthetic experimental evidence, or guessed production pinouts. Add real artifacts in focused contributions when available, and update the status table in the README.
