The tests exposed range parsing that used the upper experience bound and case-sensitive city/deduplication.
Parsing now uses the lower bound; city aliases and duplicate keys are normalized.
Added deterministic search filtering and newest-first ordering.
Added a dependency-free JSON GET /jobs API with city and q filters.
README documents local use, the exact pytest -q command, and container deployment.
No implementation or data was discarded.
The code is published in the public GitHub repository; no live hosting deployment has been completed.
