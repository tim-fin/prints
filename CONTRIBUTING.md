# Contributing

`main` accepts changes through a pull request. [CLAUDE.md](CLAUDE.md) has the full steps from an
idea to a print, for people and for Claude.

1. Run `scripts/setup.sh` once in your clone. It turns on the privacy hooks.
2. Run `scripts/check.sh`. It tells you if this computer can design and slice.
3. Put each print in its own folder, with a `README.md`, a `source/` and a `release/vN/`.
4. Never overwrite a release that has been printed. Add the next `vN`.
5. Draw a picture for the README with `scripts/render.py`. Use a picture of the model, not a photo.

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
which is not in this repo. To use a list on your computer, put one word on each line of
`~/.config/prints/private-terms.txt`.

If something private gets out, treat a key as stolen and replace it first. A later commit does
not remove it, because old commits stay visible.
