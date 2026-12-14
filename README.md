# Companion material

Companion material for Trusted Data Exchanges Across Regulatory Boundaries: Extending Trust Envelopes for Health Data under the GDPR, Data Act and EHDS, 21st IFIP Summer School on Privacy and Identity Management, Leuven, 2026 (Sect. 5.2 and Listing 1).

## Envelopes

| File                                    | Hand-off                                                      | Disclosing party        | Requirements it must answer |
| --------------------------------------- | ------------------------------------------------------------- | ----------------------- | --------------------------- |
| `envelopes/h1-ingestion.ttl`            | H1, the manufacturer makes the readings available on request (Data Act Art. 4.1)            | Manufacturer            | R3                          |
| `envelopes/h2-primary-use.ttl`          | H2, the GP reads from the vault                               | Vault                   | R1, R2                      |
| `envelopes/h3-secondary-use.ttl` | H3, the vault releases to a research institution on consent (Listing 1) | Vault | R1, R2, R4, R5, R6 |

`sequence-diagram.pdf`: message sequence of the secondary-use hand-off (H3), Sect. 5.3.

Shared prefixes are in `envelopes/prefixes.ttl`. Core terms follow the
[Trust Envelope specification](https://w3id.org/trustenvelope); `te-legal:` terms are the paper's proposed extensions (Sect. 5.1), under the namespace `https://w3id.org/trustenvelope/legal/eu#`, which will resolve once the vocabulary is published there. Until then, the terms are defined in vocab/te-legal.ttl, the file proposed to the Trust Envelope specification.
Requests follow the evaluation request model of the ODRL evaluator (`sotw:`, https://w3id.org/force/sotw). Legal bases are ODRL constraints with `dpv:LegalBasis` as left operand.
Signatures are placeholders.

## Competency questions

Each requirement R1 to R6 is written as a SPARQL `ASK` query in `competency-questions/`.
`run.py` runs every applicable query twice per envelope: once as written, and once with
every `te-legal:` triple removed, which simulates the Trust Envelope core model alone.

```
pip install rdflib
python competency-questions/run.py
```


## Licence

CC0 1.0 Universal (see `LICENSE`).