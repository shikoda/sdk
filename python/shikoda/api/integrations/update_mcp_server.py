from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.mcp_server import MCPServer
from ...models.update_mcp_server_input_body import UpdateMCPServerInputBody
from ...types import Response


def _get_kwargs(
    org: str,
    server_id: UUID,
    *,
    body: UpdateMCPServerInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/organizations/{org}/mcp-servers/{server_id}".format(
            org=quote(str(org), safe=""),
            server_id=quote(str(server_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | MCPServer:
    if response.status_code == 200:
        response_200 = MCPServer.from_dict(response.json())

        return response_200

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
    server_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateMCPServerInputBody,
) -> Response[ErrorModel | MCPServer]:
    """Rename an outside MCP server or choose its tools

     Needs integrations.manage. allowed_tools replaces the tools the assistant may use (names from
    tools), at most 20.

    Args:
        org (str): The organization's id
        server_id (UUID):
        body (UpdateMCPServerInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | MCPServer]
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
    body: UpdateMCPServerInputBody,
) -> ErrorModel | MCPServer | None:
    """Rename an outside MCP server or choose its tools

     Needs integrations.manage. allowed_tools replaces the tools the assistant may use (names from
    tools), at most 20.

    Args:
        org (str): The organization's id
        server_id (UUID):
        body (UpdateMCPServerInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | MCPServer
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
    body: UpdateMCPServerInputBody,
) -> Response[ErrorModel | MCPServer]:
    """Rename an outside MCP server or choose its tools

     Needs integrations.manage. allowed_tools replaces the tools the assistant may use (names from
    tools), at most 20.

    Args:
        org (str): The organization's id
        server_id (UUID):
        body (UpdateMCPServerInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | MCPServer]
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
    body: UpdateMCPServerInputBody,
) -> ErrorModel | MCPServer | None:
    """Rename an outside MCP server or choose its tools

     Needs integrations.manage. allowed_tools replaces the tools the assistant may use (names from
    tools), at most 20.

    Args:
        org (str): The organization's id
        server_id (UUID):
        body (UpdateMCPServerInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | MCPServer
    """

    return (
        await asyncio_detailed(
            org=org,
            server_id=server_id,
            client=client,
            body=body,
        )
    ).parsed
