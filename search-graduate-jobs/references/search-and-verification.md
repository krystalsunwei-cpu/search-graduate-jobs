# Search and verification playbook

## Query construction

Combine one title family, one graduate signal, and one geography or source constraint. Examples:

```text
("software engineer" OR "software developer") ("new grad" OR junior OR "0-2 years") Toronto
site:jobs.lever.co (analyst OR "data analyst") (graduate OR junior) Canada
site:boards.greenhouse.io "university graduate" Canada
site:myworkdayjobs.com "entry level" "data" Ontario
```

Rotate title variants instead of relying on one giant query. Search company career sites separately for target employers. Use local-language variants where relevant.

## Source order

1. Employer career page
2. Employer-controlled ATS page
3. Government, university, or professional association board
4. Major job board linking to a canonical application page
5. Aggregator or social post as a discovery lead only

## Verification checklist

- Page names a specific title and employer.
- Application action is available and the page is not marked closed, filled, expired, or removed.
- Location and work mode are captured without guessing.
- Posting date comes from the page or structured metadata; otherwise record `unknown` and the date checked.
- Requirements and constraints come from the canonical description.
- Requisition ID is saved when present.
- URL is canonicalized and resolves without relying on a search-result redirect.

## Common traps

- "Entry level" roles requiring 3–5 years: retain only as stretch when the requirements are flexible, otherwise mark ineligible.
- Talent communities and generic landing pages: do not count as openings.
- Evergreen pipelines: label them as pipelines, not current requisitions.
- Reposts: prefer the newest canonical record while preserving the original requisition ID.
- Salary estimates supplied by a job board: distinguish them from employer-posted compensation.
- Search snippets: use for discovery, never as sole verification.
