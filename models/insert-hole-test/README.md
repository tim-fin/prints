# M3 insert hole test

Finds the hole size that holds a heat-set M3 insert best. Use the result in every design with inserts.
Status: **v1 not sliced yet, not printed yet.**

![Render of the bar with six numbered holes](images/insert-hole-test.png)

Live design: https://claude.ai/artifact/NYag54KBMJE2eauLxmJ1rr

## Part (no supports, about 5 g of PETG by estimate)

One bar, 63 x 10 x 8 mm, with six holes: 3.4, 3.5, 3.6, 3.7, 3.8 and 3.9 mm. Each is 6.5 mm deep,
with 3 mm of plastic around a 4 mm insert. It fits M3 inserts that are 4 mm across and 4 or 5 mm long.
A 6 mm one also fits, with only 0.5 mm left for melted plastic.

## Print

1. Open `release/v1/insert-hole-test.3mf` in Bambu Studio and choose the P2S, 0.4 mm nozzle.
2. Load the filament of the part that gets the inserts, because each filament needs its own test.
   Start with PETG Basic Black.
3. Keep supports off. The file sets 4 walls and 20% infill.

## Use

1. Set the iron to about 220 C for PETG, a starting guess. Raise it in small steps if the insert
   does not sink under light pressure.
2. Set one 5 mm insert in each hole. Let the iron's heat do the work, and stop when it is flush.
3. Let the bar cool, then turn an M3 x 8 screw into each insert and pull.

The best hole takes the insert straight, pushes up little plastic, and does not let it turn or pull out.
If two are equal, take the smaller. Record it in [`docs/fits.md`](../../docs/fits.md).
