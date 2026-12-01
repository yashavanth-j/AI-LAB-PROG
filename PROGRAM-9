def resolve(c1, c2):
    resolvents = []

    for literal in c1:
        if literal.startswith("~"):
            complement = literal[1:]
        else:
            complement = "~" + literal

        if complement in c2:
            new_clause = (c1 - {literal}) | (c2 - {complement})
            resolvents.append(new_clause)

    return resolvents

def resolution(clauses):
    clauses = [frozenset(c) for c in clauses]

    while True:
        new = set()

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                results = resolve(clauses[i], clauses[j])

                for result in results:
                    if not result:
                        print("Empty clause derived!")
                        return True

                    if result not in clauses and result not in new:
                        print("Resolved:", sorted(result))
                        new.add(result)

        if not new:
            return False

        clauses.extend(sorted(new, key=lambda c: sorted(c)))

# Knowledge Base after substitution and CNF conversion
kb = [
    {"Human(Socrates)"},
    {"~Human(Socrates)", "Mortal(Socrates)"},
    {"~Mortal(Socrates)"}
]

print("Query: Mortal(Socrates)")
print("Resolution Steps:")

if resolution(kb):
    print("Query is proved successfully!")
else:
    print("Query cannot be proved.")
