"""A text from the dog, who has opinions about the vacuum."""

import os

DOG_TEXT = (
    "hi. the vacuum is out again. i have hidden under your bed and left "
    "you the couch, the remote, and my dignity. send snacks."
)


def send():
    # Lowercase, because paws and shift keys do not mix.
    msg = DOG_TEXT
    assert 0 < len(msg) <= 160 and "\n" not in msg
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(msg + "\n")


if __name__ == "__main__":
    send()
