# GH-600 practice by learning module

Original practice questions, organized using Microsoft Learn's two learning paths. These are not copied exam questions, a compilation of third-party question banks, or an official mock exam. Module groups differ from the six exam-domain headings. Questions spanning modules are at the end. Start with module 1; hide the answer key until finished.

## Sources and further practice

Official learning paths:
- [Part 1](https://learn.microsoft.com/en-us/training/paths/gh-developing-agentic-systems-1)
- [Part 2](https://learn.microsoft.com/en-us/training/paths/github-agentic-systems-part-two/github-agentic-systems-part-two)
- [Official exam objectives](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-600)

Resources found (availability checked 6 December 2026; individual answers not audited):
- [Cert Espresso](https://certespresso.com/gh-600/practice/): free question sets and explanations.
- [MicroExams](https://microexams.com/gh-600/): advertises a free 15-question demo and paid additional questions.
- [Udemy: Kadhiravan Jayachandiran's practice tests](https://www.udemy.com/course/gh-600-practice-tests-github-agentic-ai-developer/): independent paid question bank; full questions were not accessible in this task.
- [Candidate exam reflections](https://sameeraman.github.io/blog/2026/08/09/gh600-exam-reflections/): personal experience and preparation advice, not a practice exam or official format guarantee.

## Part 1 — Module 1: Foundations of Agentic AI in GitHub

**F1. Agent or workflow?** A team automatically labels every issue whose title begins with “Bug.” Should this task use an agent or a deterministic workflow? Explain why.

**F2. Contributor model.** An agent opens a PR. Its tests are green, but nobody has checked whether it meets the issue. What should the team do?
A. Merge because green checks prove the task is complete.
B. Reject it because an agent wrote it.
C. Review its code and evidence against the issue, as with any contributor.
D. Let the agent decide whether its own work is correct.

**F3. Agent lifecycle.** After editing a function, an agent runs a test, reads its failure, and changes its approach. How does this illustrate plan → act → evaluate?

**F4. System of record versus control plane.** GitHub stores PR discussions and test results, and a rule blocks merging without approval. Which part records evidence, and which part enforces a decision boundary?

## Part 1 — Module 2: Designing Agent Architecture and SDLC Integration

**A1. Acceptance criteria.** An issue says “Night incidents get the wrong priority.” Name three details needed before an agent can reliably finish it.

**A2. Separate planning.** A planner can write a plan, but code must wait for approval. What should happen between the planner's proposal and the implementer's work?

**A3. Two approval controls.** CODEOWNERS requests the tech lead's review, but the plan PR can merge without it. Which missing control makes that approval mandatory?

**A4. Plan-check limit.** A check validates only PRs containing changes in docs/plans/. It passes on an implementation PR with only code changes. Has it proved the implementation follows the approved plan? Why?

## Part 1 — Module 3: Tooling, MCP, and Agent Execution Environments

**T1. Edit versus execute.** An agent has read, search, and edit tools but no execute tool. Can it change a Python file? Can it run pytest through execute? Explain the distinction.

**T2. MCP.** An agent needs to obtain incident records from an external service through an MCP server. What does the server provide, and why should its allowed tools and credentials be limited?

**T3. Environment error.** The test command fails because a dependency is missing. Should the agent keep changing business logic? What should it investigate first?

**T4. Runner ownership.** A company needs to maintain the operating system and installed tools used for Actions jobs itself. Which runner category fits, and what responsibility comes with it?

## Part 2 — Module 4: Multi-Agent systems and orchestration

**O1. Dependency.** A planner and implementer are available. May they independently start the same issue at the same time if implementation requires an approved plan? Describe the handoff.

**O2. Collision.** Two agents change the same function on separate branches. What should the coordinator detect before merging, and how can the team reduce this problem?

**O3. Partial failure.** One of three agent tasks fails; the other two produce useful PRs. Must all three tasks be repeated? What information should be inspected before choosing recovery?

**O4. Observable handoff.** An implementer receives only “the planner finished.” What durable output should accompany that message, and why?

## Part 2 — Module 5: Memory, State, and Evaluation

**M1. State versus memory.** An agent must resume after a restart. What should it persist about completed work and decisions rather than relying only on the current conversation?

**M2. Stale context.** An agent's saved instructions mention an old API that has been removed. What is the risk, and what should happen before using that information?

**M3. Evaluation.** All tests pass, but none covers a critical customer-facing incident during maintenance. Has the PR proved that case correct? What evidence is missing?

**M4. Claim versus evidence.** Copilot says it linked the approved plan, but the PR description has no link. Which should determine whether the requirement is satisfied, and what should the reviewer do?

## Part 2 — Module 6: Governance, guardrails, and operations

**G1. Least privilege.** A bug-fix agent has production deployment credentials although it only needs to propose a code change. What anti-pattern is this, and what is the fix?

**G2. Workflow approval.** A person clicks “Approve and run workflows” on a Copilot PR. Does this also approve the PR for merge? Explain what this permission authorizes.

**G3. Steering or stopping?** An agent repeatedly runs the same failing command and edits files outside the approved plan. Should the operator merely wait, steer, or stop and reassess? Explain.

**G4. Accountability.** An agent's accepted fix later causes a production bug. Does responsibility transfer to the agent? Which human decisions and records matter?

## Questions covering multiple modules

**X1 — Architecture + tooling + governance.** A planner is instructed to edit only docs/plans/, but its edit tool can write any file. It changes application code. Explain the difference between an instruction, tool permissions, a check validating changed paths, and a required review.

**X2 — Memory/evaluation + governance.** An agent stops after a package installation error, but the workflow stays green and nobody follows up. Identify the failure pattern and propose both a visible signal and a human owner.

**X3 — Orchestration + state + architecture.** An implementer starts from an old plan while the planner is revising its scope. How should the team prevent contradictory changes and preserve a reliable handoff?

<details>
<summary>Answer key — open after attempting questions</summary>

- F1: Deterministic workflow; a fixed title-matching rule needs no judgment.
- F2: C. Tests cover configured cases; independent review assesses the task and evidence.
- F3: The edit is an action; the test evaluates it; the failure informs another plan/action cycle.
- F4: Discussions/results are records. The enforced merge rule is a control.
- A1: Expected priority, applicable times/weekends, unchanged behavior, and tests are examples. Confirm these with the team's rules.
- A2: A person reviews and approves a durable plan before implementation begins.
- A3: An active branch ruleset or equivalent branch protection requiring code-owner approval.
- A4: No. That check's plan-file condition did not apply; tests and review must assess implementation.
- T1: Yes, edit can write code. No execute means no command execution through that tool; it does not limit file paths.
- T2: An interface exposing tools/resources for the service. Limit credentials and tools to required data/actions.
- T3: Investigate environment/setup first; do not guess that application logic caused a missing dependency.
- T4: Self-hosted; the organization maintains the host, runner software, tools, and security.
- O1: No for this dependency. Hand over a reviewed plan and its version/link, then implement.
- O2: Overlapping changes and conflicts; assign clear file/task boundaries and coordinate dependent work.
- O3: Not necessarily. Inspect progress, dependencies, outputs, and side effects before resuming failed work.
- O4: The approved plan and its exact version/link, success criteria, boundaries, and relevant decisions.
- M1: Completed steps, outstanding work, key decisions, links, and relevant versions; persist durable state safely.
- M2: Stale context can cause incorrect actions. Verify against current sources, then update or discard outdated information.
- M3: No; add a test for the expected maintenance behavior and inspect the relevant rule interaction.
- M4: The actual PR artifact. Request or add the missing link and verify it rather than relying on the reply.
- G1: Over-permissioned agent; remove unnecessary credentials and scope permissions to the task.
- G2: It permits workflow execution, which may use sensitive permissions; PR approval/merge rules remain separate.
- G3: Stop and reassess continued harmful or unproductive work; inspect logs and choose clarification, recovery, or closure.
- G4: No. Requesters, configurators, reviewers, and mergers remain accountable for their decisions; inspect commits, logs, and reviews.
- X1: Instructions guide; tool permissions limit actions; checks detect changed-path violations; enforced review judges scope and approach before merge.
- X2: Silent failure. Report the blocker/fail a required check and name a person to investigate and restart or reassign.
- X3: Sequence dependent work; identify the approved plan version; update the handoff and resolve stale/conflicting context before continuing.

</details>
