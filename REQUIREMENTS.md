# Requirements and acceptance criteria

| Requirement | Acceptance | Goal |
| --- | --- | --- |
| R1. Capture in order | `capture` validates the GeoJSON before creating a new file. `ingest` uses `metadata.generated` and rejects distinct content whose timestamp is equal to or older than the latest import. | G2, G4 |
| R2. Detect changes | The report matches `feature.id` and compares magnitude, depth in kilometers, and review status. It contains only new IDs and tracked revisions. | G1 |
| R3. Retain observations | Absence never deletes history. A returning ID uses its last observation. `null` stays distinct from a known value. | G3 |
| R4. Import idempotently | A byte-identical copy under a different filename is ignored. Snapshots and observations are committed together. Invalid input leaves imported data intact. | G2 |
| R5. Keep output equivalent | English is the default for messages and text reports, with Brazilian Portuguese available. Both render the same comparison. JSON v1 is language-neutral, includes UTC dates and field changes, and distinguishes a baseline from a ready report. | G1, G4 |
| R6. Reproduce offline | Real and synthetic examples have documented provenance and work offline. The data source receives credit. The interview script stays ignored. | G4 |

Use the standard library, stable ordering, nonzero error exit codes, and automated coverage of ingestion and comparison regressions. Update the usage docs when the public contract changes.
