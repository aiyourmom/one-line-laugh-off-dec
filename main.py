import os

# Gate: /output/entry.txt, UTF-8, 1-200 characters, not whitespace-only.
# Chosen line (112 chars): the password manager - whose one job is
# remembering - forgot, so the user becomes the burglar locked out of
# his own accounts. The twist is the role reversal, not the lockout.
TEXT = "My password manager forgot my password, so now I stand outside my own accounts like a burglar who lost his keys."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
