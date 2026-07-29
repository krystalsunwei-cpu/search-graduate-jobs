# Job record schema

Use UTF-8 CSV with these columns when creating a tracker or using the ranking script:

```text
title,employer,location,work_mode,canonical_url,requisition_id,source,posting_date,checked_date,status,employment_type,experience_min_years,role_alignment,qualification_match,constraint_compatibility,location_fit,freshness,preference_fit,confidence,requirements_evidence,constraints_evidence,gap,next_action,notes
```

## Values

- `status`: verified, needs review, ineligible, closed, duplicate, or unverified.
- Six score fields: integer or decimal from 0 through 5; leave blank when evidence is insufficient.
- `confidence`: high, medium, or low.
- Dates: ISO `YYYY-MM-DD` when known.
- `canonical_url`: remove analytics parameters while preserving parameters needed to identify the requisition.
- Evidence fields: concise quotation or faithful paraphrase plus where it appeared on the posting.

The ranking script adds `weighted_score` and `rank`. It does not decide eligibility.
