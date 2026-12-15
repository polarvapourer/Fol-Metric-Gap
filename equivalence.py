# @Author: Ibrahim Bashir
# @Date: 15 December 2026
# @Version: 1.0.0

"""Step 2: test whether two formulas mean the same thing, by brute force.

An "interpretation" decides which things have which properties. For a domain of
size 2 (things 0 and 1) and a predicate Student, one interpretation says
"Student is true of thing 0 only". We try EVERY interpretation on domains of
size 1, 2 and 3 and compare the two formulas on each.

  * If they disagree somewhere, that interpretation is a counterexample and the
    formulas are definitely NOT equivalent.
  * If they never disagree, they agree on small domains only. That is evidence,
    not proof, for larger domains.
"""

import itertools

from fol_parser import parse, predicate_arities, FormulaError


def evaluate(tree, interpretation, domain, assignment):
    # Work out whether `tree` is true. `assignment` maps variable names to things.
    kind = tree[0]
    if kind == "pred":
        values = tuple(assignment[name] for name in tree[2])
        return values in interpretation[tree[1]]
    if kind == "not":
        return not evaluate(tree[1], interpretation, domain, assignment)
    if kind == "and":
        return evaluate(tree[1], interpretation, domain, assignment) and evaluate(
            tree[2], interpretation, domain, assignment
        )
    if kind == "or":
        return evaluate(tree[1], interpretation, domain, assignment) or evaluate(
            tree[2], interpretation, domain, assignment
        )
    if kind == "imp":
        return (not evaluate(tree[1], interpretation, domain, assignment)) or evaluate(
            tree[2], interpretation, domain, assignment
        )
    if kind == "iff":
        return evaluate(tree[1], interpretation, domain, assignment) == evaluate(
            tree[2], interpretation, domain, assignment
        )
    # The two remaining kinds are the quantifiers: ("all", variable, body) etc.
    variable, body = tree[1], tree[2]
    results = (
        evaluate(body, interpretation, domain, {**assignment, variable: thing})
        for thing in domain
    )
    return all(results) if kind == "all" else any(results)


def _all_extensions(arity, size):
    # Every possible 'which tuples are true' choice for one predicate.
    tuples = list(itertools.product(range(size), repeat=arity))
    for mask in range(2 ** len(tuples)):
        yield frozenset(t for index, t in enumerate(tuples) if (mask >> index) & 1)


def all_interpretations(arities, size):
    # Yield every interpretation (a dict: predicate name -> set of true tuples).
    names = sorted(arities)
    choices = [list(_all_extensions(arities[name], size)) for name in names]
    for combination in itertools.product(*choices):
        yield dict(zip(names, combination))


def find_counterexample(text_a, text_b, max_size=3):
    # Return None if no difference is found, else (domain size, interpretation).
    tree_a, tree_b = parse(text_a), parse(text_b)
    arities = predicate_arities(tree_a)
    for name, count in predicate_arities(tree_b).items():
        if arities.setdefault(name, count) != count:
            raise FormulaError(f"Predicate {name} has different numbers of arguments.")
    for size in range(1, max_size + 1):
        domain = list(range(size))
        for interpretation in all_interpretations(arities, size):
            if evaluate(tree_a, interpretation, domain, {}) != evaluate(
                tree_b, interpretation, domain, {}
            ):
                return size, interpretation
    return None


def describe(counterexample):
    # Turn a counterexample into one readable line.
    size, interpretation = counterexample
    parts = []
    for name in sorted(interpretation):
        members = sorted(interpretation[name])
        shown = ", ".join(str(m[0]) if len(m) == 1 else str(m) for m in members)
        parts.append(f"{name}={{{shown}}}")
    return f"domain size {size}: " + "; ".join(parts)