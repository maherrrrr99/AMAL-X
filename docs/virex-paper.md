# ViREx: manuscript-based technical update

## Source and status

This page summarizes the user-supplied eight-page manuscript **ViREx: Design and Experimental Validation of a VR-Integrated Lower-Limb Exoskeleton with Real-Time Motion Feedback** (`ViREx_Conference_paper (1).pdf`). Page numbers refer to PDF pages, not external publication pagination. The manuscript is the source for the ViREx-specific claims below; the repository does not independently reproduce the experiments.

The author list is Maher N. Abo Abed, Abdelrahman Hassan, Omar K. Yousef, Helal S. Mandakar, Mohammed Ghazal, Mohammad Alkhedher and Mohammad I. Awad. The title page identifies Maher N. Abo Abed and Abdelrahman Hassan as co-first authors and Mohammad I. Awad as corresponding author. All listed affiliations are at Abu Dhabi University. This is manuscript authorship, not a claim that a conference has accepted or published the paper. No venue, acceptance notice, publication date or DOI was established from the supplied file.

The full PDF is not included in this repository update. Its redistribution and a public bibliographic link can be added after the authors confirm the appropriate version and publication permissions. The source fingerprint is recorded in the [reference index](../references/README.md).

## Relationship to the AMAL X archive

The paper provides the ViREx-stage mechanical, control and immersive-interface account for this exoskeleton portfolio. Earlier AMAL X material remains available as a record of design evolution. In particular, ROS 2/Gazebo, terrain perception, offline AI, a companion app and SEA concepts must not be assumed to have participated in the paper's experimentally evaluated loop.

The paper describes team-level work. Co-first authorship does not establish that any individual implemented every subsystem, and no new individual contribution allocation is inferred here.

## Mechanical system and kinematics

Source: Section II-A, PDF pp. 2-4, Tables I-II and Figures 2-3.

| Item | Manuscript description |
| --- | --- |
| Architecture | Bilateral branched open chain, six actuated rotational DOF |
| Per-leg joints | Hip abduction/adduction (HAA), hip flexion/extension (HFE), knee flexion/extension (KFE) |
| Actuators | Six CubeMars AK80-64; 64:1 reduction; reported 48/120 N m rated/peak torque, 0.85 kg each, 24-48 V DC |
| Structure | Al 6182 plates and 3K T300 carbon-fibre tubes |
| Total mass | 14 kg reported; not independently weighed here |
| Anthropometric adjustment | Approximately 150-200 cm user height and 30-45 cm hip width |
| Adjustment mechanisms | Back-link bolt-and-slot hip spacing; T-clamp collars on paired carbon-fibre tubes |
| Mechanical travel limits | HAA -5 to 20 degrees; HFE -5 to 100 degrees; KFE 0 to 120 degrees, enforced by hard-stop geometry |

Relative joint coordinates are defined by `q_i = d_i * (q_raw,i - q_0,i)`, with a physical standing zero and a direction coefficient for mirrored mounting. The same joint-coordinate convention supports physical control and virtual joint motion.

ANSYS analysis uses an 80 kg / approximately 785 N body-weight reference with gait-dependent load sharing. The manuscript reports a minimum static factor of safety of 5.9 and swing-phase transient von Mises stress of 19.6 MPa, concentrated near the upper-thigh/hip bracket and pin-slot region (Section II-A.3, p. 4). These are analysis-specific claims, not a certified user load or an all-configuration safety rating. Native FEA files and convergence records remain absent.

## Implemented control and communication

Source: Section II-B, PDF pp. 4-6, Figure 4.

The physical command path is **MATLAB -> serial -> Arduino/MCP2515 -> CAN -> AK80-64 embedded drivers**. The paper specifies 500 kbps serial and 1 Mbps CAN using the CubeMars MIT protocol. The embedded motor driver executes impedance-style action; MATLAB supplies desired states and gains, and Arduino forwards/decodes the messages. It is not a claim that ROS 2 or SocketCAN ran this experiment.

