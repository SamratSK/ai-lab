def match(pattern, fact, env):
    if pattern[0] != fact[0] or len(pattern) != len(fact):
        return None
    bound = env.copy()
    for term, value in zip(pattern[1:], fact[1:]):
        if term.startswith("?"):
            if bound.setdefault(term, value) != value:
                return None
        elif term != value:
            return None
    return bound


def forward_chain(facts, rules, query):
    facts = set(facts)
    while query not in facts:
        inferred = set()
        for premises, head in rules:
            bindings = [{}]
            for premise in premises:
                bindings = [
                    new for env in bindings for fact in facts
                    if (new := match(premise, fact, env)) is not None
                ]
            for env in bindings:
                inferred.add((head[0], *(env.get(t, t) for t in head[1:])))
        new_facts = inferred - facts
        if not new_facts:
            return False
        for fact in sorted(new_facts):
            print("Derived:", fact)
        facts.update(new_facts)
    return True


facts = {("Parent", "Ada", "Ben"), ("Parent", "Ben", "Cara")}
rules = [
    ([("Parent", "?x", "?y")], ("Ancestor", "?x", "?y")),
    ([("Parent", "?x", "?y"), ("Ancestor", "?y", "?z")],
     ("Ancestor", "?x", "?z")),
]
query = ("Ancestor", "Ada", "Cara")
print("Query:", query)
print("Entailed:", forward_chain(facts, rules, query))
