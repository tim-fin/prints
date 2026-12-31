# How to work in this repo

The owner brings ideas and refines the results. You own the designs, the settings and the files.
The owner presses Print. Never start a print.

Run `scripts/setup.sh` once in each new clone. Then start with `scripts/check.sh`. Exit 0 means ready, exit 1 means that something failed, and
exit 2 means that this computer can design but not slice.

## From an idea to a print

1. **Ask only for what the design needs:** what it must do or fit, the measurements, a photo.
   The owner can measure anything. Before you model, list every size that the design depends on,
   and ask for all of them at once with a marked picture. Look up published sizes first. Do not
   design around a guess.
   Read `docs/fits.md` for measured gaps and `docs/printer.md` for the printer and the spools.
   Choose a spool from that table, and write it in the print's README.
2. **Design it as a 3D Builds artifact.** Follow the instructions of that artifact type, and
   read them again each time, because each release changes the tool and its checksum.
   Save the printer in the design as `{"name":"Bambu Lab P2S","bed":["256 mm","256 mm","256 mm"]}`.
3. **Export the 3MF** with the `buildIt.export` call of the type's own tool.
4. **Copy the design into `models/<name>/`:** the text files of the artifact's `project/`
   folder go in `source/`, and the 3MF goes in `release/vN/`. Leave out the generated
   `.mesh`, `.stress` and `.result` files. Copy an existing print's README for the layout,
   and add a picture and one line to the root README. Draw the picture with
   `scripts/render.py models/<name>/images/<name>.png <file>.3mf --spool "<spool>"`. Never use a photo.
5. **Slice it:** `scripts/slice.py <file>.3mf --filament <name>`. Report the time and weight.
   The script checks the layout only. Look at thin tips and overhangs in the preview too.
6. **Open a pull request.** Then tell the owner which file to open and which filament to load.
7. **After the print,** write the result in the print's README and `docs/fits.md`.
   Never overwrite a release that was printed. Add the next `vN`.

A part that holds weight, or that can hurt someone if it breaks, needs the safety check of
the 3D Builds type. Tell the owner to have someone qualified check it before use.

## What works where

| Step | The owner's Mac | Cloud |
|---|---|---|
| Design, build and export a 3MF | yes | yes, with the artifact tools and Node 22 |
| Edit this repo and open a pull request | yes | yes |
| `scripts/slice.py` | yes | no, it needs Bambu Studio |
| Look at the slicer preview, start a print | yes, the owner starts it | no |

A cloud thread skips step 5. It marks the print "not sliced yet" in the print's README and
opens the pull request. A thread on the Mac then does step 5.

## Rules

- This repo is for the public. Keep out keys, names, email and street addresses, phone numbers,
  home folder paths, photos of people or a home, the printer's access code and serial number,
  Wi-Fi details and Bambu account details. This covers files, commits, branches, pull requests,
  issues and comments. Write "the owner" or a GitHub login in place of a name. The
  owner's public profile name is allowed as a commit author.
- Do not skip the privacy hooks. If a hook stops you, remove the detail. If a detail is already
  on GitHub, tell the owner at once, because a later commit does not remove it.
- Do not turn on Developer Mode or LAN Only mode, and do not install a tool that controls the
  printer. The owner has not decided on those.
- The live design and this repo do not sync. Download the design again before you change it,
  because the owner can edit it in the page.
