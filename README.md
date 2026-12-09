# Companion material

Companion material for Trusted Data Exchanges Across Regulatory Boundaries: Extending Trust Envelopes for Health Data under the GDPR, Data Act and EHDS, 21st IFIP Summer School on Privacy and Identity Management, Leuven, 2026 (Sect. 5.3).

sequence-diagram.pdf: message sequence for the secondary-use hand-off (H3b), moved out of the paper for space

## Envelopes

| File                                    | Hand-off                                                      | Disclosing party        | Requirements it must answer |
| --------------------------------------- | ------------------------------------------------------------- | ----------------------- | --------------------------- |
| `envelopes/h1-ingestion.ttl`            | H1, device data into the vault (Data Act Art. 3.1)            | Manufacturer            | R3                          |
| `envelopes/h2-primary-use.ttl`          | H2, the GP reads from the vault                               | Vault                   | R1, R2                      |
| `envelopes/h3a-secondary-use-spe.ttl`   | H3a, secondary use as the EHDS is enacted                     | Health Data Access Body | R1, R4, R5, R6              |
| `envelopes/h3b-secondary-use-vault.ttl` | H3b, forward-looking: the vault releases directly (Listing 1) | Vault                   | R1, R2, R4, R5, R6          |

Shared prefixes are in `envelopes/prefixes.ttl`. Core terms follow the
[Trust Envelope specification](https://w3id.org/trustenvelope); `te-legal:` terms are the paper's proposed extensions (Sect. 5.1), under the namespace `https://w3id.org/trustenvelope/legal/eu#`, which will resolve once the vocabulary is published there.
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