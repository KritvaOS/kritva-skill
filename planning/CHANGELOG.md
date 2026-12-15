# Changelog: kritva-skill

## Unreleased

- Proposed task KOS-SKILL-003 (maintenance fixes: bug, test and CI corrections after acceptance, one pull request each) in `planning/TASKS.md`, status NOT_STARTED until the owner registers and starts it (Tasks: None; task record proposal, no code). Fix pull requests that belong to no other open task cite it in their `Task:` footer, since every commit other than docs or chore needs a task.

- Record corrections (audit finding KCI-SKILL-07): `contract/SKILL_CONTRACT.md` section 2 now gives this draft's `contract_version` as `0.1.1-draft` (it still said `0.1.0-draft`); `docs/architecture/ARCHITECTURE.md` states that its `0.1.0-draft` is the version of the architecture document, not of the contract, and points to the 0.1.1-draft contract package; contract section 4 and the section 10 exclusions state that the only proposal source in this draft is a Mind result (`source.kind` is the constant `MIND`), so a run that does not start from a Mind proposal cannot be reported. Wording only: no schema, rule, criterion or version change. Tasks: None (record corrections; KOS-SKILL-001 is accepted)
- PR gate `scripts/pipeline/pr_gate.py` updated to a byte-identical copy of the kritva-program template (Tasks: None; tool copy, no task change): static mode reports R06 required workflows and R07 required approvals as NOT_EVALUATED, so its verdict is at most NEEDS_HUMAN and never APPROVE (exit code unchanged: 1 only on REJECT); R03 also covers `ACCEPTANCE_CRITERIA*.md` under any `tasks/` directory and R05 every `COMPLETION_RECORD.md`, each reported by path.

- Added the proposed KOS-SKILL-001 contract package under `contract/`: contract document, manifest schema, execution-report schema, candidate Skill error-code registry and conformance test plan. The package explicitly marks all AC-001..AC-006 section 3A dependencies PROVISIONAL and states that a preview tag does not freeze them. No runtime, validator, test implementation, approval, tag, release, task completion or credit is added (Task: KOS-SKILL-001).

- Recorded Owner approval of functional acceptance criteria AC-001 through AC-006 under kritva-program decision D-209 (2026-12-07), through pull request #34, merged at `9640ca10eb1f7871bbb820492793404c32a0e956`. Criteria approval is not task acceptance, completion, credit or release. D-195 section 3B remains separately applicable; no runtime implementation or preview tag is authorized (Tasks: None — governance record only).

- Acceptance criteria: replaced the "none are pinned yet" statement with the recorded Mind and Motion preview tags and the Core UNDEFINED state; added section 3A (parts of AC-001, AC-002, AC-005 and AC-006 that stay PROVISIONAL) and section 3B (what the V2-M1 preview tag means, as a preview in the manner of D-182 and D-190). The criteria were proposed when this historical entry was written; AC-001..AC-006 were subsequently approved under D-209 (2026-12-07). No weight or credit change (Task: KOS-SKILL-001).

- Updated the upstream dependency register: Mind is recorded at its v0.1.0 preview tag (8cc3329) and Motion at its v0.1.0 preview tag (4e072fd, contract revision 6, section 16 PROVISIONAL), both as provisional DRAFT dependencies, replacing the stale references 7569b80 and d286114 (program decisions D-182 and D-190). No approval, weight or credit change (Task: KOS-SKILL-001).

- Aligned README, architecture README and task record with the repository-adopted PROPOSED ADR status and with program decisions D-159 and D-160: the Skill docs now point to kritva-program for the schedule instead of restating dates; replaced the 'snapshot v12' references with the program plan register after checking the four PROPOSED-NEW-SKILL IDs and milestones against baseline v18 on 2026-11-30. No task ID, approval, weight or credit changes (Task: KOS-SKILL-001).

- Marked the eight ADRs PROPOSED, REPOSITORY-ADOPTED after pull request #25, and recorded the program decisions D-158 and D-159 (PD-022 tracks the V2-M1 reforecast); corrected a literal line break in the task record. No approval, weight or credit change (Task: KOS-SKILL-001).

- Added the KOS-SKILL-001 architecture consolidation package: architecture overview, eight proposed ADRs agreed in discussion and pending repository adoption and upstream dependency register; repository adoption and normative contract work remain pending (Task: KOS-SKILL-001).

- Governance baseline: acceptance criteria, planning files, CI checks, CODEOWNERS, AGENTS.md, SECURITY.md (Task: KOS-SKILL-001 planning; program milestone V2-M0-SKILL-001).
- Started KOS-SKILL-001 on the owner's chat instruction (2026-11-03): task file and a proposed design note answering Mind's seven open questions. Nothing approved; no Mind contract version pinned (Task: KOS-SKILL-001).
- Synced the Mind to Skill design note with kritva-mind `main` 7569b80 (still a proposal; no Mind contract version pinned): replaced the stale gap list, used `SKILL_VERSION_UNAVAILABLE` throughout, stated that Skill's run lifecycle and Motion's public command states are separate (Task: KOS-SKILL-001).
- Added the kritva-motion facts (read at `d286114`) to the Mind to Skill design note, renamed Skill's proposal dispositions to CLEARED and DECLINED to avoid Motion's ACCEPTED and REJECTED, and proposed a deterministic `client_request_id` (Task: KOS-SKILL-001).

- Refined the proposed lifecycle with pre-start LOADED-to-FAILED handling, termination_status, revocation-aware dispatch, safety-contract handling for active commands, safety-stop initiator evidence, and runtime authority-service availability open items (Task: KOS-SKILL-001).
- Recorded the explicit multi-CLEARED-proposal scheduling open item and aligned proposed follow-on work items with kritva-program snapshot v12; no new task IDs were added to planning/TASKS.md (Task: KOS-SKILL-001).
