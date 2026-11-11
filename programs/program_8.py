def opposite(literal):
    return literal[1:] if literal.startswith("~") else "~" + literal


def format_clause(clause):
    return " OR ".join(sorted(clause)) or "{}"


def prove(knowledge_base, query):
    negated_query = frozenset({opposite(query)})
    clauses = list(dict.fromkeys([*knowledge_base, negated_query]))
    known = set(clauses)
    if frozenset() in known:
        return True

    frontier = 0
    while frontier < len(clauses):
        left = clauses[frontier]
        for right in clauses[:frontier]:
            for literal in sorted(left):
                complement = opposite(literal)
                if complement not in right:
                    continue
                merged = (left - {literal}) | (right - {complement})
                if any(opposite(item) in merged for item in merged):
                    continue
                if merged in known:
                    continue
                print(f"{format_clause(left)} + {format_clause(right)}"
                      f" -> {format_clause(merged)}")
                if not merged:
                    return True
                known.add(merged)
                clauses.append(merged)
        frontier += 1
    return False


kb = [frozenset(c) for c in ({"P"}, {"~P", "Q"}, {"~Q", "R"})]
print("KB entails R:", prove(kb, "R"))
print("KB entails S:", prove(kb, "S"))
