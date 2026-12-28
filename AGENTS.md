# Repository development guidelines

## PowerShell approval

- Git and Python commands, including Python tests, may run through PowerShell without further approval subject to the exceptions below. Follow the Git workflow below. For other PowerShell commands, show the command and its purpose first and obtain my explicit approval.
- Explicitly identify any installation (especially via `winget`) and any command that calls an external API or parses an external API response. Obtain my specific approval for those operations before running them.
- Outside the permitted Git and Python commands, standing workflow authorization, prior tool permissions and automatic approvals do not replace my approval. Do not use another shell, Git or Python to bypass this rule.

## Project documentation and authority

1. Read [docs/ASSESSMENT.md](docs/ASSESSMENT.md) before planning or implementing any feature. It governs requirements. Follow all Important Instructions. Never change the assessment without explicit user approval.
2. [docs/SPEC.md](docs/SPEC.md) owns the approved technical design, contracts and material design decisions. It takes precedence over progress notes and individual stories.
3. This file governs development workflow, scope, coding standards and completion.
4. Once created and approved, `docs/IMPLEMENTATION_PLAN.md` tracks order, dependencies, estimates, assessment mapping, story links, status and completion evidence. Individual `docs/stories/STORY-<number>-<title>.md` files define bounded work and acceptance checks. Milestones may group stories in the tracker.
5. Maintain a concise evaluator-facing `README.md` for setup, execution, implementation and links. `docs/AI_WORKFLOW.md` explains methodology, refinement, privacy, risks and future staff assistance. `docs/VALIDATION.md` records actual checks, experiments, discrepancies and limitations.

Treat repository documents as persistent context. Do not rely on prior conversations or duplicate contracts across files. Progress documents are future artifacts until authorized. Their absence during specification review or story preparation is expected. Do not generate a tracker, stories or implementation as a side effect of document review.

## Scope and conflicts

- Follow the assessment when resolving conflicts. Flag inconsistent lower-level documents. Investigate differences between code and approved design before changing either. Explain unresolved material conflicts and request clarification.
- Choose routine names, local data structures, helper functions, loop forms, tests and non-contractual wording independently. Keep changes focused and preserve working behavior.
- Discuss material changes to schemas, classifications, rankings, commands, AI stages, review, privacy, outputs or dependencies before implementation. Record authorized design changes in `docs/SPEC.md`. Keep sequencing and actual progress in the tracker.
- Prioritize assessed behavior within ten hours. Prefer explainable, training-level Python. Avoid unrelated refactoring, speculative infrastructure and additional features.

## Python Coding Standards

- Follow PEP 8 coding conventions.
- Use meaningful variable, function and class names.
- Use Python type hints where appropriate.
- Target Python 3.14.x using the existing 3.14.4 environment and standard library only. Document actual tested versions without claiming unverified compatibility.
- Use dictionaries, lists, tuples, sets, functions and classes
  where they provide educational or functional value.
- Keep functions small and focused.
- Avoid unnecessary abstraction and complex design patterns.
- Handle exceptions explicitly and provide meaningful messages.
- Do not hardcode calculated results or statistical summaries.
- Keep business logic separate from file handling and
  presentation where practical.

## AI implementation and reliability

- Preserve both original CSVs. Keep original labels, Python rules and Stage 1 AI classifications independent. Never tune individual answers to eliminate disagreement.
- Share only inspected prompts and allowlisted AI inputs. Check free text for sensitive details. Never hardcode credentials, send replies automatically or introduce live API dependencies.
- Follow SPEC §§6–8 for evidence and review. Preserve each exact prompt, input and raw response unchanged, including rejected or malformed attempts. Give retries and revisions distinct IDs. Never invent AI outputs, tests or findings. Isolate synthetic fixtures.
- Evaluate genuine refinements on unchanged data with fixed rules. Preserve each version's metrics and contextual observations before replacing comparison exports. Document discrepancies, possible reasons and regressions.
- Run automated checks before contextual verification. Check every finding against originals, including agreements. Require the participant's applicable review for final reporting. Never set review completion on the participant's behalf or present unverified claims as facts.
- Respect artifact ownership. Only regenerate working inputs and designated outputs as specified. Never overwrite evidence, review decisions or authored documentation through application commands.