The reported gait generator adapts published Fourier hip/knee reference profiles from Wang et al. (paper reference [14]). It does not reproduce that source's adaptive controller. An 8-second cycle uses a 4-second left/right phase offset and a 4-second quintic start transition. Automated gait references drive HFE/KFE; the HAA/back joints remain available for manual positioning and are not incorporated into automated gait trajectories.

The paper describes stored zero references, software limits, feedback prerequisites and termination of commanded motion upon actuator faults. These descriptions are not released operating instructions, validated fault-injection evidence or an independently verified emergency-stop specification. In particular, the stated software knee range (-5 to 70 degrees) differs from Table II's physical KFE range (0 to 120 degrees). Coordinate/sign conventions and the permitted command envelope need clarification before implementation; the repository does not silently reconcile them.

## Measured-state VR and operator input

Source: Section II-B.3, PDF pp. 5-6, Figures 4-5.

- CAD is exported as GLB into Unity with separate joint pivot hierarchies.
- MATLAB sends **measured**, zero-corrected joint coordinates in the order LH, LK, RH, RK, RB, LB over UDP; the Unity receiver uses port 25000.
- The target visualization stream is 30 Hz. Unity rendering was limited to 72 FPS during the final validation test; rendering FPS is not the telemetry rate.
- Meta Quest 3 is used through PC-VR. Left and right controller thumbsticks provide independent manual commands for the corresponding legs through the control layer.
- Both gait and manual modes use the reported actuation/feedback infrastructure. Arbitration details and reproducible source are not supplied.

This is physical-to-virtual measured-state visualization with a return operator-command path, not merely playback of a desired gait animation. No end-to-end sensor-to-display latency distribution is reported.

## Preliminary experimental results

Source: Section III, PDF pp. 6-7, Figure 6 and Tables III-IV.

Physical tests used a manually supported **non-worn** exoskeleton. Human subject use had not been authorized at the time of those experiments. Representative quantitative tracking was evaluated for the left hip and knee, not all six joints.

| Joint | RMSE | MAE | Maximum absolute error |
| --- | --- | --- | --- |
| Left hip | 1.30 degrees | 1.18 degrees | 2.76 degrees |
| Left knee | 1.82 degrees | 1.48 degrees | 9.60 degrees |

An estimated knee temporal lag of 50 ms is reported, with larger deviations near peak flexion. Joint samples with absolute magnitude greater than 180 degrees were classified as nonphysical telemetry artifacts and excluded from tracking-error calculations. No exclusion count or raw log is supplied with this repository update.

| Metric | Reported result | Interpretation |
| --- | --- | --- |
| Real-time test window | 60 seconds | Finite test, not long-duration reliability evidence |
| Motor-control mean rate | 39.02 Hz | Nominal target 40 Hz |
| Median control interval | 25.59 ms | Loop interval, not emergency-stop latency |
| 95th percentile interval | 27.0 ms | Reported timing statistic |
| Maximum interval | 29.87 ms | No interval exceeded 50 ms in this test |
| MATLAB-Unity mean rate | 29.8 Hz | Configured target 30 Hz |
| Sequence-number packet loss | 0% in analyzed window | No missing sequence numbers; not proof of universal zero loss |
| Transmitted/received joint values | Identical within logged numerical precision | Value agreement, not zero-latency synchronization |

The earlier poster's >=100 Hz and <50 ms stop claims are different evidence and must not be presented as measurements from this experiment. A short control interval does not validate emergency stopping.

## Limitations and next evidence

The manuscript supports proof-of-concept physical tracking and VR integration, not clinical efficacy, human-worn gait performance, independent balance, terrain-adaptive gait, integrated SEA validation or regulatory approval. Its stated next directions include bilateral quantitative tracking, HAA integration and additional immersive/human-exoskeleton interaction work.

For reproduction, release the exact MATLAB controller and UDP interface, Arduino/MCP2515 firmware and protocol revision, Unity/Quest project, GLB model/pivot definitions, joint IDs/zeros/signs, software/hardware versions, raw timing and tracking logs, telemetry exclusion counts and analysis scripts. Electrical protection ratings, battery/runtime and material certification remain separate open items in the [specification register](specification-register.md).
