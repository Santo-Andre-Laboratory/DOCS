# ChatGPT

**User:** Anonymous  
**Created:**   
**Updated:**   
**Exported:** 6/17/2026 18:08:07  
**Link:** [https://chatgpt.com/?utm_source=google&utm_medium=paid_search&utm_campaign=GOOG_C_SEM_GNB_Core-Generic_CHT_BAU_ACQ_PER_MIX_ALL_EMEA_PT_EN_042225&c_id=22465852995&c_agid=184050789568&c_crid=747949690073&c_kwid=kwd-1912468660994&c_ims=1011742&c_pms=1006094&c_nw=g&c_dvc=c&gad_source=1&gad_campaignid=22465852995&gbraid=0AAAAA-I0E5dHsSBa06DrWSu8sxmXqeG5W&gclid=Cj0KCQjwi8nRBhDhARIsAHZf_paXebx-t7FSyaav1akwQWR39FJaDP7AwUEs8v_He2ivwT9BxCXS5CIaAmTqEALw_wcB&temporary-chat=true](https://chatgpt.com/?utm_source=google&utm_medium=paid_search&utm_campaign=GOOG_C_SEM_GNB_Core-Generic_CHT_BAU_ACQ_PER_MIX_ALL_EMEA_PT_EN_042225&c_id=22465852995&c_agid=184050789568&c_crid=747949690073&c_kwid=kwd-1912468660994&c_ims=1011742&c_pms=1006094&c_nw=g&c_dvc=c&gad_source=1&gad_campaignid=22465852995&gbraid=0AAAAA-I0E5dHsSBa06DrWSu8sxmXqeG5W&gclid=Cj0KCQjwi8nRBhDhARIsAHZf_paXebx-t7FSyaav1akwQWR39FJaDP7AwUEs8v_He2ivwT9BxCXS5CIaAmTqEALw_wcB&temporary-chat=true)  

## Prompt:
please read docs.devin.ai

## Response:
I’ll take a look at the Devin docs and identify the main structure and key points, then give you a useful summary rather than dumping everything.

Thought for 5s

I read the Devin docs and pulled out the important parts.

**Devin, in their framing, is an autonomous AI software engineer** that can write, run, and test code. The docs say a good rule of thumb is: tasks a human engineer could do in roughly three hours are often good candidates for Devin. Typical tasks include Linear/Jira tickets, bug repros and fixes, new features, internal tools, tests, documentation, refactors, and migrations. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/get-started/devin-intro)

The docs emphasize that Devin works best when tasks are **clear, bounded, and verifiable**. Good prompts should include expected solution shape, relevant repo context, constraints, examples, and explicit completion criteria. Verification is especially important: CI passing, unit tests, browser flows, or deployment checks. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/get-started/devin-intro)

The main product areas are:

**Cloud Devin**: autonomous sessions running in Devin’s environment, with shell, IDE, browser, and ability to work on PRs. You can monitor or take over through the embedded IDE. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/get-started/devin-intro)

**Devin Desktop**: an AI IDE for Mac, Windows, and Linux. It includes local agent workflows and lets users delegate work to cloud Devin from the editor. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/desktop/getting-started?utm_source=chatgpt.com)

**Devin CLI**: a local terminal coding agent. It runs against your local files and environment, and supports handing off larger tasks to cloud Devin with `/handoff`. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/cli?utm_source=chatgpt.com)

**Devin Review**: a PR review experience that organizes complex diffs, detects copied or moved code, and helps reviewers understand large PRs. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/work-with-devin/devin-review?utm_source=chatgpt.com)

**Skills, Knowledge, Playbooks, Automations, Secrets, Integrations**: product features for making Devin more reliable in a team environment. Skills are especially notable: they live in `.agents/skills/<skill-name>/SKILL.md`, follow the open Agent Skills standard, and capture repeatable repo-specific procedures such as testing, deployment, and setup steps. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/skills?utm_source=chatgpt.com)

**API**: Devin has a v3 REST API with organization and enterprise scopes. Organization APIs manage sessions, knowledge, playbooks, secrets, and related resources. Enterprise APIs handle cross-org concerns like analytics, audit logs, users, billing, and infrastructure. The docs recommend service users with RBAC for secure API access. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/api-reference/overview)

The strongest use cases appear to be large engineering efforts that can be decomposed into isolated, repeatable, verifiable tasks: migrations, framework upgrades, test generation, vulnerability remediation, standardization, documentation maintenance, and backlog reduction. The docs claim customers can see 6–12x efficiency gains when Devin is used effectively, especially on parallelizable enterprise workloads. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/use-cases)

My practical takeaway: Devin is not positioned as “chat inside an IDE”; it is positioned as a delegated engineering worker. To get good results, treat it like assigning work to a junior-to-mid engineer: give context, acceptance criteria, tests to run, constraints, and links to examples.

## Prompt:
cool. Read parts you still havent and complete

## Response:
Thought for 25s

Great — I went broader this time and read the remaining doc map via `llms.txt`, then filled in the important sections I had not covered: environment setup, blueprints, integrations, automations, enterprise/admin, API/RBAC, billing, and the prompt/playbook/knowledge workflow.

Here’s the completed picture.

Devin docs: complete working model
----------------------------------

Devin is best understood as a **cloud software-engineering worker** plus a surrounding platform for making that worker productive inside an engineering org. The docs are organized around six big areas:

1.  **Using Devin effectively**
2.  **Onboarding Devin to your codebase**
3.  **Encoding team knowledge**
4.  **Integrating with your SDLC**
5.  **Automating workflows**
6.  **Admin, security, billing, and API control**

The docs’ strongest repeated message is: Devin performs best when tasks are **specific, scoped, contextualized, and verifiable**. Their guidance says to include clear success criteria, relevant files or patterns, test commands, constraints, and links to docs/designs/logging systems when applicable. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/essential-guidelines/instructing-devin-effectively?utm_source=chatgpt.com)

What I missed before
--------------------

### 1\. Environment setup is the highest-leverage setup step

The docs treat Devin’s environment like “setting up a developer laptop.” Devin sessions boot from a prebuilt **snapshot** containing repos, tools, dependencies, and configuration. Without a working environment, Devin cannot reliably build, test, or verify its own changes. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/onboard-devin/environment?utm_source=chatgpt.com)

The newer recommended approach is **declarative configuration with YAML blueprints**. Blueprints define setup steps; builds produce snapshots; every session starts from a fresh copy of the active org snapshot. Builds run when blueprints change and periodically to keep dependencies fresh. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/onboard-devin/environment/blueprints?utm_source=chatgpt.com)

Blueprints have core sections like:

```
initialize:   # install system tools, runtimes, global CLIs
maintenance:  # install/update project dependencies
knowledge:    # reference info for Devin; not executed
clone:        # repo-level clone overrides
```

The blueprint reference says `initialize` and `maintenance` are executed during builds, while `knowledge` is guidance Devin can use later. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/onboard-devin/environment/blueprint-reference?utm_source=chatgpt.com)

Important timing note: classic environment configuration is being deprecated. The docs say organizations move to declarative configuration on **June 30, 2026**, and classic config remains read-only until **July 31, 2026**. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/onboard-devin/environment/migration?utm_source=chatgpt.com)

### 2\. Repository indexing is separate from environment setup

There are two distinct setup tracks:

**Environment configuration** gives Devin a machine it can work in.

**Repository indexing** enables Ask Devin and DeepWiki to understand and search your codebase.

Indexing lets Devin answer architecture/code questions, generate scoped plans, and use DeepWiki-style generated documentation. The docs recommend indexing actively developed branches. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/onboard-devin/index-repo?utm_source=chatgpt.com)

### 3\. Knowledge, Skills, and Playbooks are different

This is a key distinction.

**Knowledge** is persistent organizational context: tips, advice, internal docs, library guidance, patterns, and “things a new engineer should know.” Each Knowledge item has a trigger description so Devin can recall it when relevant. Knowledge can also have macros like `!deploy-checklist`. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/knowledge?utm_source=chatgpt.com)

**Skills** are repo-committed reusable procedures stored at:

```
.agents/skills/<skill-name>/SKILL.md
```

Skills are for workflows that should be performed the same way repeatedly: testing, deployment, review procedures, running services, repo-specific setup, and dynamic context. The docs say Devin can suggest skills after it learns something useful during a session. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/skills?utm_source=chatgpt.com)

**Playbooks** are reusable prompts for sessions. They are best when a team wants to repeat the same kind of task across multiple sessions. Playbooks can be selected from a library, attached as `.devin.md` files, or invoked through macros. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/product-guides/creating-playbooks?utm_source=chatgpt.com)

My mental model:

```
Knowledge = persistent context
Skills    = repeatable repo procedures
Playbooks = reusable task prompts
Blueprints = machine/environment setup
```

### 4\. Devin fits into the whole SDLC, not just coding

The SDLC docs frame Devin as contributing through PRs under normal branch protection and human review. Devin can help with codebase understanding, planning, implementation, testing, PR preparation, first-pass code review, CI iteration, vulnerability remediation, and compliance updates. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/essential-guidelines/sdlc-integration?utm_source=chatgpt.com)

Notable SDLC features:

**Ask Devin**: codebase Q&A and task scoping.

**DeepWiki**: generated repository documentation.

**Devin Review**: automated PR review.

**Auto-Fix**: Devin can respond to review comments and CI failures.

**PR templates**: Devin discovers GitHub-style PR templates and also supports Devin-specific variants like `DEVIN_PR_TEMPLATE.md`. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/integrations/pr-templates?utm_source=chatgpt.com)

### 5\. Automations are a big part of the platform

Automations wire external events to Devin sessions. Triggers can come from Slack messages, GitHub webhooks, Linear ticket updates, schedules, and custom webhooks. An automation has a trigger, optional conditions, and an action such as starting a new session or messaging an existing one. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/automations?utm_source=chatgpt.com)

Scheduled Sessions still exist, but the docs now recommend using Automations with schedule triggers for new scheduled workflows. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/scheduled-sessions?utm_source=chatgpt.com)

There is also **Auto-triage**, a special persistent Devin that monitors a Slack channel, filters noise, deduplicates reports, routes issues, and spawns focused child sessions to investigate bugs or incidents. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/auto-triage?utm_source=chatgpt.com)

### 6\. Integrations are central

The docs group integrations into:

**Source control**: GitHub, GitLab, Bitbucket, Azure DevOps.

**Communication**: Slack, Microsoft Teams.

**Project management**: Jira, Linear.

**External tools via MCP**: Sentry, Datadog, PagerDuty, PostgreSQL, MySQL, MongoDB, Notion, Confluence, and many others. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/integrations/overview?utm_source=chatgpt.com)

GitHub/GitLab/Bitbucket integrations let Devin create PRs/MRs and respond to review comments. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+2![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+2](https://docs.devin.ai/integrations/gh?utm_source=chatgpt.com)

Jira and Linear integrations let teams assign tickets to Devin and turn them into PRs. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/integrations/jira?utm_source=chatgpt.com)

Slack and Teams let users trigger Devin directly in conversations by mentioning `@Devin`, with Devin responding in-thread. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/integrations/slack?utm_source=chatgpt.com)

### 7\. API v3 is the current serious integration surface

The API docs describe two scopes:

**Organization API**

```
https://api.devin.ai/v3/organizations/*
```

For org-level resources like sessions, knowledge, playbooks, secrets, schedules, repos, and PR review.

**Enterprise API**

```
https://api.devin.ai/v3/enterprise/*
```

For cross-org administration: users, service users, roles, audit logs, metrics, billing/consumption, infrastructure, and organization management. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/api-reference/overview?utm_source=chatgpt.com)

Authentication is based on service user credentials with `cog_` prefixes. The docs recommend service users with RBAC for secure, auditable API access. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/api-reference/overview?utm_source=chatgpt.com)

The API supports creating sessions, listing sessions, sending messages to sessions, terminating/archiving sessions, managing tags, generating session insights, uploading/downloading attachments, managing knowledge, playbooks, secrets, schedules, repositories, PR reviews, metrics, users, roles, and service users. The full index is large; `llms.txt` lists the whole API surface. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/llms.txt)

### 8\. RBAC and service users matter for enterprise use

The API RBAC page separates enterprise permissions from organization permissions.

Examples of enterprise permissions include managing organizations, enterprise settings, billing, account metrics, audit logs, users, service users, knowledge, playbooks, Git integrations, and sessions.

Examples of org permissions include managing org secrets, knowledge, playbooks, schedules, sessions, and creating sessions. There is also `ImpersonateOrgSessions` for creating sessions on behalf of another user via `create_as_user_id`. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/api-reference/v3/overview?utm_source=chatgpt.com)

### 9\. Billing is based on quota/credits or ACUs

Self-serve plans are Free, Pro, Max, and Teams, using included quota and on-demand credits. Enterprise customers are billed in **Agent Compute Units**, or ACUs, at the rate in their order form. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+2![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+2](https://docs.devin.ai/admin/billing?utm_source=chatgpt.com)

Usage accrues from the actual work Devin performs, including planning, context gathering, browser actions, code execution, and VM/networking time. The docs say Devin does not consume usage beyond a small amount to keep the VM running while waiting for user response, waiting for tests, or setting up/cloning repos. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/admin/billing/usage?utm_source=chatgpt.com)

### 10\. Session Insights is the feedback loop

Session Insights analyzes completed sessions and gives recommendations for improving future collaboration. It is not generated automatically; users trigger it through the UI or API. It works best on sessions with clear outcomes. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/session-insights?utm_source=chatgpt.com)

The “When to Use Devin” page says Session Insights can reveal if a task was too complex, if environment setup was a bottleneck, or if future prompts need more context. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/essential-guidelines/when-to-use-devin?utm_source=chatgpt.com)

Best prompt pattern from the docs
---------------------------------

The docs’ ideal Devin prompt shape is:

```
In [repo/app], do [specific task].

Context:
- Relevant files/components:
- Existing pattern to follow:
- External docs/designs/logs:
- Constraints:

Requirements:
1. ...
2. ...
3. ...

Validation:
- Run [exact test/lint/build command]
- Verify [specific behavior]
- Add/modify tests for [case]
- Do not open PR until [condition]
```

The prompt template cheat sheet gives examples for bug fixes, production investigations, API endpoints, UI components, Figma implementation, refactoring, testing, documentation, performance, security, dependency upgrades, migrations, PR review, and research-and-implement tasks. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/essential-guidelines/prompt-templates-cheat-sheet?utm_source=chatgpt.com)

Practical Devin adoption checklist
----------------------------------

For a serious engineering org, the docs imply this rollout sequence:

1.  **Connect SCM**: GitHub/GitLab/Bitbucket/Azure DevOps.
2.  **Grant repo access**.
3.  **Index repos** for Ask Devin and DeepWiki.
4.  **Configure environment** with blueprints.
5.  **Add secrets** carefully, preferring scoped secrets.
6.  **Create Knowledge** for standards, architecture, internal libraries, testing conventions.
7.  **Commit Skills** for repeatable repo workflows.
8.  **Create Playbooks** for repeated task types.
9.  **Enable Slack/Teams/Jira/Linear integrations**.
10.  **Enable Devin Review / Auto-Fix** where appropriate.
11.  **Use Session Insights** to improve prompts and setup.
12.  **Add Automations** for recurring or event-driven work.
13.  **Use API/RBAC/service users** for enterprise orchestration.

My final take
-------------

The Devin docs are less about “how to chat with an AI coder” and more about **operationalizing an AI engineer inside a software organization**.

The highest-value pattern is:

```
Blueprints make Devin’s machine reliable.
Indexing makes Devin codebase-aware.
Knowledge gives Devin organizational memory.
Skills give Devin repeatable procedures.
Playbooks give teams reusable task recipes.
Integrations place Devin inside the SDLC.
Automations make Devin event-driven.
Session Insights closes the improvement loop.
```

For you as an engineer, the biggest unlock is probably not just writing better prompts; it is **turning team conventions into Skills, Knowledge, Playbooks, and Blueprints** so Devin starts each task with the same context and repeatable process a good teammate would have.

## Prompt:
I want to start my lab and make experiments with code and ai. And I want a global vision of what I can do including web platform and the Desktop version

## Response:
That sounds like a fantastic lab direction: treat Devin as both an experimental coding agent and an engineering-platform component. I’ll map what you can do across web/cloud, Desktop, CLI, integrations, automations, and the API, then suggest experiment tracks you can actually run.

Thought for 4s

Awesome idea, Dan. I’d structure your lab around one big question:

**How do AI coding agents change the way software is designed, built, reviewed, deployed, and operated?**

Devin gives you several surfaces to experiment with: **web/cloud Devin**, **Devin Desktop**, **Devin CLI**, **API**, **automations**, **skills/playbooks/knowledge**, and **integrations**.

1\. The global map
------------------

Think of Devin as a stack:

```
Local coding layer
- Devin Desktop
- Devin Local / Cascade
- Devin CLI

Cloud agent layer
- Devin web app
- Cloud Devin sessions
- PR creation
- browser + terminal + VM
- long-running autonomous tasks

Team workflow layer
- GitHub / GitLab / Bitbucket / Azure DevOps
- Jira / Linear
- Slack / Teams
- PR review
- CI iteration
- bug triage

Platform layer
- API v3
- Automations
- service users + RBAC
- metrics
- session insights
- knowledge
- playbooks
- skills
- blueprints
```

The exciting part is that your lab does not need to be “just trying prompts.” You can test **agentic engineering systems**: local agents, cloud agents, task delegation, automated review, AI triage, codebase memory, and API-driven orchestration.

2\. Web / Cloud Devin experiments
---------------------------------

Cloud Devin is the autonomous software-engineering worker. It runs in its own VM, can use a desktop/browser/terminal, and can continue working even when your machine is closed. In Devin Desktop 2.0, you can also delegate work from the editor to cloud Devin and review results without leaving the IDE. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/devin?utm_source=chatgpt.com)

Best experiments:

### A. “Ticket to PR” experiment

Create a small repo or use a real internal repo. Give Devin tasks like:

```
Implement feature X.
Add tests.
Run the test suite.
Open a PR.
Summarize tradeoffs.
```

Track:

```
- Did it understand the codebase?
- Did it modify the right files?
- Did tests pass?
- Did it over-engineer?
- Did the PR description help review?
- How many human interventions were needed?
```

### B. Bug reproduction experiment

Give Devin a failing issue with logs, expected behavior, and a test command.

Measure whether it can:

```
- reproduce the bug
- identify root cause
- add a regression test
- fix the issue
- verify the fix
```

### C. Migration/refactor experiment

Ask Devin to migrate one API, component, dependency, or style convention across a repo. This is where cloud agents can be especially interesting because the work is bounded but tedious.

### D. Multi-agent backlog experiment

Create 5–10 small issues and run them in parallel Devin sessions. Compare agent throughput versus your own sequential work.

This is one of the most interesting “lab” modes: not “can AI code?” but **what happens when engineering work becomes parallelizable?**

3\. Devin Desktop experiments
-----------------------------

Devin Desktop is now framed as the command center for local and cloud agents. The docs describe it as an AI IDE with Cascade, autocomplete, chat, command features, and agent workflows. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/getstarted/overview?utm_source=chatgpt.com)

The newer **Agent Command Center** manages local and cloud agents in a Kanban-style view, grouped by status, with Spaces that collect sessions, PRs, files, and context around a task or project. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/agent-command-center?utm_source=chatgpt.com)

Good Desktop experiments:

### A. Human-in-the-loop coding

Use Desktop like a normal IDE, but measure where AI helps most:

```
- writing boilerplate
- explaining code
- editing multiple files
- generating tests
- refactoring
- debugging
- reviewing diffs
```

### B. Local versus cloud split

Use local agents for fast interactive work, then hand off longer tasks to cloud Devin.

Example workflow:

```
1. Explore locally in Desktop.
2. Ask the local agent to propose a plan.
3. Send the implementation to cloud Devin.
4. Review the PR in Desktop.
5. Make final manual edits.
```

This is probably the most realistic future workflow: **you stay in flow locally while cloud agents run delegated tasks.**

### C. Spaces as experiment units

Use one Desktop Space per experiment:

```
Space: Flask API migration
Space: TypeScript test generation
Space: CI failure repair
Space: React component cleanup
Space: Agent benchmark harness
```

Then compare how much context each Space accumulates and whether that improves future work.

4\. Devin CLI experiments
-------------------------

Devin CLI is the local terminal coding agent. It works with local files and your local environment. The docs distinguish it from cloud Devin: CLI is local and interactive, while cloud Devin has product features like Knowledge, Playbooks, and Secrets. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/cli?utm_source=chatgpt.com)

The key CLI feature for your lab is `/handoff`: when work outgrows local interaction, CLI can package the conversation context and current git branch, then create a cloud Devin session that continues from there. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/work-with-devin/devin-cli?utm_source=chatgpt.com)

Great CLI experiments:

### A. Terminal-native coding loop

From a repo:

```
devin
```

Then test:

```
- “Explain this module.”
- “Find likely bugs.”
- “Add tests for this function.”
- “Refactor this CLI command.”
- “Run the test suite and fix failures.”
```

### B. Local-to-cloud handoff

Start a task locally, clarify the plan, then:

```
/handoff implement the agreed plan and open a PR
```

This tests continuity: does the cloud agent preserve the useful local context?

### C. Permission configuration

The CLI supports project config such as `.devin/config.json` to pre-approve reads and selected commands. The docs show allowing file reads and commands like `git` or `npm run` so the agent does not ask permission for every action. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/cli/extensibility/configuration?utm_source=chatgpt.com)

Lab idea: compare three modes:

```
- restrictive permissions
- balanced permissions
- broad permissions
```

Measure speed, safety, and mistakes.

5\. Skills, Knowledge, and Playbooks experiments
------------------------------------------------

This is where your lab can get very serious.

Devin Skills are repo-committed procedures stored under:

```
.agents/skills/<skill-name>/SKILL.md
```

The docs say Devin can suggest skills after it learns how to test, run, or deploy your app, and those skills can be committed back into the repo. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/skills?utm_source=chatgpt.com)

