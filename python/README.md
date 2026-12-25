# Shikoda for Python

The [Shikoda Management API](https://docs.shikoda.com/api) for Python 3.11+, generated from its OpenAPI document.

```sh
pip install shikoda
```

```python
import os
from shikoda import AuthenticatedClient
from shikoda.api.organizations import list_organizations
from shikoda.api.screens import list_screens

client = AuthenticatedClient(base_url="https://api.shikoda.com", token=os.environ["SHIKODA_API_KEY"])

orgs = list_organizations.sync(client=client)
for org in orgs.organizations or []:
    screens = list_screens.sync(client=client, org=org.id)
    print(org.name, len(screens.screens or []))
```

Each operation is a module under `shikoda.api.<group>` with `sync`, `asyncio` and `*_detailed` versions
(the detailed ones also give the status code and headers). Make an API key under **Admin → API keys**.
