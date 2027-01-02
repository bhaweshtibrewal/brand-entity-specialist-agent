# Changelog

All notable changes to Brand Entity Specialist Agent are listed here. Versions follow semantic versioning.

## v0.5.5

Fixes to `entity_consistency.py`. Some of these gave a false "consistent", so run it again on pages you passed before.

- Fixed: a page with `Exampleo Inc` passed when the fact sheet says `Ltd`. Another legal form is a MISMATCH now. Ordinary words such as company and limited do not count.
- Fixed: a meta description, title or image text was skipped when the page has no quotes around its attributes, as many built pages do.
- Fixed: with `--fetch` a page over 2 MB was read only in part, without a word. It is an ERROR now.
- Fixed: a PDF, a Word file or an image counted as checked. It is an ERROR now that asks for a text file.
- Fixed: a brand name that looks like a domain, such as `Exampleo.ai`, was never found. The same was true for such a misspelling and such a former name.
- Fixed: a file with the older Windows letters lost its accents, so a name such as `Caféo` was not found.
- Fixed: a year in a script, a style or a comment was taken for the founding year.
- Fixed: a brand founded before 1900 could not be checked at all.
- Fixed: a summary with a bold word in it was said not to be word for word.

## v0.5.4

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.3

- The page has a new title: "Brand Entity Specialist: make it clear to Google and AI who you are". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.2

Fixes to `entity_consistency.py`.

- Fixed: with `--fetch` a page could send the check on to any other host, also inside your own network. The result then stood under the address you gave. That is now an ERROR that names the new address. With or without `www.` counts as the same host.
- Fixed: a page with many comments, tags or hyphens that never end could keep the check busy without an end.
- Fixed: a broken JSON-LD block with very many brackets crashed the run. It is a MISMATCH like any other block that does not parse.

## v0.5.1

Fixes to `entity_consistency.py`. Some of these gave a false "consistent", so run it again on pages you passed before.

- Fixed: an empty page, or a page whose text is built by JavaScript, was "consistent". It is an error now, and exit 2 when no source could be checked.
- Fixed: `founded: 2021` written as a number crashed the check. A date with a day in it (January 15, 2019) and `foundingDate` in JSON-LD are compared too.
- Fixed: a known misspelling was missed in lower case, over a line break, in the meta description, in the social title and in image alt text.
- Fixed: a legal name with two forms ("Pvt Ltd" against "Private Limited") passed.
- Fixed: a single text where the fact sheet needs a list was read letter by letter.
- Fixed: a name with `&` was not found on a page that writes `&amp;`.
- Fixed: a fact sheet with a byte order mark and unusual JSON-LD values crashed the check.

## v0.5.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.4.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.3.0

- Corrected the worked example: the drift check finds 4 mismatches and 1 warning, not 6 mismatches.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `brand-entity-specialist-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
