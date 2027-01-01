# Radius gauges

Reads the radius of a rounded corner, inside or outside, from 1 to 25 mm.
Status: **v1 designed, not sliced yet, not printed yet.**

![Render of the radius gauges](images/radius-gauges.png)

Live design: https://claude.ai/artifact/SyzyzwHp4MAZJvUQdkHSjS

## Parts (one plate, no supports, about 37 g before slicing)

- 25 gauges, one for each whole mm, 2 mm thick and 20 to 43 mm wide
- A 5 mm hole in each one, for a key ring or a cord

The number on a gauge is its radius in mm. The hollow end fits outside corners, and the round
end fits inside corners.

## Print

1. Open `release/v1/radius-gauges.3mf` in Bambu Studio and choose the P2S, 0.4 mm nozzle.
2. Use PLA Basic Jade White, because the engraved numbers show best in white. The fit gauge uses
   the same spool, so print both in one session.
3. Keep supports off. The file sets 0.2 mm layers, 3 walls and 100% infill.

## Use

Hold the gauge flat against the corner, with a light behind it. Try sizes until no light shows.

| What you see | Next |
|---|---|
| Light in the middle of an outside corner | Try a larger number |
| Light at both sides of an outside corner | Try a smaller number |
| Light in the middle of an inside corner | Try a smaller number |
| Light at both sides of an inside corner | Try a larger number |

One size too small leaves a gap of about 0.4 mm in the middle of an outside corner. If two sizes
look equally close, the radius is between them.

These work on corners of about 90 degrees with one steady radius. If no gauge fits all the way
round, the corner is not part of a circle, so trace it instead.

## Check after printing

Hold R12 against the edge of a US quarter, which has a radius of 12.13 mm. Almost no light should
show. The file's curves are
within about 0.01 mm of a true circle, but the printer adds its own error, which is not measured
yet. Write the result here and in [`docs/fits.md`](../../docs/fits.md).
