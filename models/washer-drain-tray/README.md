# Washer drain tray

Catches the water when the pump filter behind the small front door of an LG WashTower is opened.
Status: **v1 not sliced yet, not printed yet. Measure the filter height before printing the tray.**

![Render of the tray, the spout and two wedges](images/washer-drain-tray.png)

Live design: https://claude.ai/artifact/Q9teDPLwuJdn3YtUdvbXPg
(exported from version 1798670571-6ebc)

This is our own design. It shares the idea, but no files, with the models in the
[print list](../../docs/print-list.md#drain-tray-for-an-lg-washer).

## Parts (PETG Basic Black, no supports, about 323 g by the design's own estimate)

| Part | Weight | What it is meant to do |
|---|---|---|
| Tray, 228 x 238 x 68 mm | 270 g | Holds about 1 L up to the ledge inside. Side grips, a pouring beak in front, a rest for the small hose |
| Spout, reaches 80 mm | 28 g | Carries the water from the filter. Drops into the back of the tray, lifts out to rinse |
| Two wedges, 80 x 36 x 16 mm | 12 g each | Slide under the back corners and lift the spout against the filter housing |

The spout is a separate part because, joined to the tray, it would hang in the air while printing and
need supports. On its own it stands on end. It is also a cheap way to test the fit.

## Measure first

The sizes come from published photos, not from a washer. LG gives no size for the opening.

- **Floor to the lower edge of the round filter opening.** v1 assumes 48 mm. The wedges can lift
  the back a little, but nothing can lower it. For another height, change `filter_h` and export v2.
- **Width of the opening.** The spout is about 84 mm across at the tray and 81 mm at the tip.

## Print

1. Open `release/v1/spout-and-wedges.3mf` in Bambu Studio, P2S, 0.4 mm nozzle, PETG Basic Black.
   Keep supports off. About 53 g.
2. Take the small door off the washer and try the spout by hand under the filter. Do not open
   the filter. The thin tip should slide under the edge of the housing and past the metal lip.
3. If it fits and the height is right, print `release/v1/tray.3mf`, about 271 g.
4. Fill the tray over a sink and leave it for an hour before the first use.

The files set 0.2 mm layers, 5 walls for the tray, and 4 walls with 100% infill for the spout.
The tray leaves 9 mm on each side of the 256 mm bed. Look at the thin spout tip in the slicer preview.

## Use

1. Unplug the washer. Let hot water cool.
2. Drop the spout into the tray, push the tray against the washer, and slide in the wedges until the
   spout touches the housing.
3. Open the filter slowly. At the ledge, tighten it again, empty the tray, and repeat. A washer that
   stopped full can hold far more than one tray.
4. Lift with both hands by the side grips, and pour from the beak.

## What was checked

On the computer only: the parts do not collide, the thinnest wall is 1.2 mm, and no face needs
supports. In a rough water simulation, 1.1 L ran in without a spill, and a carried tray
poured 0.9 of 1.0 L from the beak. An earlier spout with less slope let water run back under the washer.
None of this shows that a real print is watertight or fits. Have someone qualified check the
design before use.
