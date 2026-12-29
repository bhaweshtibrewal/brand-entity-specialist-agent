# Diagnosing a weak brand query

Goal: when someone types the exact brand name, the official site is the first result, with the right logo, summary
and profiles around it. Before fixing anything, find out which problem you have.

## Run the brand query properly

- Use a private window, signed out, with personal results off where the engine allows it.
- Search the exact name on Google and Bing. Bing matters twice, because several AI assistants ground on it.
- Note the top ten results, whether the engine rewrote the query and which profiles appear.
- Results shift with place and history, so fix them: one region setting for every run, the exact query string in
  quotes in your notes, the date and a screenshot of the first page. Re-runs use the same region and string.
- Also search each entry in `common_misspellings` from the fact sheet. If the engine rewrites the real name into one
  of them, or the reverse, write it in the diagnosis table.

## Read what you see

| What you see | What it usually means | First move |
|---|---|---|
| The engine shows results for a different, more popular word | The engine reads the name as a misspelling of a bigger term. The entity is weak. | Entity work below. A file alone will not stop the rewrite. |
| The engine stops rewriting when told to search the exact term, and the site then ranks | Indexed, but the exact string is rare on the web | Consistent exact-name mentions on profiles and independent sites |
| Own social profiles outrank the site | The profiles carry stronger signals than the homepage | Fix homepage head tags and schema. Link profiles back to the site. |
| The site is missing even for a `site:` search | An indexing problem, not an entity problem | Run a crawl audit first: robots, noindex, canonicals, redirects |
| The site ranks but with a wrong title or summary | Head tags or schema disagree with each other | Freeze the facts. Align title, description and schema. |
| Unrelated companies with similar names fill the page | Name collision | Use the exact name plus a category word everywhere, consistently |

## Causes to check on the site

- Title, description and canonical rendered inside `<head>` in the raw HTML, not injected later.
- An Organization and WebSite graph on the homepage whose name equals the visible brand name.
- Duplicate homepage variants (query strings, trailing slashes, `www` and bare domain) collapsed into one URL.
- A substantive About page that states the same facts as the schema.

## What does not work

Buying links, link networks between your own sites, keyword-stuffed titles, dozens of thin subdomains and repeated
indexing requests. They add risk and do not fix the entity. Time and genuine searches for the exact name matter too.
