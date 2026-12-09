# KOS-SKILL-001 — Acceptance Criteria, version 2

**Status:** PROPOSED (drafted 2026-12-09 by Claude, advisory). Normative only when the owner approves it and kritva-program records the approval. Until then, version 1 stands.
**Supersedes, for KOS-SKILL-001 only:** the "Verified by" column of AC-001 to AC-006 in [ACCEPTANCE_CRITERIA.md](../../ACCEPTANCE_CRITERIA.md) section 3 (version 1, approved by kritva-program D-209). Version 1 is not edited (its section 10); it stays the record of what D-209 approved.
**Why:** the owner chose on 2026-12-08 to make KOS-SKILL-001 acceptable on specification-level evidence. Version 1 verifies AC-001 to AC-004 and AC-006 with executable tests ("manifest validation tests", "lifecycle tests", "failure-path tests" and so on), while its own section 5 keeps the unit, integration and regression gates NOT_IMPLEMENTED until KOS-SKILL-002. Read literally, version 1 cannot be met before KOS-SKILL-002 exists.

## 1. What changes and what does not

- The six criteria keep their IDs and their wording in the "Criterion" column. Only the evidence that verifies them changes.
- Executable conformance (implementing the CT cases of [contract/CONFORMANCE_TEST_PLAN.md](../../contract/CONFORMANCE_TEST_PLAN.md) and the unit, integration and regression gates) moves to KOS-SKILL-002 (manifest validation and lifecycle conformance tests). KOS-SKILL-001 does not claim any of it.
- Section 3A of version 1 (PROVISIONAL parts) is unchanged and carried over: those parts are deferred, never counted as met.
- Section 3B (the V2-M1 preview reading, D-195, D-211) is unchanged and already satisfied; it is not part of task acceptance.

## 2. Criteria

| ID | Criterion (unchanged from version 1) | Verified by (version 2) |
|---|---|---|
| AC-001 | A skill manifest declares identity, version, capabilities used, and input and output schemas. | `contract/manifest.schema.json` requires `skill_id`, `skill_version`, `capabilities`, `input_schema` and `output_schema` (with the rest of its required fields), and is a valid JSON Schema Draft 2020-12 document; `SKILL_CONTRACT.md` section 3 specifies each field; conformance cases CT-001 to CT-005 are specified with expected results. |
| AC-002 | Preconditions are explicit and checked before execution; a failed precondition gives a defined error. | `SKILL_CONTRACT.md` section 6 specifies when preconditions are evaluated (before any dispatch), the SATISFIED, NOT_SATISFIED and UNKNOWN outcomes, and fail-closed handling; `SKILL_PRECONDITION_UNMET` is defined in `ERROR_CODES.md`; CT-006 to CT-009 are specified. |
| AC-003 | The skill lifecycle (loaded, running, completed, cancelled, failed) is specified and conformance-tested. | `SKILL_CONTRACT.md` section 7.1 specifies the five states and every permitted transition, and forbids the rest; CANCELLED requires confirmed termination; CT-010 to CT-013 cover every transition and the illegal ones. "Conformance-tested" is met at specification level by the complete, reviewed test cases; executing them is KOS-SKILL-002. |
| AC-004 | Resource use and failures are reported in defined fields. | `contract/execution-report.schema.json` defines the resource records (measured, estimated, declared limit, unavailable, with units) and the failure fields (error code, severity, message, detail, event reference); `SKILL_CONTRACT.md` section 8.1 states their meaning; CT-014 to CT-016 are specified. |
| AC-005 | Skill orchestrates capabilities through declared interfaces only; capability repositories never depend on Skill. | Dependency review (unchanged): `docs/architecture/DEPENDENCY_REGISTER.md` and `SKILL_CONTRACT.md` section 9 state the direction; a recorded check at the closing commit that no capability repository (Core, Sense, Mind, Motion) references kritva-skill; CT-017 to CT-019 specified. |
| AC-006 | A proposal from another capability (for example a Mind result) is independently resolved, validated and authorized by Skill; a declined proposal executes nothing, and the execution report links back to the proposal. | `SKILL_CONTRACT.md` section 4 specifies intake, eligibility, validation and DECLINED handling; the report schema's Mind proposal source links result, request, context and proposal; CT-020 to CT-027 specified; and the findings of the joint reviews kritva-mind#48 and kritva-motion#76 are dispositioned in the contract (each applied, or recorded as deferred with its reason). |

## 3. Additional conditions

| ID | Condition | Verified by |
|---|---|---|
| AC-V2-1 | The contract package is internally consistent: the contract, both schemas, the error registry, the conformance plan and the design note agree, and the contract version is raised for any normative change. | Owner review record against the closing commit (interim D-047, not independent). |
| AC-V2-2 | Nothing in the package claims a runtime, an executed test, an approved upstream contract, a release or a physical property. | Owner review record; repository README and task record. |
| AC-V2-3 | Every PROVISIONAL part listed in version 1 section 3A is still marked PROVISIONAL in the contract, with its blocker. | Owner review record. |

## 4. Gates and evidence

| Gate | Command | Required result |
|---|---|---|
| Structure | `make check` | passes on the closing commit |
| Documentation | `make docs-check` | passes on the closing commit |
| Schema well-formedness | both schemas validate against the JSON Schema Draft 2020-12 meta-schema | passes; recorded in the review record with the validator and version used |
| Unit, integration, regression | `make test-unit`, `make test-integration`, `make test-regression` | NOT_IMPLEMENTED; not required for KOS-SKILL-001 under this version, never reported as a pass |

Evidence: the immutable closing commit; CI run IDs for secret-scan and commit-message-check on it; the owner review record against it.

## 5. Not changed by this version

Task ID, title, milestone (V2-M1-SKILL-001), baseline weight (5, baseline v19, D-220), version 1 sections 3A, 3B and 4 to 10, and the scope boundaries in version 1 section 1.