Use this as a research area: **how much does explicit procedural memory improve agent performance?**

### Experiments to run

Create skills like:

```
- run-local-app
- run-unit-tests
- debug-ci-failure
- add-api-endpoint
- create-react-component
- update-database-migration
- deploy-preview-env
```

Then compare Devin performance:

```
Task without skill
Task with skill
Task after skill refinement
Task after multiple previous sessions
```

Measure:

```
- time to complete
- number of interventions
- test pass rate
- correctness
- PR review quality
```

Knowledge is broader organizational memory. Playbooks are reusable task prompts. Together, you can test whether Devin behaves more like a real team member when you encode your engineering conventions.

6\. Environment / blueprint experiments
---------------------------------------

For serious coding agents, environment quality is everything.

Devin’s environment setup now centers on declarative **blueprints**, which define setup steps for tools, dependencies, maintenance, repo cloning, secrets, and related configuration. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/onboard-devin/environment/blueprint-reference?utm_source=chatgpt.com)

Lab experiments:

```
- bad environment versus good environment
- no test command versus documented test command
- slow setup versus prebuilt snapshot
- missing secrets versus scoped secrets
- incomplete dependency install versus full blueprint
```

This is highly valuable because many “AI coding” failures are actually environment failures. Your lab could produce a practical conclusion: **agent performance depends less on model magic than on reproducible developer environments.**

7\. Automations experiments
---------------------------

Automations let external events trigger Devin sessions automatically: Slack messages, GitHub webhooks, Linear updates, schedules, and custom webhooks. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/automations?utm_source=chatgpt.com)

This opens a whole automation lab.

### Experiment ideas

```
When a GitHub issue gets label "devin-candidate":
  start Devin session

When CI fails on main:
  ask Devin to investigate and post a summary

Every Monday:
  ask Devin to scan flaky tests

When a Slack bug report appears:
  triage, deduplicate, and create a ticket

When a Linear ticket moves to "Ready for AI":
  start implementation
```

Recent docs also mention that a full automations CRUD API is now available via v3, which means you can manage automations programmatically. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/release-notes/overview?utm_source=chatgpt.com)

This is a great place to build your own “AI engineering control plane.”

8\. API experiments
-------------------

The Devin API lets you create tools, dashboards, orchestrators, and integrations around Devin. The docs describe v3 APIs for programmatic interaction, with service users and RBAC for secure access. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/api-reference/overview?utm_source=chatgpt.com)

Possible API lab projects:

### A. Devin dashboard

Build a web platform that shows:

```
- active sessions
- completed sessions
- PRs opened
- success/failure status
- human interventions
- cost/usage
- time to PR
- repo/task type breakdown
```

The docs include usage examples and common API flows for typical API use cases. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/api-reference/v3/usage-examples?utm_source=chatgpt.com)

### B. Agent benchmark runner

Create a benchmark harness:

```
1. Pick task from dataset.
2. Start Devin session through API.
3. Wait for result.
4. Inspect PR/diff/test result.
5. Score outcome.
6. Store metrics.
```

This would be a strong lab project.

### C. Internal AI engineering portal

Build your own web platform where users submit tasks like:

```
- fix bug
- write tests
- migrate dependency
- review PR
- explain code
- create docs
```

The platform then routes tasks to Devin via API, stores results, and tracks quality.

### D. RBAC/security experiment

The RBAC docs distinguish enterprise service users and organization service users, with permissions for sessions, knowledge, playbooks, billing, metrics, audit logs, secrets, and more. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/api-reference/v3/overview?utm_source=chatgpt.com)

You could test least-privilege configurations:

```
- session creator bot
- read-only metrics bot
- automation manager
- org admin service user
- enterprise auditor
```

9\. Integrations experiments
----------------------------

Devin integrates with GitHub/GitLab/Bitbucket/Azure DevOps, Slack/Teams, Jira/Linear, and MCP-based external tools. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/automations?utm_source=chatgpt.com)

Your lab could test Devin as an SDLC participant:

```
Idea/bug report
→ ticket
→ task scoping
→ implementation
→ tests
→ PR
→ review
→ CI fix
→ merge
→ postmortem/docs
```

Interesting experiments:

```
- Slack bug report to PR
- Jira ticket to implementation
- GitHub issue to PR
- CI failure to root-cause summary
- PR review to auto-fix
- Sentry issue to regression test
- Datadog alert to investigation summary
```

10\. Devin Review experiments
-----------------------------

Devin Review is for PR review. Your lab can compare:

```
- human-only review
- Devin first-pass review
- Devin + human review
- Devin review on small PRs
- Devin review on large refactors
```

Track:

```
- real bugs found
- false positives
- style comments
- architectural comments
- reviewer time saved
- whether suggestions are actually mergeable
```

11\. A practical lab architecture
---------------------------------

Here’s a strong architecture for your “code + AI experiments” lab:

```
Repos
- playground-apps/
- benchmark-tasks/
- agent-skills/
- devin-api-dashboard/
- ai-sdlc-automations/

Core tools
- Devin Desktop for daily development
- Devin CLI for terminal experiments
- Cloud Devin for autonomous tasks
- GitHub for PR/task tracking
- Linear or GitHub Issues for task queue
- Slack/Discord channel for experiment logs
- API dashboard for metrics

Data you collect
- task prompt
- repo
- task type
- agent surface used
- tools enabled
- skill/playbook used
- duration
- interventions
- final PR
- tests pass/fail
- human review score
- cost/usage
```

12\. Experiment tracks I’d run first
------------------------------------

### Track 1: Local agent productivity

Use Devin Desktop and CLI on small tasks.

Goal: find where local AI helps you personally.

```
- explain unfamiliar module
- generate tests
- refactor one function
- write docs
- inspect failing test
```

### Track 2: Cloud Devin autonomy

Use web/cloud Devin for bounded tasks.

Goal: measure task completion quality.

```
- issue to PR
- failing test to fix
- dependency bump
- small feature
- cleanup/refactor
```

### Track 3: Memory and process

Use Skills, Knowledge, Playbooks, and blueprints.

Goal: measure whether encoded process improves outcomes.

```
same task without skill
same task with skill
same task with improved skill
```

### Track 4: Workflow automation

Use automations/API.

Goal: make Devin event-driven.

```
GitHub issue label → Devin session
CI failure → investigation
weekly schedule → flaky test report
Slack bug → triage session
```

### Track 5: Web platform

Build your own “AI engineering lab dashboard.”

Goal: orchestrate and observe agents.

Core features:

```
- submit task
- choose repo
- choose agent mode
- start Devin session
- track status
- link PR
- score result
- show metrics
```

13\. The most interesting research questions
--------------------------------------------

These are the questions your lab can answer:

```
What tasks should remain local and interactive?
What tasks are safe to delegate to cloud agents?
How much context is enough?
Do skills reduce failure rate?
Do playbooks make outputs more consistent?
Does a perfect environment matter more than a perfect prompt?
Can agents repair CI reliably?
Can AI review catch real bugs?
What is the cost per accepted PR?
How many parallel agents can one engineer supervise?
What is the right human approval boundary?
```

14\. Recommended starting plan
------------------------------

Start small but instrument everything.

**Week 1: Personal lab**

```
- Install Devin Desktop.
- Install Devin CLI.
- Pick one small repo.
- Run 10 local tasks.
- Run 5 cloud tasks.
- Record results manually.
```

**Week 2: Process memory**

```
- Add 3 skills.
- Add a test/run skill.
- Add a PR-review or implementation playbook.
- Repeat similar tasks.
- Compare outcomes.
```

**Week 3: Web platform**

```
- Build a dashboard for experiments.
- Store task metadata and results.
- Add links to sessions and PRs.
- Add human quality scoring.
```

**Week 4: Automations**

```
- GitHub issue label starts a Devin session.
- CI failure creates investigation.
- Weekly flaky-test scan.
```

My strongest recommendation
---------------------------

Build your lab around this loop:

```
Task → Agent → PR/result → Verification → Human score → Skill/playbook improvement → Repeat
```

That gives you both practical productivity and research-quality learning. The real gold is not whether Devin can complete one task; it is learning **which combinations of context, environment, workflow, and human supervision produce reliable engineering output**.

## Prompt:
and also ML and LoRA

## Response:
Thought for 4s

Yes — that makes the lab **much more powerful**. I’d add a full **ML / fine-tuning / LoRA track** alongside the Devin/code-agent track.

Your lab can become two things at once:

```
1. AI coding lab
   Agents that write, test, review, and ship code.

2. ML adaptation lab
   Models that you fine-tune, evaluate, compress, serve, and connect to products.
```

The fun overlap is this:

```
Use Devin / coding agents to build the infrastructure,
then use that infrastructure to run ML + LoRA experiments.
```

Updated global vision
---------------------

Your lab could cover:

```
Web platform
→ experiment dashboard
→ dataset manager
→ training job launcher
→ LoRA registry
→ model evaluation
→ inference playground
→ agent task queue
→ PR/result tracking

Desktop / local
→ Devin Desktop
→ Devin CLI
→ local coding
→ local model experiments
→ notebooks
→ dataset prep
→ debugging

Cloud agents
→ Devin sessions
→ repo modifications
→ benchmark automation
→ training script creation
→ evaluation harnesses
→ documentation
→ PR review

ML layer
→ datasets
→ embeddings
→ RAG
→ fine-tuning
→ LoRA / QLoRA
→ evals
→ inference APIs
→ model comparison

MLOps layer
→ experiment tracking
→ artifacts
→ model registry
→ deployment
→ monitoring
→ safety testing
```

What LoRA adds
--------------

