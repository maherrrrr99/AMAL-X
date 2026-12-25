# Validation and reported results

## ViREx preliminary physical and VR results

The supplied manuscript adds manually supported **non-worn** physical tests. Representative left-hip and left-knee RMSE values are 1.30 and 1.82 degrees; maximum errors are 2.76 and 9.60 degrees. Reported tracking metrics exclude joint samples with absolute magnitude over 180 degrees as nonphysical telemetry artifacts. Quantitative results do not cover all six joints or powered human use.

A 60 s real-time test reports 39.02 Hz motor control (40 Hz target), 25.59 ms median / 27.0 ms 95th percentile / 29.87 ms maximum control interval, and 29.8 Hz MATLAB-Unity updates (30 Hz target). No missing packet sequence numbers were found in the analyzed window. This does not establish universal zero packet loss, zero latency, or emergency-stop timing. The poster's >=100 Hz / <50 ms stop statements remain separate earlier claims.

See the [ViREx results and limitations](virex-paper.md) for all metrics, PDF page references and reproduction gaps. Older evidence tables below remain capstone-source records. Historical frame fitting photographs are not evidence of authorized powered wearing trials for the paper.

## Evidence levels

This archive distinguishes analysis, bench/subsystem tests, supported frame fitting, offline ML evaluation, and clinical evaluation. Evidence at one level does not establish success at another. None of the results below was independently reproduced while assembling this repository.

| Claim or result | Source | Evidence level | Missing evidence |
| --- | --- | --- | --- |
| FEA factor of safety 5.9 | Poster | Structural analysis claim | Native solver/model files, load-case definition, convergence |
| Factor 5.6 after Al 6182 substitution | Presentation slide 8 | Configuration-specific analysis claim | Material certificate and revised analysis |
| Approximately 13 kg, down from 30 kg | Presentation slide 22 | Prototype comparison claim | Weighing record and included components |
| ≥100 Hz control and <50 ms stop | Poster | Bench-level claims | Timestamped loop and power-cutoff traces, measurement method |
| ±5% torque accuracy | Poster results panel; report validation criterion | Poster claim versus report target | Calibrated torque reference, error definition, raw trials |
| Hip-width, limb adjustment, ROM checks | Presentation slide 9 | Supported human frame fitting | Protocol, sample size, fit records, approvals where applicable |
| 87.7% accuracy / 0.876 macro F1 | Presentation slides 15–17 | Offline 22-subject LOSO | Source, checkpoints, per-fold predictions |
| 90.9% accuracy / 0.901 macro F1 | Presentation slides 15, 18–19 | Offline 9-subject LOSO | Source, checkpoints, per-fold predictions |
| Terrain processing and motor triggering | Presentation slides 13–14; report perception/testing | Described subsystem work | Recordings, ground truth, latency and failure-case results |
| Powered stroke-patient rehabilitation benefit | No completed trial supplied | Future work | Approved protocol and clinical outcome data |

## Proposed verification sequence

The following is a release plan, not a claim of completed testing or a patient-use protocol.

| Stage | What to verify | Required record / exit evidence |
| --- | --- | --- |
| 1. Configuration audit | As-built materials, joint map, actuator count, power ratings | Versioned CAD/BOM/schematic and resolved specification register |
| 2. Mechanical inspection | Hard-stops, fastener retention, handed parts, adjustment locks, pinch/clearance | Signed inspection with dimensions/photos and load-case traceability |
| 3. Secured electrical bench | Protection, polarity, precharge, disconnect, thermal behavior | Measurements under defined normal and fault loads |
| 4. Actuator fixture | Encoder signs, limits, torque calibration, communications loss | Calibration, CAN logs, watchdog and restart behavior |
| 5. Simulation replay | Joint limits, trajectories, state transitions | Reproducible model/configuration and expected traces |
| 6. Sensor/AI replay | Subject splits, preprocessing, metrics, streaming timing | Fold artifacts, failure cases, latency and parity checks |
| 7. Integrated unloaded rig | End-to-end timing, command arbitration, emergency isolation | Synchronized logs and fault-injection results |
| 8. Authorized supervised evaluation | Fit and later powered trials under appropriate oversight | Approved protocol, trained supervision, consent, and predefined outcomes |

## Economics: keep cost scopes separate

| Amount | Scope in source |
| --- | --- |
| AED 8,841 | Workshop fabrication, presentation slide 7 |
| Approximately AED 35,000 | Prototype total, presentation slide 23 |
| AED 36,000–48,000 | Poster platform cost comparison |
| AED 12,500–18,500 | Earlier report Fact Sheet estimate |

These figures are not additive and do not form a validated product price, lifecycle cost, or procurement quotation.
