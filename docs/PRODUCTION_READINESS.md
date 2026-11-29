# Template readiness and maintenance boundary

Baseline inspected: ffc09fd8df0d018d6de49905401a59c11d039f97.
The [baseline CI](https://github.com/pskeffington/Research-Template/actions/runs/40241612656)
passed R figures and failed Python lint before Python tests ran. All 13 logged
Ruff findings were under the separately published RustGIS contribution. The
[contribution workflow](https://github.com/pskeffington/Research-Template/actions/runs/40241612654)
passed at that same revision.

Maintain the template's Python lint gate over src, tests and scripts. The
checksum-pinned contribution remains unchanged and has its own dedicated
verification workflow. Do not rewrite its archived files solely to satisfy a
different style contract. Run contribution validation on its own source changes.

| Gate | Acceptance evidence |
| --- | --- |
| Template hygiene | Core lint, Python tests, R tests, unchanged contribution checksums |
| Fresh install | Clean environment install, CLI help, synthetic demo |
| Agent routing | All profiles, ordered dependencies, local skill metadata and negative tests |
| Study initialization | New directory only, blocked release, plan/brief tamper detection |
| Runtime integration | Authorized configured runtime executes one synthetic study, records evidence and stops at human gates |
| Research release | Study-specific methods, rights, independent verification, human approval |

The first four gates are code/CI checks; the runtime gate requires an actual
configured agent session. A passing scaffold build is not a validated research
result. Do not mark the template or any study production-ready solely from this
document. Record the candidate SHA and CI/run evidence before accepting a release.
