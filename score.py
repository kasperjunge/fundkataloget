"""Reproducerbare parvise mål på alle accepterede v15-besvarelser."""

import argparse
from collections import Counter, defaultdict
from pathlib import Path

from check import load, norm, schema


def items(record):
    _, mentions, relations, flags = record
    anchors = [(m[0], norm(m[1]), m[3] if len(m) == 4 else 1) for m in mentions]
    nodes = {a: m[2] if len(m) > 2 else {} for a, m in zip(anchors, mentions)}
    edges = {
        (r[0], anchors[r[1] - 1], anchors[r[2] - 1]): r[3] if len(r) > 3 else {}
        for r in relations
    }
    return nodes, edges, {f[0] for f in flags}


def alpha(labels):
    counts = Counter(v for pair in labels for v in pair)
    n = sum(counts.values())
    diff = sum(a != b for a, b in labels)
    denom = sum(v * (n - v) for v in counts.values())
    return 1 - 2 * diff * (n - 1) / denom if denom else None


def rate(row):
    return 2 * row[0] / (row[1] + row[2]) if row[1] + row[2] else None


def fmt(x):
    return "-" if x is None else f"{x:.3f}"


def difference(edge, other):
    kind, source, target = edge
    nodes, edges, _ = other
    if source not in nodes or target not in nodes:
        return "endpoint"
    if (kind, target, source) in edges:
        return "direction"
    if any((a, b) == (source, target) for _, a, b in edges):
        return "type"
    return "absent"


def compare(left, right):
    counts = {"Omtaler": [0, 0, 0], "Relationer": [0, 0, 0]}
    categories = defaultdict(list)
    causes = Counter()
    flags = Counter()
    for doc in left:
        a, b = items(left[doc]), items(right[doc])
        for name, x, y in (("Omtaler", a[0], b[0]), ("Relationer", a[1], b[1])):
            matches = x.keys() & y.keys()
            counts[name][0] += len(matches)
            counts[name][1] += len(x)
            counts[name][2] += len(y)
            for unit in matches:
                for field, (_, _, choices) in schema[unit[0]]["attrs"].items():
                    if choices:
                        pair = []
                        for attrs in (x[unit], y[unit]):
                            value = attrs.get(field, [])
                            pair.append(
                                tuple(sorted(value))
                                if isinstance(value, list)
                                else (value,)
                            )
                        categories[field].append(pair)
        flags.update(a[2] | b[2])
        for edge in a[1].keys() - b[1].keys():
            causes[difference(edge, b)] += 1
    for name, row in counts.items():
        yield f"{name}: F1 = {fmt(rate(row))} (fælles {row[0]}, A {row[1]}, B {row[2]})"
    for cause, label in [
        ("endpoint", "forskellige omtaler"),
        ("direction", "modsat retning"),
        ("type", "anden type"),
        ("absent", "mangler i B"),
    ]:
        if causes[cause]:
            yield f"Relationer i A uden match i B ({label}): {causes[cause]}"
    for field, pairs in sorted(categories.items()):
        yield f"Alfa for {field}: {fmt(alpha(pairs))} (n = {len(pairs)})"
    yield f"Tekster med mindst ét flag: unsure {flags['unsure']}, nothing_fits {flags['nothing_fits']} (af {len(left)})"


def run(folder):
    texts = load(folder / "input.jsonl")
    return compare(load(folder / "A.jsonl", texts), load(folder / "B.jsonl", texts))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Sammenlign to læsninger med FOF-kodebog v15."
    )
    parser.add_argument(
        "mappe",
        type=Path,
        nargs="?",
        default=Path(__file__).with_name("eksempler"),
        help="Mappe med input.jsonl, A.jsonl og B.jsonl",
    )
    args = parser.parse_args()
    try:
        for line in run(args.mappe):
            print(line)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
