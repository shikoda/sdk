#!/usr/bin/env bash
# Sets every SDK's version: scripts/version.sh 0.1.1. With --check, only fails unless all of them already are.
set -euo pipefail
cd "$(dirname "$0")/.."
check=; [ "${1:-}" = --check ] && { check=1; shift; }
v=${1:?usage: scripts/version.sh [--check] 0.1.1}

files=(typescript/package.json python/pyproject.toml python-config.yaml csharp/Shikoda/Shikoda.csproj)
found=(
  "$(sed -n 's/^  "version": "\(.*\)",$/\1/p' typescript/package.json)"
  "$(sed -n 's/^version = "\(.*\)"$/\1/p' python/pyproject.toml)"
  "$(sed -n 's/^package_version_override: \(.*\)$/\1/p' python-config.yaml)"
  "$(sed -n 's/.*<Version>\(.*\)<\/Version>.*/\1/p' csharp/Shikoda/Shikoda.csproj)"
)
if [ -n "$check" ]; then
  bad=0
  for i in "${!files[@]}"; do [ "${found[$i]}" = "$v" ] || { echo "${files[$i]}: ${found[$i]}, not $v"; bad=1; }; done
  exit $bad
fi
sed -i.bak "s/^  \"version\": \".*\",$/  \"version\": \"$v\",/" typescript/package.json
sed -i.bak "s/^version = \".*\"$/version = \"$v\"/" python/pyproject.toml
sed -i.bak "s/^package_version_override: .*$/package_version_override: $v/" python-config.yaml
sed -i.bak "s/<Version>.*<\/Version>/<Version>$v<\/Version>/" csharp/Shikoda/Shikoda.csproj
rm -f typescript/package.json.bak python/pyproject.toml.bak python-config.yaml.bak csharp/Shikoda/Shikoda.csproj.bak
(cd typescript && npm install --package-lock-only --silent)
(cd python && uv lock --quiet)
"$0" --check "$v" && echo "all SDKs at $v; commit, then tag v$v"
