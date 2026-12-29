# Fit gauge

Shows which clearances give a press fit or a sliding fit on this printer.
Status: **v1 ready to slice, not printed yet.**

![Render of the fit gauge](images/fit-gauge.png)

Live design: https://claude.ai/artifact/BPUDAwRqkzzwzgkkEQqPKv

## Parts (one plate, no supports, about 20 g and 50 minutes in a PLA test slice)

- Gauge block, 106 x 38 x 7 mm: eight round holes and eight flat slots
- Round peg, 8 mm diameter
- Flat tongue, 4 x 10 mm

Gaps are **per side**, in mm: .00 .05 .10 .15 .20 .25 .30 .40.
The .20 hole is therefore 8.4 mm across for the 8 mm peg.

## Print

1. Open `release/v1/fit-gauge.3mf` in Bambu Studio and choose the P2S, 0.4 mm nozzle.
2. Choose the filament. The file says PLA, so change it for the PETG print.
3. Keep supports off. The file sets 0.2 mm layers, with 3 walls / 15% infill for the
   block and 4 walls / 100% for the keys.
4. Print once in PLA Basic Jade White, because the engraved numbers show best in white. Then
   print once in PETG Basic Black.

## Use

Let the parts cool. Start each key at .40 and work down.

- Smallest gap that slides freely: sliding fit
- Gap that needs a firm push: press fit

Stop before forcing it. A stuck key can be pushed out from below.
Record the round and flat results in [`docs/fits.md`](../../docs/fits.md).
