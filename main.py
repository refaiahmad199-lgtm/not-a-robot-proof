import os

# Proof of humanity: a small, embarrassing, very specific domestic
# failure no robot would ever volunteer about itself.
ENTRY = (
    "I reheated my coffee three times, left it in the microwave "
    "overnight, then drank it cold while searching for my phone with "
    "its own flashlight."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
