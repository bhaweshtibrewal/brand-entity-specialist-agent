<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Brand Entity Specialist Agent: Find out why you are not first for your own name and what to fix. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Brand Entity Specialist: make it clear to Google and AI who you are

AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Find out why you are not first for your own name and what to fix.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/brand-entity-specialist-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of entity_consistency.py: four mismatches with the fact sheet, then none after the fixes." width="100%"></picture></p>

</div>

**Brand Entity Specialist Agent** (job title: Brand Entity Specialist) is a free, open-source AI agent skill. It diagnoses why a brand is not first for its own name, freezes one fact sheet, checks every source against it and plans corroboration. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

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

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add brand-entity-specialist -- npx -y bhaweshtibrewal-crew --only brand-entity-specialist-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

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
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Brand Entity Specialist Agent is one folder in the open Agent Skills format (`skills/brand-entity-specialist-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install brand-entity-specialist-agent@bhaweshtibrewal` or copy `skills/brand-entity-specialist-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/brand-entity-specialist-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/brand-entity-specialist-agent
mkdir -p ~/.agents/skills && cp -R brand-entity-specialist-agent/skills/brand-entity-specialist-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Brand Entity Specialist Agent?

Brand Entity Specialist Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It diagnoses why a brand is not first for its own name, freezes one fact sheet, checks every source against it and plans corroboration.

### Is Brand Entity Specialist Agent a Claude skill?

Yes. Brand Entity Specialist Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Brand Entity Specialist Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Brand Entity Specialist Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/brand-entity-specialist-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Brand Entity Specialist Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Brand Entity Specialist Agent installed?

Run `npx skills add bhaweshtibrewal/brand-entity-specialist-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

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
cp -R brand-entity-specialist-agent/skills/brand-entity-specialist-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/brand-entity-specialist-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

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
