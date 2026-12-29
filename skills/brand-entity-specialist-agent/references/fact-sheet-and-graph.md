# The fact sheet and the entity graph

## Freeze one fact sheet

Write it once in `facts.json` (start from `assets/facts.example.json`). Every other place copies it.

| Field | Rule |
|---|---|
| name | Exact spelling and casing. Never vary it, not even in a footer. |
| legal_name | One legal form only. Pick "Ltd" or "Limited" and keep it. |
| summary | One plain sentence: who it helps and what it does. Reuse it word for word. |
| url | The single canonical https origin. |
| logo | A square image on a light background, crawlable, at least a few hundred pixels wide. |
| founded | The real date. Do not round. |
| founder | Name and a personal site or profile. |
| headquarters | One real place, never a list of cities. |
| profiles | Only live accounts you own whose name and summary already match. |

Then copy it into the homepage title and H1, the About page, the footer, the schema, the llms.txt file, each
profile bio, directory listings and the press kit. Run `scripts/entity_consistency.py` over the pages and saved
profile text until it reports no mismatches.

## The entity graph

One JSON-LD block in the homepage `<head>`, rendered on the server, with nodes linked by `@id`:

- **WebSite**: `name` equal to the brand name, `url`, `publisher` pointing at the Organization.
- **Organization** (or a fitting subtype): `name`, `legalName`, `url`, `logo`, `description` (the summary),
  `foundingDate`, `founder`, `sameAs` (only the profiles in the fact sheet), plus `parentOrganization` or
  `subOrganization` when a real group structure exists.
- **Person** for the founder: `name`, `url`, `jobTitle`, `sameAs`. A personal site with a Person node that links to
  each company by its exact name ties a portfolio together openly.

Validate with a schema validator and the engine's rich results tool. Schema and visible text have to state the same
facts. Do not add markup for result types an engine has retired. Check the engine's current docs.

## Several brands under one owner

- Show real relationships openly: the parent site lists each company, each company points to the parent and the
  founder's site links all of them.
- Each site needs its own purpose and content. Sites that exist mainly to link to each other look like a link
  scheme. Many near-identical domains look like doorway pages.
- Prefer folders on one strong domain over many thin subdomains, unless the subdomain hosts a truly distinct product.
