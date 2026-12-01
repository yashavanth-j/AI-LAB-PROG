from itertools import product

def knowledge_base(model):
    P = model["P"]
    Q = model["Q"]
    R = model["R"]

    return P and (not P or Q) and (not Q or R)

def query(model):
    return model["R"]

def entails(symbols):
    result = True

    print("P\tQ\tR\tKB\tQuery")
    print("-------------------------------------")

    for values in product([False, True], repeat=len(symbols)):
        model = dict(zip(symbols, values))

        kb_value = knowledge_base(model)
        query_value = query(model)

        print(*values, kb_value, query_value, sep="\t")

        if kb_value and not query_value:
            result = False

    return result

symbols = ["P", "Q", "R"]

print("Knowledge Base: P AND (P -> Q) AND (Q -> R)")
print("Query: R\n")

if entails(symbols):
    print("\nKnowledge Base entails the Query.")
else:
    print("\nKnowledge Base does not entail the Query.")
