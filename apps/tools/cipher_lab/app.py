from collections import Counter
from string import ascii_letters


def transform(message, key, direction):
    offsets = [int(key)] if key.lstrip("-").isdigit() else [ord(c.upper()) - 65 for c in key if c in ascii_letters]
    if not offsets or (not key.lstrip("-").isdigit() and any(c not in ascii_letters for c in key)):
        raise ValueError("Use an integer shift or an A-Z keyword.")
    result = []
    index = 0
    for c in message:
        if c in ascii_letters:
            base = 65 if c.isupper() else 97
            c = chr(base + (ord(c) - base + direction * offsets[index % len(offsets)]) % 26)
            index += 1
        result.append(c)
    return "".join(result)


def main():
    message = input("Message: ")
    print("Letter counts:", dict(Counter(c.upper() for c in message if c in ascii_letters)))
    while key := input("Shift or keyword (blank to finish): ").strip():
        try:
            direction = -1 if input("Decode? [y/N] ").lower() == "y" else 1
            print(transform(message, key, direction))
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
