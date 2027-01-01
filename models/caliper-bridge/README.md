# Caliper curve bridge

Turns digital calipers into a radius gauge for curves from about 25 to 300 mm.
Status: **v1 designed, not sliced yet, not printed yet.**

![Render of the two bridges and the clamp cap](images/caliper-bridge.png)

Live design: https://claude.ai/artifact/9RzoMojdcs1N9FBaBU23ew

## Parts (one plate, no supports, about 21 g before slicing)

- Small bridge, feet 40 mm apart, for radii of about 25 to 60 mm
- Large bridge, feet 80 mm apart, for radii of about 45 to 300 mm
- Clamp cap, shared by both bridges
- Hardware: 2 M3 × 12 mm screws and 2 M3 nuts. With 4 nuts, each bridge can keep its own.

Use the [radius gauges](../radius-gauges/) for corners up to 25 mm.

## Print

1. Open `release/v1/caliper-bridge.3mf` in Bambu Studio and choose the P2S, 0.4 mm nozzle.
2. Use PLA Basic Jade White, the same spool as the radius gauges.
3. Keep supports off. The parts lie flat on their backs, so the outline sets the foot spacing. The
   file sets 4 walls and 40% infill.

## Use

1. Push the nuts into the back of a bridge. Lay the end of the caliper beam in the channel, with
   the display facing you and its end against the ledges. Screw the cap on until the beam does
   not slide.
2. Stand the feet on something flat, such as glass. Lower the depth rod until it touches, and zero the
   calipers. Every reading is then a change from flat.
3. Hold both feet on the curve, square to it, and lower the rod until it touches. Ignore the
   minus sign.
4. Put the reading in the **Find radius** tab of the live design, or use the formula.

With `h` for the reading and `w` for the foot spacing, both in mm:

- Outside curve: R = w² / (8h) + h/2 − 2
- Inside curve: R = w² / (8h) + h/2 + 2

The 2 is the radius of the round feet. Example: on the small bridge, 5.07 mm on the outside of a
pipe means a radius of 40 mm.

A reading that is 0.05 mm off changes the radius by about this much:

| Bridge | Radius | Error |
|---|---|---|
| Small | 40 mm | 0.4 mm |
| Small | 60 mm | 0.8 mm |
| Large | 100 mm | 0.6 mm |
| Large | 200 mm | 2.5 mm |
| Large | 300 mm | 5.7 mm |

On inside curves the corner of the flat rod tip touches first, so the radius reads up to about
0.4 mm too large. Above about 300 mm, trace the curve instead.

## Calipers

Made for the owner's Carrera Precision digital calipers.

| Measured | Size |
|---|---|
| Beam | 15.75 × 3.17 mm |
| Thickness over the two metal plates at the beam's end | 5.34 mm |
| Plate on the display side, from the beam's end | 6.03 mm |
| Plate on the back, from the beam's end | 10.16 mm |
| Depth rod | 3.58 mm wide, 1.77 mm at the tip for the last 6.87 mm |
| Rod tip to the nearer beam edge | 6.37 mm |

- The channel has 0.2 mm of room on each side of the beam. That gap is not tested yet.
- The recess for the back plate is 12 mm long and 2 mm deep. The plate stands out about 1.1 mm, which
  leaves room for its screw heads.
- The cap starts 11 mm from the beam's end, past the plate on the display side.

Other calipers need their own sizes in the design.

## Check after printing

Measure the foot spacing from outside to outside and take off 4 mm. If it is not 40 or 80 mm, use the
measured number for `w`. Then measure something round that the calipers can also measure
across, such as a jar, and compare. Write the result here and in [`docs/fits.md`](../../docs/fits.md).
