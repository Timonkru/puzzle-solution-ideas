"""Check our reading of the postcard to Josef Bauer, Mitterfels, 28 March 1900.

The first list holds the signs as we see them on the card, the second our
German reading. The script lines both up, collects what every sign stands for
and stops if a sign gets a value that is not in the key below.
"""
SIGNS = ("1 e 4|2 ä 8 e|a b e 4|3 e i 1|e 2 1 7 e 4 2 1|"
         "U 2 1|8 a b e 2|5 i e|a u ch|3 l r 9 l b l 2|1 l 2|"
         "2 1 4 3 u 4 7|1 l 2|2 l 4 1 a ch 1|"
         "1 1 ch|9 1: 2 l 2|5 f l|2 f ch 1|1 a|9 l 9 l 2|5 1 4 l b l 2")
READING = ("d e r|N ä h e|a b e r|w e i t|e n t f e r n t|"
           "U n d|h a b e n|S i e|a u ch|v e r g e b e n|d e n|"
           "V o r w u r f|d e n|V e r d a ch t|"
           "d o ch|k ö nn e n|S i e|n i ch t|d a|g e g e n|s t r e b e n")
KEY = {"1": "d t o", "1:": "ö", "2": "n v nn", "3": "w v", "4": "r", "5": "s",
       "7": "f", "8": "h", "9": "g k", "l": "e", "f": "i"}


def main():
    used, total, changed = {}, 0, 0
    for signs, letters in zip(SIGNS.split("|"), READING.split("|"), strict=True):
        for sign, letter in zip(signs.split(), letters.split(), strict=True):
            total += 1
            if sign in KEY:
                changed += 1
                assert letter.lower() in KEY[sign].split(), (signs, sign, letter)
                where = used.setdefault(sign, {})
                where[letter.lower()] = where.get(letter.lower(), 0) + 1
            else:
                assert sign == letter, (signs, sign, letter)
    print(" ".join(w.replace(" ", "") for w in READING.split("|")))
    print(f"{changed} of {total} signs are replaced")
    for sign in KEY:
        print(f"{sign:>3} = " + ", ".join(f"{k} ({n}x)" for k, n in used[sign].items()))


if __name__ == "__main__":
    main()
