# Sources

Full citation list for every data point in `data/`. Each row in the CSVs
carries a `source` field; this file expands those into full citations.
Data points not yet backed by a primary document are marked `[ESTIMATE]`
in the relevant CSV's notes — none currently are, but this file is the
place to log them as the dataset grows.

## Federal policy

- White House, National Security Memorandum 10 (NSM-10), "Promoting
  United States Leadership in Quantum Computing While Mitigating Risks to
  Vulnerable Cryptographic Systems," May 2022.
- Office of Management and Budget, M-23-02, "Migrating to Post-Quantum
  Cryptography," November 2022.
- NSA, "Commercial National Security Algorithm Suite 2.0 (CNSA 2.0)" fact
  sheet, September 2022.

## Standards

- NIST, FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA), August
  2024.
- NIST Computer Security Resource Center, "Post-Quantum Cryptography"
  project status page (ongoing).

## Vendor / implementation

- OpenSSL Project, OpenSSL 3.5 release notes, April 2025.
- Google, BoringSSL changelog and Chrome release notes (X25519MLKEM768
  hybrid key exchange), 2024.
- Mozilla, Firefox release notes, October 2024.
- Cloudflare Blog, posts on default post-quantum key exchange rollout,
  2024.
- AWS Security Blog, posts on AWS-LC / s2n-tls and s2n-quic PQC support,
  2024.
- Microsoft Security Blog, posts on SymCrypt PQC support, 2024.
- Apple, "iMessage with PQ3: The new state of the art in quantum-secure
  messaging," February 2024.
- IBM Newsroom, announcements on IBM z16/z17 quantum-safe cryptography,
  2024.

## National policy

- European Union Agency for Cybersecurity (ENISA), post-quantum
  cryptography roadmap.
- UK National Cyber Security Centre (NCSC), "Next steps in preparing for
  post-quantum cryptography," 2023.
- Germany BSI, Technical Guideline TR-02102-1.
- France ANSSI, views on post-quantum cryptography migration.
- Canadian Centre for Cyber Security, PQC migration advisory, 2023.
- Australian Signals Directorate, PQC guidance, 2023.
- Japan CRYPTREC, public monitoring reports.
- Singapore Cyber Security Agency (CSA), PQC guidelines, 2023.
- China: limited public disclosure; OSCCA public statements only —
  flagged as early-stage / low-confidence in `data/national_policy.csv`.

## Notes on methodology

Where an agency or vendor has not made a specific commitment publicly,
the corresponding field is left as `No` / `Not Started` / `N/A` rather
than inferred. Target years reflect the latest publicly stated deadline,
not a projection. As primary documents are added or updated, update both
the relevant CSV row and the citation here in the same commit.
