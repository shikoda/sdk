#!/bin/sh
# Fetches the public OpenAPI document and regenerates every SDK from it.
#   scripts/generate.sh          # fetch the live spec, then generate
#   scripts/generate.sh --local  # use openapi.json as it is
set -eu
cd "$(dirname "$0")/.."

if [ "${1:-}" != "--local" ]; then
	curl -fsS "${SPEC_URL:-https://docs.shikoda.com/api/openapi.json}" -o openapi.json
fi

echo "typescript"
(cd typescript && npm ci --silent && npx openapi-ts >/dev/null && npm run --silent build)

echo "python"
rm -rf python/shikoda
uvx --with ruff --from openapi-python-client@0.30.0 openapi-python-client generate \
	--path openapi.json --config python-config.yaml --output-path python --meta uv --overwrite >/dev/null
cp templates/python/README.md python/README.md
sed -i.bak 's|^description = .*|description = "Shikoda Management API for Python"\
license = "MIT"|' python/pyproject.toml && rm python/pyproject.toml.bak
(cd python && uv build --quiet)

echo "go"
(cd go && go generate ./... && go vet ./...)

echo "csharp"
dotnet tool restore >/dev/null
DOTNET_ROLL_FORWARD=Major dotnet kiota generate -l CSharp -d openapi.json -c ShikodaClient -n Shikoda \
	-o csharp/Shikoda/Generated --exclude-backward-compatible --clean-output --log-level Error
(cd csharp/Shikoda && dotnet build -c Release --nologo -v q)
