# Arrival day

These steps need the printer, so nobody can do them earlier. Written on 2026-12-28
from a search summary of Bambu's wiki, not from the full guide. Follow the guide where it
differs.

## The owner, at the printer

1. Follow the [unboxing guide](https://wiki.bambulab.com/en/p2s/manual/unboxing-p2s) for the
   P2S Combo. It also covers the AMS 2 Pro.
2. Put the build plate on the bed, then run the first calibration from the screen.
3. Remove the foam below the bed after the calibration, as the guide shows.
4. Choose how the printer connects. See the next section.
5. Update the firmware before the first print.
6. Load the PLA for the fit gauge. Its [README](../models/fit-gauge/README.md#print) names the spool.

## Choose the connection

| Mode | What you get | What you lose |
|---|---|---|
| Cloud | Prints from the Mac or phone, from any place | Jobs pass through Bambu's cloud |
| LAN Only | Jobs stay on the home network | Cloud features, the phone app and print history |

Bambu documents the limits in its
[network guide](https://wiki.bambulab.com/en/h2/manual/h2d-network-connection-guide).
Developer Mode is a separate switch that lets other software control the printer. This
workflow does not need it.

## First prints

1. Slice `models/fit-gauge/release/v1/fit-gauge.3mf` with PLA, look at the preview, and print it.
2. Print it again in PETG Basic.
3. Send Claude the press fit and the sliding fit for each. They go in `fits.md`.
4. Print the glass mount test corners, unless a corner already fits.

## Claude, on the Mac

1. Run `scripts/check.sh`.
2. Record the connection mode and the firmware version in `printer.md`. Leave out the serial
   number and the access code.