## Story-based development workflow

### Before implementation

1. Review these guidelines, the assessment and approved specification.
2. For story work, read the approved tracker, requested story and only relevant dependencies. Verify prerequisites and inspect relevant code and tests. Avoid loading unrelated stories.
3. Check assessment references, learning objectives, scope, exclusions, acceptance criteria and verification instructions. Identify gaps or conflicts and give a short approach for the requested work.
4. Before implementing each story, remind the user of the story ID and the model and reasoning effort listed in the **Recommended model** column of `docs/IMPLEMENTATION_PLAN.md`. Include the reminder in the opening progress update. Continue without waiting for confirmation unless the user asks you to pause.

### During implementation

- Implement only the explicitly requested story. Respect scope and exclusions. Keep functions focused and dependencies minimal. Do not begin future work.
- Use the agreed architecture, small independently verifiable stories and standard-library tests. Keep the participant able to explain the work.

### Verification and completion

- Run focused unit tests and applicable regression discovery. Exercise applicable commands. Verify each acceptance criterion and record only observed results. Report missing evidence, failures and unverified criteria explicitly.
- Update story checkboxes, synchronize tracker status and evidence, and update README and relevant documentation for verified behavior. Use `NOT_STARTED`, `IN_PROGRESS`, `BLOCKED` or `COMPLETED`. Mark a story complete only after all criteria are verified, relevant tests pass, no known regressions remain, documentation and progress are current and limitations are disclosed.
- Summarize created and modified files, decisions, execution and verification. Explain new Python concepts, data structures and edge cases with Java comparisons where useful. Avoid repeating prior lessons. Leave enough context for another session to resume.
- Stop after the requested story. Follow the Git workflow below unless the user gives different instructions for that ticket.

### Git workflow for tickets

- For each requested ticket, start a local branch named `STORY-<number>-<short-description>` from up-to-date `master`. Resume the same local branch if the ticket is already in progress. Keep ticket branches local. Never publish them or configure a remote upstream for them.
- Before every commit, run `git status --short --untracked-files=all` and `git diff`. Inspect new files separately because ordinary diffs omit untracked files. Stage only intended paths on the local branch. Review `git diff --cached --name-status` and `git diff --cached`, then run `git diff --cached --check`. Preserve unrelated local edits.
- The user authorizes this workflow for subsequent tickets. Once the ticket meets the completion rules, switch to `master`, fast-forward it to the latest `origin/master` if needed, and merge the local ticket branch into `master`. Recheck the merged result before publishing. If a conflict or unexpected divergence needs a decision, stop and report it.
- Before every push, fetch `origin/master`. Review `git diff --name-status origin/master..master`, `git diff origin/master..master` and `git log --name-status origin/master..master`. Check each outgoing commit for files added and later removed. Run `git ls-files -ci --exclude-standard` to catch tracked files that match ignore rules.
- Stop before publishing unexpected files, credentials, private data, local backups, caches or environment files. Add narrow ignore rules when needed. Ignoring a file does not remove it from Git history. Resolve any exposure before pushing and repeat the review. Keep required assessment files tracked.
- Push only `master` with `git push origin master`. Never force-push or push all branches. Verify that local `master` and remote `master` match. Leave incomplete work on its local branch.

## Historical material and submission boundaries

- Keep `original/original-prompt.md` unchanged as historical context. Consult it only when requested or investigating a relevant past decision. It has no authority over current requirements. If an original assessment PDF becomes available, preserve it and compare it with the transcription. Report differences before requesting authorization for any assessment edits.
- During authorized entry-point implementation, preserve existing introductory exercises in `learning/python_basics.py` before replacing them. Never assume Git already preserves untracked content. Reserve `main.py` for the CLI. Keep exercises outside runtime dependencies. Leave the empty customer CSV placeholder until dataset creation.
- Keep the existing ignore rules unless a real need arises. Do not blanket-ignore assessment CSVs, JSON, evidence or outputs. Inspect submission artifacts for privacy. Follow SPEC §9 for deliverables. Exclude local environments, caches, Git internals, agent instructions, progress files, learning exercises and historical prompts from the submission.

