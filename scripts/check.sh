#!/usr/bin/env bash
# Checks that this computer can take a print from design to a sliced file.
# It changes no design and never contacts a printer.
#
# Exit 0: ready to design and slice. Read any warnings first.
# Exit 1: something failed.
# Exit 2: ready to design, but this computer cannot slice.
#
#     scripts/check.sh
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

TESTED_STUDIO="02.09.02.65" # Update after scripts/check.sh passes on a new version.
APP="/Applications/BambuStudio.app/Contents"
failed=0
ok() { printf 'ok    %s\n' "$1"; }
warn() { printf 'warn  %s\n' "$1"; }
fail() { printf 'FAIL  %s\n' "$1"; failed=1; }

node_major=$(node -p 'process.versions.node.split(".")[0]' 2>/dev/null || echo 0)
if [ "$node_major" -ge 22 ]; then ok "Node $node_major builds the designs"
else fail "Node 22 or later is missing, so designs cannot be built"; fi

if command -v sha256sum >/dev/null; then ok "sha256sum verifies the design tool"
else fail "sha256sum is missing, so the design tool cannot be verified"; fi

if git ls-remote --exit-code origin HEAD >/dev/null 2>&1; then ok "GitHub answers for this repo"
else fail "GitHub does not answer for this repo. Run: gh auth status"; fi

if [ "$(git config core.hooksPath)" = .githooks ]; then ok "the privacy hooks are on"
else fail "the privacy hooks are off. Run: scripts/setup.sh"; fi

if git fetch -q origin main 2>/dev/null; then
  behind=$(git rev-list --count HEAD..origin/main)
  if [ "$behind" -eq 0 ]; then ok "this checkout has everything on origin/main"
  else warn "this checkout is $behind commits behind origin/main"; fi
else
  warn "git fetch failed, so nobody knows if this checkout is current"
fi

if gh auth status >/dev/null 2>&1; then ok "gh is signed in and can open a pull request"
elif [ "$(uname)" = Darwin ]; then fail "gh is not signed in. Run: gh auth login"
else warn "gh is not signed in. Open the pull request with another GitHub tool"; fi

if [ "$(uname)" != Darwin ]; then
  warn "slicing works only on a Mac with Bambu Studio, so the slice checks did not run"
  [ "$failed" -eq 0 ] && exit 2
  exit 1
fi

if [ -d "$APP" ]; then
  version=$(plutil -extract CFBundleShortVersionString raw "$APP/Info.plist")
  if [ "$version" = "$TESTED_STUDIO" ]; then ok "Bambu Studio $version is the tested version"
  else warn "Bambu Studio is $version, but $TESTED_STUDIO was tested"; fi
else
  fail "Bambu Studio is missing. Run: brew install --cask bambu-studio"
  exit 1
fi

# This is a layout check, so one filament is enough. Slice the final file with its own.
count=0
while IFS= read -r -d '' model; do
  count=$((count + 1))
  if output=$(scripts/slice.py "$model" --filament petg 2>&1); then
    ok "slices: $model"
    while IFS= read -r line; do warn "$line"; done < <(printf '%s\n' "$output" | grep 'warning:')
  else fail "does not slice: $model"; printf '%s\n' "$output" | tail -n 1; fi
done < <(find . -path '*/release/*' -name '*.3mf' -print0 | sort -z)
[ "$count" -gt 0 ] || fail "no release files were found"

exit "$failed"
