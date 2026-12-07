The tests exposed range parsing that used the upper experience bound and case-sensitive city/deduplication.
Parsing now uses the lower bound; city aliases and duplicate keys are normalized.
Added deterministic search filtering and newest-first ordering.
Added a dependency-free JSON GET /jobs API with city and q filters.
README now covers local use, tests, and container deployment.
No implementation or data was discarded; no deployment or publication was performed.
