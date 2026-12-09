import os

# Jintiao is a real cream kitten, not a generic cat.
# Belly-up sleeping is the signature pose.
# Tiny landlord captures the household power dynamic.
# Baby fangs flashing mid-dream is the exact detail.
# Rent paid in snacks closes the joke.
# One line, under 200 characters.
# Specific behaviour beats "cats are cute".
# The whole cat has to fit in one breath.
# Revised: rent line kept as the closer.
LINE = (
    "Jintiao, a cream kitten, sleeps belly-up like a tiny landlord, "
    "flashes baby fangs mid-dream, and collects rent exclusively in snacks."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
