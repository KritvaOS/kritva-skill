# Skill Contract Conformance Test Plan 0.1.1-draft

**Task:** KOS-SKILL-001  
**Status:** PROPOSED test plan; no test implementation  
**Contract:** [SKILL_CONTRACT.md](SKILL_CONTRACT.md)  
**Schemas:** [manifest.schema.json](manifest.schema.json), [execution-report.schema.json](execution-report.schema.json)  
**Error registry:** [ERROR_CODES.md](ERROR_CODES.md)

## 1. Purpose

This plan defines the conformance evidence required for AC-001 through AC-006. It is a specification artifact only. No validator, runtime, unit test, integration test or regression test is implemented by this package. The repository test targets remain NOT_IMPLEMENTED as recorded in ACCEPTANCE_CRITERIA.md and must never be reported as passes.

The plan separates:
- schema-level validation, which can be tested with JSON Schema Draft 2020-12;
- semantic validation, which requires code beyond JSON Schema;
- upstream-dependent behavior, which remains blocked until the referenced interface is approved and jointly reviewed;
- repository/dependency review, which is a human/static check.

## 2. Required test environment and evidence

Before a future implementation task begins, the owner must approve the validator and its exact configuration. It must:
1. support JSON Schema Draft 2020-12;
2. validate the schema files themselves against the 2020-12 meta-schema;
3. assert `format` for date-time and URI where this plan requires it (format annotation alone is insufficient);
4. validate embedded `input_schema` and `output_schema` resources as schemas, not merely as arbitrary JSON objects;
5. record the validator name, version, configuration and test-vector digest.

Each executed test records test ID, contract/schema revision, input-vector digest, validator/runtime version, observed result and CI run identity. A NOT_IMPLEMENTED test target is not evidence of a pass.

## 3. Test matrix

| Test ID | AC | Test | Expected result | Test class |
|---|---|---|---|---|
| CT-001 | AC-001 | Validate a manifest with all required fields and valid embedded object schemas | PASS; manifest identity and schemas are accepted | Schema + semantic |
| CT-002 | AC-001 | Add an unknown top-level manifest property | REJECT; unknown top-level fields are not silently accepted | Schema |
| CT-003 | AC-001 | Use malformed Skill SemVer, malformed schema URN, missing digest metadata in release identity, or an invalid source revision | REJECT | Schema |
| CT-004 | AC-001 | Declare duplicate capability identifiers with conflicting versions | REJECT or explicit semantic conflict; no silent overwrite | Semantic; capability grammar PROVISIONAL |
| CT-005 | AC-001 | Declare an unknown/unapproved capability identifier or permission mapping | Must not become executable; result is blocked pending the approved vocabulary | Upstream-dependent; PROVISIONAL |
| CT-006 | AC-002 | Required precondition returns SATISFIED using valid, sufficiently fresh trusted state | Progression may continue to subsequent independent checks | Semantic; trusted state PROVISIONAL |
| CT-007 | AC-002 | Required precondition returns NOT_SATISFIED | Block; no operation dispatch; report SKILL_PRECONDITION_UNMET | Semantic |
| CT-008 | AC-002 | Required precondition returns UNKNOWN because state is absent, stale, unavailable or unverifiable | Block; no operation dispatch; record UNKNOWN and the applicable reason | Semantic; freshness/source PROVISIONAL |
| CT-009 | AC-002 | Mind supplies a descriptive precondition expression but no matching Skill precondition | Do not evaluate the expression as executable policy; fail closed for any required condition that cannot be resolved | Semantic |
| CT-010 | AC-003 | Exercise each permitted lifecycle transition and attempt an illegal transition | Only LOADED->RUNNING->terminal or LOADED->FAILED is accepted; illegal transition is rejected | Semantic |
| CT-011 | AC-003 | Start-time authority or release check fails while LOADED | LOADED->FAILED; no Motion dispatch; termination_status=NOT_REQUESTED | Semantic; authority source PROVISIONAL |
| CT-012 | AC-003 | Cancellation is requested but required active-operation termination is unconfirmed | FAILED with termination_status=UNRESOLVED; never CANCELLED | Semantic; Motion mapping PROVISIONAL |
| CT-013 | AC-003 | Cancellation reaches a verified safe terminal outcome | CANCELLED only with termination_status=CONFIRMED | Semantic; Motion mapping PROVISIONAL |
| CT-014 | AC-004 | Produce measured, estimated, declared-limit and unavailable resource records | Classification and units preserved; unavailable is null, not zero; estimate is not called a measurement | Schema + semantic |
| CT-015 | AC-004 | Produce a failure with error code, severity, message, structured detail and event-history reference | Report is schema-valid and error code is from the draft registry | Schema + semantic |
| CT-016 | AC-004 | Omit an expected resource measurement | Report says UNAVAILABLE; it does not fabricate a value or a pass | Semantic |
| CT-017 | AC-005 | Review capability dependency graph | Capability repositories do not depend on kritva-skill; Skill consumes only declared interfaces | Repository/dependency review |
| CT-018 | AC-005 | Attempt concurrent Motion dispatch in the 0.1.0 initial model | No concurrent/coordinated dispatch is implied or accepted by this draft | Architecture/conformance review; Motion mapping PROVISIONAL |
| CT-019 | AC-005 | Submit one operation, observe terminal outcome, then submit the next | Sequential per-run orchestration is maintained; downstream rejection/failure/unresolved outcome blocks later dispatch | Integration; Motion mapping PROVISIONAL |
| CT-020 | AC-006 | Use a COMPLETED Mind result with a well-formed proposal and independently valid Skill release, authorization, parameters and preconditions | Proposal may become CLEARED; this does not mean Motion admission or execution | Semantic/integration; upstreams PROVISIONAL |
| CT-021 | AC-006 | Use PARTIAL, FAILED or CANCELLED Mind result | Proposals are DECLINED; no dispatch | Semantic; Mind contract PROVISIONAL |
| CT-022 | AC-006 | Submit a malformed or incompatible Mind result | DECLINED with SKILL_RESULT_MALFORMED or SKILL_CONTRACT_INCOMPATIBLE; no dispatch | Schema + semantic; Mind contract PROVISIONAL |
| CT-023 | AC-006 | Version selector matches only unapproved, suspended, revoked or prerelease release candidates | No selected release; DECLINED with SKILL_VERSION_UNAVAILABLE; no dispatch | Semantic; approval registry PROVISIONAL |
| CT-024 | AC-006 | Caller lacks a required permission or authority cannot be verified | Fail closed; no dispatch; SKILL_NOT_AUTHORIZED | Security/conformance; principal interface PROVISIONAL |
| CT-025 | AC-006 | Mind result contains more than one CLEARED proposal | No ordering/concurrency assertion is made; test remains blocked until later scheduling decision | Deferred; no V0.1.0 execution ordering |
| CT-026 | AC-006 | Inspect a report for a declined proposal | Report links result_id, request_id, context_ref and proposal_id; no execution object or Motion operation exists | Schema + semantic |
| CT-027 | AC-006 | Inspect a report for a cleared proposal that failed before RUNNING | Report includes exact release identity and approval evidence reference; FAILED, NOT_REQUESTED and no dispatched operation | Schema + semantic; approval interface PROVISIONAL |
| CT-028 | AC-006 | Resolve selector `^0.0.3` against held APPROVED releases 0.0.3, 0.0.4 and 0.1.0 | 0.0.4 selected (highest match); 0.1.0 never matches | Semantic |
| CT-029 | AC-006 | Proposal with selector `>=2.0.0 <2.0.0` | DECLINED with SKILL_RESULT_MALFORMED; no dispatch | Semantic |
| CT-030 | AC-006 | Proposal with no `version_constraint`; held APPROVED releases 1.0.0 and 1.2.0, plus pre-release 1.3.0-rc.1 | 1.2.0 selected; the pre-release is never selected | Semantic; approval registry PROVISIONAL |
| CT-031 | AC-006 | Inspect the report of a proposal declined because its result was PARTIAL | `mind_result_status` is PARTIAL and the reason is SKILL_RESULT_STATUS; `context_ref` has exactly `context_id` and `revision` | Schema + semantic |
| CT-032 | AC-006 | Compute `mind_result_digest` for one Mind result serialized with different key order and whitespace | Identical digest (RFC 8785), scope `mind-result` | Semantic |
| CT-033 | AC-005 | Retry a step after the admission reply is lost | Same `client_request_id`; Motion replays (`idempotent_replay` true); no second command | Integration; Motion mapping PROVISIONAL |
| CT-034 | AC-003 | Cancel a running step; Motion ends the target FAILED instead of CANCELLED | Motion CANCEL on Skill's own command_id; Skill run FAILED, never CANCELLED | Semantic; Motion mapping PROVISIONAL |
| CT-035 | AC-005 | Dispatch a step from a proposal whose Mind `priority` is 2 | The Motion submission carries no `priority` field | Semantic; Motion mapping PROVISIONAL |

