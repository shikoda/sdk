# Shikoda for .NET

The [Shikoda Management API](https://docs.shikoda.com/api) for .NET 8+ and .NET Standard 2.0, generated from its
OpenAPI document with Kiota.

```sh
dotnet add package Shikoda
```

```csharp
using Shikoda;
using Shikoda.Models;

var shikoda = ShikodaApi.Connect(Environment.GetEnvironmentVariable("SHIKODA_API_KEY")!);
try
{
    var orgs = await shikoda.V1.Organizations.GetAsync();
    var screens = await shikoda.V1.Organizations[orgs!.Organizations![0].Id.ToString()].Screens.GetAsync();
}
catch (ErrorModel e)
{
    Console.WriteLine($"{e.Status}: {e.Detail}");
}
```

Make an API key under **Admin → API keys**.
