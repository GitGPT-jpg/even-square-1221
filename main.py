"""First-to-pass even-square sum for the make.fun bounty.

Contract (per test): the only file in the input directory
(``MAKEFUN_INPUT_DIR``, default ``/input``) is ``<id>.in`` holding one
line of 1 to 500,000 space-separated integers (optional minus sign,
no plus sign, no leading zeros) ending in a line feed.  The answer
goes to ``<id>.out`` in the output directory (``MAKEFUN_OUTPUT_DIR``,
default ``/output``): the sum of the squares of the even integers, as
one decimal integer and a line feed.

Zero and negative even integers count (``-2`` adds 4, ``0`` adds 0);
odd integers are ignored, and with no even integer the answer is 0.
Integers run to 1,000 digits, far past 64 bits, so the arithmetic is
Python's exact integers throughout -- no floats, no fixed width.

Scoring is first entry to pass every hidden test, so plain correct
parsing with room inside the time caps is the whole job.
"""

import os


def even_square_sum(data):
    """Sum the squares of the even integers in the input bytes.

    Parity is read off each token's last digit before any conversion,
    so a 1,000-digit odd integer is skipped without building it, and
    squares are memoised by token: the tests include hundreds of
    thousands of draws from a handful of distinct values, where the
    cache turns nearly every step into a dict lookup.  ``-2`` and
    ``2`` are distinct tokens with the same square; both are cached
    separately, which costs one extra entry and no correctness.
    """
    total = 0
    squares = {}
    for token in data.split():
        if token[-1] in b"02468":
            square = squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                squares[token] = square
            total += square
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    case_name = next(name for name in os.listdir(input_dir)
                     if name.endswith(".in"))
    with open(os.path.join(input_dir, case_name), "rb") as handle:
        answer = even_square_sum(handle.read())
    os.makedirs(output_dir, exist_ok=True)
    output_name = case_name[:-3] + ".out"
    with open(os.path.join(output_dir, output_name), "w") as handle:
        handle.write(str(answer) + "\n")


main()
