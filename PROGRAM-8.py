facts = {
    ("Human", "Socrates"),
    ("Human", "Plato")
}

rules = [
    ("Human", "Mortal"),
    ("Mortal", "Dies")
]

def forward_chaining(facts, rules, query):
    inferred = set(facts)

    while True:
        new_facts = set()

        if query in inferred:
            return True

        for condition, conclusion in rules:
            for predicate, constant in inferred:

                if predicate == condition:
                    new_fact = (conclusion, constant)

                    if new_fact not in inferred:
                        new_facts.add(new_fact)

        if not new_facts:
            return False

        for fact in sorted(new_facts):
            print("Inferred:", fact)

        inferred.update(new_facts)

query = ("Dies", "Socrates")

print("Initial Knowledge Base:")
for fact in sorted(facts):
    print(fact)

print("\nQuery:", query)
print("\nForward Reasoning:")

if forward_chaining(facts, rules, query):
    print("\nQuery is proved successfully!")
else:
    print("\nQuery cannot be proved.")
