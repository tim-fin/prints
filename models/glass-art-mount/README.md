# Glass art wall mount

Two-piece keyhole mount for a curved fused-glass piece.
Status: **v2 on hold. Do not print the full size until the pocket depth is confirmed.**

> [!WARNING]
> Do not hang glass on this mount yet. It fits one specific piece, and its fit and strength are not
> proven on a real print.

![Render of the two mount pieces](images/mount.png)

Live design: https://claude.ai/artifact/2xbjdsmK3DSS2NkTC5Prap
(exported from version 1798506078-4fa1)

## Glass

93.62 mm wide, 315.5 mm long, 8.01 mm thick, 613 g. Long edges rise about 16 mm.
Hangs vertically in drywall, on one screw, with the inside of the curve facing out.

## Versions

- **v1**, printed Dec 27, 2026 on a P1S (files not in this repo): length and width good,
  pockets about 3 mm too loose front to back, lock pawls far too weak.
- **v2**, not printed: 8.4 mm pockets, one solid glue-in tongue in place of the pawls,
  thin strap joining the legs near the bottom.

## Before printing v2

Choose the pocket depth from the test corners: A 7.6, B 8.0, C 8.4, D 8.8 mm.
v2 uses C. If another letter fits best, change the design and export v3.
Test corner result: _not recorded yet_

![Render of the four test corners](images/test-corners.png)

The two files are in `release/v2-test-corners/`. Each takes about 64 minutes and 19 g.
Print them in PETG Translucent Clear, the same filament as the mount, because the fit can change
with the filament. Left and right corners mirror each other,
so each file fits two diagonally opposite corners of the glass. Each piece has its letter
on the flat back. Mark the mirrored pieces, because both sets use the same letters.

## Print

- PETG Translucent Clear, dry, supports off, flat wall side down, textured plate
- 5 walls, 100% infill, 0.2 mm layers (set in the files as a height range)
- Base 241.2 x 100.2 x 24.3 mm, about 32 g. Cap 105.5 x 100.2 x 24.3 mm, about 21 g.
- Test slices: about 97 minutes for the base and 67 minutes for the cap
- The base leaves about 7 mm at each end of the 256 mm bed. It slices on the P2S
  without a warning.
- The claws taper to a feather edge, so check them in the slicer preview.
  Nobody has checked that preview yet.
- `source/printer.txt` still names the P1S the design was first made for.

## Before it holds the glass

Dry-fit both pieces, then hang the empty bottom piece with 2 kg on its two claws overnight.
Full steps are in the live design's Build it tab. Have someone qualified check the mount
first. The saved strength tests were not rerun for this export.

There is no STEP file: the claws are meshes and did not convert cleanly. Use the STL.
