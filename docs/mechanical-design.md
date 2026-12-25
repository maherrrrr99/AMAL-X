# Mechanical design and manufacturing

## ViREx configuration described by the manuscript

The ViREx manuscript reports six powered DOF: bilateral HAA, HFE and KFE, driven by six AK80-64 actuators. It reports a 14 kg Al 6182 / 3K T300 carbon-fibre structure, approximately 150-200 cm height adjustment and 30-45 cm hip width. These specify the paper's configuration, not every earlier concept. Table II gives mechanical ranges of HAA -5 to 20 degrees, HFE -5 to 100 degrees and KFE 0 to 120 degrees. The software knee lower limit differs and remains a clarification item, not a recommended setting.

Section II-A.3 reports minimum static FOS 5.9 for an 80 kg loading basis and swing-phase transient von Mises stress of 19.6 MPa. Keep these distinct from earlier presentation values and material-substitution cases. The manuscript does not establish completed SEA integration. See the [ViREx summary](virex-paper.md) for PDF pages and limitations; the capstone design history follows.

![Full AMAL X CAD concept](../assets/exoskeleton/cad-concept-3.png)

*Report Figure 4.17, Concept Design 3. See the [exoskeleton gallery](gallery.md) for physical prototype photos and alternative designs.*

## Structure and fit

The design uses aluminium load-bearing parts and carbon-fibre reinforced polymer limb links. Adjustable thigh/shank interfaces and T-clamp collars support wearer alignment. The documents describe an 8-DOF concept, but the exact count and assignment of active/passive axes differ across descriptions. The final joint table must be confirmed from as-built CAD before modeling or control configuration.

| Feature | Source description | Interpretation |
| --- | --- | --- |
| Thigh adjustment | 320–500 mm in report Fact Sheet | Design range; as-built measurement required |
| Shank adjustment | 160–340 mm in report Fact Sheet | Design range; as-built measurement required |
| Hip width | 450–600 mm earlier; corrected to 300–450 mm in presentation | Later fitting correction takes precedence for the narrative |
| Carbon-fibre cut length | 180 mm in presentation slide 7 | Cut component length, not the complete adjustable segment length |
| Mass | Approximately 13 kg in presentation slide 22 | Weighed configuration and inclusion of battery/electronics unspecified |
| Wearer mass | 80 kg reference in report | Analysis assumption, not a certified rated load |

## Materials and fabrication changes

| Change | Reason described | Follow-up evidence needed |
| --- | --- | --- |
| Al 6061-T6 to Al 6182 | Required stock unavailable locally | Stock certificates, temper, updated allowables, configuration-specific analysis |
| Handed left/right links | Direction-dependent hard-stop geometry | Released mirrored drawing pairs and inspection records |
| Blind threaded holes to through-bolts | Tool/wall geometry constraints | Fastener specification, locking method, assembly drawings |
| Shortened back link | Motor housings omitted from hip-centre dimension | Measured hip-centre range and supported fit record |

Fabrication described in the presentation includes CNC machining for motor seats and collars; manual milling/turning; welded back-link fabrication; press-fit and welded hard-stop pins; and carbide-tool cutting of CFRP tubes. Workshop fabrication cost is reported as AED 8,841. This is not the total system bill of materials.

## Series-elastic actuation

The report develops a tensile spring array between motor output and the joint load path. Elastic deflection is intended to support torque estimation and impact compliance. The approximate linear relationship is `torque = rotational_stiffness × angular_deflection`; actual stiffness, geometry, hysteresis, pretension, travel limits, sensing, and calibration must be measured for each assembly. The presentation explicitly retains SEA integration in future work, so completed integrated SEA performance is not claimed here.

## Structural analysis

ANSYS static/transient studies and gait-related loading are described in the report. The poster reports a minimum factor of safety of 5.9; the later material substitution is associated with 5.6 in the presentation. The presentation also summarizes stresses around 44 MPa and factors above 2.0. These values are configuration/load-case dependent and must not be combined into one universal rating.

To reproduce the studies, release native model/mesh files, materials, contacts, constraints, applied loads, gait-phase definitions, mesh convergence, and solver settings. FEA alone does not establish fatigue life, manufacturing quality, or wearer safety.

Sources: [presentation](../references/AMALX.pdf), slides 5 and 7–10, 22–23; [poster](../references/AMALX-Poster.pdf); [report](../references/Capstone-2.docx), Fact Sheet, design selection, detailed design, SEA, and FEA sections.
