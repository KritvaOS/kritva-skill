# KOS-SKILL-001: Skill manifest and execution contract

Status: ACCEPTED (owner acceptance 2026-12-09, kritva-program D-226, approval A911, under criteria version 2 approved by D-225; evidence in [EVIDENCE.md](EVIDENCE.md)). Milestone: V2-M1-SKILL-001. The eight architecture decisions (ADR-001 to ADR-008) remain a PROPOSED architecture baseline adopted by pull request #25 and recorded in kritva-program as D-158; normative contract work remains subject to upstream contract review. Functional criteria AC-001 through AC-006 are Owner-approved under kritva-program D-209 (2026-12-07). Criteria approval is not task acceptance, completion, credit or release. D-195 section 3B separately governs the M1 preview package and tag conditions.

## Start

The owner (Dinesh) instructed in chat on 2026-11-03 to start the groundwork. That start instruction was not a task-acceptance record. AC-001 through AC-006 were subsequently Owner-approved under D-209; the design note and contract package remain PROPOSED drafts. This repository reports facts; the program repository decides baseline, weights, task acceptance, approvals and gates.

## Scope

The Skill manifest and execution contract: skill identity and version, declared capabilities, input and output schema, preconditions, lifecycle, resource and failure reporting. Not in scope: capability implementations, the control plane, the platform foundation.

## Why now

The joint Mind and Skill contract review is blocked until Skill has a manifest and execution contract to review against. kritva-mind holds a proposed Mind contract (0.1.0-draft, task KOS-MIND-001) with seven open questions for Skill.

## Work so far

- [Draft specification package](../../contract/README.md): contract 0.1.0-draft, manifest schema, execution-report schema, candidate error-code registry and conformance test plan. Package is PROPOSED, not approved or released; the sections listed in ACCEPTANCE_CRITERIA.md 3A remain PROVISIONAL under D-195.

- [Design note, proposed](../../docs/design/MIND_SKILL_INTERFACE.md): answers to Mind's seven questions; reconciled with the proposed architecture decisions agreed in discussion, but remains a draft input.
- [Architecture consolidation package](../../docs/architecture/README.md): architecture overview, ADR-001 through ADR-008 and upstream dependency register; repository-adopted as PROPOSED (pull request #25, D-158), normative contract approval pending upstream review.

- [Criteria version 2](ACCEPTANCE_CRITERIA_v2.md) (2026-12-09), approved by kritva-program D-225 on 2026-12-09. The file's own header still reads PROPOSED because the approved file is kept byte for byte (sha256 `350f9277edaed44eb8f579033cd2826bd31511b8c24852bb722445883add9476`, the hash D-225 records); D-225 is the approval record. The owner chose on 2026-12-08 to make this task acceptable on specification-level evidence, with executable conformance moved to KOS-SKILL-002. Version 1 (D-209) stays in force until the owner approves version 2 in kritva-program. The next step under version 2 is a 0.1.1-draft contract revision that dispositions the kritva-mind#48 and kritva-motion#76 review findings.

- Contract 0.1.1-draft (2026-12-09): every finding of the joint reviews kritva-mind#48 and kritva-motion#76 is dispositioned in [contract section 11](../../contract/SKILL_CONTRACT.md) (applied, no change, deferred or upstream), as criteria version 2 requires for AC-006; criteria version 2 approved by kritva-program D-225.

- Evidence against criteria version 2 (2026-12-09): [EVIDENCE.md](EVIDENCE.md), all nine conditions assessed MET on `ef4924a`; acceptance is decided in kritva-program.

## Not done

- No runtime, manifest validator or automated contract tests exist. Draft manifest and execution-report schemas and a conformance test plan now exist under `contract/`; the package remains PROPOSED and is not yet approved or released. `make test-unit`, `make test-integration` and `make test-regression` remain NOT_IMPLEMENTED.
- No approved normative Mind, Motion or Core contract version is pinned. Mind and Motion have M1 preview references only; Core has no approved identity/role interface.
- The architecture package was merged by the owner (pull request #25) under the interim reviewer roles of program decision D-047, so owner review is not independent review. Review by the upstream contract owners is outstanding.

## Programme alignment and schedule

The kritva-program plan register (IDs and milestones checked against baseline v18 on 2026-11-30) lists proposed future Skill work items: `PROPOSED-NEW-SKILL-002` (M2 build/package), `PROPOSED-NEW-SKILL-003` (M3 Control Plane registration), `PROPOSED-NEW-SKILL-004` (M5 runtime against simulated capabilities), and `PROPOSED-NEW-SKILL-005` (M8 production readiness). These are not registered as task IDs in this repository's `planning/TASKS.md`; any addition or change requires a kritva-program baseline amendment.

The program schedule is maintained by kritva-program in `v2/planning/milestones.json`; refer to the program milestone plan for current owner-approved planning dates and schedule decisions. Planning dates are not delivery commitments. D-159 withdrew confidence in the previous V2-M1 target and D-160 (PD-022) later approved a replacement schedule. This task remains IN_PROGRESS. A draft specification package now exists; upstream contract approvals, Owner review, the later D-195 program decision and any preview tag remain outstanding. No M1 progress or completion is claimed.