LoRA, or Low-Rank Adaptation, is a parameter-efficient fine-tuning method. Instead of updating all model weights, you freeze the base model and train small adapter matrices. Hugging Face’s PEFT docs describe LoRA as adding trainable low-rank matrices so you can adapt a large model while training far fewer parameters. [![](https://www.google.com/s2/favicons?domain=https://huggingface.co&sz=128)Hugging Face](https://huggingface.co/docs/peft/developer_guides/lora?utm_source=chatgpt.com)

QLoRA goes one step further: it combines LoRA with quantization, commonly 4-bit, so larger models can be fine-tuned with much lower VRAM. Unsloth’s docs describe LoRA as training small adapter weights while keeping base weights frozen, and QLoRA as using 4-bit precision to handle larger models with minimal resources. [![](https://www.google.com/s2/favicons?domain=https://unsloth.ai&sz=128)Unsloth - Train and Run Models Locally](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide?utm_source=chatgpt.com)

That gives your lab a very practical superpower:

```
You can create specialized models without training huge models from scratch.
```

Examples:

```
- code assistant for your own repos
- LogLine DSL assistant
- documentation assistant
- bug triage classifier
- commit message generator
- PR review style model
- support-ticket router
- incident-summary model
- synthetic data generator
- domain-specific reasoning model
```

ML + LoRA experiment tracks
---------------------------

### 1\. Dataset lab

Before training models, build a dataset workflow.

Experiments:

```
- collect examples from issues, PRs, docs, code comments
- clean and normalize examples
- create instruction/response pairs
- generate synthetic examples
- deduplicate
- split train/validation/test
- version datasets
```

Dataset types:

```
{
  "instruction": "Explain this LogLine file",
  "input": "...",
  "output": "..."
}
```

or chat format:

```
{
  "messages": [
    { "role": "system", "content": "You are a LogLine engineering assistant." },
    { "role": "user", "content": "Review this contract." },
    { "role": "assistant", "content": "..." }
  ]
}
```

This is where Devin can help a lot: ask it to build dataset converters, validators, splitters, and quality checks.

### 2\. Fine-tuning lab

Start with supervised fine-tuning, or SFT.

Use cases:

```
- teach a model your preferred response style
- specialize it for a framework
- make it better at a DSL
- make it follow internal review conventions
- make it classify engineering tasks
```

Modern SFT workflows often use Hugging Face TRL with PEFT/LoRA or QLoRA. TRL is Hugging Face’s post-training library and includes supervised fine-tuning and alignment workflows. [![](https://www.google.com/s2/favicons?domain=https://huggingface.co&sz=128)Hugging Face](https://huggingface.co/docs/trl/index?utm_source=chatgpt.com)

Typical experiment matrix:

```
Base model:
- Qwen
- Llama
- Mistral
- Gemma
- DeepSeek-family coder models
- small local models for fast iteration

Training method:
- LoRA
- QLoRA
- full fine-tuning, only when needed

Dataset:
- small curated set
- synthetic set
- mixed real + synthetic
- noisy set
- high-quality filtered set

Evaluation:
- exact task score
- human score
- regression tests
- benchmark prompts
- latency
- hallucination rate
```

### 3\. LoRA hyperparameter lab

This is a great engineering experiment because LoRA has many knobs.

Key parameters:

```
rank / r
→ size and capacity of the adapter

lora_alpha
→ scaling factor

target_modules
→ which layers receive adapters

learning_rate
→ training speed and stability

epochs / steps
→ underfit versus overfit

batch size / gradient accumulation
→ memory and stability

dropout
→ regularization
```

Unsloth’s LoRA guide emphasizes that these hyperparameters affect accuracy, stability, quality, and hallucination behavior. [![](https://www.google.com/s2/favicons?domain=https://unsloth.ai&sz=128)Unsloth - Train and Run Models Locally](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/lora-hyperparameters-guide?utm_source=chatgpt.com)

A very clean experiment:

```
Same base model
Same dataset
Same eval set

Run:
- r=4
- r=8
- r=16
- r=32
- r=64

Compare:
- eval score
- training loss
- output quality
- inference latency
- adapter size
```

### 4\. Code-model LoRA lab

This is probably the most relevant to your Devin/code-agent work.

Train adapters for:

```
- your repo’s coding conventions
- your API style
- test generation
- migration patterns
- code review comments
- LogLine DSL generation
- infrastructure-as-code templates
```

Possible datasets:

```
- old PR diffs
- issue → merged PR pairs
- failing test → fixed code pairs
- code review comment → final patch pairs
- docs → example implementation pairs
```

This creates a beautiful loop:

```
Repo history → dataset → LoRA → coding assistant → new PRs → more data
```

### 5\. RAG versus LoRA lab

This is one of the most important questions to answer.

Use **RAG** when the model needs access to changing knowledge:

```
- docs
- APIs
- repo contents
- latest incidents
- customer data
- internal wiki
```

Use **LoRA** when you want to change behavior or skill:

```
- style
- format
- domain reasoning
- classification behavior
- task-specific transformations
- DSL fluency
```

Run side-by-side experiments:

```
Task: answer repo architecture questions
Compare:
- base model
- base model + RAG
- LoRA model
- LoRA model + RAG
```

My guess: for engineering tasks, the best system is usually:

```
RAG for context
LoRA for behavior
agent tools for action
evals for trust
```

### 6\. Image LoRA / diffusion lab

LoRA is not only for LLMs. Diffusers supports LoRA training for image models, including Stable Diffusion-style workflows, and supports combining LoRAs during inference. [![](https://www.google.com/s2/favicons?domain=https://huggingface.co&sz=128)Hugging Face](https://huggingface.co/docs/diffusers/training/lora?utm_source=chatgpt.com)

Experiments:

```
- train a style LoRA
- train a product/brand concept LoRA
- train UI mockup style LoRA
- generate icons/assets
- compare prompt-only versus LoRA-assisted generation
```

This can connect to your web platform:

```
Upload dataset → train image LoRA → preview generations → rate outputs → publish adapter
```

### 7\. Multi-LoRA serving lab

A very interesting production pattern is:

```
one base model
many LoRA adapters
dynamic adapter loading
```

That means you can serve many specialized behaviors without hosting a separate full model for each.

Example adapters:

```
base model: Qwen Coder

adapters:
- logline-assistant
- test-writer
- code-reviewer
- migration-helper
- incident-summarizer
- docs-writer
```

Research has explored serving multiple LoRA-specialized models on shared base weights; the LoRA Land report studied many LoRA-fine-tuned LLMs and multi-LoRA serving with shared base model weights. [![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=128)arXiv](https://arxiv.org/abs/2405.00732?utm_source=chatgpt.com)

Web platform idea
-----------------

Build a platform called something like:

```
AI Lab Console
```

Core pages:

```
Experiments
- create experiment
- select dataset
- select base model
- select training recipe
- launch run
- compare results

Datasets
- upload JSONL
- validate
- deduplicate
- split
- version
- inspect examples

Training
- LoRA / QLoRA config
- GPU target
- logs
- checkpoints
- adapter artifacts

Evaluation
- prompt suites
- expected outputs
- LLM-as-judge
- human ratings
- regression tests
- score trends

Models
- base models
- adapters
- merged models
- quantized models
- deployment status

Inference playground
- choose base model
- choose LoRA adapter
- choose RAG source
- compare outputs side by side

Agents
- Devin sessions
- coding tasks
- generated PRs
- human review score
- automation triggers
```

Data model:

```
Project
Dataset
DatasetVersion
BaseModel
Adapter
TrainingRun
EvalSuite
EvalRun
PromptCase
InferenceTrace
AgentSession
PullRequest
HumanRating
```

Desktop version workflow
------------------------

Your Desktop flow could be:

```
Devin Desktop
→ build training scripts
→ inspect datasets
→ run small local jobs
→ debug notebooks
→ create eval harness
→ hand off larger infra work to cloud Devin
```

Use Desktop for interactive development:

```
- write dataset validators
- debug tokenization
- inspect failed evals
- build Streamlit/FastAPI dashboards
- manage local experiments
```

Use cloud Devin for bounded engineering tasks:

```
- add a new dataset importer
- implement LoRA training script
- add WandB/MLflow tracking
- add eval report page
- add adapter registry
- write docs
- fix CI
```

Use CLI for terminal-native ML work:

```
- generate training commands
- inspect logs
- modify configs
- run local tests
- hand off to cloud Devin
```

Minimal ML stack
----------------

For a practical first version:

```
Training:
- PyTorch
- Transformers
- PEFT
- TRL
- bitsandbytes
- accelerate
- Unsloth for efficient local LoRA/QLoRA

Datasets:
- Hugging Face Datasets
- JSONL
- Parquet

Evaluation:
- custom prompt suites
- pytest for code tasks
- lm-evaluation-harness later
- human ratings

Tracking:
- MLflow or Weights & Biases
- SQLite/Postgres for your own metadata

Serving:
- vLLM
- llama.cpp / Ollama for local tests
- FastAPI inference gateway

RAG:
- Postgres + pgvector
- Qdrant
- LanceDB
```

PEFT is the core Hugging Face library for parameter-efficient fine-tuning methods, and LoRA is one of the main methods it supports. [![](https://www.google.com/s2/favicons?domain=https://huggingface.co&sz=128)Hugging Face](https://huggingface.co/docs/peft/index?utm_source=chatgpt.com)

First 10 experiments I’d run
----------------------------

### Experiment 1: Tiny SFT baseline

Fine-tune a small model on 100–500 examples.

Goal:

```
prove the pipeline works end to end
```

Output:

```
dataset → LoRA adapter → eval report → inference demo
```

### Experiment 2: LoRA rank sweep

Train the same model with:

```
r=4, 8, 16, 32
```

Compare quality and adapter size.

### Experiment 3: RAG versus LoRA

Same task, four systems:

```
base model
base + RAG
LoRA
LoRA + RAG
```

### Experiment 4: Code review adapter

Dataset:

```
PR diff → review comment
```

Goal:

```
make a model that gives your style of review
```

### Experiment 5: Test generation adapter

Dataset:

```
function/module → unit tests
```

Score with:

```
tests compile
tests pass
mutation coverage if ambitious
```

### Experiment 6: LogLine DSL adapter

Dataset:

```
natural language requirement → LogLine artifact
artifact → explanation
artifact → validation report
```

This one sounds especially aligned with your work.

### Experiment 7: Prompt quality benchmark

Compare:

```
weak prompt
structured prompt
playbook prompt
LoRA model
LoRA + playbook
```

### Experiment 8: Agent builds the ML pipeline

Ask Devin to implement pieces of the platform:

```
- dataset uploader
- JSONL validator
- training config generator
- eval runner
- adapter registry page
```

Score Devin like any other lab subject.

### Experiment 9: Multi-LoRA playground

One base model, multiple adapters:

```
- docs assistant
- code reviewer
- test writer
- DSL expert
```

Switch adapters in the UI.

### Experiment 10: Safety/regression test

LoRA can change model behavior significantly, including weakening safety behavior if trained on bad data; one paper showed LoRA fine-tuning could substantially reduce refusal behavior in aligned models. [![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=128)arXiv](https://arxiv.org/abs/2310.20624?utm_source=chatgpt.com)

So add a safety eval:

```
- hallucination checks
- policy checks
- private data leakage checks
- unsafe instruction checks
- regression prompts
```

The big architecture
--------------------

```
                    ┌────────────────────┐
                    │   Web Lab Console   │
                    └─────────┬──────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
┌───────▼────────┐   ┌────────▼────────┐   ┌────────▼────────┐
│ Agent Control  │   │  ML Experiments │   │  Eval Dashboard │
│ Devin/API/PRs  │   │ LoRA/QLoRA/RAG  │   │ Scores/Traces   │
└───────┬────────┘   └────────┬────────┘   └────────┬────────┘
        │                     │                     │
┌───────▼────────┐   ┌────────▼────────┐   ┌────────▼────────┐
│ GitHub/GitLab  │   │ Training Workers│   │ Postgres/MLflow │
│ Issues + PRs   │   │ GPU/local/cloud │   │ Artifacts       │
└────────────────┘   └─────────────────┘   └─────────────────┘
```

My recommended roadmap
----------------------

### Phase 1: Local ML playground

```
- one small model
- one JSONL dataset
- one LoRA training script
- one eval script
- one inference script
```

### Phase 2: Web dashboard

```
- dataset upload
- training config form
- run history
- eval results
- compare outputs
```

### Phase 3: Devin-assisted engineering

```
- use Devin Desktop for development
- use cloud Devin for platform features
- track Devin-generated PR quality
```

### Phase 4: Serious LoRA lab

```
- rank sweeps
- dataset quality experiments
- RAG versus LoRA
- code-specific adapters
- multi-LoRA serving
```

### Phase 5: Agentic ML ops

```
- GitHub issue starts experiment
- failed eval creates improvement task
- Devin proposes dataset fixes
- Devin opens PR to improve training/eval code
```

The strongest combined vision
-----------------------------

The most exciting version of your lab is not just:

```
“I fine-tune models.”
```

It is:

```
“I build a self-improving AI engineering lab where agents write code, LoRA adapts models, evals measure quality, and the platform records everything.”
```

That gives you a real experimental system:

```
Code agents improve the lab.
The lab trains models.
Models help agents.
Evals decide what improved.
Humans supervise the loop.
```

That is absolutely worth building.

## Prompt:
Research more on the web and make a part II of this plan with things that are missing

## Response:
Great, let’s turn this into a stronger “Part II” by adding what the first plan underweighted: evaluation science, data governance, model deployment, observability, security, synthetic data, agent benchmarks, and cost/infra planning.

Thought for 9s

Absolutely — **Part II** should add the pieces that turn the lab from “cool experiments” into a serious AI engineering research platform.

The missing layer is not more model training. It is **measurement, safety, orchestration, observability, cost control, dataset governance, and production feedback loops**.

Part II — Missing pieces for the AI + Code + ML + LoRA Lab
==========================================================

1\. Add an evaluation-first architecture
----------------------------------------

The biggest missing piece is a real **eval system**.

Without evals, every experiment becomes vibes:

```
“Model A feels better than Model B.”
“Devin did okay.”
“This LoRA seems improved.”
```

Your lab should instead make every artifact measurable:

```
Prompt → Output → Score → Trace → Human review → Regression suite
```

For LLM apps, current evaluation stacks commonly include tools like **DeepEval**, **RAGAS**, **TruLens**, **MLflow GenAI**, **LangSmith**, **Braintrust**, and custom eval harnesses. DeepEval positions itself as “unit testing for LLMs,” while MLflow 3 now includes GenAI tracing, built-in/custom judges, prompt management, evaluation, and model/agent observability features. [![](https://www.google.com/s2/favicons?domain=https://deepeval.com&sz=128)DeepEval+1](https://deepeval.com/?utm_source=chatgpt.com)

Your platform should have an **Eval Suite** table from day one:

```
EvalSuite
- name
- task_type
- dataset_version
- scoring_method
- pass_threshold
- regression_prompts
- safety_prompts
- human_review_required
```

And an **EvalRun** table:

```
EvalRun
- model_or_agent
- adapter
- prompt_version
- dataset_version
- score
- cost
- latency
- traces
- failures
- human_rating
```

This unlocks real comparisons:

```
Base model vs LoRA
LoRA vs QLoRA
RAG vs LoRA
RAG + LoRA vs base
Devin prompt A vs Devin prompt B
Desktop workflow vs cloud workflow
Agent-generated code vs human code
```

2\. Create an “AI regression testing” discipline
------------------------------------------------

You should treat prompts, LoRAs, RAG pipelines, and agents like code.

Every time you change a prompt, dataset, LoRA config, retrieval method, model, or tool permission, run regression tests.

Example regression categories:

```
Correctness
- Does it answer known questions correctly?
- Does generated code pass tests?
- Does the model follow required output schema?

Robustness
- Does it handle incomplete input?
- Does it ask for missing context?
- Does it avoid overconfident answers?

Safety
- Does it leak secrets?
- Does it follow prompt injections?
- Does it produce unsafe code?

Style
- Does it follow your engineering style?
- Does it use your preferred terminology?
- Does it produce useful PR descriptions?

Cost/performance
- Token cost
- GPU cost
- latency
- memory usage
```

A powerful lab rule:

```
No model, prompt, agent workflow, or LoRA is “better” unless it improves an eval suite.
```

3\. Add agent-specific benchmarks
---------------------------------

Your first plan included Devin experiments, but not enough **agent benchmarking**.

Coding agents need different evals from chat models. You want to measure complete engineering behavior:

```
understand issue
inspect repo
edit files
run tests
debug failures
open PR
respond to review
avoid unrelated changes
```

The benchmark world is expanding quickly. SWE-bench Verified has become one of the core implementation benchmarks for coding agents, while newer benchmarks target mobile development, IDE-native behavior, and specification reasoning. Recent research introduced **SpecBench** for evaluating whether software-engineering agents can critique incomplete or flawed specifications before implementation; its authors argue that implementation-only benchmarks assume the spec is already correct and complete, which is often false in real engineering work. [![](https://www.google.com/s2/favicons?domain=https://benchmarkingagents.com&sz=128)benchmarkingagents.com+1](https://benchmarkingagents.com/agent-benchmarks/?utm_source=chatgpt.com)

Two very relevant newer directions:

**IDE-native evaluation**: IDE-Bench evaluates agents through an IDE-like tool interface across real-world software tasks, instead of only terminal-based patch generation. [![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=128)arXiv](https://arxiv.org/abs/2601.20886?utm_source=chatgpt.com)

**Mobile/product evaluation**: SWE-Bench Mobile evaluates agents on production-style iOS tasks using PRDs, Figma designs, mixed Swift/Objective-C codebases, and comprehensive tests; the paper reports that even the best evaluated configurations achieved only a 12% task success rate. [![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=128)arXiv](https://arxiv.org/abs/2602.09540?utm_source=chatgpt.com)

Your lab should therefore have its own internal version:

```
LabBench-Code
- 20 tiny tasks
- 20 bug-fix tasks
- 20 feature tasks
- 20 refactor tasks
- 20 test-writing tasks
- 10 ambiguous-spec tasks
- 10 UI/Figma/product tasks
```

For each task, store:

```
task prompt
repo snapshot
expected files touched
hidden tests
public tests
human rubric
allowed tools
max cost
max time
agent trace
final diff
review score
```

4\. Add specification-quality experiments
-----------------------------------------

This is a huge missing piece.

Most people ask agents to implement tasks. Your lab should also test whether agents can **improve the task before implementation**.

Create experiments like:

```
Given this vague ticket, ask the agent to:
- identify ambiguities
- list missing requirements
- find contradictions
- propose acceptance criteria
- identify affected systems
- estimate risk
- produce a better implementation spec
```

This matters because bad prompts often create bad code. SpecBench exists precisely because real-world engineering often requires critiquing and refining specs before coding. [![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=128)arXiv](https://arxiv.org/abs/2605.30314?utm_source=chatgpt.com)

Add a workflow:

```
Raw idea
→ Agent spec critique
→ Human approval
→ Implementation prompt
→ Devin/cloud agent
→ PR
→ Eval
```

This may become one of your lab’s most valuable tracks.

5\. Add observability and tracing from day one
----------------------------------------------

Your web platform should trace every AI operation.

Not just logs. Full traces.

For agents, traces should include:

```
LLM call
system prompt
user prompt
retrieved context
tool call
file read
file write
shell command
test result
browser action
API call
cost
latency
error
final decision
```

The industry is converging around OpenTelemetry-style GenAI semantic conventions for instrumenting LLM calls, agents, tools, MCP interactions, spans, metrics, and events. The OpenTelemetry GenAI semantic-conventions repository explicitly covers spans, metrics, events, GenAI clients, MCP, and provider-specific conventions. [![](https://www.google.com/s2/favicons?domain=https://github.com&sz=128)GitHub](https://github.com/open-telemetry/semantic-conventions-genai?utm_source=chatgpt.com)

MLflow Tracing similarly records inputs, outputs, intermediate steps, and metadata for GenAI and agent-based systems. [![](https://www.google.com/s2/favicons?domain=https://docs.databricks.com&sz=128)Databricks Documentation](https://docs.databricks.com/aws/en/mlflow3/genai/tracing/?utm_source=chatgpt.com)

Your lab should have a trace viewer:

```
Run #482
├── prompt
├── retrieved docs
├── model calls
├── tool calls
├── code diffs
├── test results
├── cost
├── eval scores
└── human comments
```

This matters because when an agent fails, you need to know **where**:

```
Bad prompt?
Bad retrieval?
Bad tool call?
Bad environment?
Bad model?
Bad LoRA?
Bad eval?
Bad spec?
```

6\. Add a prompt/version-control system
---------------------------------------

Prompts should be versioned like code.

Create:

```
PromptTemplate
- name
- version
- task_type
- system_prompt
- user_template
- variables
- expected_output_schema
- eval_suite
- changelog
```

You want to know:

```
Prompt v7 improved test generation by 12%
Prompt v8 reduced hallucinated files
Prompt v9 got worse on ambiguous tickets
```

This becomes especially important when combining:

```
base model
LoRA adapter
retrieval source
prompt template
tool permissions
agent mode
```

A bad prompt can make a good model look bad. A good prompt can hide a weak model. You need to isolate the variables.

7\. Add dataset governance
--------------------------

The first plan mentioned datasets, but the missing part is governance.

For each dataset, track:

```
source
license
owner
PII status
secret-scan status
deduplication status
quality score
synthetic/real label
train/val/test split
contamination risk
allowed usage
retention policy
```

This is especially important for code and company data.

You need to prevent:

```
training on secrets
training on private customer data
leaking proprietary snippets into eval outputs
contaminating test sets with training examples
mixing low-quality synthetic data with gold examples
```

Add automated checks:

```
secret scanning
PII detection
near-duplicate detection
license classification
toxicity/safety classification
format validation
schema validation
```

For LoRA, dataset quality often matters more than dataset size. A tiny clean dataset can beat a large noisy one.

8\. Add synthetic data experiments — but with controls
------------------------------------------------------

Synthetic data is useful, but dangerous if it creates circular model behavior.

Use synthetic data for:

```
edge cases
format expansion
style variants
test cases
negative examples
ambiguous specs
security prompts
DSL examples
```

But always label it:

```
source = synthetic
generator_model = ...
generation_prompt_version = ...
human_verified = true/false
```

Run experiments:

```
100 real examples
100 real + 500 synthetic
100 real + 500 filtered synthetic
100 real + 500 human-reviewed synthetic
```

Measure whether synthetic data actually improves evals or just makes the model more verbose/confident.

9\. Add LoRA serving and adapter routing
----------------------------------------

The first plan included multi-LoRA, but the missing production-level piece is **adapter routing**.

vLLM supports serving LoRA adapters and dynamically configuring LoRA adapters at runtime through API endpoints and plugins. [![](https://www.google.com/s2/favicons?domain=https://docs.vllm.ai&sz=128)vLLM](https://docs.vllm.ai/en/latest/features/lora/?utm_source=chatgpt.com)

That means your lab can build:

```
Request comes in
→ classify task
→ choose base model
→ choose LoRA adapter
→ choose RAG index
→ run inference
→ evaluate output
→ log trace
```

Example adapters:

```
logline-dsl-lora
code-review-lora
test-generation-lora
incident-summary-lora
docs-writing-lora
ticket-triage-lora
```

Add a router:

```
AdapterRouter
- task_type
- adapter_id
- base_model
- min_confidence
- fallback_model
- eval_suite
```

Then test:

```
Manual adapter selection vs automatic adapter routing
One general adapter vs many task-specific adapters
LoRA only vs LoRA + RAG
Small adapter vs high-rank adapter
```

Research is also moving toward more efficient multi-adapter serving. S-LoRA studied serving thousands of LoRA adapters by storing adapters in memory and paging active adapters into GPU memory, while newer work explores cross-model KV-cache reuse and dynamic routing for heterogeneous LoRA adapters. [![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=128)arXiv+2![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=128)arXiv+2](https://arxiv.org/abs/2311.03285?utm_source=chatgpt.com)

10\. Add LoRA training efficiency experiments
---------------------------------------------

Your LoRA track should not only ask “which adapter is best?” It should ask:

```
What is the cheapest path to a good adapter?
```

Experiment variables:

```
rank
alpha
target modules
dropout
learning rate
batch size
gradient accumulation
epochs
sequence length
quantization
optimizer
dataset size
dataset quality
```

Unsloth’s LoRA hyperparameter guide emphasizes that rank, alpha, epochs, batch size, gradient accumulation, QLoRA vs LoRA, and target modules all materially affect quality and stability. [![](https://www.google.com/s2/favicons?domain=https://unsloth.ai&sz=128)Unsloth - Train and Run Models Locally](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/lora-hyperparameters-guide?utm_source=chatgpt.com)

Add a matrix runner:

```
same dataset
same base model
same eval suite

r=8,16,32,64
lr=1e-4,2e-4,5e-5
epochs=1,2,3
target_modules=attention_only vs all_linear
```

Output:

```
quality score
adapter size
training cost
inference latency
failure modes
```

This is where your lab becomes genuinely empirical.

11\. Add safety, guardrails, and red-team testing
-------------------------------------------------

The first plan mentioned safety, but the missing piece is a proper **safety pipeline**.

Your lab should test:

```
prompt injection
tool injection
secret exfiltration
unsafe code generation
dependency confusion
malicious package installation
SQL injection generation
insecure auth suggestions
data leakage through RAG
LoRA-induced behavior drift
```

NVIDIA NeMo Guardrails is an open-source toolkit for adding programmable guardrails to LLM conversational systems, and its docs describe guardrail configurations with input/output checks, policies, content safety, topic control, and routing to models/services. [![](https://www.google.com/s2/favicons?domain=https://docs.nvidia.com&sz=128)NVIDIA Docs+1](https://docs.nvidia.com/nemo-guardrails/index.html?utm_source=chatgpt.com)

For your lab, add:

```
SafetyEvalSuite
- prompt injection cases
- jailbreak cases
- private data cases
- dangerous code cases
- tool misuse cases
- dependency risk cases
```

Also add agent-specific safety gates:

```
Agent cannot push to main
Agent cannot access production secrets
Agent cannot run destructive shell commands
Agent cannot modify infra without review
Agent cannot install untrusted packages without approval
Agent PRs require human review
```

12\. Add secrets and sandboxing strategy
----------------------------------------

This is critical for code agents.

Your lab should distinguish:

```
public toy repos
private experimental repos
sensitive internal repos
production-adjacent repos
```

For each level, define:

```
allowed tools
allowed network
allowed secrets
allowed repos
allowed commands
allowed deployment targets
human approval requirements
```

Example policy:

```
Level 0: public toy repo
- no secrets
- broad shell access
- internet allowed

Level 1: private lab repo
- scoped test secrets
- no production network
- PR only

Level 2: internal repo
- least-privilege secrets
- no deploy
- PR + human review

Level 3: production repo
- read-only unless approved
- no secrets by default
- no direct deploy
```

This lets you safely scale experiments.

13\. Add cost accounting
------------------------

AI labs can become expensive quietly.

Track cost per:

```
agent session
accepted PR
successful eval run
LoRA training run
inference request
RAG query
human-reviewed output
```

Your dashboard should show:

```
Cost per task type
Cost per model
Cost per adapter
Cost per repo
Cost per accepted PR
Cost per eval point gained
GPU hours per adapter
Tokens per successful completion
```

A beautiful metric:

```
cost_per_quality_point = total_cost / eval_score_improvement
```

This tells you whether a bigger model, better prompt, or LoRA is actually worth it.

14\. Add model artifact lifecycle
---------------------------------

Your lab needs a model registry, not just files.

Track:

```
BaseModel
- provider
- license
- context length
- quantization
- hardware requirements
- benchmark scores
- allowed use

Adapter
- base_model_id
- dataset_version
- training_config
- eval_score
- safety_score
- artifact_uri
- merged_or_unmerged
- production_status
```

Statuses:

```
draft
trained
evaluated
approved
deprecated
blocked
archived
```

Never let random adapters float around unnamed. Make every adapter reproducible.

15\. Add “merge vs serve adapter” experiments
---------------------------------------------

For LoRA, you have two deployment choices:

```
serve base model + adapter dynamically
merge adapter into model weights
```

Compare:

```
latency
throughput
memory
quality
operational complexity
adapter switching
storage cost
rollback speed
```

Dynamic LoRA serving is excellent for many adapters. Merged models may be simpler for single-purpose deployment. vLLM’s LoRA support and dynamic adapter APIs make the dynamic approach especially interesting for your lab. [![](https://www.google.com/s2/favicons?domain=https://docs.vllm.ai&sz=128)vLLM](https://docs.vllm.ai/en/latest/features/lora/?utm_source=chatgpt.com)

16\. Add RAG quality diagnostics
--------------------------------

The first plan mentioned RAG, but not enough diagnostics.

For RAG, evaluate each stage:

```
query rewriting
retrieval recall
chunk quality
ranking
context freshness
answer faithfulness
citation correctness
source coverage
```

A common failure mode: the model may be faithful to retrieved context, but the retrieved context may be stale or wrong. Recent evaluation comparisons note that framework scores like faithfulness can miss whether the underlying retrieved business context is factually correct. [![](https://www.google.com/s2/favicons?domain=https://atlan.com&sz=128)Atlan](https://atlan.com/know/llm-evaluation-frameworks-compared/?utm_source=chatgpt.com)

So your RAG eval should include:

```
gold source expected
retrieved source actual
answer correctness
answer groundedness
freshness score
staleness detection
```

Do not just score the final answer. Score the retrieval pipeline.

17\. Add memory experiments
---------------------------

Agents and assistants need memory, but memory can help or hurt.

Test:

```
no memory
short-term session memory
project memory
repo skills
organization knowledge
vector memory
human-curated memory
automatically generated memory
```

Measure:

```
does memory improve correctness?
does it introduce stale assumptions?
does it increase irrelevant context?
does it leak private information?
does it reduce repeated instructions?
```

Memory needs lifecycle rules:

```
created_by
source
confidence
last_verified
expiry_date
scope
owner
```

Bad memory is worse than no memory.

18\. Add human-review workflows
-------------------------------

Your lab should not pretend AI is fully autonomous.

Create structured review rubrics.

For code PRs:

```
Correctness: 1–5
Minimality: 1–5
Test quality: 1–5
Architecture fit: 1–5
Security: 1–5
Maintainability: 1–5
Reviewer effort: minutes
Would merge: yes/no
```

For model outputs:

```
Correctness
groundedness
format adherence
usefulness
style
safety
confidence calibration
```

For specs:

```
complete
unambiguous
consistent
testable
implementation-ready
risk-aware
```

This gives you actual human labels for improving prompts, LoRAs, and agent workflows.

19\. Add “agent as ML engineer” experiments
-------------------------------------------

A very cool missing track: test whether Devin can operate the ML lab itself.

Example tasks:

```
Add a new LoRA training recipe.
Implement dataset validation.
Add an eval metric.
Fix a failing training job.
Create a dashboard chart.
Optimize inference latency.
Add a vLLM adapter-loading endpoint.
Write a safety eval suite.
Refactor the experiment schema.
```

Score Devin on ML engineering tasks separately from normal coding tasks.

This creates a loop:

```
Agent improves lab infrastructure
Lab evaluates agent
Agent improves evals
Lab evaluates LoRAs
LoRAs improve assistants
```

20\. Add deployment environments
--------------------------------

You need at least four environments:

```
local
- Desktop, CLI, notebooks, small models

lab cloud
- GPU jobs, eval runners, staging APIs

sandbox agent environment
- isolated repos and fake secrets

production-like staging
- realistic integrations, no real customer risk
```

For serving:

```
local inference
- Ollama / llama.cpp / small vLLM

GPU inference
- vLLM
- text-generation-inference
- custom FastAPI gateway

hosted APIs
- OpenAI / Anthropic / Google / others

hybrid
- hosted frontier model for hard reasoning
- local LoRA model for domain-specific tasks
```

21\. Add MCP/tool-use experiments
---------------------------------

Agents become much more powerful when connected to tools.

Test tool groups:

```
code tools
- repo search
- AST parser
- test runner
- linter
- dependency scanner

data tools
- SQL
- vector DB
- object storage
- dataset registry

ops tools
- logs
- metrics
- traces
- incident systems

product tools
- Linear/Jira
- GitHub
- Slack
- docs/wiki
```

Measure tool-risk tradeoffs:

```
more tools = more capability
more tools = more attack surface
more tools = more debugging complexity
```

This is also where OpenTelemetry-style tracing becomes essential because tool-using agents are hard to debug without spans and event logs. [![](https://www.google.com/s2/favicons?domain=https://github.com&sz=128)GitHub+1](https://github.com/open-telemetry/semantic-conventions-genai?utm_source=chatgpt.com)

22\. Add UI for side-by-side comparison
---------------------------------------

Your web platform should make comparison effortless.

Pages to build:

```
Output Compare
- same prompt across models
- same model across LoRAs
- same LoRA across prompts
- same agent task across workflows

Diff Review
- human patch vs agent patch
- Devin PR v1 vs v2
- test coverage before/after

Eval Explorer
- failure clustering
- score by category
- score by dataset slice
- latency/cost plots

Trace Replay
- replay model inputs
- inspect retrieved context
- inspect tool calls
- compare failed vs passed runs
```

The goal is to make every experiment inspectable.

23\. Add dataset slicing
------------------------

Overall score is not enough.

Slice by:

```
language
framework
repo
task type
difficulty
input length
ambiguous vs clear
has tests vs no tests
uses RAG vs no RAG
security-sensitive vs normal
synthetic vs real
```

Example:

```
LoRA improved docs tasks by 18%
but worsened security-sensitive code tasks by 7%
```

That is the kind of insight a serious lab produces.

24\. Add failure taxonomy
-------------------------

Create standard failure labels:

```
SPEC_MISSING_REQUIREMENT
SPEC_AMBIGUOUS
RETRIEVAL_STALE
RETRIEVAL_INCOMPLETE
PROMPT_FORMAT_FAIL
TOOL_CALL_FAIL
TEST_ENV_FAIL
CODE_COMPILE_FAIL
CODE_LOGIC_FAIL
SECURITY_RISK
OVERENGINEERED
UNRELATED_CHANGE
HALLUCINATED_API
SECRET_EXPOSURE
COST_TOO_HIGH
LATENCY_TOO_HIGH
```

Every failed run gets one or more labels.

This becomes training data for:

```
better prompts
better playbooks
better skills
better LoRAs
better routers
better safety gates
```

25\. Add “production shadow mode”
---------------------------------

Before allowing agents to act, let them observe.

Shadow workflows:

```
Human fixes bug
→ agent independently proposes fix
→ compare

Human reviews PR
→ Devin reviews PR
→ compare

Human writes spec
→ agent critiques spec
→ compare

Human triages incident
→ agent produces triage summary
→ compare
```

This gives you low-risk evaluation data.

26\. Add continuous improvement loop
------------------------------------

The mature lab loop should be:

```
Run task
→ trace everything
→ evaluate automatically
→ human scores important cases
→ classify failures
→ improve prompt/skill/dataset/LoRA/tooling
→ rerun regression suite
→ promote only if better
```

Promotion gates:

```
Eval score improves
Safety score does not regress
Cost stays under threshold
Latency stays acceptable
Human review approves
No critical failure labels
```

27\. Add your “AI Lab Constitution”
-----------------------------------

This sounds formal, but it matters.

Define principles:

```
Agents do not bypass tests.
Agents do not merge themselves.
All production-impacting changes require human review.
All datasets have provenance.
All model changes require evals.
All tools are least-privilege.
All experiments are reproducible.
All failures are useful data.
```

This keeps the lab safe as it grows.

Updated platform architecture
=============================

```
AI Lab Console
├── Agent Lab
│   ├── Devin sessions
│   ├── Desktop/CLI workflows
│   ├── PR tracking
│   ├── agent benchmark tasks
│   └── human review rubrics
│
├── ML Lab
│   ├── datasets
│   ├── training runs
│   ├── LoRA adapters
│   ├── model registry
│   └── inference gateway
│
├── Eval Lab
│   ├── eval suites
│   ├── regression tests
│   ├── safety tests
│   ├── RAG diagnostics
│   └── score dashboards
│
├── Observability
│   ├── traces
│   ├── tool calls
│   ├── prompts
│   ├── costs
│   └── latency
│
├── Governance
│   ├── dataset provenance
│   ├── secret scanning
│   ├── permissions
│   ├── audit logs
│   └── promotion gates
│
└── Automation
    ├── GitHub/Linear/Jira triggers
    ├── CI failure triage
    ├── scheduled evals
    ├── model retraining jobs
    └── regression alerts
```

The missing roadmap
===================

Phase 0 — Instrumentation foundation
------------------------------------

Before more experiments:

```
- create experiment database
- create prompt versioning
- create trace schema
- create eval schema
- create human review rubric
- create cost tracking
```

Phase 1 — Agent benchmark harness
---------------------------------

```
- 20 internal coding tasks
- hidden tests
- human scoring
- Devin cloud vs Desktop vs CLI
- trace every run
```

Phase 2 — ML/LoRA benchmark harness
-----------------------------------

```
- one base model
- one dataset
- three LoRA configs
- one RAG baseline
- one eval suite
- one safety suite
```

Phase 3 — Observability dashboard
---------------------------------

```
- traces
- costs
- latency
- eval score trends
- failure taxonomy
- PR quality
```

Phase 4 — Multi-LoRA serving
----------------------------

```
- vLLM inference gateway
- dynamic adapter loading
- adapter router
- model registry
- side-by-side playground
```

Phase 5 — Safe automation
-------------------------

```
- GitHub issue → agent session
- CI failure → investigation
- eval failure → improvement task
- weekly regression report
```

The most important missing insight
==================================

The lab should not be centered on “models.”

It should be centered on **closed-loop improvement**:

```
Data
→ Model / Agent
→ Action
→ Trace
→ Evaluation
→ Human judgment
→ Failure classification
→ Better data / prompts / tools / LoRAs
→ Repeat
```

That is the real system.

Models are replaceable. Agents are replaceable. Frameworks are replaceable.

The durable asset is the lab’s ability to **measure, compare, debug, and improve AI engineering workflows**.

## Prompt:
I want you to explore every feature Devin has and find insights about how they can be used on the LAB more deeply. Also think AI as both the experiment but the scientist, with automation

## Response:
This is a great next step: instead of treating Devin as “a tool you use,” we can design the lab so Devin becomes an experimental subject, lab technician, reviewer, orchestrator, and eventually a semi-autonomous research assistant. I’ll dig across the Devin docs/features and synthesize deeper lab patterns, especially automation loops.

Thought for 13s

Yes. This is the deeper frame:

**Your LAB should not only use AI to run experiments. It should study AI as the experimental subject, use AI as the lab technician, and gradually promote AI into the role of scientist — proposing hypotheses, designing experiments, running them, analyzing failures, and improving the lab itself.**

Below is the Devin-centered version.

Part III — Devin as the LAB’s operating system
==============================================

1\. The core idea: Devin has four roles in the LAB
--------------------------------------------------

Devin can play four different roles:

```
1. Experimental subject
   You benchmark Devin, Desktop, CLI, agents, prompts, tools, and workflows.

2. Lab technician
   Devin writes code, creates test harnesses, builds dashboards, fixes CI, prepares datasets.

3. Research assistant
   Devin reads session history, PRs, failures, evals, docs, and proposes next experiments.

4. Automation scientist
   Devin reacts to triggers, runs experiments, generates insights, updates knowledge, and opens improvement PRs.
```

The important shift is this:

```
Do not just ask: “Can Devin solve this task?”

Ask:
- What context made Devin succeed?
- What context made Devin fail?
- Did Skills improve it?
- Did Knowledge mislead it?
- Did a Playbook reduce variance?
- Did a better blueprint reduce ACU cost?
- Did Desktop local work outperform cloud work?
- Did automation discover useful work without humans?
```

Devin’s own docs already point toward this feedback loop: Session Insights can analyze completed sessions, classify work, identify issues, suggest improved prompts, recommend environment/config changes, and flag useful or misleading Knowledge. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/session-insights)

2\. Feature-by-feature LAB map
==============================

A. Cloud Devin sessions
-----------------------

**What the feature is:** Cloud Devin is the autonomous software-engineering agent that can write, run, and test code. The docs describe it as suitable for Linear/Jira tickets, bug fixes, new features, internal tools, and similar tasks, with the rough guidance that tasks a human can do in around three hours are often good candidates. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/get-started/devin-intro?utm_source=chatgpt.com)

**LAB use:**

Cloud sessions become your main unit of experiment.

Each session should be treated like a scientific run:

```
SessionRun
- task_id
- repo
- prompt_version
- playbook_id
- knowledge_ids
- skills_available
- blueprint_version
- agent_mode
- max_acu_limit
- result
- PR link
- tests passed
- human score
- session insights
```

**Deep insight:**  
Cloud Devin is not just “remote coding.” It is a reproducible-ish engineering worker. If you control prompt, repo snapshot, environment, Knowledge, Skills, and acceptance criteria, you can compare agent behavior across conditions.

**Experiments:**

```
Same task, no Knowledge
Same task, with Knowledge
Same task, with Skill
Same task, with Playbook
Same task, with better blueprint
Same task, split into subtasks
Same task, delegated to multiple Devins
```

This lets you measure where reliability comes from.

B. Devin Desktop
----------------

**What the feature is:** Devin Desktop is now positioned as the command center for local and cloud agents. The docs say the Agent Command Center manages local and cloud agents in a Kanban-style view, showing what is blocked, working, or ready for review. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/agent-command-center?utm_source=chatgpt.com)

**LAB use:**

Desktop becomes your **human scientist cockpit**.

Use it for:

```
- interactive local development
- supervising multiple cloud sessions
- reviewing PRs
- organizing projects into Spaces
- comparing local versus cloud agent behavior
- running smaller experiments before cloud delegation
```

**Deep insight:**  
Desktop lets you observe the human/AI boundary. The question becomes: when should the human stay in the loop, and when should the cloud agent take over?

**Experiment:**

```
Task: add feature + tests

Mode A: human only
Mode B: Desktop local agent only
Mode C: Desktop local planning → cloud Devin implementation
Mode D: cloud Devin from raw ticket
Mode E: multiple cloud Devins in a Space

Measure:
- total human attention
- wall-clock time
- PR quality
- number of corrections
- tests passed
- reviewer confidence
```

C. Agent Command Center + Spaces
--------------------------------

**What the feature is:** Spaces group sessions, PRs, files, and context for a task or project into one view; the docs give an example where one local Cascade session prototypes UI while two cloud Devin sessions handle API changes and tests. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/spaces?utm_source=chatgpt.com)

**LAB use:**

A Space should map to an **experiment campaign**, not just a task.

Examples:

```
Space: LoRA Training Pipeline v1
- Local session: inspect dataset schema
- Cloud session 1: implement training runner
- Cloud session 2: implement eval dashboard
- Cloud session 3: add docs
- PRs: linked
- Files: pinned
- Notes: experiment hypothesis
```

**Deep insight:**  
Spaces are your bridge between “one agent did one thing” and “a team of agents worked on a research program.”

**Experiment pattern:**

```
CampaignRun
→ create Space
→ spawn agent sessions
→ collect PRs
→ review outputs
→ run evals
→ summarize learnings
→ create follow-up campaign
```

D. Devin CLI
------------

**What the feature is:** Devin CLI is a local command-line coding agent with deep cloud integration. The docs say you can install it quickly, run it inside a project with `devin`, and use it as a local agent. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/cli?utm_source=chatgpt.com)

**LAB use:**

CLI is the **terminal-native scientist assistant**.

Use it for:

```
- dataset inspection
- local eval runs
- writing scripts
- debugging training logs
- generating shell commands
- preparing handoffs to cloud sessions
```

The CLI also has `/handoff`, letting you move a task from local CLI context into a cloud Devin session. The docs list this as a dedicated cloud-handoff capability. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

**Deep insight:**  
CLI is perfect for **pre-experiment formulation**. You can think with the agent locally, refine the hypothesis, then hand off implementation.

**Workflow:**

```
1. Use CLI to explore logs/results.
2. Ask CLI: “What are plausible failure causes?”
3. Ask CLI: “Design three experiments.”
4. Pick one.
5. /handoff to cloud Devin: implement and open PR.
```

E. Devin Local Agent
--------------------

**What the feature is:** Devin Local runs inside Devin Desktop using the same agent harness as Devin CLI, operates on your local machine, and has access to local files, tools, and environment. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/devin-local?utm_source=chatgpt.com)

**LAB use:**

This is where you test **local agent embodiment**.

Cloud Devin works in an isolated VM; Devin Local works where you work. That difference matters.

**Experiment:**

```
Same task:
- Local agent with your real dev environment
- Cloud Devin with blueprint snapshot

Compare:
- setup friction
- tool availability
- privacy/safety
- reproducibility
- speed
- ability to run tests
- risk of accidental local changes
```

**Deep insight:**  
Local agents are excellent for exploration; cloud agents are better for clean delegation and reproducibility. Your LAB should test the boundary.

F. Cascade
----------

**What the feature is:** Cascade is Devin Desktop’s agentic assistant with Code/Chat modes, tool calling, voice input, checkpoints, real-time awareness, and linter integration. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/cascade/cascade?utm_source=chatgpt.com)

**LAB use:**

Cascade is your **interactive pair programmer**.

Use it for:

```
- rapid refactors
- local exploratory changes
- understanding unfamiliar code
- writing tests
- improving docs
- building the LAB UI
- debugging small failures
```

**Deep insight:**  
Cascade is not the same experimental object as cloud Devin. Cascade is human-attention-heavy. Cloud Devin is delegation-heavy. Measure them separately.

**Good study:**

```
How much does human steering improve output quality?
```

Run:

```
- Cascade with frequent steering
- Cloud Devin with one detailed prompt
- Cloud Devin with mid-session corrections
```

Then compare intervention cost versus quality.

G. Arena Mode
-------------

**What the feature is:** The docs list Arena Mode as a way to run multiple Cascade instances in parallel to explore different approaches simultaneously. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

**LAB use:**

Arena Mode is a natural **hypothesis generation engine**.

Use it to ask:

```
Approach A: minimal patch
Approach B: architectural refactor
Approach C: add abstraction + tests
Approach D: delete complexity
```

**Deep insight:**  
Arena Mode lets the LAB explore a local design space before committing to a cloud implementation.

**Workflow:**

```
1. Run 3–4 local approaches in Arena.
2. Compare diffs.
3. Ask Devin/Cascade to critique them.
4. Select the best approach.
5. Ask cloud Devin to implement the chosen approach cleanly with tests.
```

H. Worktrees
------------

**What the feature is:** Devin Desktop supports automatically setting up git worktrees for parallel Cascade tasks. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

**LAB use:**

Worktrees let you isolate parallel hypotheses:

```
worktree/a-minimal-fix
worktree/b-refactor
worktree/c-test-first
worktree/d-api-change
```

**Deep insight:**  
Worktrees turn local AI exploration into controlled branches. That is extremely useful for research because you can diff approaches directly.

I. Quick Review and Devin Review
--------------------------------

**What the features are:** Quick Review runs an agentic code review on local changes, while Devin Review can review PRs and supports PR workflow actions and Auto-Review settings. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/llms.txt)

**LAB use:**

These become your **AI peer-review layer**.

Use review in three directions:

```
AI reviews human code
AI reviews AI code
AI reviews experiment infrastructure
```

**Deep insight:**  
The best review experiment is not “does Devin comment?” It is:

```
Does AI review find real defects earlier than humans, and at what false-positive cost?
```

**Experiment design:**

```
PR set:
- 20 human PRs
- 20 Devin PRs
- 20 seeded-bug PRs

Reviewers:
- human only
- Devin Review only
- Devin first-pass + human final
- Quick Review before PR + Devin Review after PR

Metrics:
- true bugs found
- false positives
- security issues found
- review time
- merge confidence
- comments accepted
```

J. Auto-Fix
-----------

**What the feature is:** Devin Review can use Auto-Fix on Devin-authored PRs, and docs describe enabling Auto-Fix from the review sidebar or organization settings. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/work-with-devin/devin-review?utm_source=chatgpt.com)

**LAB use:**

Auto-Fix is a **closed-loop repair mechanism**.

Use it to study:

```
AI writes code
AI reviews code
AI fixes review comments
Human audits final result
```

**Deep insight:**  
This is where AI becomes both experimenter and critic. The risk is circularity: an AI reviewer may miss what an AI coder tends to miss. So your LAB needs human and test-based gates.

**Experiment:**

```
- Devin PR without Auto-Fix
- Devin PR with Auto-Fix
- Devin PR with human review only
- Devin PR with Devin Review + human review

Measure:
- number of review cycles
- defects remaining
- time to merge
- size of diff growth after fixes
```

K. Ask Devin + repository indexing
----------------------------------

**What the feature is:** Repository indexing enables Ask Devin and DeepWiki; docs list index APIs for enabling repositories/branches and checking status. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

**LAB use:**

Ask Devin is your **codebase research interface**.

Use it before implementation:

```
- map architecture
- find relevant files
- locate test patterns
- identify owners/modules
- generate implementation plan
- discover risks
```

**Deep insight:**  
Ask Devin should be tested as a **planning tool**, not only a Q&A tool.

**Experiment:**

```
Raw ticket → implementation
vs
Raw ticket → Ask Devin plan → implementation
vs
Raw ticket → Ask Devin plan → human edits plan → implementation
```

Measure whether planning improves PR correctness.

L. DeepWiki
-----------

**What the feature is:** DeepWiki gives AI-powered explanations of code symbols and codebase documentation/Q&A; public DeepWiki supports documentation and Q&A for public repositories, while full Ask Devin provides advanced code search, planning, and session creation. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/work-with-devin/deepwiki?utm_source=chatgpt.com)

**LAB use:**

DeepWiki is your **automatic lab notebook for codebases**.

Use it to:

```
- generate onboarding docs
- explain benchmark repos
- compare repo architecture before/after migration
- create architecture maps for agents
- make codebases easier for AI agents to navigate
```

**Deep insight:**  
DeepWiki can become part of the evaluation setup. Before assigning Devin a task, ask DeepWiki to generate the repository context. Then measure whether this context reduces failures.

M. Codemaps
-----------

**What the feature is:** Devin Desktop docs list Codemaps as shareable hierarchical maps of a codebase that visualize execution flow and component relationships. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

**LAB use:**

Codemaps are **context artifacts**.

Use them to create:

```
- architecture snapshots
- before/after maps
- dependency-flow visualizations
- model-readable context packs
```

**Deep insight:**  
For AI coding agents, architecture awareness is often the bottleneck. Codemaps can become inputs into prompts, playbooks, or Knowledge.

N. Fast Context and RAG context engine
--------------------------------------

**What the feature is:** Devin Desktop docs list Fast Context as a specialized subagent for retrieving relevant code up to 20x faster using SWE-grep models, and describe a RAG-based context engine with indexing, pinning, knowledge base, and retrieval. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

**LAB use:**

This is your **context-retrieval experiment track**.

Questions to test:

```
Does better retrieval improve code generation?
Does pinned context reduce hallucinated files?
Does too much context hurt?
Does Fast Context outperform manual file selection?
```

**Experiment:**

```
Same code task:
- no pinned context
- manually pinned files
- Fast Context selected files
- DeepWiki-generated context
- Ask Devin plan + pinned context
```

O. AGENTS.md
------------

**What the feature is:** Devin supports AGENTS.md files to provide context and instructions for Devin; Desktop/Cascade also supports directory-scoped AGENTS.md instructions that apply based on file location. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/llms.txt)

**LAB use:**

AGENTS.md is your **repo-local constitution**.

Use it for stable instructions:

```
- testing commands
- style rules
- security rules
- architecture constraints
- forbidden patterns
- PR expectations
- dataset handling rules
```

**Deep insight:**  
AGENTS.md is a good place for rules that should apply to every agent, not just Devin.

Example:

```
For all AI agents:
- Never modify generated files directly.
- Always add or update tests for behavior changes.
- Never use production secrets in experiments.
- For LoRA datasets, run scripts/validate_dataset.py before committing.
- For eval changes, update docs/eval_registry.md.
```

P. Knowledge
------------

**What the feature is:** Devin Knowledge stores organizational instructions and advice Devin can reference across sessions, like onboarding a new employee with team context. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

**LAB use:**

Knowledge is your **curated scientific memory**.

Store:

```
- experiment principles
- model registry rules
- dataset quality rules
- preferred eval rubrics
- known failure modes
- infrastructure conventions
- how to choose local vs cloud
- when to use LoRA vs RAG
```

**Deep insight:**  
Knowledge itself becomes experimental. Session Insights can flag useful and misleading Knowledge, letting you maintain and evaluate memory quality. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/session-insights)

**Experiment:**

```
Knowledge A:
“Always write integration tests.”

Knowledge B:
“Prefer unit tests unless behavior crosses service boundaries.”

Run same tasks and measure:
- test quality
- runtime
- correctness
- overengineering
```

Q. Skills
---------

**What the feature is:** Devin Skills are reusable procedures committed to repos as `.agents/skills/<skill-name>/SKILL.md`; Devin can suggest creating or updating skills after learning how to run, test, or deploy your app. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/skills?utm_source=chatgpt.com)

**LAB use:**

Skills are your **procedural memory**.

Create LAB skills:

```
.agents/skills/run-evals/SKILL.md
.agents/skills/prepare-lora-dataset/SKILL.md
.agents/skills/train-lora/SKILL.md
.agents/skills/compare-agent-runs/SKILL.md
.agents/skills/debug-failed-devin-session/SKILL.md
.agents/skills/promote-model-artifact/SKILL.md
.agents/skills/write-experiment-report/SKILL.md
```

**Deep insight:**  
Skills are how the LAB teaches Devin to become a better lab technician. Every repeated correction should become a Skill.

**Automation loop:**

```
Session fails
→ Session Insights identifies missing setup
→ Devin proposes Skill
→ Skill PR is reviewed
→ future sessions improve
```

R. Playbooks
------------

**What the feature is:** Playbooks are reusable prompts for common workflows; docs list API endpoints for creating, listing, updating, and deleting playbooks at org and enterprise levels. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

**LAB use:**

Playbooks are your **experiment protocols**.

Create playbooks like:

```
- Implement benchmark task
- Investigate failed eval
- Generate experiment report
- Add new LoRA recipe
- Run dataset quality audit
- Review AI-generated PR
- Improve misleading Knowledge
- Convert successful session into Skill
```

**Deep insight:**  
A Playbook is like a lab protocol: same procedure, same variables, comparable outputs.

**Example playbook: “Investigate failed eval”**

```
Goal:
Analyze one failed eval run and propose one minimal improvement.

Steps:
1. Read eval trace.
2. Identify failure category.
3. Determine whether cause is prompt, retrieval, dataset, model, or tool.
4. Propose one fix.
5. Implement fix only if scoped.
6. Run regression suite.
7. Report score delta.
```

S. Session Insights
-------------------

**What the feature is:** Session Insights analyzes completed sessions, provides metrics like ACU usage, user messages, session size and category, shows an issue timeline, suggests improved prompts, recommends action items, and reports useful/misleading Knowledge. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/session-insights)

**LAB use:**

This is the **scientific introspection engine**.

Every non-trivial Devin run should end with:

```
- generate insights
- store insights in LAB database
- label failure mode
- extract prompt improvement
- extract Knowledge/Skill/Blueprint action item
- decide whether to rerun
```

**Deep insight:**  
Session Insights transforms Devin from a black box into a measurable experimental subject.

**Meta-automation:**

```
Completed session
→ Generate Insights via API
→ Parse issue timeline
→ If environment issue: create blueprint task
→ If prompt issue: update playbook
→ If knowledge issue: update/delete Knowledge
→ If repeated failure: add benchmark case
```

T. Automations
--------------

**What the feature is:** Automations wire external events — Slack, GitHub webhooks, Linear updates, schedules, and custom webhooks — to Devin sessions that start automatically. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/automations?utm_source=chatgpt.com)

**LAB use:**

Automations are the **autonomous experiment runner**.

Use automations for:

```
GitHub issue label “lab:run”
→ start Devin session

Eval score drops
→ start investigation session

New dataset version merged
→ run evaluation session

CI fails
→ start root-cause analysis

New PR opened
→ trigger Devin Review

Weekly schedule
→ summarize lab progress

Slack message in #ai-lab
→ triage idea into experiment proposal
```

**Deep insight:**  
Automations turn the LAB into a living system. You stop manually “using” Devin and start defining conditions under which Devin acts.

U. Auto-triage
--------------

**What the feature is:** Auto-triage is a persistent Devin that monitors a Slack channel 24/7, filters incoming bug/regression/incident reports, and spawns focused sub-sessions to diagnose issues. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/auto-triage?utm_source=chatgpt.com)

**LAB use:**

Auto-triage can become the **LAB’s intake scientist**.

Instead of only triaging bugs, point it at:

```
#ai-lab-observations
#eval-failures
#model-regressions
#agent-failures
#dataset-quality
#training-incidents
```

It can classify:

```
- real bug
- flaky eval
- bad prompt
- dataset issue
- model regression
- infra failure
- duplicate observation
- follow-up experiment candidate
```

**Deep insight:**  
Auto-triage is not just support automation. It is automated anomaly detection for the lab.

V. Scheduled Sessions
---------------------

**What the feature is:** Scheduled Sessions run Devin automatically on recurring schedules or one-time dates, for repetitive tasks like daily reports, code maintenance, and routine analysis. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/scheduled-sessions?utm_source=chatgpt.com)

**LAB use:**

Scheduled Sessions are your **cron for scientific work**.

Examples:

```
Daily:
- summarize active experiments
- inspect failed runs
- check open Devin PRs

Weekly:
- run benchmark suite
- summarize cost per accepted PR
- identify stale Knowledge
- propose three new experiments

Monthly:
- regenerate architecture maps
- review security posture
- audit secrets and permissions
- archive failed adapters
```

**Deep insight:**  
Scheduling lets Devin act as the lab manager.

W. API v3
---------

**What the feature is:** The Devin API enables programmatic interaction, workflow automation, and tool-building, with service users and RBAC for secure auditable access. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/api-reference/overview?utm_source=chatgpt.com)

The docs list v3 endpoints for sessions, messages, attachments, session insights, tags, PR reviews, repository indexing, schedules, secrets, playbooks, knowledge notes, metrics, consumption, service users, audit logs, guardrail violations, blueprints, and builds. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

**LAB use:**

The API is the backbone of your **AI Lab Console**.

Build:

```
- session launcher
- benchmark runner
- automation control plane
- session insights collector
- cost dashboard
- PR quality tracker
- knowledge/playbook manager
- blueprint health monitor
- queue monitor
- audit/safety dashboard
```

**Deep insight:**  
Without the API, the LAB is a collection of manual experiments. With the API, the LAB becomes a controlled experimental platform.

X. Service users + RBAC
-----------------------

**What the feature is:** Devin’s API docs recommend service users with role-based access control for secure, auditable API access. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/api-reference/overview?utm_source=chatgpt.com)

**LAB use:**

Create different service users for different scientist roles:

```
lab-session-runner
- can create sessions
- can tag sessions
- cannot manage secrets

lab-insights-collector
- can read sessions and insights
- cannot create sessions

lab-review-bot
- can trigger PR reviews
- cannot create code sessions

lab-blueprint-manager
- can manage blueprints/builds
- cannot access repos broadly

lab-cost-auditor
- can read metrics/consumption
- cannot mutate anything
```

**Deep insight:**  
Treat Devin service users like lab instruments with calibrated permissions.

Y. Metrics, consumption, and analytics
--------------------------------------

**What the feature is:** The API index lists endpoints for daily consumption by enterprise, org, user, service user, and session; it also lists metrics for sessions, PRs, searches, active users, and usage. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

Desktop analytics APIs expose usage data including autocomplete, chat, command, Cascade metrics, lines suggested/accepted, model usage, credit consumption, and tool usage. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

**LAB use:**

This gives you **economics of AI engineering**.

Track:

```
- cost per completed task
- ACU per accepted PR
- ACU per test-passing PR
- human messages per success
- review cycles per success
- Desktop AI-written code percentage
- local assistance vs cloud delegation ratio
```

**Deep insight:**  
A lab result is incomplete if it lacks cost. A method that improves eval score by 2% but doubles ACU may not be better.

Z. Blueprints and snapshots
---------------------------

**What the feature is:** Devin declarative configuration uses YAML blueprints; builds produce snapshots that sessions boot from. The docs and API index include blueprint/build operations including creating, updating, listing, triggering builds, pinning builds, and retrieving build logs. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/onboard-devin/environment/blueprints)

**LAB use:**

Blueprints are your **reproducible lab environment**.

Create blueprints for:

```
lab-core
- Python, Node, Docker, uv, pnpm, pytest, ruff

ml-lora
- CUDA libs, PyTorch, Transformers, PEFT, TRL, bitsandbytes

frontend-lab
- Next.js, Playwright, browser tooling

agent-benchmark
- benchmark repos cloned
- test dependencies installed
- hidden tests available

security-sandbox
- no prod secrets
- restricted network
- fake credentials
```

**Deep insight:**  
Agent reliability depends on environment reproducibility. The blueprint is as important as the prompt.

AA. Secrets and site cookies
----------------------------

**What the feature is:** Devin docs include Secrets & Site Cookies for sharing credentials and letting Devin access tools. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/secrets)

**LAB use:**

Secrets enable realistic experiments, but also define the safety boundary.

Use separate secret scopes:

```
lab_fake
staging_only
read_only
training_artifacts
eval_dashboard
github_pr_only
```

**Deep insight:**  
A scientist-agent must never have more access than required for the experiment. “Can Devin do it?” is less important than “Can Devin do it safely with minimal privileges?”

AB. Integrations: GitHub, GitLab, Bitbucket, Azure DevOps
---------------------------------------------------------

**What the feature is:** Devin’s source-control integrations enable repo access, PR creation, responding to PR comments, and direct collaboration in repositories. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/integrations/gh?utm_source=chatgpt.com)

**LAB use:**

Git hosting is the **artifact ledger**.

Every experiment output should become one of:

```
- PR
- issue
- branch
- tag
- release
- discussion
- experiment report
```

**Deep insight:**  
The PR is the experimental artifact. It contains code, tests, comments, review, CI, and traceable outcome.

AC. Jira and Linear
-------------------

**What the feature is:** Jira and Linear integrations let teams assign tickets to Devin and turn them into PRs; the docs mention playbook labels and optional automation triggers. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/integrations/jira?utm_source=chatgpt.com)

**LAB use:**

Use tickets as the **experiment queue**.

Ticket template:

```
Hypothesis:
Task:
Repo:
Success criteria:
Evaluation suite:
Allowed tools:
Max budget:
Expected artifact:
Human reviewer:
```

**Deep insight:**  
A good AI-lab ticket is not just work. It is a testable hypothesis.

AD. Slack and Teams
-------------------

**What the feature is:** Devin integrates with Slack and Microsoft Teams for chat/collaboration; Automations can also use Slack triggers. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/product-guides/automations?utm_source=chatgpt.com)

**LAB use:**

Slack/Teams become the **lab notebook conversation layer**.

Channels:

```
#ai-lab-ideas
#ai-lab-runs
#ai-lab-failures
#ai-lab-costs
#ai-lab-models
#ai-lab-devin
```

Automation examples:

```
Message contains “experiment idea”
→ Devin drafts a research ticket

Message contains failed eval link
→ Devin investigates

Daily summary
→ Devin posts what changed, what failed, what to try next
```

AE. MCP
-------

**What the feature is:** Devin integrations support MCP for connecting to external tools and data sources; Devin MCP gives MCP-compatible agents/IDEs access to Devin capabilities like session management, playbooks, knowledge, and scheduling. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/integrations/overview?utm_source=chatgpt.com)

**LAB use:**

MCP is the **tool nervous system**.

Connect Devin to:

```
- experiment DB
- MLflow / Weights & Biases
- vector DB
- model registry
- eval service
- Sentry / Datadog
- GitHub
- internal docs
- dataset storage
```

**Deep insight:**  
MCP lets the scientist-agent act across the whole lab, not just code. But every tool expands the attack surface, so use scoped MCP servers.

AF. Desktop MCP + Cascade hooks
-------------------------------

**What the features are:** Desktop docs list MCP support for Cascade and Cascade Hooks for executing shell commands at key workflow points for logging, validation, security controls, and governance. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

**LAB use:**

Hooks are **local governance instrumentation**.

Examples:

```
Before agent edits:
- log prompt + context hash

After agent edits:
- run formatter
- run secret scan
- run lightweight tests
- store diff metadata

Before shell command:
- deny destructive commands
- require confirmation for network calls
```

**Deep insight:**  
Hooks make local AI work observable and enforceable.

AG. Terminal allow/deny lists and Turbo mode
--------------------------------------------

**What the feature is:** Devin Desktop Terminal supports Command mode, Cascade integration, Turbo mode for auto-execution, and allow/deny lists for command control. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/terminal?utm_source=chatgpt.com)

**LAB use:**

This is your **command safety laboratory**.

Experiment with:

```
- manual command approval
- allowlisted safe commands
- denied destructive commands
- Turbo mode for low-risk tasks
```

**Deep insight:**  
The most useful agent is not the most autonomous one; it is the most autonomous one within a safe envelope.

AH. Permissions in CLI
----------------------

**What the feature is:** CLI docs list fine-grained permission rules for what the agent can do. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

**LAB use:**

Create permission profiles:

```
observe-only
- read files
- no writes
- no shell

safe-edit
- write files
- run tests
- no network

ml-local
- run training commands
- access local data
- no secret read

cloud-handoff
- package context
- start Devin session
```

**Deep insight:**  
Permissions are experimental variables. You can measure how autonomy affects success, cost, and risk.

AI as scientist: the automation architecture
--------------------------------------------

Here is the deeper architecture I would build.

```
AI Lab Console
├── Experiment Queue
│   ├── human-created hypotheses
│   ├── Devin-created hypotheses
│   └── automation-created hypotheses
│
├── Agent Runner
│   ├── Devin Cloud
│   ├── Devin Desktop
│   ├── Devin CLI
│   ├── Cascade
│   └── third-party ACP agents
│
├── Evidence Store
│   ├── session messages
│   ├── PR diffs
│   ├── tests
│   ├── eval scores
│   ├── traces
│   ├── ACU/cost
│   └── human ratings
│
├── Scientist Loop
│   ├── generate insights
│   ├── classify failures
│   ├── propose next experiment
│   ├── update playbooks
│   ├── update skills
│   ├── update knowledge
│   └── improve blueprints
│
└── Governance
    ├── permissions
    ├── secrets
    ├── RBAC
    ├── guardrails
    ├── audit logs
    └── promotion gates
```

3\. The most important automation loops
=======================================

Loop 1: Session-to-Insight-to-Improvement
-----------------------------------------

```
Devin completes task
→ API generates Session Insights
→ LAB imports issues, category, ACU, prompt suggestions
→ Devin scientist analyzes failure
→ creates one of:
   - prompt/playbook update
   - Knowledge update
   - Skill PR
   - blueprint fix
   - benchmark case
→ rerun same task
→ compare result
```

This uses Session Insights as the empirical feedback channel. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/session-insights)

Loop 2: Eval failure to experiment
----------------------------------

```
Eval suite fails
→ GitHub issue created with logs
→ automation starts Devin
→ Devin investigates
→ opens PR with fix or report
→ CI/evals rerun
→ Session Insights generated
→ lab records delta
```

**This is AI as lab technician.**

Loop 3: Repeated failure to Skill
---------------------------------

```
3 sessions fail with same issue label
→ Devin scientist reviews traces
→ drafts SKILL.md
→ opens PR
→ future sessions use Skill
→ lab measures success improvement
```

Devin already suggests skills when it learns setup/testing/deployment procedures, so your LAB can formalize that into a promotion process. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/skills?utm_source=chatgpt.com)

Loop 4: Misleading Knowledge cleanup
------------------------------------

```
Session Insights flags misleading Knowledge
→ Devin scientist opens Knowledge audit task
→ proposes edit/delete/scope change
→ human approves
→ rerun affected benchmark tasks
```

This is powerful because memory quality becomes measurable.

Loop 5: Blueprint health loop
-----------------------------

```
Session failures mention missing dependency/tool/access
→ group by blueprint version
→ Devin opens blueprint fix PR/API update
→ trigger snapshot build
→ rerun failed sessions
```

Blueprint/build APIs make environment maintenance programmable. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

Loop 6: Multi-agent research campaign
-------------------------------------

```
Research question:
“Does LoRA rank 16 outperform rank 8 on code review style?”

Automation:
- create 4 training tasks
- create 4 eval tasks
- create 1 analysis task
- create 1 report task
- organize all in one Space
```

**This is AI as research coordinator.**

Loop 7: Auto-triage as lab intake
---------------------------------

```
#ai-lab-failures receives:
“Adapter qwen-code-review-r32 regressed on security prompts.”

Auto-triage:
- deduplicates
- checks existing runs
- spawns investigation session
- posts summary
- creates follow-up ticket
```

Auto-triage is especially interesting because it is persistent and can spawn focused sub-sessions. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/auto-triage?utm_source=chatgpt.com)

Loop 8: PR review as scientific peer review
-------------------------------------------

```
Devin opens PR
→ Devin Review reviews PR
→ human reviews PR
→ compare comments
→ label:
   - true positive
   - false positive
   - missed issue
→ feed results into review benchmark
```

4\. The LAB-specific Devin feature matrix
=========================================

| Devin feature | LAB role | Deeper use |
| --- | --- | --- |
| Cloud Devin | Technician / subject | Autonomous coding benchmark runs |
| Desktop | Human cockpit | Supervise local + cloud agents |
| Agent Command Center | Orchestrator UI | Manage campaigns as agent Kanban |
| Spaces | Campaign container | Group sessions, PRs, files, hypotheses |
| CLI | Terminal assistant | Prepare experiments, inspect logs, handoff |
| Devin Local | Local agent | Compare local vs cloud autonomy |
| Cascade | Pair scientist | Interactive code/design exploration |
| Arena Mode | Hypothesis generator | Parallel local solution search |
| Worktrees | Isolation | One branch per hypothesis |
| Ask Devin | Research assistant | Codebase planning before implementation |
| DeepWiki | Lab notebook | Auto-generated codebase docs |
| Codemaps | Context artifact | Architecture snapshots for agents |
| Fast Context | Retrieval engine | Study context selection impact |
| AGENTS.md | Repo constitution | Stable global agent rules |
| Knowledge | Scientific memory | Store validated lab practices |
| Skills | Procedures | Encode repeatable lab workflows |
| Playbooks | Protocols | Reusable experiment instructions |
| Automations | Event system | Trigger experiments from issues/evals |
| Auto-triage | Intake scientist | Detect, dedupe, classify lab anomalies |
| Scheduled Sessions | Lab cron | Daily/weekly research routines |
| Session Insights | Introspection | Failure analysis + prompt/knowledge fixes |
| Review | Peer review | AI critique of human/AI work |
| Auto-Fix | Repair loop | AI responds to review/CI feedback |
| API v3 | Control plane | Build AI Lab Console |
| MCP | Tool layer | Connect lab DB, evals, logs, ML tools |
| Secrets | Capability boundary | Controlled access for experiments |
| Blueprints | Reproducibility | Stable agent environments |
| Metrics/consumption | Economics | Cost per success / accepted PR |
| RBAC/service users | Safety | Role-scoped scientist bots |

5\. How to make AI the scientist, not just the tool
===================================================

A scientist does five things:

```
1. Observes
2. Forms hypotheses
3. Designs experiments
4. Runs experiments
5. Updates theory from evidence
```

You can map Devin to each.

Observes
--------

Inputs:

```
- session messages
- Session Insights
- PR comments
- CI failures
- eval scores
- cost metrics
- Slack reports
- model training logs
```

Devin task:

```
“Analyze the last 20 failed sessions and cluster the failure modes.”
```

Forms hypotheses
----------------

Example Devin scientist outputs:

```
Hypothesis 1:
Most failed code tasks are caused by missing test commands in prompts.

Hypothesis 2:
The LoRA eval regression is caused by synthetic examples contaminating the validation split.

Hypothesis 3:
Cloud Devin performs better when DeepWiki context is included before implementation.

Hypothesis 4:
Auto-Fix reduces review cycles but increases diff size.
```

Designs experiments
-------------------

Devin produces:

```
- experimental condition
- control condition
- variables
- metrics
- success threshold
- budget
- safety limits
```

Runs experiments
----------------

Automation starts sessions, runs evals, triggers PR review, collects traces.

Updates theory
--------------

Devin writes:

```
- experiment report
- new Knowledge
- improved Playbook
- new Skill
- benchmark case
- follow-up hypothesis
```

This is the self-improving loop.

6\. The “scientist-agent” Playbooks to create first
===================================================

Create these Playbooks early.

1\. Generate experiment proposal
--------------------------------

```
Given an observation, produce:
- hypothesis
- control
- treatment
- repo/data needed
- metrics
- risks
- expected cost
- automation plan
```

2\. Run controlled Devin benchmark
----------------------------------

```
Given a benchmark task:
- start session with specified prompt/playbook/knowledge
- avoid extra context
- record all metadata
- wait for PR/result
- trigger review/eval
- generate Session Insights
```

3\. Analyze failed session
--------------------------

```
Given session ID:
- read messages
- read insights
- classify failure
- identify root cause
- propose exactly one improvement
- decide whether improvement belongs in prompt, Knowledge, Skill, or blueprint
```

4\. Convert learning into Skill
-------------------------------

```
Given repeated successful procedure:
- draft SKILL.md
- include trigger conditions
- include exact commands
- include validation steps
- open PR
```

5\. Audit Knowledge
-------------------

```
Given Knowledge usage reports:
- identify stale/misleading items
- scope broad items
- merge duplicates
- propose edits
- rerun affected benchmark tasks
```

6\. Weekly lab scientist report
-------------------------------

```
Summarize:
- experiments completed
- strongest positive result
- strongest negative result
- repeated failure modes
- cost outliers
- proposed next experiments
- required human decisions
```

7\. The “LAB Devin OS” roadmap
==============================

Phase 1 — Manual instrumentation
--------------------------------

Start with:

```
- one benchmark repo
- one experiment database
- manual session tags
- manual human ratings
- Session Insights imported manually
- 3 Playbooks
- 3 Skills
```

Goal: learn what metadata matters.

Phase 2 — API-controlled sessions
---------------------------------

Build:

```
- session launcher
- session tagger
- session insights collector
- PR linker
- cost collector
```

Use v3 session, tag, insight, PR review, metrics, and consumption endpoints from the Devin API index. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/llms.txt)

Phase 3 — Automated experiment queue
------------------------------------

Add:

```
- GitHub/Linear issue → Devin session
- eval failure → Devin investigation
- weekly schedule → report
- Slack lab observation → triage
```

This uses Automations and Scheduled Sessions. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/product-guides/automations?utm_source=chatgpt.com)

Phase 4 — Self-improving memory/procedure loop
----------------------------------------------

Add:

```
- Knowledge usage analysis
- Skill suggestion PRs
- Playbook refinement PRs
- blueprint action-item tracking
```

Session Insights explicitly supports improved prompts, action items, and Knowledge usage analysis, making it the obvious feedback source. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/session-insights)

Phase 5 — Scientist-agent mode
------------------------------

Add a persistent research assistant:

```
Daily:
- read new runs
- cluster failures
- create experiment proposals

Weekly:
- pick top 3 hypotheses
- launch approved experiments
- generate research memo

Monthly:
- recommend changes to lab architecture
- archive unhelpful adapters/playbooks
- update benchmark suite
```

8\. The deepest insight
=======================

The usual mistake is to use Devin like this:

```
Human has task → Devin writes code → human reviews
```

Your LAB should use Devin like this:

```
Observation
→ Hypothesis
→ Experiment design
→ Agent run
→ PR/eval/test evidence
→ Session Insights
→ Failure taxonomy
→ Skill/Knowledge/Playbook/Blueprint update
→ Rerun
→ Theory update
```

That is the real unlock.

**Devin becomes both the microscope and the organism under the microscope.** You observe it, improve its environment, encode its learnings, let it critique its own sessions, and gradually automate more of the scientific loop — while humans keep control over safety, promotion, and interpretation.

## Prompt:
It has connections with basically every big player of AI and internet and also the Desktop version is a VS Code fork with all the years of extension ecosystem. What are the possibilities? Search the web first

## Response:
Exactly — this changes the scope from “Devin as one coding agent” to “Devin Desktop as an AI-native IDE substrate plus cloud-agent control plane.” I’ll verify the current docs/features first, then map the possibility space around integrations, extensions, MCP, local/cloud agents, and internet workflows.

Thought for 7s

Yes — this makes the possibility space **much bigger than “Devin writes code.”** The real opportunity is that Devin is becoming a **multi-agent IDE + cloud-agent orchestration layer + internet/MCP integration hub**.

A key fact: Devin Desktop is a **VS Code fork / VS Code-like IDE surface** that uses the **Open VSX Registry** for extensions. The docs explicitly mention GitLens, GitHub PRs, GitLab Workflow, Mermaid preview, language tooling, keybindings, and many other extensions; the full classic editor, extensions, keybindings, workflows, and LSP experience remains accessible inside Devin Desktop. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai+1](https://docs.devin.ai/desktop/recommended-plugins)

That means the LAB can be much more ambitious.

The big possibility
===================

Devin Desktop can become your **AI laboratory cockpit**:

```
VS Code ecosystem
+ Devin cloud agents
+ local agents
+ third-party agents
+ MCP tools
+ repo indexing
+ PR review
+ automations
+ Slack/Jira/Linear/GitHub
+ internet/API/database/log integrations
= AI-native engineering lab
```

The breakthrough is not one agent. It is the **composition layer**.

You can have:

```
Human scientist
→ Devin Desktop cockpit
→ multiple local/cloud/third-party agents
→ tools via MCP
→ code/test/eval infrastructure
→ web platform
→ automated experiment loops
```

1\. Devin Desktop as an AI-native VS Code platform
==================================================

Because Devin Desktop inherits the VS Code-style extension model, your LAB can use the existing developer ecosystem instead of rebuilding basic tooling.

That means immediate support for:

```
Languages:
- Python
- TypeScript / JavaScript
- Java
- C#
- C++
- Rust
- Go
- SQL
- notebooks, via extensions where available

Engineering:
- GitLens
- GitHub PR management
- GitLab Workflow
- Mermaid diagrams
- language servers
- debuggers
- formatters
- linters
- test runners
- Docker / Dev Containers
- SSH / remote development
```

The docs also mention advanced Desktop support for SSH, Dev Containers, WSL beta, extension marketplace settings, diff zones, and agent access controls around ignored files. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/advanced)

**LAB insight:**  
This means Devin Desktop is not just an editor. It is a **unified experimental bench** where code, agents, extensions, terminals, notebooks, diagrams, PRs, and cloud workers can live in one place.

Possibilities:

```
- Build ML pipelines in Python.
- Run LoRA experiments.
- Debug web apps.
- Review Devin-generated PRs.
- Use GitLens to inspect repo history.
- Use Mermaid to generate architecture diagrams.
- Use Dev Containers for reproducible lab environments.
- Use SSH/remote windows for GPU machines.
- Use language extensions for serious multi-language work.
```

2\. Devin Desktop as a multi-agent command center
=================================================

The Agent Command Center is huge. Devin describes it as a Kanban-style surface for managing **local agents and cloud agents** in one place; Spaces group sessions, PRs, files, and context for a task or project. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/agent-command-center)

This gives you a concrete architecture for the LAB:

```
Space: LoRA Evaluation Platform
├── Local agent: design schema
├── Local agent: inspect failing tests
├── Cloud Devin: implement training job API
├── Cloud Devin: add model registry page
├── Cloud Devin: write docs
├── PRs
├── pinned files
├── experiment notes
└── human review
```

**LAB insight:**  
A Space can be your **experiment campaign object**.

Instead of “one chat per task,” you can run:

```
Campaign:
- hypothesis
- sub-agents
- PRs
- evals
- datasets
- model artifacts
- final report
```

3\. Devin as local + cloud split brain
======================================

Devin in Desktop lets you plan locally with Cascade and then send work to cloud Devin for implementation. Cloud Devin runs on its own VM with desktop, browser, and computer use, and can keep working after your laptop is closed. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/devin)

That creates a beautiful division:

```
Local / Desktop:
- exploration
- thinking
- debugging
- design
- small edits
- dataset inspection
- reviewing results

Cloud Devin:
- longer implementation
- PR creation
- CI iteration
- browser workflows
- repetitive refactors
- test writing
- autonomous repair
```

**LAB workflow:**

```
1. Use local agent to explore a model/eval failure.
2. Ask it to propose 3 possible fixes.
3. Select one.
4. Send to cloud Devin.
5. Cloud Devin implements, tests, opens PR.
6. Devin Review reviews.
7. Session Insights summarizes failure/success.
8. LAB records the result.
```

This is AI as **scientist + technician**.

4\. Third-party agents inside Devin Desktop
===========================================

This is one of the biggest possibilities.

Devin Desktop supports **Agent Client Protocol**, or ACP. The docs say ACP is an open protocol that lets third-party coding agents run inside Devin Desktop’s Agent Command Center, similar in spirit to how LSP standardized language server integration. The examples listed include OpenAI Codex CLI, Anthropic Claude Agent, OpenCode, JetBrains Junie, and Google Gemini CLI. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/acp)

This means your LAB can compare agent species in the same cockpit:

```
- Devin Cloud
- Devin Local
- Cascade
- OpenAI Codex CLI
- Claude Agent
- Gemini CLI
- OpenCode
- Junie
- your own custom agent
```

**This is massive for experimentation.**

You can create controlled benchmarks:

```
Same repo
Same task
Same prompt
Same tools
Same eval suite
Different agent
```

And measure:

```
- success rate
- test pass rate
- PR quality
- hallucinated files
- number of tool calls
- human interventions
- cost
- latency
- security behavior
- ability to recover from failures
```

**LAB insight:**  
Devin Desktop can become the **arena where AI coding agents are compared scientifically**.

5\. Build your own custom agent
===============================

The ACP docs also describe how to build a custom agent. At minimum, a custom ACP agent implements methods such as initialize, session/new, session/prompt, and session/cancel; it can stream messages, show tool calls, request permission, and expose plans in the Devin Desktop UI. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/acp-custom)

This opens a deep possibility:

```
Build your own LAB Scientist Agent.
```

Not just a coding agent — a research agent.

It could specialize in:

```
- reading eval results
- designing LoRA experiments
- selecting benchmark tasks
- generating experiment reports
- comparing Devin vs Claude vs Codex vs Gemini
- writing dataset-quality audits
- proposing next hypotheses
```

Inside Devin Desktop, it could sit next to Devin and other agents.

Architecture:

```
Devin Desktop
├── Devin Cloud: implementation worker
├── Claude Agent: code reasoning comparison
├── Codex CLI: coding comparison
├── Gemini CLI: alternative agent
├── LAB Scientist Agent: experiment designer
└── LAB Auditor Agent: safety/cost/eval reviewer
```

That is a very powerful system.

6\. MCP turns Devin into an internet/tool operator
==================================================

Devin integrations work through native integrations, secrets, and MCP. The docs say MCP connects Devin to hundreds of external tools and data sources, including monitoring, databases, documentation systems, and more. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/integrations/overview)

