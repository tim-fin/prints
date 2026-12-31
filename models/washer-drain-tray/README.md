# Washer drain tray

Catches the water when the pump filter behind the small front door of an LG WashTower is opened.
Status: **one-piece draft, waiting for measurements. There is no print file yet.**

![Render of the one-piece tray](images/washer-drain-tray.png)

Live design: https://claude.ai/artifact/Q9teDPLwuJdn3YtUdvbXPg
(copied from version 1798681143-5ae5)

This is our own design. It shares the idea, but no files, with the models in the
[print list](../../docs/print-list.md#drain-tray-for-an-lg-washer).

## Design

One part, with nothing to lose: tray, spout, side grips, pouring beak and a rest for the small hose.
An earlier draft had a loose spout and two wedges. The owner asked for one piece.

- About 246 x 248 x 76 mm and 285 g of PETG Basic Black, plus the supports.
- A ledge inside marks about 0.9 L, where to stop and empty it.
- The spout runs through the back wall without a seam. Two ribs tie it to the floor.
- Only the spout needs supports, because it sticks out above the bed. They snap off and are thrown away.

## Measurements

The sizes in the draft come from published photos, not from a washer. LG gives no size for the opening.

![Where to measure](images/measure-guide.png)

| | Measure | Draft assumes | Sets | Measured |
|---|---|---|---|---|
| 1 | Floor to the lowest point of the round cap or its ring | 48 mm | Height of the spout | |
| 2 | Floor to the bottom edge of the door opening | under 37 mm | Slope of the spout | |
| 3 | Width of the door opening | over 84 mm | Width of the spout | |
| 4 | Width of the round cap | about 75 mm | Width of the spout | |
| 5 | Front panel to the front of the cap | under 80 mm | Reach of the spout | |
| 6 | Left edge of the opening to the left edge of the cap | room for the spout | Width of the spout on each side | |
| 7 | Hose to cap, and thickness of the hose | 72 mm to its rest, 14 mm slot | Place and size of the hose rest | |
| 8 | Front panel to where a ruler stops under the cap | over 80 mm | Reach of the spout | |
| 9 | Floor to the top of any metal edge under the cap | under 40 mm | Slope and thickness of the spout | |
| 10 | Free floor in front, left and right of the cap | 170 mm in front, 125 mm each side | Size of the tray | |

Also asked: does the small door come off, and does anything below it stick out past the panel?

## Next

1. Fill in the table, change the design and export v1.
2. Print only the spout end as a throwaway test, and try it with the round cap closed.
3. Print the tray in one piece. Look at the thin spout tip and the supports in the slicer preview.
4. Fill it over a sink and leave it for an hour before the first use.

## Use

1. Unplug the washer. Let hot water cool.
2. Push the tray in until the spout is under the round cap, then open the cap slowly.
3. At the ledge, tighten the cap again, empty the tray, and repeat. A washer that stopped full can hold
   far more than one tray.
4. Lift with both hands by the side grips, not by the spout, and pour from the beak.

## What was checked

On the computer only: the thinnest wall is 1.2 mm. In a rough water simulation, 0.88 L ran in without a
spill, and a carried tray poured 0.79 of 0.9 L from the beak. A 3 kg push down on the spout's tip is an
estimated pass, with a safety factor of 2.06 against a target of 2. A poorly bonded print could
break at that load. None of this shows that a real print is watertight or fits. Have someone
qualified check the design before use.
