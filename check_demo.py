"""Validate the pinned profile examples without importing or running other projects."""
import argparse
import json
import math
import random
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def leaf(report):
    row, = report["images"]
    require((row["width"], row["height"]) == (320, 160), "Expected a 320 by 160 fixture")
    tp, fp, fn = 22559, 146, 992
    for item in (row, report["micro"]):
        require((item["tp"], item["fp"], item["fn"]) == (tp, fp, fn), "Unexpected pixel counts")
    for item in (row, report["micro"], report["macro"]):
        require(math.isclose(item["iou"], tp / (tp + fp + fn)), "Check IoU")
        require(math.isclose(item["dice"], 2 * tp / (2 * tp + fp + fn)), "Check Dice")
    return f"Leaf union {tp + fp} pixels"


def duel(report):
    require(report["seed"] == 42 and report["grid"] == [[0,0,0],[0,1,0],[0,0,0]],
            "Use the seed 42 demo grid")
    rng = random.Random(42)
    delays = {(r, c): rng.randrange(101) for r, row in enumerate(report["grid"])
              for c, blocked in enumerate(row) if not blocked}
    for side, expected in (("user", 570), ("adversary", 469)):
        steps = report[side]
        require(len(steps) == 5 and steps[0]["cell"] == [0, 0]
                and steps[-1]["cell"] == [2, 2], "Expected four moves between opposite corners")
        total = 0
        for i, step in enumerate(steps):
            r, c = step["cell"]
            require(type(r) is int and type(c) is int, "Invalid coordinates")
            require(0 <= r < 3 and 0 <= c < 3 and not report["grid"][r][c], "Blocked cell")
            if i:
                y, x = steps[i-1]["cell"]
                require(abs(r-y) + abs(c-x) == 1, "Invalid move")
                require(type(step["traffic"]) is int and step["traffic"] == delays[r, c],
                        f"{side} move {i} expected delay {delays[r, c]}")
                total += 100 + step["traffic"]
            require(total == step["total"], "Incorrect cumulative cost")
        require(steps[0]["traffic"] == delays[0, 0], "Incorrect starting delay")
        require(total == expected, "Unexpected final cost")
    require(report["winner"] == "ADVERSARY", "Incorrect winner")
    return "Traffic-aware route saves 101 units"


def breakdown(report):
    duel(report)
    lines = ["Move | Fewest moves | Traffic-aware | Difference"]
    for i, (a, b) in enumerate(zip(report["user"], report["adversary"])):
        lines.append(f"{i:4} | {a['total']:12} | {b['total']:13} | {a['total'] - b['total']:10}")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", choices=["leaf", "duel", "breakdown"])
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    try:
        result = json.loads(args.report.read_text(encoding="utf-8"))
        print({"leaf": leaf, "duel": duel, "breakdown": breakdown}[args.fixture](result))
    except (OSError, ValueError, KeyError, TypeError, IndexError, OverflowError) as error:
        parser.error(f"Check the selected fixture and JSON file ({error})")
