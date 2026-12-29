import unittest
from check_demo import leaf, duel


class Examples(unittest.TestCase):
    def test_counts_and_metrics(self):
        row = dict(width=320, height=160, tp=22559, fp=146, fn=992,
                   iou=22559/23697, dice=45118/46256)
        report = dict(images=[row], micro=row.copy(), macro=row.copy())
        self.assertEqual(leaf(report), "Leaf union 22705 pixels")
        report["macro"]["dice"] = 1
        with self.assertRaisesRegex(ValueError, "Dice"):
            leaf(report)

    def test_obstacle(self):
        steps = [dict(cell=[0, 0], total=0), dict(cell=[1, 1]), {}, {}, dict(cell=[2, 2])]
        with self.assertRaisesRegex(ValueError, "Blocked"):
            duel(dict(seed=42, grid=[[0,0,0],[0,1,0],[0,0,0]], user=steps))

    def test_missing_frames(self):
        with self.assertRaisesRegex(ValueError, "four moves"):
            duel(dict(seed=42, grid=[[0,0,0],[0,1,0],[0,0,0]], user=[]))

    def test_breakdown_and_compensating_errors(self):
        import json
        from pathlib import Path
        from check_demo import breakdown
        report = json.loads(Path(__file__).with_name("race-42.json").read_text())
        rows = breakdown(report).splitlines()[1:]
        self.assertEqual([int(row.split("|")[-1]) for row in rows], [0, 80, 108, 101, 101])
        first, second = report["user"][1:3]
        first["traffic"] -= 1
        first["total"] -= 1
        second["traffic"] += 1
        with self.assertRaisesRegex(ValueError, "user move 1 expected delay 94"):
            breakdown(report)

    def test_cli_bad_input(self):
        import subprocess
        import sys
        from pathlib import Path
        result = subprocess.run([sys.executable, str(Path(__file__).with_name("check_demo.py")),
                                 "breakdown", __file__], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Check the selected fixture", result.stderr)
