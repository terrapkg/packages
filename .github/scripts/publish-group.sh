#!/usr/bin/env bash
set -euo pipefail

# the builder image ships whichever subatomic its branch is on.
# satm only exists in v1, v0 only has subatomic-cli
subatomic_upload() {
  local repo=$1
  shift
  if command -v satm >/dev/null; then
    subatomic repo upload "$repo" "$@"
  else
    subatomic-cli upload --prune --server "$SUBATOMIC_SERVER" --token "$SUBATOMIC_TOKEN" "$repo" "$@"
  fi
}

declare -A rpms=() srpms=() seen=()
missing=0

while IFS=$'\t' read -r pkg arch subrepo no_upload_srpms; do
  artifact="artifacts/group-$GROUP--${pkg//\//@}-$arch-$VERSION"
  repo="$REPO${subrepo:+-$subrepo}"

  shopt -s nullglob
  built=("$artifact"/rpms/*.rpm)
  sources=("$artifact"/srpm/*.rpm)
  shopt -u nullglob

  if ((${#built[@]} == 0)); then
    echo "::error::No RPMs found for $pkg ($arch)"
    missing=1
  fi
  if [[ "$no_upload_srpms" != "1" ]] && ((${#sources[@]} == 0)); then
    echo "::error::No source RPM found for $pkg ($arch)"
    missing=1
  fi

  # noarch subpackages get built on every arch, so only upload each filename once per repo
  for rpm in "${built[@]}"; do
    key="$repo/$(basename "$rpm")"
    [[ -n "${seen[$key]:-}" ]] && continue
    seen[$key]=1
    rpms[$repo]+="$rpm"$'\n'
  done
  if [[ "$no_upload_srpms" != "1" ]]; then
    for srpm in "${sources[@]}"; do
      key="$repo-source/$(basename "$srpm")"
      [[ -n "${seen[$key]:-}" ]] && continue
      seen[$key]=1
      srpms[$repo-source]+="$srpm"$'\n'
    done
  fi
done < <(jq -r '.[] | [.pkg, .arch, (.labels.subrepo // ""), (.labels.no_upload_srpms // "")] | @tsv' <<< "$PACKAGES")

if ((missing)); then
  echo "::error::Not publishing $GROUP: some build artifacts are missing"
  exit 1
fi

for repo in "${!rpms[@]}"; do
  mapfile -t files < <(printf '%s' "${rpms[$repo]}")
  echo "Uploading ${#files[@]} RPMs to $repo"
  subatomic_upload "$repo" "${files[@]}"
done
for repo in "${!srpms[@]}"; do
  mapfile -t files < <(printf '%s' "${srpms[$repo]}")
  echo "Uploading ${#files[@]} source RPMs to $repo"
  subatomic_upload "$repo" "${files[@]}"
done
