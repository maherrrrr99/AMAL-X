# Contributing

Contributions should improve traceability and reproducibility. Open an issue describing the subsystem, evidence, and proposed scope before a substantial change.

## Documentation changes

1. Cite a source slide, report section, or versioned engineering artifact.
2. Distinguish design targets, simulations, bench measurements, fitting, and clinical outcomes.
3. Update the specification register when resolving a conflict; include evidence and revision.
4. Check relative links and run `python scripts/check_repository.py`.

## Engineering artifacts

Include source/configuration, dependency versions, units, coordinate frames, calibration, and a minimal reproduction procedure. Hardware changes need an as-built revision and a validation record. AI changes need subject-level splits, preprocessing provenance, per-fold metrics, and rights-compliant dataset access instructions. Do not present newly reconstructed code as the original implementation.

## Data and rights

Contribute only material you are authorized to share. Keep credentials, personal identifiers, patient records, and raw physiological datasets outside Git. Do not apply a software or hardware license to the source documents without rights-holder approval. Avoid assigning team members tasks or credits without their agreement.
