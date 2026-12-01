def is_variable(x):
    return isinstance(x, str) and x.startswith("?")

def unify(x, y, substitution):

    if substitution is None:
        return None

    if x == y:
        return substitution

    if is_variable(x):
        return unify_variable(x, y, substitution)

    if is_variable(y):
        return unify_variable(y, x, substitution)

    if isinstance(x, tuple) and isinstance(y, tuple):
        if len(x) != len(y) or x[0] != y[0]:
            return None

        for a, b in zip(x[1:], y[1:]):
            substitution = unify(a, b, substitution)

        return substitution

    return None

def occurs(var, x, substitution):
    if var == x:
        return True

    if is_variable(x) and x in substitution:
        return occurs(var, substitution[x], substitution)

    if isinstance(x, tuple):
        return any(occurs(var, a, substitution) for a in x[1:])

    return False

def unify_variable(var, x, substitution):
    if var in substitution:
        return unify(substitution[var], x, substitution)

    if is_variable(x) and x in substitution:
        return unify(var, substitution[x], substitution)

    if occurs(var, x, substitution):
        return None

    substitution[var] = x
    return substitution

expr1 = ("Knows", "?x", "John")
expr2 = ("Knows", "Mary", "?y")

print("Expression 1:", expr1)
print("Expression 2:", expr2)

result = unify(expr1, expr2, {})

if result is not None:
    print("Unification Successful!")
    print("Most General Unifier:", result)
else:
    print("Unification Failed!")
