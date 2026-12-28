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
