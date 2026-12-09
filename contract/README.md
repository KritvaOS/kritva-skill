# Kritva Skill Contract Package 0.1.1-draft

**Task:** KOS-SKILL-001  
**Package status:** PROPOSED specification draft; not approved or released  
**Schema dialect:** JSON Schema Draft 2020-12

This directory contains the five artifacts required by ACCEPTANCE_CRITERIA.md section 3B / program decision D-195. They are specification documents only. There is no runtime, service, validator implementation or test implementation in this package.

## Package artifacts

| Artifact | Purpose |
|---|---|
| [SKILL_CONTRACT.md](SKILL_CONTRACT.md) | Contract document: identity/versioning, manifest, proposal intake, release resolution, authorization, preconditions, lifecycle, orchestration and reporting |
| [manifest.schema.json](manifest.schema.json) | JSON Schema Draft 2020-12 for the Skill manifest |
| [execution-report.schema.json](execution-report.schema.json) | JSON Schema Draft 2020-12 for one report per considered proposal, including declined proposals |
| [ERROR_CODES.md](ERROR_CODES.md) | Draft Skill error/reason-code registry |
| [CONFORMANCE_TEST_PLAN.md](CONFORMANCE_TEST_PLAN.md) | Planned schema, semantic, dependency and integration conformance cases mapped to AC-001..AC-006 |

## Status and limits

- The functional acceptance criteria AC-001 through AC-006 are Owner-approved under kritva-program D-209. The criteria approval does not approve this contract package or accept KOS-SKILL-001.
- This package is draft `0.1.1-draft`: 0.1.0-draft (reviewed in REV-008 and preview-tagged `v0.1.0`) plus the joint review dispositions of kritva-mind#48 and kritva-motion#76 (contract sections 11 and 12). It needs Owner review under the interim D-047 role; the review record must state that the review is not independent. The `v0.1.0` tag still identifies 0.1.0-draft.
- All parts listed in ACCEPTANCE_CRITERIA.md section 3A are explicitly marked PROVISIONAL in SKILL_CONTRACT.md. A preview tag does not freeze any PROVISIONAL section.
- Mind and Motion remain draft upstream dependencies. Core currently provides no authenticated identity/role interface. The package does not invent one.
- A separate program decision is required after this package exists and before any M1 preview tag may be created, under D-195.
- Unit, integration and regression tests remain NOT_IMPLEMENTED until KOS-SKILL-002. The conformance plan is not executed test evidence.
- No runtime, tag, release, task completion, credit or milestone closure is authorized by the presence or merge of these files.

See [ACCEPTANCE_CRITERIA.md](../ACCEPTANCE_CRITERIA.md) section 3B and [kritva-program D-195](https://github.com/KritvaOS/kritva-program/blob/main/v2/DECISIONS.md).