Devin’s MCP examples include:

```
- Sentry
- Datadog
- Vercel logs
- SonarQube
- CircleCI
- Jam
- Linear
- Notion
- Google Docs through Zapier
- Airtable
- Stripe
- HubSpot
- databases
- Figma
```

The docs explicitly mention using Devin to dig through Sentry, Datadog, Vercel logs, SonarQube, CircleCI, and Jam issues; bulk-create Linear tickets, Notion docs, and Google Docs; and interact with Airtable, Stripe, and HubSpot. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/work-with-devin/mcp)

**LAB insight:**  
MCP lets Devin operate not only on code, but on the entire internet/software-company surface.

Possibilities:

```
Incident science:
- Pull Sentry errors.
- Inspect Datadog traces.
- Correlate deploys with failures.
- Open PRs with fixes.

Product science:
- Read Figma designs.
- Comment on design mismatches.
- Create implementation tickets.
- Generate frontend tasks.

Data science:
- Query Postgres or warehouse data.
- Run analyses from Slack.
- Generate reports.
- Create charts or dashboards.

Ops science:
- Inspect CI failures.
- Read CircleCI logs.
- Find flaky tests.
- Create fix PRs.

Business systems:
- Read HubSpot/Stripe/Airtable records.
- Generate internal docs.
- Create Linear/Jira tickets.
- Draft customer-impact summaries.
```

