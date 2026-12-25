# Specification differences and resolution register

## ViREx-stage reconciliation

The supplied manuscript describes a specific later test configuration. Its figures are attributed to that configuration, not applied retroactively to every capstone source. See the [paper summary](virex-paper.md).

| Topic | ViREx evidence | Treatment / remaining gap |
| --- | --- | --- |
| Powered joint map | Six AK80-64: HAA/HFE/KFE on each side (Table I, pp. 3-4) | Resolves the paper's configuration; does not rewrite earlier 8-DOF concepts |
| Mass/material | 14 kg; Al 6182 and 3K T300 carbon fibre (Table I) | Paper-specific report; earlier approximately 13 kg and Al 6061-T6 claims retained historically |
| Structural analysis | Static minimum FOS 5.9; transient swing stress 19.6 MPa (p. 4) | Native models, material temper and configuration-specific analysis still needed |
| Compute and communication | MATLAB, Arduino/MCP2515, CAN; Unity/Quest 3 (pp. 4-6) | Not ROS 2/SocketCAN in the reported test; release source and deployment versions |
| Timing | 39.02 Hz control and 29.8 Hz visualization (Table IV, p. 7) | Distinct from earlier >=100 Hz; control intervals do not validate stop latency |
| Knee envelope | Mechanical KFE 0-120 degrees; software gait -5 to 70 degrees (p. 4) | Coordinate/limit discrepancy requires clarification; do not infer a safe command range |
| Tested joints | Left HFE/KFE quantitatively evaluated; HAA excluded from automated gait | Bilateral/HAA performance remains future evaluation |
| Human testing | Non-worn, manually supported; subject use not yet authorized for these tests | Do not infer powered wearing/clinical approval from earlier fitting images |
| Publication | Supplied manuscript, named co-first authors | Acceptance, venue/date and DOI not established |

Earlier source-comparison entries follow and remain applicable to their original configurations.

The presentation supplies the later prototype narrative. It does not automatically resolve every conflicting technical value. Open entries below must be reconciled against as-built records.

| ID | Topic | Values/descriptions in sources | Repository treatment | Evidence needed |
| --- | --- | --- | --- | --- |
| S01 | Actuation / DOF | 8-DOF concept; eight motors on presentation slide 5; six in report and electrical slide | Do not equate DOF count with motor count | Per-side powered/passive joint map and BOM |
| S02 | Material | Al 6061-T6/CFRP in report/poster; Al 6182 substitution on slide 8 | Describe design and fabrication separately | Stock/temper certificates and as-built drawing revision |
| S03 | Structural factor | Poster 5.9; substitution 5.6; general >2.0 in presentation/report | Attribute each to its source/configuration | Analysis case matrix with minima |
| S04 | Hip width | Earlier 450–600 mm; corrected 300–450 mm | Present the latter as reported fitting correction | Physical range measurement |
| S05 | Main fuse | 60 A on slide 11; 80 A in report | No installation rating recommended | Protection coordination and as-built schematic |
| S06 | 5 V supply | 3 A slide 11; 8 A report prose | Unresolved | Converter part number and load measurements |
| S07 | Compute | Orin, Xavier NX, Raspberry Pi 4 | Treat as platform/role variants | Wiring and software deployment map |
| S08 | Battery/runtime | 48 V, 120 Ah, 2–3 h; also 50–70 min and 1.8 h estimates | Do not advertise a confirmed runtime | Pack label, usable Wh, discharge log and load profile |
| S09 | Power arithmetic | Report states 48×60 = 4608 W; also 80 A ≈2.9 kW | Correct arithmetic is 2880 W and 3840 W respectively | Revised power budget and peak duty profile |
| S10 | Cost | 8841 fabrication; ~35000 total; 36000–48000 poster; 12500–18500 early estimate | Keep scopes and phases separate | Dated invoices and complete BOM |
| S11 | Completion | Report says fabrication not initiated; presentation shows assembled/fitted frame | Chronological evolution, not full system completion | Dated as-built release and integration checklist |
| S12 | SEA / ankle | Source narratives include SEA architecture; slide 23 lists completion/integration as future | Do not claim final integrated validation | Assembly/calibration and integrated tests |
| S13 | Timing and torque | Report criteria versus poster bench claims | Reported claims, not reproduced measurements | Instrumented timing/torque records |
| S14 | Names | Helal/Leen and supervisor names vary | Report title-page team names; presentation supervisor spelling | Team-confirmed preferred attribution |
| S15 | Intent terminology | Offline activity windows called intent prediction | Distinguish activity classification from anticipatory prediction | Transition timing and predictive-horizon evaluation |

Sources: [presentation](../references/AMALX.pdf), [poster](../references/AMALX-Poster.pdf), and [report](../references/Capstone-2.docx).
