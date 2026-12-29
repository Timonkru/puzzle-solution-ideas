# A postcard to Mitterfels, Bavaria, 28 March 1900

[The card on HCPortal](https://crypto.hcportal.eu/dashboard/cryptograms/911) (number 911, collection of Tobias Schrödel) · Status: **not confirmed yet** (29 December 2026), the portal lists the card as not solved

This is not a set puzzle but a real card. Somebody wrote to Josef Bauer, an assistant teacher in Mitterfels, and swapped some of the letters for digits. We found no published reading on the portal, in its register of AI-assisted solutions or with a web search.

**Our reading:**

> [Gruss aus] der Nähe aber weit entfernt.
> Und haben Sie auch vergeben den Vorwurf, den Verdacht, doch können Sie nicht dagegen streben.

In English: "[Greetings from] nearby, yet far away. And even if you have forgiven the reproach, the suspicion, you still cannot strive against it." The words "Gruss aus" are printed on the card, the commas and full stops are ours.

![Every sign on the card with its letter below](images/signs-and-letters.png)

## How the card gives itself away

The first line hardly hides anything. In `abe4` only the last letter is missing, so 4 is r. Then `1e4` is "der", `2ä8e` is "Nähe", `3ei1` is "weit" and `e217e421` is "entfernt". That already gives six digits.

After "Sie auch" the writer makes it harder: e becomes a loop that looks like an l, and i becomes f. `5fl 2fch1` is "Sie nicht", `514lbl2` is "streben".

| Sign | 1 | 2 | 3 | 4 | 5 | 7 | 8 | 9 | l | f |
|---|---|---|---|---|---|---|---|---|---|---|
| Letter | d, t, o | n, v | w, v | r | s | f | h | g, k | e | i |

## What is less certain

- **"können"** is written with 9, which is g everywhere else. "gönnen" is possible, but makes less sense.
- **"Vorwurf" and "Verdacht"** need the 2 as a V. Everywhere else the 2 is an n.
- **One loop in "vergeben"** is written over an older sign.
- **The end of the card** is not read: "O L.", two or three words in normal handwriting and the signature.

As a check, a second, separate AI run saw only the pictures and not our reading. It came to the same words. It also marked "können", "Vorwurf" and "Verdacht" as probable instead of certain.

## Code

[`read_card.py`](read_card.py) lines up signs and letters and stops if a sign gets a value outside the key. It needs nothing but Python 3.10.