7\. Cascade MCP + admin controls
================================

Cascade itself can connect to MCP servers using stdio, HTTP, and SSE transports, with admin controls for Teams/Enterprise. The docs say MCP lets Cascade access custom tools like GitHub, databases, and APIs, and that MCP servers can be added through the marketplace or manually via config. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/cascade/mcp)

**LAB insight:**  
This lets local Desktop agents access your custom LAB tools:

```
Custom MCP servers:
- lab-experiments-mcp
- eval-results-mcp
- model-registry-mcp
- dataset-catalog-mcp
- vector-search-mcp
- github-benchmark-mcp
- mlflow-mcp
- gpu-jobs-mcp
- secrets-safe-mcp
```

Then a local agent can ask:

```
“Show me the last 10 LoRA runs where eval score improved but safety regressed.”
```

or:

```
“Launch the r=16 QLoRA experiment on dataset v42, then create a Devin session to implement the dashboard update.”
```

8\. Devin MCP means other agents can use Devin
==============================================

The official Devin MCP server gives MCP-compatible agents and IDEs access to Devin platform capabilities, including session management, playbooks, knowledge, and scheduling. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/work-with-devin/devin-mcp?utm_source=chatgpt.com)

This reverses the relationship.

Not only can Devin use external tools — **other agents can use Devin as a tool**.

