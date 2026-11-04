def is_variable(term):
    return isinstance(term, str) and term.startswith("?")


def substitute(term, bindings):
    if is_variable(term) and term in bindings:
        return substitute(bindings[term], bindings)
    if isinstance(term, tuple):
        return (term[0], *(substitute(t, bindings) for t in term[1:]))
    return term


def occurs(variable, term):
    if isinstance(term, tuple):
        return any(occurs(variable, arg) for arg in term[1:])
    return variable == term


def unify(left, right):
    bindings = {}
    pending = [(left, right)]
    while pending:
        a, b = (substitute(term, bindings) for term in pending.pop())
        if a == b:
            continue
        if is_variable(b) and not is_variable(a):
            a, b = b, a
        if is_variable(a):
            if occurs(a, b):
                return None
            bindings[a] = b
        elif (isinstance(a, tuple) and isinstance(b, tuple)
              and a[0] == b[0] and len(a) == len(b)):
            pending.extend(zip(a[1:], b[1:]))
        else:
            return None
    return {v: substitute(t, bindings) for v, t in sorted(bindings.items())}


print("Unifier:", unify(("P", "?x", ("f", "?y")),
                       ("P", "alice", ("f", "bob"))))
print("Occurs check:", unify("?x", ("f", "?x")))
