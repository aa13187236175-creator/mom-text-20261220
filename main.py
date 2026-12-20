import os

MESSAGE = (
    "HI HONEY THIS IS MOM. I FOUND THE TEXTING. "
    "CALL ME SO I KNOW YOU GOT THIS. LOVE, MOM (sent from my phone)"
)


def send_it():
    assert 0 < len(MESSAGE) <= 120, len(MESSAGE)
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(MESSAGE)
    print(MESSAGE)


if __name__ == "__main__":
    send_it()
