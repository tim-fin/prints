#!/usr/bin/env bash
# Run this once in each clone. It turns on the privacy hooks, and it makes commits show
# your GitHub login and no-reply address in place of your name and email.
#
#     scripts/setup.sh
set -euo pipefail
cd "$(dirname "$0")/.."
git config core.hooksPath .githooks
if person=$(gh api user --jq '"\(.login) \(.id)+\(.login)@users.noreply.github.com"' 2>/dev/null); then
  git config user.name "${person%% *}"
  git config user.email "${person#* }"
  echo "commits show: $person"
else
  echo "gh is not signed in. Set user.name to your GitHub login, and set user.email to your" >&2
  echo "no-reply address from https://github.com/settings/emails" >&2
fi
command -v gitleaks >/dev/null || echo "install gitleaks for the full key check: https://github.com/gitleaks/gitleaks"
echo "the privacy hooks are on"
