# Printer

Status: **ordered, not here yet.** The settings below come from test slices.

- Bambu Lab P2S Combo (AMS 2 Pro), on its custom stand
- Nozzle: 0.4 mm hardened steel
- Build volume: 256 x 256 x 256 mm

## Slicing setup

Checked on an M4 MacBook Air on 2026-12-28.

- Bambu Studio 02.09.02.65, from the Homebrew cask `bambu-studio`
- Printer preset: Bambu Lab P2S 0.4 nozzle
- Process preset: 0.20mm Standard @BBL P2S
- Plate: Textured PEI
- Filament presets: the bundled Bambu preset for each spool

Test-slice a file before a release:

    scripts/slice.py models/fit-gauge/release/v1/fit-gauge.3mf --filament pla

A print keeps its own walls and infill inside its `.3mf`. This repo has no custom presets
yet, because no print has been measured. When a measurement calls for one, add it to
`docs/presets/` and import it with **File > Import > Import Configs**. Do not edit the
settings folder of Bambu Studio directly.

Developer Mode is the owner's decision, and this workflow does not need it. The owner starts each print, after a look at the preview and the plate.

## Spools

Design, slice and draw only with these. `scripts/render.py` reads this table. The colors are the
values in Bambu Studio's own filament data.

| Spool | Filament | Bambu code | Color | `slice.py --filament` |
|---|---|---|---|---|
| Jade White | PLA Basic | 10100 | #FFFFFF | `pla` |
| Blue | PLA Basic | 10601 | #0A2989 | `pla` |
| Charcoal | PLA Matte | 11101 | #000000 | `pla-matte` |
| Black | PETG Basic | 30105 | #000000 | `petg` |
| Clear | PETG Translucent | 32101 | clear | `petg-translucent` |

Clear PETG prints frosted, not see-through, because light scatters between the layers.

## Filament notes

Fill in once each spool has been printed.

| Filament | Preset used | Dried? | Notes |
|---|---|---|---|
