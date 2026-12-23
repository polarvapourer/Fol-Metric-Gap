# @Author: Ibrahim Bashir
# @Date: 23 December 2026
# @Version: 1.0.0
# Rename experiment: how far does BLEU-2 move when names change, compared with when the meaning changes?

# re finds and replaces words inside a piece of text.
import re

# These are the pieces the project already has. We reuse them unchanged.
from bleu import bleu2
from equivalence import find_counterexample
from fol_parser import parse, predicate_arities, tokenize
from run_report import wait_before_closing
from statements import STATEMENTS

# Write your guess here BEFORE the first run: highest BLEU-2 score first.
PREDICTION = ["all renamed", "one renamed", "quantifier swapped"]


# Replace whole words in a formula, using a table of {old word: new word}.
def rename(formula, table):
    return re.sub(r"\w+", lambda word: table.get(word.group(), word.group()), formula)


# Turn the first "all" into "exists", or the first "exists" into "all".
def swap_first_quantifier(formula):
    other = {"all": "exists", "exists": "all"}
    return re.sub(r"\b(all|exists)\b", lambda word: other[word.group()], formula, count=1)


# Count how many tokens differ. Our edits never add or remove a token.
def tokens_changed(first, second):
    return sum(a != b for a, b in zip(tokenize(first), tokenize(second)))


# Build the three edited versions of one formula.
# Each entry is: (name of the edit, edited formula, table that undoes the aliases).
def make_edits(reference):
    # The predicate names, in the order they appear.
    names = list(predicate_arities(parse(reference)))
    # Give every predicate a new name that shares nothing with the old one.
    aliases = {name: f"Alias{number}" for number, name in enumerate(names, start=1)}
    # The second edit renames only the first predicate.
    first_only = {names[0]: aliases[names[0]]}
    edits = []
    for label, table in (("all renamed", aliases), ("one renamed", first_only)):
        undo = {new: old for old, new in table.items()}
        edits.append((label, rename(reference, table), undo))
    edits.append(("quantifier swapped", swap_first_quantifier(reference), {}))
    return edits


# True if the edited formula means the same as the original on domains 1 to 3.
# An alias is only another name for the same predicate, so we translate it back
# before checking. Without this the checker would treat it as a new predicate.
def same_meaning(reference, edited, undo):
    return find_counterexample(rename(edited, undo), reference) is None



# Score all three edits of one formula.
def measure(reference):
    rows = []
    for label, edited, undo in make_edits(reference):
        rows.append(
            {
                "edit": label,
                "formula": edited,
                "score": bleu2(edited, reference),
                "changed": tokens_changed(reference, edited),
                "same": same_meaning(reference, edited, undo),
            }
        )
    return rows


# The average of a list of numbers.
def mean(numbers):
    return sum(numbers) / len(numbers)


# Run the experiment and print the report.
def main():
    everything = []
    for number, (english, reference, _) in enumerate(STATEMENTS, start=1):
        print(f"\n{number}. {english}")
        print(f"   reference: {reference}")
        rows = measure(reference)
        for row in rows:
            verdict = "same" if row["same"] else "DIFFERENT"
            print(
                f"   {row['edit']:<19} BLEU-2 {row['score']:.3f}  "
                f"tokens changed {row['changed']}  meaning {verdict}"
            )
            print(f"      {row['formula']}")
        everything.append(rows)

    # Average each edit over all the statements.
    print("\n--- Averages ---")
    averages = {}
    for position, label in enumerate(["all renamed", "one renamed", "quantifier swapped"]):
        rows = [item[position] for item in everything]
        averages[label] = mean([row["score"] for row in rows])
        kept = sum(row["same"] for row in rows)
        print(
            f"{label:<19} score {averages[label]:.3f}  "
            f"drop {1 - averages[label]:.3f}  "
            f"tokens changed {mean([row['changed'] for row in rows]):.1f}  "
            f"meaning kept {kept} of {len(rows)}"
        )

    # Compare only where both edits are the same size.
    matched = [item for item in everything if item[1]["changed"] == item[2]["changed"]]
    print(f"\n--- Size-matched: one rename against quantifier swap ({len(matched)} items) ---")
    if matched:
        print(f"one renamed        score {mean([item[1]['score'] for item in matched]):.3f}")
        print(f"quantifier swapped score {mean([item[2]['score'] for item in matched]):.3f}")

    # Where the edited word sits matters: the very first token of a formula is
    # part of only one token pair, a token in the middle is part of two.
    print("\n--- Same comparison, split by where the swapped quantifier sits ---")
    for title, wanted in (("quantifier is the first token", True), ("quantifier is further in", False)):
        group = [
            item
            for item, (_, reference, _) in zip(everything, STATEMENTS)
            if (tokenize(reference)[0] in ("all", "exists")) == wanted
        ]
        print(
            f"{title:<30} {len(group)} items  "
            f"one renamed {mean([item[1]['score'] for item in group]):.3f}  "
            f"quantifier swapped {mean([item[2]['score'] for item in group]):.3f}"
        )

    # Compare your guess with what happened.
    measured = sorted(averages, key=averages.get, reverse=True)
    print(f"\nYour prediction: {' > '.join(PREDICTION)}")
    print(f"Measured order:  {' > '.join(measured)}")
    print("Ten hand-made statements: an illustration, not a result. No encoder is used.")


# Only run when started directly. "finally" keeps the .exe window open even
# after an error, so a double-clicked program can still be read.
if __name__ == "__main__":
    try:
        main()
    finally:
        wait_before_closing()
