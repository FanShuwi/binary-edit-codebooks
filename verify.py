from itertools import combinations
from pathlib import Path
import hashlib
import json


def edit_distance(left, right):
    previous = list(range(len(right) + 1))
    for i, symbol in enumerate(left, start=1):
        current = [i]
        for j, other in enumerate(right, start=1):
            current.append(min(previous[j] + 1, current[-1] + 1,
                               previous[j - 1] + (symbol != other)))
        previous = current
    return previous[-1]


def main():
    root = Path(__file__).resolve().parent
    for item in json.loads((root / "manifest.json").read_text()):
        data = (root / item["file"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == item["sha256"]
        words = data.decode("ascii").splitlines()
        assert len(words) == len(set(words)) == item["size"]
        assert all(len(w) == item["n"] and set(w) <= {"0", "1"} for w in words)
        distances = (edit_distance(a, b) for a, b in combinations(words, 2))
        minimum = min(distances)
        assert minimum >= item["d"]
        pairs = len(words) * (len(words) - 1) // 2
        print(f"{item['file']}: {pairs} pairs, minimum distance {minimum}", flush=True)


if __name__ == "__main__":
    main()
