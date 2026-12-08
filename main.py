"""One bold line: crypto and AI predictions for 2027.

Writes the winning prediction to /output/entry.txt. The call is specific
enough to check in 2027: the seed phrase disappears, and the wallet's own
agent argues with contracts and charges gas for the argument.
"""
import os

ENTRY = "By 2027 the seed phrase dies: your wallet's AI agent guards the keys, argues with every contract it meets, and bills you in gas for the argument."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
