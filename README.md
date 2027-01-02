<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Partnerships Manager Agent: Know what a partner deal leaves you before you sign it. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Partnerships Manager: say yes only to partner deals that pay

AI marketplace listing agent: an AI agent skill for any AI assistant or agent.

<h3>Know what a partner deal leaves you before you sign it.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/partnerships-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of partner_deal.py: a half-price offer loses money on every customer, then a share for twelve months holds." width="100%"></picture></p>

</div>

**Partnerships Manager Agent** is a free, open-source AI agent skill. It works out what a partner deal leaves you before you sign it, finds and orders the first partners to ask and drafts the message and the terms. It also files your listings with a fact behind every form tick and rechecks that they are live. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>What known programmes pay</h3>

<img align="right" src="assets/row-1.svg" alt="What known programmes pay: quoted from the worked example" width="470">

A dated table from their own pages, so you know what is usual before you name a number.

<br clear="all">

<h3>Blocked is not the same as live</h3>

<img align="right" src="assets/row-2.svg" alt="Blocked is not the same as live: quoted from the worked example" width="470">

When a site refuses the check, the listing stays unverified until a person looks.

<br clear="all">

<h3>Every tick box is true</h3>

<img align="right" src="assets/row-3.svg" alt="Every tick box is true: quoted from the worked example" width="470">

A box you cannot honestly tick stops the submission and comes with what would fix it.

<br clear="all">

<h3>Paid tiers have to earn it</h3>

<img align="right" src="assets/row-4.svg" alt="Paid tiers have to earn it: quoted from the worked example" width="470">

It sets the price against what the free route already gives you.

<br clear="all">

**What it won't do:** launch-day timing (use the [Launch Planner Agent](https://github.com/bhaweshtibrewal/launch-planner-agent)), the choice of places to list (use the [VP Go-to-Market Agent](https://github.com/bhaweshtibrewal/vp-go-to-market-agent)) or contract terms (use the [Contracts Manager Agent](https://github.com/bhaweshtibrewal/contracts-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The Partnerships Manager agent gets the product listed where buyers look and finds partners worth a brief.

1. **Partner deal.** `partner_deal.py` works out a share, a reseller discount or a bounty: what you keep, the highest rate and the bad
   case. With a dated table of what twelve programmes pay.
2. **Listing recheck script.** `listing_recheck.py` records each listing's HTTP status and registry answer with a
   timestamp. Blocked pages stay unverified.
3. **Rules fetched today.** A dated copy of each directory's rules and the eligibility rule quoted.
4. **Tick tables.** One row per form checkbox with the fact behind it.
5. **One go per public act.** Exact text, account, cost and proof command in one request.
6. **Listings kept in step.** Sync steps after every product change and reviewer reply drafts.
7. **Who to ask first.** Ten names in an hour, an order to write to them, a first message and one page of terms.

**An agency wants 50% and bills the clients itself. Do you sign?** Put in your price and the offer:

```text
$ python3 scripts/partner_deal.py --price 49 --margin 45% --churn 5% --discount 50%
  one customer leaves you   312.23 in 24 months before the partner
  the partner gets          346.93 (111.1% of it)
  you keep                  -34.69
DO NOT SIGN: each customer costs you more than it brings
```

Shortened. Run it inside `skills/partnerships-manager-agent/`. Next to it: what twelve known programmes pay, read on their own pages on 31 December 2026, a first message, one page
of terms to start from and a stop point after 90 days.

**What the scripts do not see:** `partner_deal.py` counts with your numbers: it does not know if a partner's customers leave sooner
than yours and it does not count tax. `listing_recheck.py` cannot tell a listing from a home page: a directory that sends removed listings to its front page looks live unless `expect` is filled.
It does not run JavaScript, so text that a page loads later counts as missing.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/partnerships-manager-agent
cd partnerships-manager-agent/skills/partnerships-manager-agent
python3 scripts/partner_deal.py --price 49 --margin 45% --churn 5% --discount 50%
python3 scripts/partner_deal.py --price 49 --margin 80% --churn 5% --commission 30% --months 12
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/partnerships-manager-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only partnerships-manager-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste or point at, before any question. Then the skill reads `.crew/profile.md` (shared by
every crew member) and `.crew/partnerships-manager-agent.md` if they exist, asks at most 3 short questions with defaults and offers to
save the answers. Skip any question, or say "reconfigure" later. No secrets are stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/partnerships-manager-agent/SKILL.md` plus 6 reference files and 2 standard-library scripts that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and two small Python scripts (standard library). Only the listing recheck uses the network. No binary, no
   background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never name a share, discount or bounty before the script has run with this founder's own price.
- DO NOT SIGN stands until a number changes. Never argue it away with "exposure".
- Every checkbox on a form is a public statement. Tick it only if the fact behind it is true today.
- Never call a supplier a partner and never show a logo without a yes in writing.
- A page that blocks the check is "unverified", never "listed".

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Get us listed in the main integration directories for our category."
- "Check which of our listings are live and whether their text is still right."
- "Prepare our submission to this marketplace."
- "A directory reviewer asked for test access. Draft the reply."
- "We changed the product. Which listings need updating?"
- "Should we pay for the featured tier on this directory?"
- "Find integration partners that share our buyers."

## Example prompts

```text
Run scripts/listing_recheck.py on listings/register.csv and tell me which listings are live, missing or blocked, with the proof.

Prepare our submission to this integration directory. Fetch its rules today, fill the tick table and give me one go request.

Score these five tools as integration partners and draft a one-page brief for the best fit. Nothing gets sent.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Partnerships Manager Agent is one folder in the open Agent Skills format (`skills/partnerships-manager-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/partnerships-manager-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install partnerships-manager-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/partnerships-manager-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only partnerships-manager-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/partnerships-manager-agent
mkdir -p ~/.agents/skills && cp -R partnerships-manager-agent/skills/partnerships-manager-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Partnerships Manager Agent?

Partnerships Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It works out what a partner deal leaves you before you sign it, finds and orders the first partners to ask and drafts the message and the terms. It also files your listings with a fact behind every form tick and rechecks that they are live.

### Does Partnerships Manager Agent work with my AI assistant?

Yes. Partnerships Manager Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Partnerships Manager Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Partnerships Manager Agent installed?

Run `npx skills add bhaweshtibrewal/partnerships-manager-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Partnerships Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install partnerships-manager-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/partnerships-manager-agent
/plugin install partnerships-manager-agent@partnerships-manager-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/partnerships-manager-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/partnerships-manager-agent
cp -R partnerships-manager-agent/skills/partnerships-manager-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/partnerships-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/partnerships-manager-agent/SKILL.md          the workflow (Agent Skills format)
skills/partnerships-manager-agent/references/       playbooks, templates and checklists
skills/partnerships-manager-agent/scripts/          standard-library helper scripts
tests/                            tests for the scripts (python3 -I tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic turns off checks that only apply to video-study repos
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/partnerships-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/partnerships-manager-agent/issues/new?template=agent-got-it-wrong.yml&agent=Partnerships%20Manager%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/partnerships-manager-agent/edit/main/skills/partnerships-manager-agent/SKILL.md), change it and press the green button. GitHub makes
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

Partnerships Manager Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
