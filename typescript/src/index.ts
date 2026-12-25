import { createClient, createConfig, type Client } from './generated/client/index.js';
import { Shikoda as Generated } from './generated/sdk.gen.js';

export * from './generated/types.gen.js';
export type { Client };

export interface ShikodaOptions {
	/** An API key from Admin → API keys. Default: the SHIKODA_API_KEY environment variable. */
	apiKey?: string;
	/** Default: https://api.shikoda.com */
	baseUrl?: string;
	/** A fetch to use in place of the global one. */
	fetch?: typeof fetch;
}

/**
 * The Shikoda Management API. Each method returns `{ data, error, response }`:
 *
 * ```ts
 * const shikoda = new Shikoda({ apiKey: process.env.SHIKODA_API_KEY });
 * const { data, error } = await shikoda.listScreens({ path: { org: orgId } });
 * ```
 */
export class Shikoda extends Generated {
	constructor(options: ShikodaOptions = {}) {
		const apiKey = options.apiKey ?? (globalThis as { process?: { env?: Record<string, string | undefined> } }).process?.env?.SHIKODA_API_KEY;
		if (!apiKey) throw new Error('Shikoda: no API key (pass apiKey or set SHIKODA_API_KEY)');
		const client = createClient(
			createConfig({
				baseUrl: options.baseUrl ?? 'https://api.shikoda.com',
				auth: () => apiKey,
				...(options.fetch && { fetch: options.fetch }),
			}),
		);
		super({ client });
	}
}
