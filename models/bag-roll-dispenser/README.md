# Bag roll dispensers

Two holders for rolls of garbage bags without a tube. One hangs under a kitchen shelf and takes
separate 13 gallon bags. The other goes inside a sink cabinet and helps tear joined 4 gallon bags.
Status: **the kitchen test is sliced without warnings. The grip test was changed after slicing, so it needs slicing again. Nothing is printed yet. The full dispensers are still being designed.**

![Render of the two kitchen test slices](images/kitchen-test.png)
![Render of the two grip test blocks](images/grip-test.png)

Live design: https://claude.ai/artifact/WMNX71sYhgiVM1MV9h6Hs2

## Test prints (no supports)

| File | What it is | Spool | Plastic | Time |
|---|---|---|---|---|
| `release/v1/kitchen-test.3mf` | Two slices of the kitchen holder, 20 mm wide | PLA Basic Jade White | 53 g, sliced | 1 h 8 min |
| `release/v1/grip-test.3mf` | Two blocks, 40 mm long | PETG Basic Black | 22 g, estimated | not sliced yet |

Open each file in Bambu Studio and choose the P2S, 0.4 mm nozzle. Each file sets its own walls and infill.

**Kitchen test:** stand the two slices on a table, about 150 mm apart, and lay a full roll in them.

- The roll should settle against the front edge, and still do so with a nearly used roll.
- A bag should pull over the rounded edge without a snag or a mark.

**Grip test:** put the folded strip of bags between the blocks, just above a tear line. Press the
blocks together and tear. Each block has a deep back, so it stands firmly while it prints.

- The bag should not slip or stretch in the blocks, and the tear should follow the line.
- See if one hand can press while the other tears, or if one hand can do both.

## Measurements (mm, by the owner)

| | Kitchen | Small |
|---|---|---|
| Full roll, length | 200 | 165 |
| Full roll, across | 120 | 95 |
| Between tear lines | separate bags | 453 |
| Folded strip, thickness | | 0.12 to 0.16 |

## Full dispensers, so far

- **Kitchen:** one piece, about 350 g of PLA. It hangs from a wooden shelf on four #8 x 3/4 in pan
  head wood screws. The roll slides in from the left.
- **Small:** about 230 g of PETG, and a 35 g press bar. It goes on a cabinet's left wall, and the roll
  slides in from the front. The bar presses the bag into a groove while you tear below it. Its
  hinge drawing is a guess, not a measurement.

Neither is ready to print. The simulated strength, as a factor of the load:

| Load | Result | Goal |
|---|---|---|
| Kitchen, full roll and a hard pull (30 N forward, 60 N down) | 3.0 | 3 |
| Kitchen, full roll for 10 years | 2.8 | 2 |
| Small, 60 N press on the bar and 50 N pull down | 3.0 | 3 |

These are estimates. They leave out how well the screws hold in the wood, and nothing has been
tested on a real print. Have someone qualified check the mounting before use.
