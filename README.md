<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Brand Entity Specialist Agent: Find out why you are not first for your own name and what to fix. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Brand Entity Specialist: make it clear to Google and AI who you are

AI agent skill for any AI assistant or agent.

<h3>Find out why you are not first for your own name and what to fix.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.4" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/brand-entity-specialist-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of entity_consistency.py: four mismatches with the fact sheet, then none after the fixes." width="100%"></picture></p>

</div>

**Brand Entity Specialist Agent** (job title: Brand Entity Specialist) is a free, open-source AI agent skill. It diagnoses why a brand is not first for its own name, freezes one fact sheet, checks every source against it and plans corroboration. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Rules out the simple cause first</h3>

<img align="right" src="assets/row-1.svg" alt="Rules out the simple cause first: quoted from the worked example" width="470">

It checks that the site is indexed before it blames the name, so you do not fix the wrong thing.

<br clear="all">

<h3>One fact sheet, frozen</h3>

<img align="right" src="assets/row-2.svg" alt="One fact sheet, frozen: quoted from the worked example" width="470">

Name, legal name, founding year and summary are agreed once. Every page and bio is checked against that sheet.

<br clear="all">

<h3>The next five places to be listed</h3>

<img align="right" src="assets/row-3.svg" alt="The next five places to be listed: quoted from the worked example" width="470">

It lists independent places where the exact name should appear, each with a draft and an owner.

<br clear="all">

<h3>Honest about how long it takes</h3>

<img align="right" src="assets/row-4.svg" alt="Honest about how long it takes: quoted from the worked example" width="470">

It says what can change this week and what only time and other people can bring.

<br clear="all">

**What it won't do:** building the JSON-LD graph or llms.txt (use the [SEO Implementation Engineer Agent](https://github.com/bhaweshtibrewal/seo-implementation-engineer-agent)) or monthly checks of what AI assistants say (use the [AI Visibility Analyst Agent](https://github.com/bhaweshtibrewal/ai-visibility-analyst-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

It makes search engines and AI assistants sure which entity a brand name means:

1. **Diagnose.** Runs the brand query the same way every time (signed out, one region, exact string, date, screenshot) and records rewrites and ranks.
2. **Freeze the facts.** One fact sheet with the name, legal name, summary, founding date, profiles, former names and common misspellings.
3. **Measure drift.** `entity_consistency.py` checks pages, bios and JSON-LD against the sheet and flags variants, known misspellings, former names, legal form drift and wrong years.
4. **Fix and hand off.** Site fixes with the owner, the schema build handed to the SEO implementation member, profile drafts for a person to post.
5. **Corroborate.** A ladder from owned profiles and registries to earned mentions, with knowledge bases gated on two independent published sources.
6. **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/brand-entity-specialist-agent.md`, detects what
   it can and asks at most 5 questions with defaults (never a secret, never over your edits).

It drafts. A person posts every public change.

**What the script does not see:** `entity_consistency.py` reads the file as it is, so it does not see text that JavaScript adds later or words inside an image.
A page that never names the brand is a warning, not a mismatch, so the exit code stays 0.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/brand-entity-specialist-agent
cd brand-entity-specialist-agent/examples
python3 ../skills/brand-entity-specialist-agent/scripts/entity_consistency.py facts.json before/about.html before/bio.txt
python3 ../skills/brand-entity-specialist-agent/scripts/entity_consistency.py facts.json after/about.html after/bio.txt
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/brand-entity-specialist-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only brand-entity-specialist-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/brand-entity-specialist-agent.md` (this role's answers). If they are missing it detects what it can from your
project, asks at most 5 short questions with a default for each and shows what it will save before saving it. Say
"skip" to use the defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a
secret (only the name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/brand-entity-specialist-agent/SKILL.md` plus 4 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown plus one standard-library Python script: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes. Every fact in the sheet must be true and provable.
- You draft. A person creates or edits every public profile, listing, post and knowledge base entry.
- Be honest about time. No file or setting fixes a weak entity overnight.
- No fake reviews, bought mentions, link networks or self-written encyclopedia articles.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "When I search our exact name, Google shows results for a different word."
- "Our LinkedIn page ranks above our own website for our name."
- "How do we get a knowledge panel like bigger companies have?"
- "Can we get a Wikipedia page?"
- "Our company facts differ across our site, profiles and directories. Clean it up."

## Example prompts

```text
When I search our exact name, the engine shows results for a different word. Diagnose it and build our fact sheet.
```

```text
Check our homepage, About page and these three profile bios against facts.json and list every mismatch.
```

```text
Plan the next five independent places our exact name should appear, with draft text for each.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Brand Entity Specialist Agent is one folder in the open Agent Skills format (`skills/brand-entity-specialist-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/brand-entity-specialist-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install brand-entity-specialist-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/brand-entity-specialist-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only brand-entity-specialist-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/brand-entity-specialist-agent
mkdir -p ~/.agents/skills && cp -R brand-entity-specialist-agent/skills/brand-entity-specialist-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Brand Entity Specialist Agent?

Brand Entity Specialist Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It diagnoses why a brand is not first for its own name, freezes one fact sheet, checks every source against it and plans corroboration.

### Does Brand Entity Specialist Agent work with my AI assistant?

Yes. Brand Entity Specialist Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Brand Entity Specialist Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Brand Entity Specialist Agent installed?

Run `npx skills add bhaweshtibrewal/brand-entity-specialist-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Brand Entity Specialist Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install brand-entity-specialist-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/brand-entity-specialist-agent
/plugin install brand-entity-specialist-agent@brand-entity-specialist-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/brand-entity-specialist-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/brand-entity-specialist-agent
cp -R brand-entity-specialist-agent/skills/brand-entity-specialist-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/brand-entity-specialist-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/brand-entity-specialist-agent/SKILL.md          the workflow (Agent Skills format)
skills/brand-entity-specialist-agent/scripts/entity_consistency.py
skills/brand-entity-specialist-agent/references/diagnosis, fact sheet and graph, corroboration ladder
skills/brand-entity-specialist-agent/assets/ facts.example.json
tests/                            offline tests: python3 tests/run_all.py
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/brand-entity-specialist-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/brand-entity-specialist-agent/issues/new?template=agent-got-it-wrong.yml&agent=Brand%20Entity%20Specialist%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/brand-entity-specialist-agent/edit/main/skills/brand-entity-specialist-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Brand Entity Specialist Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
