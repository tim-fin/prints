#!/usr/bin/env python3
"""Slice a .3mf for the P2S with Bambu Studio's command line and print a summary.

This script never contacts a printer. It uses a temporary settings folder, so
an open Bambu Studio window keeps its own settings.

    scripts/slice.py models/fit-gauge/release/v1/fit-gauge.3mf --filament pla
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

APP = Path("/Applications/BambuStudio.app/Contents")
PROFILES = APP / "Resources/profiles/BBL"
MACHINE = "Bambu Lab P2S 0.4 nozzle"
PROCESS = "0.20mm Standard @BBL P2S"
FILAMENTS = {
    "pla": "Bambu PLA Basic @BBL P2S",
    "pla-matte": "Bambu PLA Matte @BBL P2S",
    "petg": "Bambu PETG Basic @BBL P2S 0.4 nozzle",
    "petg-translucent": "Bambu PETG Translucent @BBL P2S 0.4 nozzle",
}
# An included template supplies settings only, not its own identity.
IDENTITY = ("name", "type", "from", "inherits", "include", "instantiation", "setting_id")


def resolve(kind, name):
    """Merge a bundled preset with its parents. The command line does not do this."""
    preset = json.loads((PROFILES / kind / f"{name}.json").read_text())
    merged = resolve(kind, preset["inherits"]) if preset.get("inherits") else {}
    for template in preset.get("include") or []:
        extra = resolve(kind, template)
        merged.update({k: v for k, v in extra.items() if k not in IDENTITY})
    merged.update(preset)
    return merged


def write_preset(folder, kind, name):
    preset = resolve(kind, name)
    preset.pop("inherits", None)
    preset.pop("include", None)
    preset["from"] = "system"
    path = folder / f"{kind}.json"
    path.write_text(json.dumps(preset))
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("model", type=Path)
    parser.add_argument("--filament", choices=FILAMENTS, required=True)
    parser.add_argument("--out", type=Path, help="keep the sliced project and G-code here")
    args = parser.parse_args()
    if not args.model.is_file():
        sys.exit(f"error: no such file: {args.model}")

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        out = (args.out or tmp / "out").resolve()
        out.mkdir(parents=True, exist_ok=True)
        # A different name, so that --out can never replace the input file.
        sliced_name = f"{args.model.stem}.sliced.3mf"
        # An old result must never look like a new one.
        for old in [out / "result.json", out / sliced_name, *out.glob("plate_*.gcode")]:
            old.unlink(missing_ok=True)
        machine = write_preset(tmp, "machine", MACHINE)
        process = write_preset(tmp, "process", PROCESS)
        filament = write_preset(tmp, "filament", FILAMENTS[args.filament])
        run = subprocess.run(
            [
                APP / "MacOS/BambuStudio",
                "--datadir", tmp / "data",
                "--load-settings", f"{machine};{process}",
                "--load-filaments", filament,
                "--curr-bed-type", "Textured PEI Plate",
                "--arrange", "0",  # check the layout in the file, not a repaired one
                "--slice", "0",
                "--outputdir", out,
                "--export-3mf", sliced_name,
                args.model.resolve(),
            ],
            cwd=tmp, capture_output=True, text=True, timeout=600,
        )
        report = out / "result.json"
        result = json.loads(report.read_text()) if report.exists() else {}
        if run.returncode or result.get("return_code") != 0 or not result.get("sliced_plates"):
            print((run.stdout + run.stderr)[-3000:], file=sys.stderr)
            sys.exit(f"error: slice failed: {result.get('error_string', 'no result file')}")

        with zipfile.ZipFile(args.model) as archive:
            expected = len(re.findall(r"<item\b", archive.read("3D/3dmodel.model").decode()))
        sliced = []
        print(f"{args.model.name}: {FILAMENTS[args.filament]}, {PROCESS}")
        for plate in result["sliced_plates"]:
            gcode = (out / f"plate_{plate['id']}.gcode").read_text()
            printer = re.search(r"^; printer_model = (.*)$", gcode, re.M)
            if not printer or printer[1] != "Bambu Lab P2S":
                sys.exit("error: the G-code is not for the P2S")
            time = re.search(r"total estimated time: (.*)", gcode)
            grams = sum(f["total_used_g"] for f in plate["filaments"])
            print(f"  plate {plate['id']}: {time[1] if time else '?'}, {grams:.1f} g")
            if plate.get("warning_message"):
                print(f"  warning: {plate['warning_message']}")
            with zipfile.ZipFile(out / sliced_name) as archive:
                layout = json.loads(archive.read(f"Metadata/plate_{plate['id']}.json"))
            sliced += [part["name"] for part in layout["bbox_objects"]]

        # Bambu Studio drops a part that is off the bed and still reports success.
        if len(sliced) != expected:
            sys.exit(f"error: the file has {expected} parts, but only these were sliced: {sliced}")
        print(f"  parts: {', '.join(sliced)}")


if __name__ == "__main__":
    main()
