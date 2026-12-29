# prints

**Things for the house, designed in a conversation and made on a 3D printer.**

One person brings the idea and the measurements. Claude, an AI model, designs the part, picks the
print settings and checks that the file slices. Then the person prints it, tries it, and says what
to change. This repo keeps every design, with the numbers and the mistakes that shaped it.

![Render of the fit gauge: an orange block with eight round holes and eight slots, a round peg and a flat tongue](fit-gauge/images/fit-gauge.png)

## The prints

Every picture here is a render of the real print file, not a photo.

### [Fit gauge](fit-gauge/)

`Ready to print` · PLA, then PETG · about 50 minutes and 20 g

The first print for a new printer, shown above. Two parts that should fit together need a small
gap, and the right gap differs for each printer. This block has eight round holes and eight slots,
with gaps from 0 to 0.4 mm on each side. Push the peg and the tongue into each one, and note which
gap holds tight and which slides. Later designs use those numbers.

### [Glass art wall mount](glass-art-mount/)

`On hold for a fit test` · PETG · about 2 hours and 53 g

![Render of the glass art wall mount: two pale pieces with four curved claws, and a tongue that joins them](glass-art-mount/images/mount.png)

Four claws hold a curved piece of fused glass, 315 mm tall, on one screw. The first version was
printed on a different printer. It held the glass too loosely, and its catch was too weak. Version 2
has tighter claws and a solid glued joint. Nobody has printed it at full size yet.

> [!WARNING]
> This part holds 613 g of glass on a wall. Do not hang glass on it yet. It fits one specific piece,
> and its fit and strength are not proven on a real print. Read the
> [checks to do first](glass-art-mount/README.md#before-it-holds-the-glass).

![Render of four small test corners in green, tan, blue and gray, each with a different pocket depth](glass-art-mount/images/test-corners.png)

These four small corners come first. Each has a different pocket depth, so an hour of printing shows
which one fits the glass before the full mount uses more time and plastic.

## From an idea to a print

```mermaid
flowchart LR
    A(Idea and<br/>measurements) --> B(Design)
    B --> C(Test slice)
    C --> D(Print)
    D --> E(Measure<br/>the fit)
    E -- next version --> B
```

Claude does the design and the test slice. A person does the rest, and always presses Print.

## The printer

A Bambu Lab P2S Combo with a 0.4 mm nozzle. **It has not arrived yet**, so the times and weights
above come from test slices. [Printer settings](_shared/printer.md) and
[measured fits](_shared/fits.md) fill up as real prints finish.

## Use a file

1. Open the print's folder and read its README. It has the measurements and the limits.
2. Download the newest `.3mf` from `release/`. It already holds the walls, the infill and the layer height.
3. Open it in Bambu Studio, choose your own printer and filament, and look at the preview.

To check a file from the command line on a Mac with Bambu Studio:

```sh
scripts/slice.py fit-gauge/release/v1/fit-gauge.3mf --filament pla
```

<details>
<summary><b>What is in this repo</b></summary>

```text
<print-name>/
  README.md          measurements, print settings and what changed
  images/            renders of the print files
  source/            editable design files, as text
  release/vN/        the exact files to slice and print
_shared/
  printer.md         printer, plate and filament settings
  fits.md            gaps measured on this printer
  arrival-day.md     steps for the day that the printer arrives
scripts/
  setup.sh           run once in each clone; turns on the privacy hooks
  check.sh           checks that this computer is ready
  slice.py           test-slices a .3mf; it never contacts a printer
  render.py          draws the pictures from a .3mf
  privacy_check.py   looks for private details before they get out
```

</details>

To change something here, start with [CONTRIBUTING.md](CONTRIBUTING.md).
