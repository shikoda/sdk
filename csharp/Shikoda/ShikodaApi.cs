using System;
using System.Collections.Generic;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.Kiota.Abstractions;
using Microsoft.Kiota.Abstractions.Authentication;
using Microsoft.Kiota.Http.HttpClientLibrary;

namespace Shikoda;

/// <summary>Makes clients for the Shikoda Management API.</summary>
public static class ShikodaApi
{
    /// <summary>
    /// A client that sends <paramref name="apiKey"/> (from Admin → API keys) with every request.
    /// <code>
    /// var shikoda = ShikodaApi.Connect(Environment.GetEnvironmentVariable("SHIKODA_API_KEY"));
    /// var screens = await shikoda.V1.Organizations[orgId].Screens.GetAsync();
    /// </code>
    /// </summary>
    public static ShikodaClient Connect(string apiKey, string baseUrl = "https://api.shikoda.com")
    {
        if (string.IsNullOrEmpty(apiKey)) throw new ArgumentException("No API key", nameof(apiKey));
        var adapter = new HttpClientRequestAdapter(new BaseBearerTokenAuthenticationProvider(new Key(apiKey))) { BaseUrl = baseUrl };
        return new ShikodaClient(adapter);
    }

    sealed class Key(string value) : IAccessTokenProvider
    {
        public AllowedHostsValidator AllowedHostsValidator { get; } = new();
        public Task<string> GetAuthorizationTokenAsync(Uri uri, Dictionary<string, object>? context = null, CancellationToken cancellationToken = default) => Task.FromResult(value);
    }
}
