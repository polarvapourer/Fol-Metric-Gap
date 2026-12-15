# @Author: Ibrahim Bashir
# @Date: 15 December 2026
# @Version: 1.0.0

"""Step 3: a small BLEU-2 score, written by hand so you can see how it works.

BLEU-2 asks: how many of the candidate's single tokens and token pairs also
appear in the reference? It never asks what the formula MEANS.

This is a simplified version, not the exact implementation used by Sang et al.
(their tokenisation and smoothing are not stated in the parts of the paper
read for this tutorial). Treat the numbers as an illustration.
"""

import math
from collections import Counter

from fol_parser import tokenize


def ngrams(tokens, n):
    # All runs of n neighbouring tokens, counted.
    return Counter(tuple(tokens[i : i + n]) for i in range(len(tokens) - n + 1))


def precision(candidate_tokens, reference_tokens, n):
    # Share of the candidate's n-grams found in the reference (clipped counts).
    candidate_counts = ngrams(candidate_tokens, n)
    reference_counts = ngrams(reference_tokens, n)
    total = sum(candidate_counts.values())
    matched = sum(min(count, reference_counts[gram]) for gram, count in candidate_counts.items())
    # Add-one smoothing for pairs, so one missing pair does not force the score to 0.
    if n > 1:
        return (matched + 1) / (total + 1)
    return matched / total if total else 0.0


def bleu2(candidate_text, reference_text):
    # BLEU-2 between two formula texts, from 0.0 (nothing shared) to 1.0 (identical).
    candidate = tokenize(candidate_text)
    reference = tokenize(reference_text)
    p1 = precision(candidate, reference, 1)
    p2 = precision(candidate, reference, 2)
    if p1 == 0 or p2 == 0:
        return 0.0
    # Penalty so that very short candidates cannot score well by copying a few tokens.
    if len(candidate) >= len(reference):
        brevity_penalty = 1.0
    else:
        brevity_penalty = math.exp(1 - len(reference) / len(candidate))
    return brevity_penalty * math.exp((math.log(p1) + math.log(p2)) / 2)