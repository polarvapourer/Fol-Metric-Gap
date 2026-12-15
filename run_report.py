# @Author: Ibrahim Bashir
# @Date: 15 December 2026
# @Version: 1.0.0

"""Step 5: run everything and print a report.

Usage:  python run_report.py
"""

import sys

from bleu import bleu2
from equivalence import find_counterexample, describe
from statements import STATEMENTS


def auc(scores_of_positives, scores_of_negatives):
    """Chance that a random 'equivalent' candidate outscores a random 'different' one.

    0.5 means the score cannot tell them apart; 1.0 means it always can.
    A tie counts as half. This is the same idea as the ROC-AUC in the paper.
    """
    wins = 0.0
    pairs = 0
    for good in scores_of_positives:
        for bad in scores_of_negatives:
            pairs += 1
            if good > bad:
                wins += 1
            elif good == bad:
                wins += 0.5
    return wins / pairs if pairs else float("nan")


def main():
    equivalent_scores = []
    different_scores = []
    wrong_beats_right = 0  # items where a wrong candidate outscored a correct rewrite
    items_with_rewrite = 0

    for number, (english, reference, candidates) in enumerate(STATEMENTS, start=1):
        print(f"\n{number}. {english}")
        print(f"   reference: {reference}")
        item_equivalent = []
        item_different = []
        for candidate in candidates:
            score = bleu2(candidate, reference)
            counterexample = find_counterexample(candidate, reference)
            if counterexample is None:
                verdict = "SAME on domains 1-3"
                item_equivalent.append(score)
            else:
                verdict = "DIFFERENT"
                item_different.append(score)
            print(f"   BLEU-2 {score:.3f}  {verdict:<20} {candidate}")
            if counterexample is not None:
                print(f"              counterexample -> {describe(counterexample)}")
        equivalent_scores += item_equivalent
        different_scores += item_different
        if item_equivalent:
            items_with_rewrite += 1
            if max(item_different, default=0) > min(item_equivalent):
                wrong_beats_right += 1

    print("\n--- Summary ---")
    print(f"Candidates found DIFFERENT from their reference: {len(different_scores)}")
    print(f"Candidates found SAME on domains 1-3:            {len(equivalent_scores)}")
    print(
        f"Items where a wrong formula scored higher than a correct rewrite: "
        f"{wrong_beats_right} of {items_with_rewrite}"
    )
    print(f"AUC of BLEU-2 at spotting correct rewrites: {auc(equivalent_scores, different_scores):.2f}")
    print("(0.5 = coin flip. Small hand-made sample: an illustration, not a result.)")
    print("A 'SAME' verdict only means no difference was found on domains of size 1 to 3.")


def wait_before_closing():
    """Keep the window open when the program is run as a double-clicked .exe.

    sys.frozen is only set inside a packaged .exe, so running the .py file
    from a terminal is not affected.
    """
    if getattr(sys, "frozen", False):
        try:
            input("\nPress Enter to close this window...")
        except EOFError:
            pass  # No keyboard attached (for example output piped to a file).


if __name__ == "__main__":
    main()
    wait_before_closing()