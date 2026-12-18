"""Missed-meeting excuse, at most twenty words, for /output/entry.txt.

The cat has since been promoted to head of scheduling.
"""

import io
import os

APOLOGY = (
    "Sorry, Priya — missed the 9 a.m. meeting: my calendar invited me, "
    "my alarm negotiated, my cat won 3–0."
)


def main():
    os.makedirs("/output", exist_ok=True)
    buffer = io.BytesIO(APOLOGY.encode("utf-8"))
    with open("/output/entry.txt", "wb") as sink:
        sink.write(buffer.getvalue())


main()
