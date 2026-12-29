# Contributing

`main` accepts changes through a pull request. [CLAUDE.md](CLAUDE.md) has the full steps from an
idea to a print, for people and for Claude.

1. Run `scripts/setup.sh` once in your clone. It turns on the privacy hooks.
2. Run `scripts/check.sh`. It tells you if this computer can design and slice.
3. Give each model its own folder in [`models/`](models/README.md), which shows the layout.
4. Never overwrite a release that has been printed. Add the next `vN`.
5. Draw a picture for the README with `scripts/render.py`. Use a picture of the model, not a photo.
6. Keep each fact in one place. The front page has only a picture and one line for
   each model, and a safety warning where one applies.

## Scripts

| Script | What it does |
|---|---|
| `scripts/setup.sh` | Turns on the privacy hooks; run it once in each clone |
| `scripts/check.sh` | Checks that this computer is ready |
| `scripts/slice.py FILE.3mf --filament pla` | Test-slices a file on a Mac; it never contacts a printer |
| `scripts/render.py OUT.png FILE.3mf --spool "Jade White"` | Draws a picture of a model |
| `scripts/privacy_check.py --all` | Looks for private details in the files |

## Privacy

This repo is for the public, so it must hold nothing that identifies a person. Run
`scripts/setup.sh` before your first commit.

| Layer | What it does |
|---|---|
| Hooks from `scripts/setup.sh` | Stop a commit or a push that matches a rule, before anything is public |
| Secret blocking by GitHub | Refuses a push that holds a known type of key |
| `privacy` check on GitHub | Blocks a merge into `main`, but the pushed branch is already visible |

The rules look for patterns, so they can miss a detail. Read each change before you push it.
No layer can see what a photo shows. A name is found only if it is on the private word list,
which is not in this repo.
Without a list, as on a pull request from a fork, the check passes and does not look for names in
the text. To use a list on your computer, put one word on each line of
`~/.config/prints/private-terms.txt`.

If something private gets out, treat a key as stolen and replace it first. A later commit does
not remove it, because old commits stay visible.