## 4. Explicitly blocked provisional tests

The following tests cannot be completed as normative integration tests until their upstream contracts are approved and pinned:

| Area | Blocker | What must be supplied before unblocking |
|---|---|---|
| Capability vocabulary and permission mapping | AC-001 / section 3.1 | Approved identifiers, versions, permission mapping and governance |
| Preconditions | AC-002 / section 6.1 | Trusted state interface, vocabulary, freshness policy and re-evaluation triggers |
| Motion mapping | AC-005 / section 7.2 | Approved Motion command/query/cancel contract, identity assertion and joint compatibility review |
| Principal and roles | AC-006 / section 5.1 | Approved platform identity and role interface; current Core is not that interface |
| Release approval | AC-006 / section 5.2 | Approved public registry API, authority, record schema, freshness and revocation semantics |
| Mind proposals | AC-006 / section 4 | Approved Mind contract and joint field/eligibility review |

No test may replace a missing upstream contract with a mock that is then reported as proving production integration. Mocks may support isolated schema and semantic tests, but the test report must label them as mocks.

## 5. AC coverage

- **AC-001:** CT-001 through CT-005.
- **AC-002:** CT-006 through CT-009.
- **AC-003:** CT-010 through CT-013, CT-034.
- **AC-004:** CT-014 through CT-016.
- **AC-005:** CT-017 through CT-019, CT-033, CT-035.
- **AC-006:** CT-020 through CT-032 (CT-028 to CT-032 come from the joint review kritva-mind#48; CT-033 to CT-035 from kritva-motion#76).

## 6. Execution status and exclusions

All CT entries are PLANNED, not executed as conformance tests. Separately from this plan, the `contract-tests` workflow runs schema and semantic fixtures under [tests/contract/](../tests/contract/) that exercise the schema or semantic part of CT-001, CT-004, CT-026, CT-029 and CT-031; `tests/contract/ct_status.py` lists every CT case with or without fixtures. The other 30 cases are not yet executable there. A fixture run executes no runtime behaviour and is not a conformance pass; the workflow is not a required check. Unit, integration and regression gates remain NOT_IMPLEMENTED until KOS-SKILL-002 as the accepted criteria state. This plan does not claim physical, hardware or safety validation, and it does not authorize runtime implementation.

## 7. Change control

Changing a test's expected behavior requires a contract change and review against the affected AC. Adding test vectors does not change the criteria. Upstream-dependent tests are promoted from blocked only after the relevant exact upstream release and approval evidence are recorded in the dependency register.
