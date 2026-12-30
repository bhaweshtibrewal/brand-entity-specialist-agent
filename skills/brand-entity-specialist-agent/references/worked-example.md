# Worked example (invented)

A six-person company sells a docs tool under a coined name, "Exampleo". Searching the exact name shows results for the
ordinary word "example" and the query is rewritten to it. Every name and number below is invented.

## 1. Diagnose

Private window, signed out, region fixed to one country. Query string `"Exampleo"`, 2 March, screenshot saved.

| Engine | Own site rank | Rewrite | Profiles in top 10 |
|---|---|---|---|
| Engine A | 7 | yes, to "Example" | professional network page (rank 2) |
| Engine B | 3 | no | code host org (rank 5) |

The site is indexed (a site-only search shows 14 pages), so this is entity work, not a crawl problem.

## 2. Freeze the facts

`facts.json`: name `Exampleo`, legal name `Exampleo Software Ltd`, founded 2025, one summary line,
`common_misspellings: ["Exampel", "ExampleO"]`, `former_names: ["Exampledocs"]`.

## 3. Measure drift

`python3 S/entity_consistency.py facts.json home.html about.html footer.html bio-network.txt bio-codehost.txt`

Before: 4 mismatches and 1 warning. "ExampleO" in the footer, "Exampleo Software Limited" on the About page, founding year 2024 in one
bio, an Organization name "Exampleo App" in the JSON-LD (the four mismatches), and "Exampledocs" still in the code host bio (the warning).

## 4. Fix

The fact sheet goes to the SEO Implementation Engineer Agent, which builds the JSON-LD graph and llms.txt from it.
The owner fixes the footer and About page. A person updates both bios from the drafts. After: 0 mismatches and no warning.

## 5. Corroboration plan (next five)

| Place | Draft ready | Owner | Status |
|---|---|---|---|
| Official company register entry check | yes | founder | done, name matches |
| Package registry page for the CLI | yes | engineer | to do |
| Two software review listings | yes | founder | to do |
| One podcast on docs tooling | pitch drafted | founder | asked |

## 6. Expectations

Site and profiles: this week. Rewrites stop only after independent mentions build up, often over months. No
knowledge base entry until two independent published sources exist.
