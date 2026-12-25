# Shikoda SDKs

Clients for the [Shikoda Management API](https://docs.shikoda.com/api) in TypeScript, Python, Go and C#.
Each one is generated from the API's public OpenAPI document, so every operation in the reference is there,
named by its id (`list-screens` is `listScreens`, `list_screens`, `ListScreens…`, `…Screens.GetAsync`).

Make an API key in the app under **Admin → API keys** and keep it in `SHIKODA_API_KEY`.

| Language | Package | Folder |
| --- | --- | --- |
| TypeScript / JavaScript | `npm install shikoda` | [typescript](typescript) |
| Python 3.11+ | `pip install shikoda` | [python](python) |
| Go | `go get github.com/shikoda/sdk/go` | [go](go) |
| C# / .NET | `dotnet add package Shikoda` | [csharp](csharp) |

## List an organization's screens

```ts
import { Shikoda } from 'shikoda';

const shikoda = new Shikoda({ apiKey: process.env.SHIKODA_API_KEY });
const { data, error } = await shikoda.listScreens({ path: { org: orgId } });
```

```python
import os
from shikoda import AuthenticatedClient
from shikoda.api.screens import list_screens

client = AuthenticatedClient(base_url="https://api.shikoda.com", token=os.environ["SHIKODA_API_KEY"])
screens = list_screens.sync(client=client, org=org_id)
```

```go
c, err := shikoda.New(os.Getenv("SHIKODA_API_KEY"))
res, err := c.ListScreensWithResponse(ctx, orgID, nil)
// res.JSON200 on success, res.ApplicationproblemJSONDefault on an error
```

```csharp
var shikoda = ShikodaApi.Connect(Environment.GetEnvironmentVariable("SHIKODA_API_KEY"));
var screens = await shikoda.V1.Organizations[orgId].Screens.GetAsync();
```

Errors come back as the API's problem details (`status`, `title`, `detail`, `errors`).

## Regenerating

`scripts/generate.sh` fetches https://docs.shikoda.com/api/openapi.json and regenerates all four
(`--local` uses the `openapi.json` here). Needs Node 18+, uv, Go and the .NET SDK.

| Language | Generator |
| --- | --- |
| TypeScript | [@hey-api/openapi-ts](https://heyapi.dev), no runtime dependencies |
| Python | [openapi-python-client](https://github.com/openapi-generators/openapi-python-client), httpx + attrs |
| Go | [oapi-codegen](https://github.com/oapi-codegen/oapi-codegen) |
| C# | [Kiota](https://learn.microsoft.com/openapi/kiota), Microsoft.Kiota.Bundle |

Only `index.ts` (TypeScript), `client.go` and `doc.go` (Go) and `ShikodaApi.cs` (C#) are written by hand.

Not in the Python SDK yet: setting an organization's picture (`PUT /v1/organizations/{org}/picture`,
a raw image body the generator skips).

## Releasing

All four share one version. `scripts/version.sh 0.1.1` sets it everywhere; commit, then push the tag `v0.1.1`. The
release workflow publishes to npm, PyPI and NuGet (trusted publishing: no tokens) and tags the Go module `go/v0.1.1`.