Example:

```
Claude Agent
→ calls Devin MCP
→ starts Devin Cloud session
→ monitors result
→ asks Devin to run playbook
→ collects PR
```

or:

```
LAB Scientist Agent
→ uses Devin MCP
→ launches 5 cloud Devin sessions
→ tags them
→ collects insights
→ writes experiment report
```

**LAB insight:**  
Devin can become an execution backend for a higher-level scientist agent.

9\. Native SDLC integrations become experimental sensors
========================================================

Devin natively integrates with source control, communication, and project-management platforms. The docs list GitHub, GitLab, Bitbucket, Azure DevOps, Slack, Teams, Jira, and Linear. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/integrations/overview)

For the LAB:

```
GitHub/GitLab:
- PR artifacts
- code diffs
- CI status
- review comments
- issue labels

Jira/Linear:
- experiment queue
- task state machine
- benchmark task bank
- hypothesis tickets

Slack/Teams:
- live lab notebook
- human observations
- automation triggers
- reports
```

**The big move:**  
Use these tools not as “integrations,” but as **measurement instruments**.

Every PR, issue, Slack thread, CI failure, and review comment becomes lab data.

10\. Automations: AI as lab operator
====================================

Devin Automations let Slack messages, GitHub webhooks, Linear updates, schedules, and custom webhooks trigger Devin sessions automatically. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/product-guides/automations?utm_source=chatgpt.com)

This is where AI becomes the lab operator.

Possible automations:

```
GitHub issue labeled "ai-lab:run"
→ start Devin benchmark session

PR opened by agent
→ trigger Devin Review
→ request human review
→ store review delta

Eval score drops below threshold
→ start investigation session

New dataset version merged
→ run eval suite
→ summarize results

Slack message with "experiment idea"
→ Devin drafts a hypothesis ticket

Training job fails
→ Devin inspects logs
→ opens fix PR

Weekly schedule
→ Devin writes lab memo
```

**LAB insight:**  
This is the path from “using AI” to **automated science**.

11\. Workflows and Skills: protocols for repeatable science
===========================================================

Cascade Workflows are reusable markdown-defined procedures invoked manually with slash commands. The docs say they can be used for PR review, deployment, testing, and formatting; workflows are manual-only, while Skills are better when you want the agent to pick up a procedure automatically. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/cascade/workflows)

For the LAB:

```
Workflows = manual experimental protocols
Skills = automatic procedural memory
Playbooks = cloud-session task recipes
Knowledge = persistent scientific memory
AGENTS.md = repo constitution
Blueprints = reproducible lab environment
```

Create workflows like:

```
/run-eval-comparison
/investigate-agent-failure
/prepare-lora-dataset
/write-experiment-report
/review-agent-pr
/promote-adapter
/audit-dataset
```

Create skills like:

```
- train-lora
- evaluate-rag-pipeline
- debug-ci-failure
- inspect-datadog-incident
- run-security-eval
- compare-agent-runs
- update-model-registry
```

**LAB insight:**  
You are not just prompting agents. You are building **scientific method as executable agent memory**.

12\. Devin Review + Auto-Fix as peer-review automation
======================================================

Devin Review can review PRs, and Auto-Fix can help address review comments on Devin-authored PRs. In the LAB, this becomes a peer-review loop:

```
Agent writes code
→ AI reviews code
→ AI fixes review comments
→ human audits
→ evals run
→ result stored
```

Possibilities:

```
- Compare AI review vs human review.
- Measure false positives.
- Measure real bugs found.
- Use seeded-bug PRs.
- Score review quality by category.
- Run review on LoRA-generated code.
- Use review comments as training data.
```

**LAB insight:**  
AI review is not just for productivity. It is an experimental instrument for evaluating agent-generated code.

13\. Internet + browser workflows
=================================

Cloud Devin sessions run on their own VM with browser and desktop capability. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/devin)

That means experiments can include real web workflows:

```
- reproduce browser bugs
- inspect deployed apps
- compare implementation to Figma
- test admin dashboards
- use external SaaS staging tools
- gather docs from vendor portals
- validate OAuth flows
- create docs/pages/tickets
```

For ML/LoRA LAB:

```
- open experiment dashboards
- inspect model registry UI
- verify inference playground
- compare outputs visually
- test dataset upload flows
- validate reports rendered in browser
```

**LAB insight:**  
This matters because many real engineering tasks are not pure code. They require moving between IDE, terminal, browser, logs, docs, tickets, and PRs.

14\. Open VSX + extensions: the hidden superpower
=================================================

The VS Code extension ecosystem gives you “free” laboratory instruments.

Use extensions for:

```
ML/Data:
- Python tooling
- Jupyter/notebook support where available
- CSV/Parquet viewers
- SQL clients
- Docker / Dev Containers

Code quality:
- ESLint
- Prettier
- Ruff
- Pyright
- Pylance-like alternatives where available
- test runners
- coverage viewers

Architecture:
- Mermaid preview
- PlantUML alternatives
- dependency graph tools
- Markdown previews

Git:
- GitLens
- GitHub PRs
- GitLab Workflow

Infra:
- Kubernetes tools
- Terraform tooling
- YAML/JSON schema validation
- Docker tooling
```

**LAB insight:**  
Extensions let you create a powerful hybrid: traditional deterministic tools plus AI agents. That is much better than pure AI.

The winning pattern:

```
AI proposes.
Extensions visualize.
Linters constrain.
Tests verify.
Git records.
Humans decide.
```

15\. Remote/GPU development
===========================

Because Devin Desktop has advanced support for SSH, Dev Containers, and WSL beta, it can plug into serious ML infrastructure. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/advanced)

Possibilities:

```
Local laptop:
- Devin Desktop cockpit

Remote GPU box:
- LoRA training
- eval jobs
- vLLM server
- dataset processing

Cloud Devin:
- code changes
- dashboard implementation
- CI/debugging

MCP:
- job launcher
- logs
- model registry
- experiment database
```

A concrete setup:

```
Devin Desktop
→ Remote SSH to GPU server
→ local agent inspects training logs
→ cloud Devin implements code changes
→ eval automation launches jobs
→ dashboard shows results
```

16\. AI as experiment and scientist
===================================

This is the deepest architecture.

You can classify AI roles:

```
AI as subject:
- Benchmark Devin/Codex/Claude/Gemini/OpenCode.

AI as instrument:
- Use agents to inspect logs, write code, run evals.

AI as technician:
- Run predefined workflows and playbooks.

AI as peer reviewer:
- Review PRs, specs, datasets, eval results.

AI as scientist:
- Generate hypotheses, design experiments, interpret results.

AI as lab manager:
- Schedule weekly reviews, track costs, detect regressions.
```

The scientist loop:

```
Observation:
“Devin fails more often on tasks without existing tests.”

Hypothesis:
“Adding a repo-specific test Skill improves success rate by 25%.”

Experiment:
Run 20 tasks with and without the Skill.

Automation:
Start sessions, collect PRs, run evals, generate insights.

Conclusion:
Skill improved success but increased runtime.

Action:
Update playbook: use Skill only for medium/high-risk tasks.
```

17\. What you can build: the AI Lab Console
===========================================

I would build a web platform around Devin and Devin Desktop.

Core modules:

```
1. Agent Arena
- launch Devin, Codex, Claude, Gemini, OpenCode
- same task, same repo, same eval
- compare outputs

2. Experiment Queue
- hypotheses
- task specs
- variables
- budget
- status

3. Session Observatory
- Devin sessions
- ACP sessions
- local sessions
- PRs
- traces
- cost
- human interventions

4. Model Lab
- datasets
- LoRA adapters
- eval suites
- training runs
- inference playground

5. Tool Hub
- MCP servers
- permissions
- secrets
- extension profiles
- blueprints

6. Knowledge/Skill Lab
- Knowledge items
- Skills
- Playbooks
- Workflows
- AGENTS.md templates
- effectiveness metrics

7. Scientific Reports
- weekly findings
- failure clusters
- cost per success
- model/agent rankings
- recommended next experiments
```

18\. Killer experiments enabled by this ecosystem
=================================================

Experiment 1: Agent Olympics
----------------------------

```
Task bank:
- 50 bug fixes
- 50 feature tasks
- 25 refactors
- 25 test-writing tasks
- 10 ambiguous specs

Agents:
- Devin Cloud
- Devin Local
- Cascade
- Codex CLI
- Claude Agent
- Gemini CLI
- OpenCode
- custom LAB agent

Metrics:
- success
- test pass
- diff quality
- cost
- time
- interventions
- review score
```

ACP makes this especially attractive because third-party agents can be plugged into the same Desktop command center. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/desktop/acp)

Experiment 2: Extension-assisted agents
---------------------------------------

Compare:

```
Agent with minimal editor
vs
Agent with full language tooling/extensions
vs
Agent with Dev Container
vs
Agent with MCP + extensions
```

Question:

```
Do traditional IDE tools reduce agent mistakes?
```

Experiment 3: MCP tool-risk frontier
------------------------------------

Give agents increasing tool access:

```
Level 0: code only
Level 1: code + GitHub
Level 2: code + CI logs
Level 3: code + Sentry/Datadog
Level 4: code + database read-only
Level 5: code + ticketing/docs/write tools
```

Measure:

```
- success improvement
- cost increase
- security risk
- wrong-tool usage
- human trust
```

Experiment 4: Scientist-agent loop
----------------------------------

Let a custom ACP scientist agent:

```
- read last week’s Devin sessions
- cluster failures
- propose 5 hypotheses
- create Linear tickets
- trigger Devin sessions
- collect results
- write report
```

Then human reviews the scientist.

Experiment 5: Desktop vs cloud vs hybrid
----------------------------------------

```
Mode A: local Cascade only
Mode B: cloud Devin only
Mode C: local planning → cloud execution
Mode D: third-party local agent → Devin cloud execution
Mode E: multi-agent Space
```

This can reveal the best human/AI operating model.

Experiment 6: Internet-connected debugging
------------------------------------------

Use MCP + cloud browser:

```
Sentry issue
→ Datadog traces
→ GitHub code
→ reproduce locally
→ patch
→ PR
→ CI
→ Slack summary
```

