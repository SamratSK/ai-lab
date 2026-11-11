from itertools import count


def to_cnf(formula):
    fresh = count(1)

    def render_term(term, env):
        if isinstance(term, tuple):
            name, *args = term
            return f"{name}({', '.join(render_term(t, env) for t in args)})"
        return env.get(term, term)

    def clauses(node, env, universals, negated=False):
        op, *args = node
        if op == "not":
            return clauses(args[0], env, universals, not negated)
        if op == "implies":
            a, b = args
            return clauses(("or", ("not", a), b), env, universals, negated)
        if op in ("forall", "exists"):
            variable, body = args
            index = next(fresh)
            if (op == "forall") != negated:
                term = f"?v{index}"
                return clauses(body, {**env, variable: term},
                               (*universals, term), negated)
            term = f"$sk{index}"
            if universals:
                term += f"({', '.join(universals)})"
            return clauses(body, {**env, variable: term}, universals, negated)
        if op in ("and", "or"):
            a, b = (clauses(arg, env, universals, negated) for arg in args)
            if (op == "and") != negated:
                return a + b
            return [left | right for left in a for right in b]

        atom = render_term(node, env)
        return [frozenset({("~" if negated else "") + atom})]

    return clauses(formula, {}, ())


# Every student knows someone who is a mentor.
formula = ("forall", "?x", ("implies", ("Student", "?x"),
           ("exists", "?y", ("and", ("Knows", "?x", "?y"),
                             ("Mentor", "?y")))))
print("Input: forall x (Student(x) -> exists y (Knows(x,y) AND Mentor(y)))")
print("Clauses (remaining variables are universally quantified):")
for clause in to_cnf(formula):
    print(" OR ".join(sorted(clause)))
