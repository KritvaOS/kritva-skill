# KOS-SKILL-001 — Evidence against criteria version 2

**Prepared:** 2026-12-09 by Claude (advisory). This is not the owner's review: the task is accepted only when the owner reviews this record under the interim roles of D-047 (not independent) and kritva-program records the acceptance.
**Criteria:** [ACCEPTANCE_CRITERIA_v2.md](ACCEPTANCE_CRITERIA_v2.md), approved by kritva-program D-225 (file at `14cb7e0`, sha256 `350f9277edaed44eb8f579033cd2826bd31511b8c24852bb722445883add9476`).
**Reviewed package:** contract 0.1.1-draft at kritva-skill `main` `ef4924a492a62f604b1139097464e27f8891f29a` (pull request #43; tree identical to the reviewed commit `91fc010`).
**Method:** each criterion was checked against the files at that commit; the schema, consistency and dependency checks below were run on 2026-12-09.

## 1. Checks run

| Check | Result |
|---|---|
| `contract/manifest.schema.json` against the JSON Schema Draft 2020-12 meta-schema (python-jsonschema 4.26.0, `Draft202012Validator.check_schema`) | valid |
| `contract/execution-report.schema.json`, same validator | valid |
| Every `SKILL_*` code used in the contract, the conformance plan and the design note is defined in `ERROR_CODES.md` | yes |
| Conformance cases: 35 (CT-001 to CT-035), unique IDs, each listed under its criterion in plan section 5 | yes |
| PROVISIONAL sections 3.1, 5.1, 5.2, 6.1 and 7.2 still marked, and "a preview tag does not freeze any PROVISIONAL section" still stated | yes |
| No capability repository depends on kritva-skill: no submodule, package dependency, import or build reference in kritva-core `42253f9`, kritva-sense `44ab5e1`, kritva-mind `f716064` or kritva-motion `5fd4d15` (Sense, Mind and Motion mention kritva-skill only in Markdown text) | none found |
| `make check`, `make docs-check`, `make check-readme` | pass |

## 2. Criteria

| ID | Verdict | Evidence |
|---|---|---|
| AC-001 | MET | `manifest.schema.json` requires `skill_id`, `skill_version`, `contract_version`, `summary`, `capabilities`, `input_schema`, `output_schema`, `preconditions`, `permission_requirements`, `resource_limits`; contract section 3 specifies each field and requires the embedded schemas to be valid Draft 2020-12; CT-001 to CT-005. Capability vocabulary and permission mapping stay PROVISIONAL (section 3.1). |
| AC-002 | MET | Contract section 6: preconditions are evaluated before dispatch with outcomes SATISFIED, NOT_SATISFIED and UNKNOWN, and only SATISFIED permits progression; `SKILL_PRECONDITION_UNMET` and `SKILL_INPUT_STALE` are defined; CT-006 to CT-009. Trusted state and freshness stay PROVISIONAL (section 6.1). |
| AC-003 | MET | Contract section 7.1 specifies LOADED, RUNNING, COMPLETED, CANCELLED and FAILED, the transitions `LOADED -> RUNNING -> terminal` and `LOADED -> FAILED`, terminal states final, and CANCELLED only with confirmed termination; CT-010 to CT-013 and CT-034 cover every permitted and illegal transition. Execution of the cases is KOS-SKILL-002. |
| AC-004 | MET | `execution-report.schema.json` `resourceRecord` (MEASURED, ESTIMATED, DECLARED_LIMIT, UNAVAILABLE, with units) and `error` (code, severity, message, detail); contract section 8.1; CT-014 to CT-016. |
| AC-005 | MET | Dependency check in section 1 (no capability repository depends on kritva-skill); `docs/architecture/DEPENDENCY_REGISTER.md` and contract section 9 state the direction; sequential orchestration through declared interfaces (section 7.3); CT-017 to CT-019, CT-033, CT-035. Motion mapping stays PROVISIONAL (section 7.2). |
| AC-006 | MET | Contract section 4 (untrusted proposal, independent validation, COMPLETED-only eligibility, DECLINED means no dispatch), section 5 (selection rule, absent selector), report schema `mindProposalSource` (result, request, context and proposal links, `mind_result_status`); CT-020 to CT-032. Every finding of kritva-mind#48 (7) and kritva-motion#76 (9) is dispositioned in contract section 11: 12 applied, 3 no change and 1 deferred with its reason (per-step timing; there is no step model), with two upstream items left to Mind (the `SEMANTICS.md` section 4 wording and the matching version fixtures). Authorization and release resolution stay PROVISIONAL (sections 5.1, 5.2). |
| AC-V2-1 | MET | The contract, both schemas (`$id` and title 0.1.1-draft), `ERROR_CODES.md`, the conformance plan and the design note agree (section 1 checks); the version was raised to 0.1.1-draft with a revision history (section 12). |
| AC-V2-2 | MET | No file claims a runtime, an executed test, an approved upstream contract, a release or a physical property: the contract and package README say PROPOSED, not approved or released; plan section 6 says all CT entries are PLANNED, not executed; section 12 says the `v0.1.0` tag still identifies 0.1.0-draft. |
| AC-V2-3 | MET | Contract section 10 still lists every PROVISIONAL part of version 1 section 3A with its upstream closure, and sections 3.1, 5.1, 5.2, 6.1 and 7.2 carry the PROVISIONAL marking. |

## 3. Deferred, not met

These are carried over from version 1 section 3A and are not counted as met by any verdict above: the capability vocabulary and permission mapping (ADR-003), the trusted state interface and freshness policy (ADR-004), the approved Motion mapping (ADR-007; Motion section 16), the Core identity and role interface (ADR-001, UNDEFINED) and the release approval registry (ADR-002, UNDEFINED). Executable conformance (CT-001 to CT-035) and the unit, integration and regression gates are KOS-SKILL-002.

## 4. Gates

| Gate | Result |
|---|---|
| Structure (`make check`) | pass |
| Documentation (`make docs-check`) | pass |
| Schema well-formedness | pass (section 1) |
| Unit, integration, regression | NOT_IMPLEMENTED; not required under version 2; not reported as a pass |

## 5. What acceptance needs

1. The owner reviews this record after it merges and confirms or overrides the verdicts.
2. kritva-program records the acceptance against the merge commit of the pull request that adds this file, with its CI run IDs.
3. The Skill status report moves KOS-SKILL-001 to COMPLETE with that evidence, and kritva-program records the approval and verifies the runs for credit.
