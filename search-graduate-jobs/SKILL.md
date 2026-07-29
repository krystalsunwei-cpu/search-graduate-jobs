---
name: search-graduate-jobs
description: Find, verify, compare, rank, and track internships, co-ops, entry-level, university-graduate, and early-career jobs for a new graduate. Use when a user asks to search for jobs, discover suitable roles or employers, build job-search queries, create a shortlist, assess fit against a resume or preferences, remove duplicate or stale postings, organize an application pipeline, or decide which roles to apply to first.
---

# Search Graduate Jobs

Build a trustworthy, evidence-backed job shortlist tailored to the candidate. Optimize for real opportunities and next actions, not a long list of links.

## Operating principles

- Treat candidate-provided facts and constraints as authoritative. Never invent skills, experience, work authorization, location flexibility, or preferences.
- Search the live web because postings change quickly. Prefer employer career pages and ATS pages over aggregators.
- Separate stated facts from inference. Quote or closely paraphrase requirements and cite the posting URL.
- Never claim a role is open until its application page is reachable and shows no closed/filled notice.
- Treat "entry level" as a search clue, not proof. Inspect required experience and seniority.
- Exclude discriminatory proxies and protected traits from scoring.
- Ask only for missing information that materially changes the search. Otherwise state assumptions and proceed.
- Do not apply, submit forms, contact people, or expose private candidate information without explicit approval.

## Workflow

### 1. Build or update the candidate profile

Read all candidate material available in the conversation and workspace, including resumes, portfolios, prior job lists, and stated preferences. Normalize it using `references/candidate-profile.md`.

If core inputs are absent, begin with reasonable defaults and label them:

- role families: infer only from demonstrated education or skills;
- geography: current location plus remote roles in the same country;
- seniority: internship, co-op, new graduate, university graduate, junior, associate, or 0–2 years;
- date window: prioritize postings from the last 14 days, then expand to 30 days;
- exclusions: roles requiring credentials, clearance, language, or work authorization not established by the candidate.

Persist a profile only when the user asks to save it. Preserve source wording for hard constraints.

### 2. Translate the profile into a search plan

Create a compact search matrix across:

- 2–5 role families and close title variants;
- target locations, remote/hybrid/on-site preferences, and commute limits;
- graduate signals such as `new grad`, `university graduate`, `early career`, `junior`, `associate`, and `0-2 years`;
- employer career sites, common ATS domains, relevant job boards, and government/university boards;
- negative terms for clearly irrelevant seniority or specialties.

Read `references/search-and-verification.md` before conducting a broad search or when results are noisy.

### 3. Discover broadly, then verify deeply

Search in batches and record each plausible posting. Open the canonical employer or ATS page and capture:

- title, employer, location, work mode, and canonical URL;
- posting date or best available freshness evidence;
- employment type and seniority signal;
- required and preferred qualifications;
- compensation when stated;
- work authorization, sponsorship, clearance, travel, or language constraints;
- closing date and application status;
- short evidence snippets or precise paraphrases supporting the record.

Do not silently discard ambiguous roles. Put them in `needs review` with the reason.

### 4. Normalize and deduplicate

Use one row per role and the columns defined in `references/job-record-schema.md`. Deduplicate in this order:

1. canonical URL after removing tracking parameters;
2. employer plus requisition ID;
3. normalized employer, title, and location;
4. clear reposts of the same opening.

Keep the employer/ATS source when duplicates disagree. Mark aggregator-only leads as unverified.

### 5. Gate and rank

Apply hard constraints before scoring. Mark a role `ineligible`, with evidence, when it has a confirmed non-negotiable mismatch. Do not treat an unmentioned criterion as a mismatch.

For remaining roles, score each dimension from 0–5:

- role alignment: 30%;
- demonstrated qualification match: 25%;
- hard-constraint compatibility: 20%;
- location/work-mode fit: 10%;
- freshness: 10%;
- candidate preference fit: 5%.

Calculate `weighted_score = 20 * sum(weight * dimension_score)`. Also give a confidence of high, medium, or low based on evidence completeness. A high fit with low confidence must remain visibly low confidence.

Use `scripts/rank_jobs.py` for a repeatable CSV pass. Run `python3 scripts/rank_jobs.py --help` for its interface. Human review remains required for eligibility and evidence quality.

### 6. Report an actionable shortlist

Lead with the best verified opportunities. For each shortlisted role include:

- rank, score, confidence, employer, title, location/work mode, and posting date;
- why it fits, grounded in candidate facts;
- the largest gap or uncertainty;
- deadline or urgency when known;
- canonical application link;
- recommended next action.

Group the remainder as `stretch`, `needs review`, `ineligible`, `closed`, or `duplicate`. State the search date, sources searched, assumptions, and coverage gaps. If nothing qualifies, explain why and propose the smallest useful expansion to titles, location, or date range.

### 7. Support follow-through

When requested, append or update the user's tracker without erasing manual notes. Use stable keys (canonical URL or requisition ID), preserve prior status, and flag changes such as closed roles or revised deadlines. Draft tailored application materials only after the user selects roles.

## Quality bar

Before delivering results, confirm that:

- every shortlisted link resolves to a specific job page;
- every hard-constraint conclusion has evidence;
- the same opening appears only once;
- dates use absolute values and include the timezone when relevant;
- scores are comparable and accompanied by confidence;
- candidate gaps are described honestly without discouraging reasonable stretch applications;
- the response distinguishes verified openings from leads.
