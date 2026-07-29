# Candidate profile

Use this structure as working memory for a search. Keep unknown fields explicitly unknown; do not infer sensitive traits.

```yaml
identity:
  preferred_name: unknown
  current_location: unknown
education:
  degree: unknown
  field: unknown
  institution: unknown
  graduation_date: unknown
evidence:
  skills: []
  experience: []
  projects: []
  certifications: []
targets:
  role_families: []
  industries: []
  locations: []
  work_modes: []
  employment_types: [full-time]
constraints:
  work_authorization: unknown
  sponsorship_needed: unknown
  earliest_start_date: unknown
  relocation: unknown
  travel_limit: unknown
  compensation_floor: unknown
preferences:
  priorities: []
  avoid: []
search_state:
  last_search_date: unknown
  sources_checked: []
  open_questions: []
```

## Evidence rules

- Attach important claims to a source: candidate statement, resume, portfolio, or prior confirmed profile.
- Distinguish `required` constraints from `preferred` choices.
- Do not store age, race, religion, disability, health, family status, or other protected/sensitive traits for ranking.
- Treat graduation date as a program-eligibility fact only when a posting explicitly uses a graduation window.
