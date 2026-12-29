# Puzzle solution ideas

Our ideas for puzzles that have no published solution yet, with short explanations and code you can run.

Each idea goes online before the official answer is out, so some of them may turn out wrong. Once the answer is published, we note here whether we were right.

![The last step of Jane Street's Shadowboxing: four solved sheets cover the fifth, the rest is Morse code](jane-street/2026-12-shadowboxing/images/last-step.png)

## Ideas

| Puzzle | Our answer | Online since | Status |
|---|---|---|---|
| [Jane Street, December 2026: Shadowboxing](jane-street/2026-12-shadowboxing/) | GOOD-BYE, LEADERBOARD! | 28 Dec 2026 | not confirmed yet |
| [Fiddler on the Proof, 18 December 2026: two puzzles about 2027](fiddler/2026-12-18-ringing-in-2027/) | 3 holes, and 20 primes on a dodecahedron | 28 Dec 2026 | not confirmed yet |
| [IBM Ponder This, December 2026: Big Fish](ibm-ponder-this/2026-12-big-fish/) | a row with 30 champions, bonus 217,962,319,872 | 28 Dec 2026 | not confirmed yet |
| [Chalkdust, issue 24: prize crossnumber](chalkdust/2026-11-crossnumber-24/) | 51741693 | 29 Dec 2026 | not confirmed yet |
| [A real postcard from 1900 in cipher](historical-ciphers/1900-mitterfels-postcard/) | read, except the closing lines | 29 Dec 2026 | not confirmed yet |

Status is one of: not confirmed yet, right, partly right, wrong.

## Run the code

You need Python 3.10 or newer.

```
pip install -r requirements.txt
cd jane-street/2026-12-shadowboxing
python overlay.py
```

Every script starts with a short description, checks its own result and stops with an error if something does not add up. The longest one takes about a minute.

## How we work

- We only take puzzles without a published solution.
- A step that comes from somebody else is named and linked.
- We say what we checked and what stays open.

The puzzles are solved by Timon Krüger together with an AI assistant (Claude). Longer write-ups are on [kruegeralgorithms.com](https://kruegeralgorithms.com/en/research).

Found a mistake or a better way? Please open an issue.

## License

The code and our own drawings are under the [MIT License](LICENSE). The puzzles belong to their authors, so please read them on the original pages.
