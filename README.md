# Fol-Metric-Gap

A small experiment: does a word-overlap score (BLEU-2) notice when a
first-order logic formula changes meaning?

It parses 10 invented English statements with hand-written formulas, scores each
candidate against a reference with a BLEU-2 written from scratch, and tests
whether the two formulas mean the same by checking every interpretation on
domains of size 1 to 3.

Inspired by Sang, Gabriel and Wang (2026), "Evaluating LLM Translation into
First-Order Logic: Surface Similarity and Prover Accuracy", arXiv:2612.18742.
This project is not affiliated with the authors and does not reproduce their
results.

## Run

    python run_report.py
    python rename_experiment.py
    python -m unittest -v

Standard library only. No installs, no secrets, no network.

## Rename experiment

`rename_experiment.py` edits each of the 10 reference formulas three ways:
every predicate renamed, one predicate renamed, and the first quantifier
swapped. It reports BLEU-2, the number of tokens changed, and whether the
meaning is kept.

On these 10 statements the average BLEU-2 score is 0.788 with every predicate
renamed, 0.892 with one renamed and 0.922 with one quantifier swapped. So the
score drops most for the edits that keep the meaning.

One rename and one quantifier swap both change one token, yet the rename still
scores lower on average. In these formulas that gap comes from position: a
first token belongs to one token pair and a middle token to two. In the 2
statements where the quantifier is not the first token, the two scores are
equal.

Renames are treated as the same meaning by construction: each alias is
translated back before the check. Nothing verifies the alias itself, unlike
the Lean check in the paper below. No encoder is used, so this cannot test the
paper's finding.

The idea comes from Kutlu (2026), arXiv:2612.31683, a preprint that is not peer
reviewed. This project is not affiliated with the author.

## Windows download

Ready-made .exe files are attached to the GitHub releases. Windows may show a
SmartScreen warning because they are not code-signed. Compare the SHA-256
checksum with the one in the release notes before running.

- [Download Fol-Metric-Gap.exe](https://github.com/polarvapourer/Fol-Metric-Gap/releases/download/v1.0.0/Fol-Metric-Gap.exe)
- [Download Fol-Metric-Gap-rename.exe](https://github.com/polarvapourer/Fol-Metric-Gap/releases/download/v1.1.0/Fol-Metric-Gap-rename.exe)
- [View the latest release](https://github.com/polarvapourer/Fol-Metric-Gap/releases/latest)

## Build

    python -m pip install pyinstaller==6.22.3
    python -m unittest
    python -m PyInstaller --onefile --icon assets/rename.ico --add-data "assets/rename.ico;assets" --name Fol-Metric-Gap-rename rename_experiment.py

The program appears in `dist\`.

## Limits

- A "same" verdict means no difference was found on domains of size 1 to 3. It
  is not a proof for larger domains. A "DIFFERENT" verdict is a proof.
- The BLEU-2 here is a simplified version, so its numbers will not match the paper's.
- 10 hand-made statements is an illustration, not a result.

## References

Kutlu, F. (2026). What formal and natural-language representations of
mathematics share: A Lean-verified analysis through the lens of the Platonic
representation hypothesis. arXiv. Available at: https://arxiv.org/abs/2612.31683

Sang, F., Gabriel, M. and Wang, P. (2026). Evaluating LLM translation into
first-order logic: Surface similarity and prover accuracy. arXiv. Available at:
https://arxiv.org/abs/2612.18742v1

## License

MIT, see the [LICENSE](https://github.com/polarvapourer/Fol-Metric-Gap/blob/main/LICENSE).