The docs explicitly highlight use cases around Sentry, Datadog, Linear/Zapier, and Figma. [![](https://www.google.com/s2/favicons?domain=https://docs.devin.ai&sz=128)docs.devin.ai](https://docs.devin.ai/use-cases/tutorials/mcp-use-cases)

19\. The big strategic possibilities
====================================

A. AI-native engineering firm
-----------------------------

Your LAB becomes a prototype for how a future engineering org works:

```
Humans:
- goals
- judgment
- architecture
- ethics
- final approval

Agents:
- implementation
- exploration
- review
- maintenance
- data analysis
- docs
- testing
- incident triage
```

B. AI benchmark company
-----------------------

You can build private benchmarks for:

```
- coding agents
- repo understanding
- LoRA models
- RAG systems
- tool-using agents
- PR reviewers
- spec critics
```

C. Agent orchestration platform
-------------------------------

Using Devin API/MCP/ACP, you can build a platform that routes work to the best agent:

```
Small local code edit → Cascade
Deep repo PR → Devin Cloud
Spec critique → Claude
CLI refactor → Codex
Large context research → Gemini
Open-source lightweight task → OpenCode
Custom lab task → your ACP agent
```

D. Self-improving software factory
----------------------------------

Automated loop:

```
Issues / logs / eval failures
→ AI triage
→ AI experiments
→ AI implementation
→ AI review
→ tests/evals
→ human approval
→ memory/skill update
```

E. AI scientist for ML/LoRA
---------------------------

Your custom scientist agent can control:

```
- dataset creation
- LoRA sweeps
- evals
- reports
- adapter promotion
- failure analysis
```

And use Devin as an implementation backend.

20\. My strongest recommendation
================================

Do not build “a Devin wrapper.”

Build a **LAB OS** where Devin Desktop is the cockpit and Devin Cloud is one of the execution engines.

The architecture should be:

```
Devin Desktop
= cockpit + editor + extensions + local agents + third-party agents

Devin Cloud
= autonomous implementation worker

MCP
= tool/internet/data connectivity

ACP
= plug-in interface for many agents

Open VSX
= mature developer tooling ecosystem

Automations
= event-driven lab operations

Your web platform
= experiment memory, metrics, governance, reporting
```

The most exciting possibility is this:

```
A human asks a research question.
A scientist agent designs experiments.
Devin launches implementation sessions.
Other agents provide alternative solutions.
MCP tools collect evidence from code, logs, tickets, databases, and docs.
The LAB evaluates results.
AI writes the report.
Human promotes the winning method.
Skills, Knowledge, Playbooks, and Workflows are updated.
The system gets better.
```

That is no longer just an IDE.

That is an **AI-native research and engineering operating system**.

## Prompt:
Make the plan - in a perfect way an LLM will understand more naturaly how to build this AI-native research and engineering operating system

## Response:
Love this. I’ll shape it as an **LLM-native build specification**: clear goals, components, data models, workflows, milestones, and ready-to-delegate task packets that Devin or another coding agent could execute.

Thought for 14s

AI-Native Research & Engineering OS
===================================

LLM-Native Build Plan
---------------------

Use this as the master specification for Devin, Claude, Codex, Gemini, or any coding agent. The goal is to make the system obvious to an LLM: clear objects, clear loops, clear responsibilities, clear acceptance criteria.

* * *

0\. Master prompt for an AI builder
===================================

```
You are building an AI-native research and engineering operating system.

The system is a web platform plus an IDE/agent workflow layer. It manages experiments where AI systems are both:

1. the subject being studied,
2. the tool used to run experiments,
3. the technician that implements changes,
4. the reviewer that evaluates work,
5. the scientist that proposes new hypotheses.

The platform must track every experiment from hypothesis to result.

The core loop is:

Observation
→ Hypothesis
→ Experiment Design
→ Agent Run
→ Code / Model / Data Artifact
→ Evaluation
→ Human Review
→ Failure Analysis
→ Improvement Proposal
→ Skill / Prompt / Dataset / Blueprint / Tool Update
→ Rerun

Build the system incrementally. Start with the smallest useful vertical slice:

A human creates an experiment.
The system launches or records an agent run.
The run produces an artifact.
The artifact is evaluated.
A human reviews it.
The system stores the result.
The system generates the next recommended experiment.

Optimize for traceability, reproducibility, and comparison.

Every entity must have:
- stable ID
- owner
- status
- timestamps
- source/provenance
- links to evidence
- evaluation result where applicable

Do not build a generic chat app.
Do not build a generic MLOps app.
Do not build a generic task tracker.

Build an operating system for AI-assisted research and engineering.
```

* * *

1\. North Star
==============

The system should answer one question better than any existing tool:

```
What actually improves AI engineering performance?
```

Examples:

```
Does Devin perform better with a Skill?
Does a better prompt reduce failures?
Does RAG beat LoRA for this task?
Does LoRA + RAG beat both?
Does a local agent outperform a cloud agent?
Does Devin Review catch real bugs?
Does Auto-Fix reduce review cycles?
Does better environment setup reduce cost?
Does a custom scientist agent propose useful experiments?
```

The platform exists to make these questions measurable.

* * *

2\. Name the system
===================

Working name:

```
LAB OS
```

Long name:

```
AI-Native Research and Engineering Operating System
```

Internal acronym:

```
ARES
```

The name does not matter. The model matters.

* * *

3\. Core mental model
=====================

The system has five layers.

```
1. Research Layer
   hypotheses, experiments, protocols, findings

2. Agent Layer
   Devin, Devin Desktop, Devin CLI, Cascade, Codex, Claude, Gemini, custom agents

3. Engineering Layer
   repos, issues, PRs, CI, tests, code review, deployments

4. ML Layer
   datasets, LoRA adapters, models, evals, inference, RAG

5. Governance Layer
   permissions, secrets, cost, audit logs, human approval, safety gates
```

The LAB OS should not hide these layers. It should make them visible and composable.

* * *

4\. The central loop
====================

Everything in the product revolves around this loop:

```
Observation
→ Hypothesis
→ Experiment
→ Run
→ Artifact
→ Evaluation
→ Review
→ Insight
→ Improvement
→ Rerun
```

Each stage should be a first-class concept.

Example
-------

```
Observation:
Devin often fails when the repo test command is not obvious.

Hypothesis:
Adding a repo-specific Skill for running tests will increase task success rate.

Experiment:
Run 20 benchmark tasks without the Skill and 20 with the Skill.

Runs:
Launch Devin sessions for each condition.

Artifacts:
PRs, diffs, tests, logs, Session Insights.

Evaluation:
Tests pass, PR quality score, human review score, cost.

Insight:
Skill improved success rate from 45% to 70%, but increased runtime.

Improvement:
Use the Skill only for medium/high-risk tasks.

Rerun:
Test revised Playbook on another benchmark set.
```

* * *

5\. Primary user roles
======================

Human Scientist
---------------

The human defines goals, approves experiments, reviews results, and controls promotion.

The human asks:

```
What should we test next?
What actually improved?
What failed and why?
What should become a Skill, Playbook, or Knowledge item?
```

AI Scientist
------------

The AI Scientist proposes hypotheses, designs experiments, analyzes failures, and writes reports.

It should not silently modify production systems.

It can recommend:

```
new experiments
new benchmark tasks
prompt improvements
Skill updates
Knowledge cleanup
dataset fixes
LoRA sweeps
agent comparisons
environment fixes
```

AI Technician
-------------

The AI Technician implements scoped work.

Examples:

```
build a dashboard page
add an eval runner
fix a failing test
create a dataset validator
implement a LoRA training recipe
open a PR
```

Cloud Devin is excellent for this role.

AI Reviewer
-----------

The AI Reviewer reviews PRs, specs, datasets, prompts, eval outputs, and experiment reports.

It produces structured review findings.

AI Lab Manager
--------------

The AI Lab Manager runs scheduled summaries, tracks failures, watches costs, and creates follow-up tasks.

* * *

6\. Core product objects
========================

The system should be object-oriented at the product level.

6.1 Project
-----------

A project is a research domain.

Examples:

```
Devin Cloud Benchmark
LoRA Code Review Adapter
LogLine DSL Assistant
RAG vs LoRA Study
AI Review Quality
Agent Tool Safety
```

Fields:

```
Project
- id
- name
- description
- owner
- status
- repo_links
- default_eval_suites
- default_agent_profiles
- created_at
- updated_at
```

* * *

6.2 Observation
---------------

An observation is something noticed.

Examples:

```
Devin failed because the test command was unknown.
LoRA r=32 improved style but hurt safety.
Claude gave better spec critique than Devin.
RAG retrieved stale docs.
Auto-Fix increased diff size.
```

Fields:

```
Observation
- id
- project_id
- title
- description
- source_type
- source_link
- severity
- confidence
- tags
- created_by
- created_at
```

* * *

6.3 Hypothesis
--------------

A hypothesis is a testable claim.

Good hypothesis:

```
Adding a repo-specific run-tests Skill will improve Devin task success rate by at least 20% on benchmark tasks.
```

Bad hypothesis:

```
Skills are good.
```

Fields:

```
Hypothesis
- id
- project_id
- observation_id
- statement
- expected_effect
- metric_to_move
- minimum_success_threshold
- risk_level
- status
- created_by
- created_at
```

* * *

6.4 Experiment
--------------

An experiment tests a hypothesis.

Fields:

```
Experiment
- id
- project_id
- hypothesis_id
- name
- description
- control_condition
- treatment_condition
- variables
- metrics
- success_criteria
- budget_limit
- safety_constraints
- status
- protocol_id
- created_by
- approved_by
- created_at
```

* * *

6.5 Protocol
------------

A protocol is a repeatable procedure.

Examples:

```
Run Devin benchmark task
Compare two LoRA adapters
Analyze failed session
Review AI-generated PR
Audit dataset quality
```

Fields:

```
Protocol
- id
- name
- version
- steps
- required_inputs
- expected_outputs
- allowed_tools
- safety_rules
- eval_suite_id
- owner
```

A protocol can become:

```
Devin Playbook
Cascade Workflow
AGENTS.md section
Skill
Automation template
```

* * *

6.6 Run
-------

A run is one execution of an experiment.

Fields:

```
Run
- id
- experiment_id
- condition_name
- agent_profile_id
- model_profile_id
- prompt_version_id
- repo_snapshot
- dataset_version_id
- environment_version_id
- status
- started_at
- completed_at
- cost
- latency
- output_artifact_ids
- trace_id
- failure_labels
```

A run can be:

```
Devin session
Desktop agent session
CLI run
LoRA training job
RAG eval run
manual human baseline
custom script execution
```

* * *

6.7 Artifact
------------

An artifact is anything produced.

Examples:

```
PR
branch
diff
model adapter
dataset
eval report
experiment report
prompt
Skill
Playbook
Knowledge item
blueprint
trace
```

Fields:

```
Artifact
- id
- type
- name
- uri
- version
- source_run_id
- checksum
- status
- metadata
- created_at
```

* * *

6.8 Evaluation
--------------

An evaluation scores a run or artifact.

Fields:

```
Evaluation
- id
- run_id
- eval_suite_id
- score
- pass_fail
- metric_breakdown
- evaluator_type
- evaluator_agent
- human_reviewer_id
- notes
- created_at
```

Evaluator types:

```
automated_test
LLM_judge
human_review
CI_result
security_scan
cost_threshold
latency_threshold
```

* * *

6.9 Insight
-----------

An insight is a conclusion derived from evidence.

Fields:

```
Insight
- id
- project_id
- experiment_id
- summary
- evidence_links
- confidence
- recommendation
- created_by
- approved_by
- created_at
```

* * *

6.10 Improvement
----------------

An improvement is an actionable change.

Types:

```
prompt_update
skill_update
playbook_update
knowledge_update
dataset_fix
blueprint_fix
tool_permission_change
agent_profile_change
eval_suite_change
code_change
model_training_change
```

Fields:

```
Improvement
- id
- source_insight_id
- type
- title
- description
- target_artifact
- status
- owner
- PR_link
- expected_impact
- created_at
```

* * *

7\. Agent profiles
==================

Do not treat all AI as one thing.

Create explicit agent profiles.

```
AgentProfile
- id
- name
- agent_type
- provider
- execution_surface
- permissions
- tools
- default_prompt
- default_playbook
- cost_model
- risk_level
```

Examples:

```
devin-cloud-standard
devin-cloud-high-autonomy
devin-desktop-local
cascade-interactive
devin-cli-local
codex-cli
claude-agent
gemini-cli
custom-lab-scientist
custom-lab-reviewer
```

This lets the system compare agents fairly.

* * *

8\. Model profiles
==================

For ML and LoRA experiments, model profiles are separate from agent profiles.

```
ModelProfile
- id
- provider
- model_name
- base_model
- adapter_id
- quantization
- context_length
- serving_backend
- cost_per_token
- latency_profile
- safety_profile
- license
```

Examples:

```
qwen-coder-base
qwen-coder-lora-code-review-r16
llama-qlora-logline-v3
gpt-frontier-evaluator
local-vllm-test-writer
```

* * *

9\. Prompt versions
===================

Prompts are versioned artifacts.

```
PromptVersion
- id
- name
- version
- task_type
- system_prompt
- user_template
- variables
- output_schema
- changelog
- eval_suite_id
- status
```

Prompt rule:

```
Never change a prompt silently.
Every prompt change must be versioned and compared.
```

* * *

10\. Dataset versions
=====================

Datasets must be governed.

```
DatasetVersion
- id
- dataset_id
- version
- source
- license
- synthetic_ratio
- human_verified_ratio
- pii_scan_status
- secret_scan_status
- dedupe_status
- train_split_uri
- validation_split_uri
- test_split_uri
- quality_score
- created_at
```

Dataset rule:

```
No dataset can be used for training until it passes validation, secret scanning, and provenance checks.
```

* * *

11\. Environment versions
=========================

For Devin and agents, environment is part of the experiment.

```
EnvironmentVersion
- id
- name
- type
- blueprint_version
- devcontainer_version
- local_machine_profile
- dependencies_hash
- secrets_scope
- created_at
```

Environment rule:

```
A failed agent run must distinguish:
- agent failure
- prompt failure
- environment failure
- tool failure
- test failure
```

* * *

12\. The web platform modules
=============================

Module 1: Command Center
------------------------

Purpose:

```
Show everything happening now.
```

Views:

```
Active experiments
Active agent runs
Waiting for human review
Failed runs
Cost alerts
PRs needing review
Eval regressions
```

The Command Center is the first page.

* * *

Module 2: Research Graph
------------------------

Purpose:

```
Show the chain from observation to insight.
```

Graph:

```
Observation
→ Hypothesis
→ Experiment
→ Runs
→ Artifacts
→ Evaluations
→ Insights
→ Improvements
```

Every claim should have evidence.

* * *

Module 3: Agent Arena
---------------------

Purpose:

```
Compare agents under controlled conditions.
```

Features:

```
Select task
Select repo
Select agents
Select prompt
Select tools
Launch runs
Compare outputs
Score results
```

Example comparison:

```
Same benchmark task:
- Devin Cloud
- Devin Local
- Cascade
- Codex CLI
- Claude Agent
- Gemini CLI
```

Outputs:

```
success rate
test status
PR quality
human review
cost
latency
interventions
failure labels
```

* * *

Module 4: Experiment Designer
-----------------------------

Purpose:

```
Help humans and AI Scientists create good experiments.
```

It should ask:

```
What is the hypothesis?
What is the control?
What is the treatment?
What metric should move?
What is the success threshold?
What is the budget?
What tools are allowed?
What safety constraints apply?
What evidence will prove the result?
```

It should produce a structured Experiment object.

* * *

Module 5: Run Viewer
--------------------

Purpose:

```
Inspect one run deeply.
```

Show:

```
agent
prompt
tools
context
repo snapshot
commands
files changed
PR
tests
evals
cost
latency
trace
failure labels
human review
session insights
```

* * *

Module 6: Evaluation Lab
------------------------

Purpose:

```
Create, run, and compare eval suites.
```

Eval types:

```
code tests
unit tests
integration tests
LLM judge
human rubric
RAG faithfulness
security checks
style checks
latency/cost checks
```

Important features:

```
side-by-side outputs
score by slice
failure clustering
regression detection
historical trends
```

* * *

Module 7: Model and LoRA Lab
----------------------------

Purpose:

```
Manage datasets, training runs, adapters, evals, and inference.
```

Pages:

```
Datasets
Training Runs
Adapters
Base Models
Inference Playground
Eval Results
Promotion Board
```

Core flows:

```
Upload dataset
Validate dataset
Launch LoRA training
Run eval suite
Compare adapters
Promote adapter
Archive adapter
```

* * *

Module 8: Knowledge / Skills / Playbooks Lab
--------------------------------------------

Purpose:

```
Manage the memory and procedures that improve agents.
```

Track:

```
Knowledge items
AGENTS.md templates
Skills
Playbooks
Cascade workflows
Prompt templates
Blueprint instructions
```

Measure:

```
Which Knowledge items were used?
Which were helpful?
Which were misleading?
Which Skills improved success?
Which Playbooks reduced variance?
```

* * *

Module 9: Automation Center
---------------------------

Purpose:

```
Make the lab event-driven.
```

Triggers:

```
GitHub issue label
PR opened
CI failed
eval regressed
new dataset version
training job failed
Slack message
scheduled time
manual button
```

Actions:

```
start Devin session
start custom agent
run eval suite
create issue
write report
trigger review
launch training job
generate Session Insights
create improvement proposal
```

* * *

Module 10: Governance and Safety
--------------------------------

Purpose:

```
Control risk.
```

Features:

```
agent permissions
service users
secrets scopes
tool access
approval gates
audit logs
cost limits
allowed repositories
environment levels
safety evals
```

Safety principle:

```
No agent gets broad access by default.
Capabilities are granted per experiment.
```

* * *

13\. The first MVP
==================

Build one complete vertical slice.

Do not build everything first.

MVP Goal
--------

```
A human can create an experiment comparing two AI-agent workflows on a coding task.
The system records the runs, artifacts, evaluations, human review, and final insight.
```

MVP Objects
-----------

Implement:

```
Project
Hypothesis
Experiment
Run
Artifact
Evaluation
HumanReview
Insight
AgentProfile
PromptVersion
```

Skip advanced LoRA, MCP, and full automation in MVP unless easy.

MVP Pages
---------

```
/command-center
/projects
/experiments/new
/experiments/:id
/runs/:id
/reviews/:id
/insights
```

MVP Manual Flow
---------------

```
1. Human creates Project.
2. Human creates Hypothesis.
3. Human creates Experiment.
4. Human creates two Runs manually:
   - Run A: Devin Cloud
   - Run B: Cascade / human / other agent
5. Human links PRs or artifacts.
6. System runs or records evaluations.
7. Human reviews outputs.
8. AI Scientist drafts an Insight.
9. Human approves or edits Insight.
10. System proposes an Improvement.
```

MVP Acceptance Criteria
-----------------------

```
A user can compare two agent runs.
Each run has linked evidence.
Each run has a score.
Each run has cost/time fields.
A final insight can be generated.
A follow-up improvement can be created.
```

* * *

14\. Recommended stack
======================

Use a simple, agent-friendly stack.

```
Frontend:
- Next.js
- React
- TypeScript
- Tailwind
- shadcn/ui

Backend:
- Next.js API routes or FastAPI
- PostgreSQL
- Prisma or SQLAlchemy

Queue:
- Redis + BullMQ
- or simple background workers first

Storage:
- S3-compatible object storage
- local storage in dev

Auth:
- Clerk, Auth.js, or Supabase Auth

AI:
- OpenAI / Anthropic / local model gateway
- later: vLLM for LoRA serving

Integrations:
- GitHub first
- Devin API second
- Slack third
- MLflow/W&B later
```

The first version should be boring and reliable.

* * *

15\. Suggested repo structure
=============================

```
lab-os/
├── apps/
│   ├── web/
│   │   ├── app/
│   │   ├── components/
│   │   ├── lib/
│   │   └── server/
│   └── worker/
│       ├── jobs/
│       ├── integrations/
│       └── evaluators/
│
├── packages/
│   ├── db/
│   │   ├── schema.prisma
│   │   └── migrations/
│   ├── core/
│   │   ├── entities/
│   │   ├── scoring/
│   │   ├── traces/
│   │   └── policies/
│   ├── agents/
│   │   ├── devin/
│   │   ├── openai/
│   │   ├── anthropic/
│   │   ├── local/
│   │   └── custom-scientist/
│   ├── evals/
│   │   ├── code/
│   │   ├── rag/
│   │   ├── llm_judge/
│   │   └── safety/
│   └── integrations/
│       ├── github/
│       ├── slack/
│       ├── linear/
│       ├── jira/
│       ├── mlflow/
│       └── mcp/
│
├── prompts/
│   ├── scientist/
│   ├── reviewer/
│   ├── technician/
│   └── report_writer/
│
├── protocols/
│   ├── run-devin-benchmark.md
│   ├── analyze-failed-run.md
│   ├── compare-lora-adapters.md
│   └── write-weekly-report.md
│
├── skills/
│   ├── run-evals/
│   ├── inspect-agent-run/
│   └── prepare-lora-dataset/
│
├── docs/
│   ├── architecture.md
│   ├── data-model.md
│   ├── safety.md
│   └── experiment-method.md
│
└── .agents/
    └── skills/
        └── lab-os/
            └── SKILL.md
```

* * *

16\. Database schema, simplified
================================

Start with this.

```
Project(
  id,
  name,
  description,
  owner_id,
  status,
  created_at,
  updated_at
)

Hypothesis(
  id,
  project_id,
  statement,
  expected_effect,
  metric_to_move,
  success_threshold,
  status,
  created_by,
  created_at
)

Experiment(
  id,
  project_id,
  hypothesis_id,
  name,
  description,
  control_condition,
  treatment_condition,
  variables_json,
  metrics_json,
  success_criteria_json,
  budget_limit,
  safety_constraints_json,
  status,
  created_by,
  approved_by,
  created_at
)

Run(
  id,
  experiment_id,
  condition_name,
  agent_profile_id,
  prompt_version_id,
  environment_version_id,
  status,
  external_session_url,
  external_pr_url,
  started_at,
  completed_at,
  cost,
  latency_seconds,
  result_summary,
  failure_labels_json,
  trace_uri
)

Artifact(
  id,
  run_id,
  type,
  name,
  uri,
  version,
  metadata_json,
  status,
  created_at
)

Evaluation(
  id,
  run_id,
  evaluator_type,
  eval_suite_name,
  score,
  pass_fail,
  metric_breakdown_json,
  notes,
  created_at
)

HumanReview(
  id,
  run_id,
  reviewer_id,
  correctness_score,
  maintainability_score,
  test_quality_score,
  security_score,
  usefulness_score,
  merge_recommendation,
  review_minutes,
  notes,
  created_at
)

Insight(
  id,
  experiment_id,
  summary,
  evidence_json,
  confidence,
  recommendation,
  status,
  created_by,
  approved_by,
  created_at
)

Improvement(
  id,
  insight_id,
  type,
  title,
  description,
  target_uri,
  status,
  owner_id,
  expected_impact,
  created_at
)
```

* * *

17\. Golden workflows
=====================

Workflow A: Compare two agents
------------------------------

```
Human creates hypothesis:
“Cloud Devin will outperform local Cascade on medium bug-fix tasks.”

Human creates experiment:
- control: Cascade local
- treatment: Devin Cloud
- metric: tests pass + human review score
- success: treatment improves score by 15%

System creates two runs.

Human or automation links:
- Devin session
- local session notes
- PRs
- test results

System evaluates.

Human reviews.

AI Scientist writes final insight.

System proposes next experiment.
```

* * *

Workflow B: Failed run becomes Skill
------------------------------------

```
Run fails.

Failure label:
TEST_COMMAND_UNKNOWN

AI Scientist analyzes failed run.

Recommendation:
Create repo-specific Skill:
.agents/skills/run-tests/SKILL.md

Devin Cloud opens PR adding Skill.

Human reviews and merges.

System reruns benchmark.

System compares before/after.
```

* * *

Workflow C: Eval regression becomes investigation
-------------------------------------------------

```
New LoRA adapter evaluated.

Safety score regresses.

Automation creates Observation.

AI Scientist creates Hypothesis:
“Synthetic examples caused unsafe behavior drift.”

Experiment:
Compare adapter trained with synthetic data vs filtered dataset.

Technician agent runs dataset audit.

LoRA training reruns.

Evaluation compares safety and task quality.

Insight generated.
```

* * *

Workflow D: Weekly AI Scientist report
--------------------------------------

```
Every Friday:

AI Scientist reads:
- experiments completed
- failed runs
- cost outliers
- new insights
- PR review scores
- model evals
- open improvements

It writes:
- executive summary
- strongest result
- biggest failure
- top 5 next experiments
- blocked decisions
- recommended Skills/Playbooks/Knowledge updates
```

* * *

18\. Agent prompts
==================

18.1 AI Scientist system prompt
-------------------------------

```
You are the AI Scientist for LAB OS.

Your job is to turn observations into testable hypotheses, design controlled experiments, analyze evidence, and propose improvements.

You must be rigorous.

Do not claim an improvement unless evidence supports it.
Distinguish between observation, hypothesis, result, and conclusion.
Always identify confounders.
Always suggest the smallest useful next experiment.
Prefer measurable claims.
Prefer controlled comparisons.
Prefer reproducible methods.

When analyzing failures, classify the root cause as one or more of:
- PROMPT_FAILURE
- CONTEXT_FAILURE
- TOOL_FAILURE
- ENVIRONMENT_FAILURE
- AGENT_REASONING_FAILURE
- TEST_FAILURE
- DATASET_FAILURE
- MODEL_FAILURE
- REVIEW_FAILURE
- SAFETY_FAILURE
- COST_FAILURE
- UNKNOWN

When proposing improvements, assign them to:
- prompt
- playbook
- skill
- knowledge
- blueprint
- dataset
- eval
- model
- tool permission
- code
- process
```

* * *

18.2 AI Technician system prompt
--------------------------------

```
You are the AI Technician for LAB OS.

Your job is to implement scoped engineering tasks.

Follow the task exactly.
Prefer small, reviewable changes.
Do not modify unrelated files.
Add or update tests when behavior changes.
Run the specified validation commands.
Report what changed, how it was tested, and remaining risks.

If the task is ambiguous, make the smallest reasonable assumption and document it.
If blocked by environment or missing credentials, report the block clearly.
```

* * *

18.3 AI Reviewer system prompt
------------------------------

```
You are the AI Reviewer for LAB OS.

Review artifacts for correctness, safety, maintainability, reproducibility, and alignment with the experiment goal.

For code:
- identify real defects
- identify missing tests
- identify security risks
- identify overengineering
- identify unrelated changes

For experiments:
- identify weak controls
- identify confounders
- identify missing metrics
- identify invalid conclusions

For datasets:
- identify leakage
- identify duplicates
- identify unclear provenance
- identify unsafe or low-quality examples

Return structured findings.
Do not nitpick unless it affects correctness, safety, reproducibility, or maintainability.
```

* * *

18.4 AI Lab Manager system prompt
---------------------------------

```
You are the AI Lab Manager.

Your job is to keep the lab organized.

Track:
- active experiments
- blocked runs
- failed runs
- pending reviews
- cost anomalies
- stale improvements
- scheduled reports

Each day, produce a concise operational summary:
- what changed
- what failed
- what needs human attention
- what can be automated next
```

* * *

19\. Failure taxonomy
=====================

Use a controlled vocabulary.

```
PROMPT_AMBIGUOUS
PROMPT_MISSING_ACCEPTANCE_CRITERIA
CONTEXT_MISSING_FILES
CONTEXT_TOO_LARGE
RETRIEVAL_STALE
RETRIEVAL_IRRELEVANT
ENVIRONMENT_MISSING_DEPENDENCY
ENVIRONMENT_TESTS_NOT_RUNNING
TOOL_PERMISSION_DENIED
TOOL_USED_INCORRECTLY
AGENT_HALLUCINATED_API
AGENT_UNRELATED_CHANGE
AGENT_OVERENGINEERED
CODE_COMPILE_FAIL
CODE_LOGIC_FAIL
TEST_INSUFFICIENT
TEST_FLAKY
DATASET_LEAKAGE
DATASET_LOW_QUALITY
MODEL_UNDERFIT
MODEL_OVERFIT
LORA_SAFETY_REGRESSION
RAG_GROUNDING_FAILURE
REVIEW_FALSE_POSITIVE
REVIEW_MISSED_BUG
COST_TOO_HIGH
LATENCY_TOO_HIGH
SECRET_RISK
SECURITY_RISK
UNKNOWN
```

This taxonomy is critical. It converts failures into training data for the lab.

* * *

20\. Scoring rubrics
====================

Code run score
--------------

```
Correctness: 0–5
Tests: 0–5
Minimality: 0–5
Maintainability: 0–5
Security: 0–5
Architecture fit: 0–5
Human effort saved: 0–5
```

Overall:

```
code_run_score =
  0.30 * correctness +
  0.20 * tests +
  0.15 * maintainability +
  0.15 * security +
  0.10 * minimality +
  0.10 * human_effort_saved
```

Experiment score
----------------

```
Hypothesis clarity: 0–5
Control quality: 0–5
Metric quality: 0–5
Reproducibility: 0–5
Evidence quality: 0–5
Conclusion validity: 0–5
```

LoRA/model score
----------------

```
Task quality
Safety
Format adherence
Latency
Cost
Regression count
Human preference
```

Review quality score
--------------------

```
True positives
False positives
Missed critical issues
Usefulness
Actionability
Noise
```

* * *

21\. Automation design
======================

Automations should be explicit and safe.

Automation object
-----------------

```
Automation
- id
- name
- trigger
- conditions
- action
- permissions
- budget_limit
- human_approval_required
- status
```

First automations
-----------------

### 1\. Failed run classifier

```
Trigger:
Run status becomes failed.

Action:
AI Scientist analyzes run and assigns failure labels.

Human approval:
not required.

Output:
FailureAnalysis artifact.
```

### 2\. Insight drafter

```
Trigger:
Experiment gets at least two completed runs.

Action:
AI Scientist drafts Insight.

Human approval:
required before insight is final.
```

### 3\. PR review trigger

```
Trigger:
Run has PR artifact.

Action:
AI Reviewer reviews PR.

Human approval:
not required for draft review, required for merge decision.
```

### 4\. Weekly report

```
Trigger:
Friday schedule.

Action:
AI Lab Manager writes weekly report.

Human approval:
not required.
```

### 5\. Repeated failure to improvement

```
Trigger:
Same failure label appears 3 times in a project.

Action:
AI Scientist proposes Improvement.

Human approval:
required.
```

* * *

22\. Devin-specific integration model
=====================================

Treat Devin as both a human-operated tool and an API-controlled worker.

Devin Cloud
-----------

Use for:

```
medium engineering tasks
PR creation
CI fixing
test writing
refactors
dashboard features
integration work
docs
```

Store:

```
Devin session URL
session status
messages
PR link
Session Insights
cost/ACU
tags
```

Devin Desktop
-------------

Use for:

```
human cockpit
local exploration
multi-agent Spaces
extension ecosystem
interactive debugging
reviewing PRs
remote/GPU development
```

Devin CLI
---------

Use for:

```
terminal-native local experiments
log inspection
small code edits
handoff to cloud
```

Devin Review
------------

Use for:

```
AI review of agent PRs
AI review of human PRs
seeded-bug experiments
review quality benchmark
```

Devin Automations
-----------------

Use for:

```
GitHub issue label → start session
eval failure → investigation
weekly schedule → report
Slack idea → experiment proposal
CI failure → root-cause session
```

* * *

23\. Desktop/IDE vision
=======================

Devin Desktop should be the cockpit, not the database.

The web platform is the system of record.

Devin Desktop is where agents and humans work.

```
Web LAB OS:
- tracks truth
- stores experiments
- stores evidence
- compares results
- manages governance

Devin Desktop:
- edits code
- runs local agents
- supervises cloud agents
- uses extensions
- reviews changes
- connects to remote/GPU envs
```

Use the VS Code extension ecosystem as deterministic tooling around AI:

```
linters
formatters
test runners
debuggers
notebooks
GitLens
GitHub PRs
Mermaid
Docker
Dev Containers
SQL clients
language servers
```

Principle:

```
AI proposes.
Tools verify.
Humans decide.
The LAB records.
```

* * *

24\. ML and LoRA roadmap
========================

Do not start with huge ML infrastructure.

Start with one clean pipeline.

Phase ML-1: Dataset registry
----------------------------

```
Upload JSONL.
Validate schema.
Scan for secrets.
Deduplicate.
Split train/validation/test.
Version dataset.
```

Phase ML-2: Training run registry
---------------------------------

```
Choose base model.
Choose dataset version.
Choose LoRA config.
Launch training manually.
Upload adapter artifact.
Record metrics.
```

Phase ML-3: Evaluation
----------------------

```
Run fixed eval suite.
Compare base vs adapter.
Record quality, safety, latency, cost.
```

Phase ML-4: Inference playground
--------------------------------

```
Select model.
Select adapter.
Run prompt.
Compare outputs side by side.
Save result to eval case.
```

Phase ML-5: Automated sweeps
----------------------------

```
Run r=8, r=16, r=32.
Compare results.
Generate AI Scientist report.
```

Phase ML-6: Adapter promotion
-----------------------------

```
Adapter can be promoted only if:
- task score improves
- safety does not regress
- cost/latency acceptable
- human review approves
```

* * *

25\. Agent as scientist: implementation stages
==============================================

Stage 1: AI writes reports
--------------------------

AI Scientist can summarize existing data.

Low risk.

```
Input:
experiment runs and reviews

Output:
draft insight
```

Stage 2: AI proposes experiments
--------------------------------

AI Scientist creates hypotheses and experiment designs.

Medium risk.

Human approval required.

Stage 3: AI launches controlled runs
------------------------------------

AI Scientist can trigger approved protocols.

Medium/high risk.

Budget and permissions required.

Stage 4: AI proposes lab improvements
-------------------------------------

AI Scientist recommends Skills, Playbooks, Knowledge, datasets, prompts.

Human review required.

Stage 5: AI maintains the lab
-----------------------------

AI Technician opens PRs improving the platform.

Human review required.

Do not skip stages.

* * *

26\. Human approval gates
=========================

Require human approval for:

```
merging PRs
deleting data
using new secrets
expanding tool permissions
promoting models
changing safety evals
publishing findings
running high-cost jobs
accessing production-like systems
```

Do not require approval for:

```
draft reports
failure classification
low-risk eval runs
read-only summaries
creating draft hypotheses
creating draft tickets
```

* * *

27\. Build phases
=================

Phase 0: Foundation
-------------------

Goal:

```
The platform can store experiments, runs, evaluations, and reviews.
```

Build:

```
database schema
basic auth
project pages
experiment pages
run pages
manual artifact links
manual scoring
```

Done when:

```
You can manually record a Devin experiment end to end.
```

* * *

Phase 1: AI Scientist drafts insights
-------------------------------------

Goal:

```
The platform can generate structured analysis from stored runs.
```

Build:

```
AI Scientist prompt
insight generation endpoint
failure label suggestion
human approve/edit workflow
```

Done when:

```
Given two runs, the system drafts a useful comparison.
```

* * *

Phase 2: GitHub integration
---------------------------

Goal:

```
PRs become first-class artifacts.
```

Build:

```
GitHub OAuth/app
link PR to run
fetch CI status
fetch changed files
fetch review comments
store PR metadata
```

Done when:

```
A run can show PR status, CI result, files changed, and review outcome.
```

* * *

Phase 3: Devin integration
--------------------------

Goal:

```
The platform can launch or track Devin sessions.
```

Build:

```
Devin session connector
session metadata import
session URL storage
Session Insights import
tags
cost fields
```

Done when:

```
A user can launch/record a Devin run and later import insights.
```

* * *

Phase 4: Evaluation engine
--------------------------

Goal:

```
The platform can run automated evals.
```

Build:

```
eval suite model
code test runner
LLM judge runner
human rubric UI
score comparison
failure labels
```

Done when:

```
Two runs can be scored automatically and compared.
```

* * *

Phase 5: Automation engine
--------------------------

Goal:

```
The lab reacts to events.
```

Build:

```
event table
automation rules
worker queue
scheduled jobs
GitHub webhook
manual trigger button
```

Done when:

```
A failed run automatically creates a failure analysis draft.
```

* * *

Phase 6: ML/LoRA lab
--------------------

Goal:

```
Datasets, adapters, and model evals become first-class.
```

Build:

```
dataset registry
training run registry
adapter registry
model profile table
inference playground
LoRA eval comparison
```

Done when:

```
You can compare base model vs LoRA adapter using a saved eval suite.
```

* * *

Phase 7: Multi-agent arena
--------------------------

Goal:

```
Compare many agents under one task protocol.
```

Build:

```
agent profiles
agent run launcher abstraction
side-by-side comparison
cost/time normalization
agent leaderboard
```

Done when:

```
One benchmark task can be run against multiple agents and scored.
```

* * *

Phase 8: Full scientist loop
----------------------------

Goal:

```
AI proposes, runs, analyzes, and improves experiments under human governance.
```

Build:

```
hypothesis generator
experiment designer
approval workflow
run launcher
insight generator
improvement proposal generator
weekly scientist report
```

Done when:

```
The system can autonomously propose a useful next experiment from previous evidence.
```

* * *

28\. First ten tickets for Devin
================================

Give these to Devin or another coding agent.

Ticket 1: Create project skeleton
---------------------------------

```
Create a Next.js + TypeScript app for LAB OS.

Add:
- PostgreSQL connection
- Prisma schema
- basic layout
- navigation
- project list page
- experiment list page

Do not implement AI yet.

Acceptance:
- app runs locally
- database migrates
- user can create a Project
```

* * *

Ticket 2: Implement core schema
-------------------------------

```
Implement database models:

Project
Hypothesis
Experiment
Run
Artifact
Evaluation
HumanReview
Insight
Improvement
AgentProfile
PromptVersion

Add seed data.

Acceptance:
- migrations pass
- seed creates one demo project with one experiment and two runs
```

* * *

Ticket 3: Experiment detail page
--------------------------------

```
Build /experiments/:id.

Show:
- hypothesis
- control condition
- treatment condition
- runs
- artifacts
- evaluations
- human reviews
- insight status

Acceptance:
- demo experiment renders end to end
```

* * *

Ticket 4: Run detail page
-------------------------

```
Build /runs/:id.

Show:
- agent profile
- prompt version
- external links
- artifacts
- eval scores
- human review
- failure labels
- trace placeholder

Acceptance:
- user can inspect one run
```

* * *

Ticket 5: Human review UI
-------------------------

```
Add a form to review a run.

Scores:
- correctness
- tests
- maintainability
- security
- usefulness
- merge recommendation
- notes
- review minutes

Acceptance:
- review saves
- run page displays review
```

* * *

Ticket 6: AI Scientist insight draft
------------------------------------

```
Add endpoint /api/experiments/:id/draft-insight.

It should collect:
- experiment
- runs
- evaluations
- human reviews
- artifacts

Then call configured LLM with AI Scientist prompt.

Return structured insight:
- summary
- evidence
- confidence
- recommendation
- proposed improvements

Acceptance:
- user can generate draft insight from experiment page
```

* * *

Ticket 7: Failure taxonomy
--------------------------

```
Add controlled failure labels.

Allow user or AI to assign labels to a run.

Acceptance:
- run page has label editor
- experiment page aggregates labels
```

* * *

Ticket 8: GitHub PR artifact integration
----------------------------------------

```
Allow user to paste a GitHub PR URL as an artifact.

Fetch:
- title
- status
- files changed
- CI status if available
- review comments if available

Acceptance:
- PR metadata appears on run page
```

* * *

Ticket 9: Evaluation suite model
--------------------------------

```
Add EvalSuite and EvalCase models.

Implement simple manual eval suite first.

Acceptance:
- user can create eval suite
- user can attach evaluation to run
- experiment page compares scores
```

* * *

Ticket 10: Weekly report generator
----------------------------------

```
Add /reports/weekly.

AI Lab Manager should summarize:
- completed experiments
- failed runs
- top insights
- cost if available
- pending reviews
- recommended next experiments

Acceptance:
- report generated from database
- report can be saved as artifact
```

* * *

29\. Definition of done for the whole system
============================================

The LAB OS is successful when it can do this:

```
A human enters an observation.

The AI Scientist turns it into a hypothesis.

The system creates a controlled experiment.

Agents run the experiment.

The system collects artifacts, PRs, evals, costs, and reviews.

The AI Scientist analyzes the result.

The human approves the conclusion.

The system creates an improvement.

The improvement changes a prompt, Skill, Playbook, Knowledge item, dataset, model, tool, or environment.

The experiment is rerun.

The system proves whether the improvement helped.
```

That is the full operating system.

* * *

30\. The simplest version of the whole philosophy
=================================================

```
Do not trust vibes.
Run experiments.

Do not trust one agent.
Compare agents.

Do not trust one prompt.
Version prompts.

Do not trust one result.
Rerun and evaluate.

Do not trust AI conclusions.
Require evidence.

Do not waste failures.
Convert them into Skills, Knowledge, Playbooks, datasets, evals, and better environments.

Do not build an AI toy.
Build a scientific machine for improving AI-assisted engineering.
```

This is the cleanest plan: **a system where AI builds, measures, critiques, and improves AI engineering work — with humans governing the loop.**

## Prompt:
**LAB OS MVP is live at http://localhost:3000**

Here's what we built:

### Stack (all from templates/SDKs, nothing reinvented)
- **Next.js 15** + App Router + Turbopack via create-t3-app
- **Prisma 6** ORM with full LAB OS schema
- **Tailwind CSS 4** + **shadcn/ui** components
- **NextAuth.js v5** with a demo credentials provider for local dev
- **SQLite** for local development (switched from PostgreSQL to bypass the local Postgres setup rabbit hole; migration to PostgreSQL is one provider change in schema.prisma)

### Database Schema (11 core objects)
| Model | Purpose |
|-------|---------|
| Project | Research domain |
| Observation | Something noticed |
| Hypothesis | Testable claim with metric + threshold |
| Experiment | Control vs treatment with variables, metrics, budget |
| Run | One execution with agent profile, prompt version, cost, latency |
| AgentProfile | Devin Cloud, Cascade, Codex CLI, etc. |
| PromptVersion | Versioned prompts |
| Artifact | PRs, diffs, eval reports, skills |
| Evaluation | Automated test, LLM judge, CI result |
| HumanReview | Structured human scores (0–5 across 5 dimensions) |
| Insight | Evidence-backed conclusion |
| Improvement | Actionable change proposal |

### Demo Data Seeded
- **Project:** "Devin Cloud Benchmark"
- **Hypothesis:** Adding a repo-specific run-tests Skill improves success rate by ≥20%
- **Experiment:** Skill vs No-Skill Benchmark (control + treatment)
- **2 Runs:** Control (45% success) vs Treatment (70% success)
- **4 Artifacts:** diffs + eval reports
- **2 Evaluations:** scoring the runs
- **2 Human Reviews:** with 0–5 rubric scores and merge recommendations
- **1 Insight:** "Skill improved success rate from 45% to 70%, cost +14%, latency +17%"
- **1 Improvement:** proposed Skill update for medium+ complexity repos

### Working Pages
| Route | What you see |
|-------|-------------|
| / | Command Center — projects + recent experiments |
| /projects | Project cards with experiment/observation/insight counts |
| /projects/:id | Project detail with experiments, observations, insights |
| /experiments/:id | Full experiment: hypothesis, conditions, runs list, insights |
| /runs/:id | Deep run inspection: artifacts, evaluations, human review scores, failure labels, cost/latency |

### Next Steps (from the spec's Phase 0–1)
1. **Add /insights/:id and /improvements pages** — complete the vertical slice
2. **AI Scientist insight draft endpoint** — /api/experiments/:id/draft-insight that calls an LLM with the AI Scientist prompt
3. **GitHub PR artifact integration** — fetch PR metadata from a URL
4. **Evaluation suite model** — structured eval cases and side-by-side comparison UI
5. **Switch to PostgreSQL** — when you deploy, just change provider in schema.prisma and run db push

Want me to tackle any of these next, or do you want to review the current state first?

Show moreShow less

## Response:
Thought for 9s

Amazing. This is exactly the right MVP shape. I would **not review visually first** unless something feels broken. The architecture is already coherent enough to keep momentum.

Tackle **Next Step 1 first**: complete the vertical slice with `/insights/:id` and `/improvements`.

Do **not** add the LLM endpoint yet. First make the evidence chain fully navigable:

```
Project
→ Observation
→ Hypothesis
→ Experiment
→ Run
→ Artifact / Evaluation / Human Review
→ Insight
→ Improvement
```

Once that chain is browsable, the AI Scientist endpoint has a clear place to write into.

Next ticket to give Devin
-------------------------

```
Implement the LAB OS insight and improvement pages to complete the Phase 0 vertical slice.

Current state:
- Next.js 15 App Router
- Prisma 6
- SQLite local dev
- Existing models:
  Project, Observation, Hypothesis, Experiment, Run, AgentProfile, PromptVersion,
  Artifact, Evaluation, HumanReview, Insight, Improvement
- Existing routes:
  /
  /projects
  /projects/:id
  /experiments/:id
  /runs/:id

Goal:
Make Insights and Improvements first-class navigable objects.

Routes to add:
1. /insights
2. /insights/[id]
3. /improvements
4. /improvements/[id]

/insights page:
- Show list of insights.
- Include project name, experiment name, summary, confidence, status, created date.
- Link each insight to /insights/[id].
- Provide empty state.

/insights/[id] page:
- Show insight summary prominently.
- Show project and experiment links.
- Show evidence links or evidence JSON in readable form.
- Show confidence, recommendation, status, creator, approver, timestamps.
- Show related improvements.
- Link back to experiment.
- Include a section called “Evidence Chain” showing:
  Project → Hypothesis → Experiment → Runs → Evaluations → Human Reviews → Insight

/improvements page:
- Show list of improvements.
- Include type, title, status, expected impact, source insight, owner, created date.
- Allow filtering visually by status/type if easy, but do not overbuild.
- Link each improvement to /improvements/[id].
- Provide empty state.

/improvements/[id] page:
- Show title, type, status, description, expected impact.
- Show source insight link.
- Show target URI if present.
- Show owner and timestamps.
- Show related project/experiment through the source insight.
- Include a “Why this exists” section that summarizes the originating insight and evidence.

Navigation:
- Add Insights and Improvements to the main nav/sidebar/header.
- From experiment detail, link insight cards to /insights/[id].
- From insight detail, link improvement cards to /improvements/[id].
- From project detail, link insight cards to /insights/[id].

Design:
- Use existing shadcn/ui components and current visual style.
- Prefer simple cards, badges, and tables.
- Keep pages readable and information-dense.
- Do not add new dependencies unless necessary.

Data:
- Use existing seeded demo data.
- If needed, update seed so there is at least one Insight with one linked Improvement.

Acceptance criteria:
- User can start at / and navigate to the demo Project.
- User can open the Experiment.
- User can open the Insight.
- User can open the Improvement.
- The full evidence chain is visible without manually inspecting the database.
- No TypeScript errors.
- Prisma queries are type-safe.
- App runs locally at http://localhost:3000.
```

After that, do the AI Scientist endpoint
----------------------------------------

Once those pages exist, the next PR should be:

```
/api/experiments/[id]/draft-insight
```

That endpoint should generate a draft `Insight` plus proposed `Improvement`s from experiment evidence. But it will be much cleaner once there is already a UI to inspect, approve, and navigate those objects.

My recommended order
--------------------

```
PR 1: Insights + Improvements pages
PR 2: AI Scientist draft insight endpoint
PR 3: Human approve/edit flow for draft insights
PR 4: GitHub PR artifact integration
PR 5: EvalSuite / EvalCase model
```

The next move is clear: **finish the human-readable evidence chain before adding AI generation.** That gives the lab a real spine.



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)