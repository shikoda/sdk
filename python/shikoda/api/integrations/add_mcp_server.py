from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.add_mcp_server_input_body import AddMCPServerInputBody
from ...models.error_model import ErrorModel
from ...models.mcp_server import MCPServer
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: AddMCPServerInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/mcp-servers".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | MCPServer:
    if response.status_code == 201:
        response_201 = MCPServer.from_dict(response.json())

        return response_201

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | MCPServer]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    body: AddMCPServerInputBody,
) -> Response[ErrorModel | MCPServer]:
    """Add an outside MCP server

     Needs integrations.manage and the mcp-servers integration on. Shikoda finds how people sign in to it
    and registers itself there (or uses the client id given). No tool is allowed until you choose them.

    Args:
        org (str): The organization's id
        body (AddMCPServerInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | MCPServer]
    """

    kwargs = _get_kwargs(
        org=org,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    body: AddMCPServerInputBody,
) -> ErrorModel | MCPServer | None:
    """Add an outside MCP server

     Needs integrations.manage and the mcp-servers integration on. Shikoda finds how people sign in to it
    and registers itself there (or uses the client id given). No tool is allowed until you choose them.

    Args:
        org (str): The organization's id
        body (AddMCPServerInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | MCPServer
    """

    return sync_detailed(
        org=org,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    body: AddMCPServerInputBody,
) -> Response[ErrorModel | MCPServer]:
    """Add an outside MCP server

     Needs integrations.manage and the mcp-servers integration on. Shikoda finds how people sign in to it
    and registers itself there (or uses the client id given). No tool is allowed until you choose them.

    Args:
        org (str): The organization's id
        body (AddMCPServerInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | MCPServer]
    """

    kwargs = _get_kwargs(
        org=org,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    body: AddMCPServerInputBody,
) -> ErrorModel | MCPServer | None:
    """Add an outside MCP server

     Needs integrations.manage and the mcp-servers integration on. Shikoda finds how people sign in to it
    and registers itself there (or uses the client id given). No tool is allowed until you choose them.

    Args:
        org (str): The organization's id
        body (AddMCPServerInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | MCPServer
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
