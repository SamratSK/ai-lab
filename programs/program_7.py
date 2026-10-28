from itertools import product


def countermodel(symbols, knowledge_base, query):
    for values in product((False, True), repeat=len(symbols)):
        model = dict(zip(symbols, values))
        if all(statement(model) for statement in knowledge_base):
            if not query(model):
                return model
    return None


symbols = ("Rain", "Wet", "Cold")
knowledge_base = [
    lambda m: m["Rain"],
    lambda m: not m["Rain"] or m["Wet"],
]
for name in ("Wet", "Cold"):
    counterexample = countermodel(
        symbols, knowledge_base, lambda model: model[name]
    )
    print(f"KB entails {name}: {counterexample is None}")
    if counterexample is not None:
        print("Counterexample:", counterexample)
