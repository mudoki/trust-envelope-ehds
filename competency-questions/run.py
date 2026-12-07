"""Run the competency questions (one per requirement R1-R6) against the envelopes,
once as written and once with every proposed ext: term removed (core model only).
Usage: python run.py [envelopes_dir]"""
import sys, pathlib, rdflib

HERE = pathlib.Path(__file__).resolve().parent
ENV = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "envelopes"
EXT = "https://github.com/mudoki/trust-envelope-ehds#"
PREFIXES = (ENV / "prefixes.ttl").read_text()

# Which requirement each hand-off has to answer (Sect. 4 of the paper).
APPLIES = {
    "h1-ingestion.ttl":            ["R3"],
    "h2-primary-use.ttl":          ["R1", "R2"],
    "h3a-secondary-use-spe.ttl":   ["R1", "R4", "R5", "R6"],
    "h3b-secondary-use-vault.ttl": ["R1", "R2", "R4", "R5", "R6"],
}
sparql_prefixes = "\n".join(
    "PREFIX " + l.split()[1] + " " + l.split()[2] for l in PREFIXES.splitlines() if l.startswith("@prefix"))
queries = {f"R{i}": (HERE / f"cq{i}-r{i}.rq").read_text() for i in range(1, 7)}

def load(name, core_only):
    g = rdflib.Graph()
    g.parse(data=PREFIXES + (ENV / name).read_text(), format="turtle")
    if core_only:
        for s, p, o in list(g):
            if str(p).startswith(EXT) or str(o).startswith(EXT):
                g.remove((s, p, o))
    return g

rows, ok = [], True
for name, reqs in APPLIES.items():
    full, core = load(name, False), load(name, True)
    for r in reqs:
        a = bool(full.query(sparql_prefixes + queries[r]).askAnswer)
        b = bool(core.query(sparql_prefixes + queries[r]).askAnswer)
        ok &= a
        rows.append((r, name, a, b))

print(f"{'Req':4} {'Envelope':30} {'extended':9} {'core only':9}")
for r, n, a, b in sorted(rows):
    print(f"{r:4} {n:30} {'yes' if a else 'NO':9} {'yes' if b else 'no':9}")
sys.exit(0 if ok else 1)
