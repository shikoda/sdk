from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.connect_mcp_server_input_body import ConnectMCPServerInputBody
from ...models.connect_mcp_server_output_body import ConnectMCPServerOutputBody
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    server_id: UUID,
    *,
    body: ConnectMCPServerInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/mcp-servers/{server_id}/connect".format(
            org=quote(str(org), safe=""),
            server_id=quote(str(server_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConnectMCPServerOutputBody | ErrorModel:
    if response.status_code == 200:
        response_200 = ConnectMCPServerOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ConnectMCPServerOutputBody | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    server_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConnectMCPServerInputBody,
) -> Response[ConnectMCPServerOutputBody | ErrorModel]:
    """Connect your account to an outside MCP server

     Returns the URL to send the browser to: the server's sign-in. It comes back through /v1/mcp/callback
    to return_to, with mcp_connected=<server id> or mcp_error=<denied|failed|expired|wrong_account>.

    Args:
        org (str): The organization's id
        server_id (UUID):
        body (ConnectMCPServerInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectMCPServerOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        server_id=server_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    server_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConnectMCPServerInputBody,
) -> ConnectMCPServerOutputBody | ErrorModel | None:
    """Connect your account to an outside MCP server

     Returns the URL to send the browser to: the server's sign-in. It comes back through /v1/mcp/callback
    to return_to, with mcp_connected=<server id> or mcp_error=<denied|failed|expired|wrong_account>.

    Args:
        org (str): The organization's id
        server_id (UUID):
        body (ConnectMCPServerInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectMCPServerOutputBody | ErrorModel
    """

    return sync_detailed(
        org=org,
        server_id=server_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    server_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConnectMCPServerInputBody,
) -> Response[ConnectMCPServerOutputBody | ErrorModel]:
    """Connect your account to an outside MCP server

     Returns the URL to send the browser to: the server's sign-in. It comes back through /v1/mcp/callback
    to return_to, with mcp_connected=<server id> or mcp_error=<denied|failed|expired|wrong_account>.

    Args:
        org (str): The organization's id
        server_id (UUID):
        body (ConnectMCPServerInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectMCPServerOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        server_id=server_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    server_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConnectMCPServerInputBody,
) -> ConnectMCPServerOutputBody | ErrorModel | None:
    """Connect your account to an outside MCP server

     Returns the URL to send the browser to: the server's sign-in. It comes back through /v1/mcp/callback
    to return_to, with mcp_connected=<server id> or mcp_error=<denied|failed|expired|wrong_account>.

    Args:
        org (str): The organization's id
        server_id (UUID):
        body (ConnectMCPServerInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectMCPServerOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            server_id=server_id,
            client=client,
            body=body,
        )
    ).parsed
