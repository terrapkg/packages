#!/usr/bin/env bash
set -euo pipefail

mapfile -t dirs < <(jq -r '[.[].pkg | sub("/[^/]+$"; "")] | unique[]' <<< "$PACKAGES")

declare -A versions=()
for dir in "${dirs[@]}"; do
  for spec in "$dir"/*.spec; do
    version=$(rpmspec -q --srpm --qf '%{VERSION}\n' "$spec")
    versions["$version"]+="  $spec"$'\n'
  done
done

if ((${#versions[@]} == 1)); then
  echo "All $GROUP specs are at version ${!versions[*]}"
  exit 0
fi

{
  echo "## $GROUP specs have mismatched versions"
  for version in "${!versions[@]}"; do
    printf '\n%s:\n```\n%s```\n' "$version" "${versions[$version]}"
  done
} | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"

if [[ "$PUBLISH" == "true" ]]; then
  echo "::error::Not publishing $GROUP: every spec in the group must be at the same version"
  exit 1
fi
echo "::warning::$GROUP would not be published: specs have mismatched versions"
