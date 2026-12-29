## Try three projects locally

These links open specific public revisions. Download a snapshot or check out the linked commit, then run the command from that project's root with Python 3.10+. No account, API key or model checkpoint is needed for the examples.

| Project | What to try | What to check |
|---|---|---|
| [Leaf segmentation](https://github.com/VishnuAravind-RG/leaf-segmentation-yolov8/tree/e447c86c6e3278d1c68000a4eea494ece0251707) | `python demo_pipeline.py sample` with NumPy and Pillow | Two synthetic masks cover 22,705 unique pixels. Compare the CSV with the PNG union. |
| [Fleet routing](https://github.com/VishnuAravind-RG/dynamic-duel-simulation-with-adversary-tracking-and-live-dashboard/tree/82d1fb11e514233bfc3cf32eb491985a04fae499) | `python duel_replay.py > race.json` | At seed 42 both paths take four moves. The traffic-aware route costs 469 units versus 570 for the shortest-path tie break. |
| [Vision Transformer assignment](https://github.com/VishnuAravind-RG/AIRL-Internship/tree/4af0a8adfe9950f69ba223c99eed61e7f83ae8ef) | `python vit_protocol.py --seed 42` | The Q1 runner compiles and splits 40 synthetic labels into 30 training and 10 validation examples. |

The leaf demo is an independent extension after the IISc internship. These fixtures test calculations and data handling. They do not measure trained-model accuracy.

<details>
<summary>Verify the two JSON reports offline</summary>

Use a fresh folder name for the leaf run. For the routing example, redirect to a new filename to preserve previous results. From a checkout of this profile branch, pass the paths to the generated files.

```sh
python check_demo.py leaf ../leaf-segmentation-yolov8/sample/scores.json
python check_demo.py duel ../dynamic-duel-simulation-with-adversary-tracking-and-live-dashboard/race.json
python -m unittest test_check_demo
```

Expected summaries are `Leaf union 22705 pixels` and `Traffic-aware route saves 101 units`. The [checker](check_demo.py) reads local JSON only. It checks the example fixtures and exits with an error if their geometry, counts or costs disagree.

</details>


### Where do the 101 units come from?

From this profile checkout, run these commands with Python 3.10+ and its standard library.

```sh
python check_demo.py breakdown race-42.json
python -m unittest test_check_demo
```

The [seed 42 trace](race-42.json) comes from the fleet routing revision above. Each move adds 100 plus the destination delay. The starting cell costs zero. The last column subtracts the traffic-aware total from the fewest-moves total. It reads **0, 80, 108, 101, 101**. Both routes pay the same final delay.

Replace the filename with your own seed 42 export to compare. The checker regenerates each free cell's delay in row order and stops on inconsistent moves, even when two errors cancel out. If a delay differs, check the seed and grid against the linked revision.
