import os

# Grandpa text: the gift exists, its location is the problem.
# Draft note: twenty dollars in a card is a real grandpa amount.
# Somewhere safe is where grandpa filing systems go to die.
# The treasure hunt turns his mistake into the present itself.
# Warm sign-off, one line, under 200 characters.
# Revision: Sarah named, so it reads as a family group chat.
TEXT = (
    "Happy birthday, Sarah. I put $20 in a card, then put the card "
    "somewhere safe, so your gift is now a treasure hunt. Love, Grandpa"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
