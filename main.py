import os

ENTRY = (
    "I finished it on time, locked it in my password manager, forgot the one "
    "password I swore I'd remember, and now I get 3 guesses a day."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
