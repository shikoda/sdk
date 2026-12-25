# Shikoda for Go

The [Shikoda Management API](https://docs.shikoda.com/api), generated from its OpenAPI document.

```sh
go get github.com/shikoda/shikoda-go
```

```go
c, err := shikoda.New(os.Getenv("SHIKODA_API_KEY"))
if err != nil {
	log.Fatal(err)
}
orgs, err := c.ListOrganizationsWithResponse(ctx)
if err != nil {
	log.Fatal(err)
}
if orgs.JSON200 == nil {
	log.Fatal(*orgs.ApplicationproblemJSONDefault.Detail)
}
```

Make an API key under **Admin → API keys**.
