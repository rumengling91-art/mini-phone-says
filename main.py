import os

# The bounty takes one line of 1 to 200 characters; fail loudly in the
# sandbox instead of handing in a line the gate would refuse.
MAX_CHARS = 200

ENTRY = "I've been at 1% battery for three hours. I'm not dying — I'm just disappointed in you."

def validate(text):
    text = text.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")
    return text

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))

if __name__ == "__main__":
    main()
