# Changelog

All notable changes to Partnerships manager are listed here. Versions follow semantic versioning.

## v0.5.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.2

- The page has a new title: "Partnerships Manager: say yes only to partner deals that pay". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

- Fixed: a `url` in the register could be a `file://` address. `listing_recheck.py` then opened that file and put its text on the screen or into the proof CSV. Only http and https are asked now. If you ran an older version on a register that others fill in, look through your proof files before you share them.
- Fixed: a redirect could lead to a machine in your own network, and the answer was written down as proof. Such addresses are not asked now, also when they stand in the register. When another public host answered, the new last column `ended_at` says where.
- Fixed: `--out` replaced any file, also last month's proof. It must be a new file now, else the script stops before the first request.
- Fixed: names from the register could carry codes that change your terminal or a formula that runs in a spreadsheet. Codes are left out and a cell that starts with `=`, `+`, `-` or `@` gets an apostrophe in front.

## v0.5.0

- New: `partner_deal.py` works out a referral share, a reseller discount or a bounty: what you keep, the highest rate that works, the
  bad case and a stop point. It says DO NOT SIGN when the deal loses money. Tests included.
- New: `references/partner-deal.md` with what twelve known programmes pay (read on their own pages on 31 December 2026), a first
  message, one page of terms to start from and the first 90 days.
- Changed: the choice of places to list belongs to VP Go To Market Agent. This agent files the listings and looks after them.
- Changed: `references/partner-programme.md` is about finding and ordering the first ten names. The private partner map and the
  weekly register report are gone.
- `SKILL.md` is shorter and gives a first result before it asks anything.

## v0.4.1

Fixes to `listing_recheck.py`. Run it again on registers where you filled `expect`: some rows were called live without that text being looked for.

- Fixed: a page that answers "this listing was not found" with status 200 counted as live, even with `expect` filled. The text is now looked for on the page when the row has no `api_url`.
- Fixed: an empty register gave "0 listings checked" and passed. No rows or no `url` column is now exit 2.
- Fixed: a register saved by Excel lost its first column. Byte order marks, semicolons and tabs are read.
- Fixed: `--out` with the name of the register replaced the register. That is now refused.
- It says how many rows have no `expect` text, because for those rows live means only that the page answered.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `partnerships-manager-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
