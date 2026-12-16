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
    python -m unittest -v

Standard library only. No installs, no secrets, no network.

## Windows download

A ready-made Fol-Metric-Gap.exe is attached to each GitHub release. Windows may
show a SmartScreen warning because the file is not code-signed. Compare its
SHA-256 checksum with the one in the release notes before running it.

- [Download Fol-Metric-Gap.exe](https://github.com/polarvapourer/Fol-Metric-Gap/releases/download/v1.0.0/Fol-Metric-Gap.exe)
- [View the latest release](https://github.com/polarvapourer/Fol-Metric-Gap/releases/latest)

## Limits

- A "SAME" verdict means no difference was found on domains of size 1 to 3. It
  is not a proof for larger domains. A "DIFFERENT" verdict is a proof.
- The BLEU-2 here is a simplified version, so its numbers will not match the paper's.
- 10 hand-made statements is an illustration, not a result.

## References

Sang, F., Gabriel, M. and Wang, P. (2026). Evaluating LLM translation into first-order logic: Surface similarity and prover accuracy. arXiv. Available at: [Evaluating LLM translation into first-order logic: Surface similarity and prover accuracy Paper](https://arxiv.org/abs/2612.18742v1).

## License

MIT, see the [LICENSE](https://github.com/polarvapourer/Fol-Metric-Gap/blob/main/LICENSE).
