# Models

Each model has its own folder, and every folder has the same layout:

```text
<model>/
  README.md       what it is, its status, measurements and print settings
  images/         renders of the print files
  source/         editable design files, as text
  release/vN/     the exact files to slice and print
```

## Print one

1. Read the README in the folder. It says if the model is ready, and what it fits.
2. Download the newest `.3mf` from `release/`. It already holds the walls, the infill and the
   layer height.
3. Open it in Bambu Studio. Choose your own printer and filament, and look at the preview.

## Add one

Follow the steps in [CLAUDE.md](../CLAUDE.md), then add a picture and one line to the
[front page](../README.md). Keep every other fact in the folder of the model.
