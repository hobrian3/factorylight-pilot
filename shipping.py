import json
import sys


def shipping(cents: int) -> str:
    if type(cents) is not int or cents < 0:
        return "invalid"
    return "free" if cents >= 5000 else "paid"


if __name__ == "__main__":
    print(json.dumps(shipping(json.load(sys.stdin))))
