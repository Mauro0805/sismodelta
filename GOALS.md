# Goals

| Goal | Success measure | Evidence |
| --- | --- | --- |
| G1. Reduce manual comparison | The demo outputs exactly one new record and one revision, with before and after values for all three changed fields. | Synthetic text and JSON reports. |
| G2. Replay safely | Reimporting the second file adds zero snapshots and zero observations. The bulletin is identical. | SQLite row counts and output comparison. |
| G3. Preserve rolling history | An absent ID stays in the database. If it returns with a change, it is compared with its last observation. | Reappearance test with a value becoming unavailable. |
| G4. Make the project easy to run and integrate | Five demo commands, zero extra Python packages, versioned JSON, and offline tests on Windows and Linux. | README, local tests, and CI matrix. |

These measures cover repeatability and observed data. Editorial time savings would require a user pilot.
