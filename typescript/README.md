# Shikoda for JavaScript and TypeScript

The [Shikoda Management API](https://docs.shikoda.com/api), generated from its OpenAPI document. No runtime
dependencies; needs a global `fetch` (Node 18+, Deno, Bun, browsers).

```sh
npm install shikoda
```

```ts
import { Shikoda } from 'shikoda';

const shikoda = new Shikoda({ apiKey: process.env.SHIKODA_API_KEY });

const { data: orgs, error } = await shikoda.listOrganizations();
if (error) throw new Error(error.detail);
for (const org of orgs.organizations ?? []) {
  const { data } = await shikoda.listScreens({ path: { org: org.id } });
  console.log(org.name, data?.screens?.length);
}
```

Every method returns `{ data, error, response }`. Make an API key under **Admin → API keys**.
