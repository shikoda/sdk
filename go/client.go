package shikoda

import (
	"context"
	"net/http"
)

// DefaultServer is the Shikoda API.
const DefaultServer = "https://api.shikoda.com"

// New returns a client for the Shikoda Management API that sends apiKey (from
// Admin → API keys) with every request. Add WithBaseURL for another server.
//
//	c, err := shikoda.New(os.Getenv("SHIKODA_API_KEY"))
//	res, err := c.ListScreensWithResponse(ctx, orgID, nil)
func New(apiKey string, opts ...ClientOption) (*ClientWithResponses, error) {
	auth := WithRequestEditorFn(func(_ context.Context, req *http.Request) error {
		req.Header.Set("Authorization", "Bearer "+apiKey)
		return nil
	})
	return NewClientWithResponses(DefaultServer, append([]ClientOption{auth}, opts...)...)
}
