# pqc-migration-tracker

**Tracking the global transition to post-quantum cryptography — and what
it reveals about who is and isn't prepared for Q-Day.**

## What this is

A structured, continuously updated dataset and dashboard tracking
post-quantum cryptography (PQC) migration status across:

- US federal agencies (per NSM-10 and OMB M-23-02 timelines)
- NIST PQC standard adoption (FIPS 203/204/205) by major tech vendors
- Browser and TLS library support (Chrome, Firefox, OpenSSL, BoringSSL)
- National policies (EU, UK, China, Five Eyes nations)

This project exists because the public conversation about "store now,
decrypt later" threats is almost entirely qualitative. There is no single
place to see, quantitatively, how far along the actual migration is —
which makes it hard to have an informed debate about how urgent the
threat really is.

## Why this matters

A sufficiently large fault-tolerant quantum computer running Shor's
algorithm breaks RSA and ECC — the cryptographic backbone of essentially
all internet security. The technical timeline for that computer existing
is genuinely uncertain. The defensive timeline — how fast organizations
migrate to quantum-resistant algorithms — is something we can actually
measure today. This project measures it.

## What's in the repo

```
data/
  agency_status.csv       — per-agency PQC migration milestones, sourced
                             from public OMB/agency disclosures
  vendor_support.csv       — TLS/crypto library PQC support by version
  national_policy.csv      — country-level PQC policy timelines
notebooks/
  01_data_collection.ipynb — scraping/parsing public disclosure documents
  02_analysis.ipynb        — gap analysis: who's behind schedule
dashboard/
  app.py                   — Streamlit dashboard visualizing migration
                             progress against NIST/NSM-10 deadlines
sources.md                  — full citation list for every data point
```

## Methodology note

Every data point is sourced from a public document (agency disclosure,
vendor changelog, government policy paper) and cited in `sources.md`.
No data point is estimated or inferred without being explicitly marked
as such. This project is meant to be defensible as a primary reference,
not just a visualization.

## Status

🚧 Early stage. Currently tracking US federal agencies and the top 10
TLS implementations by market share. Planned expansion to EU member
states and major cloud providers (AWS, Azure, GCP) in the next phase.

## Why I'm building this

This sits at the intersection of my technical work on topological
quantum computing (see [isef-2027-bdg-eigensolver](../isef-2027-bdg-eigensolver))
and my interest in how quantum computing progress should inform national
security policy timelines. A tool like this is the kind of quantitative
grounding that's currently missing from public PQC policy debate — and
exactly the kind of project I think belongs at the intersection of
technical credibility and policy relevance.

## License

MIT
