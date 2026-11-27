"""The Word You'd Delete From the Dictionary.

Writes the single word this entry would erase from the dictionary
forever to /output/entry.txt: floccinaucinihilipilification.

Why this word: it is the dictionary's longest word, a 29-letter
monster whose own spelling is the joke. Erasing it is funny at first
sight -- the longest word in the book, gone in one stroke -- and the
humour comes from the word itself, not from shock. Nobody reaches for
it first, yet every reader recognises it instantly as the word that
takes up the most room in the dictionary.
"""

import os

WORD = "floccinaucinihilipilification"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
