from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.hub import Hub
from ...models.update_hub_input_body import UpdateHubInputBody
from ...types import Response


def _get_kwargs(
    org: str,
    hub: UUID,
    *,
    body: UpdateHubInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/organizations/{org}/hubs/{hub}".format(
            org=quote(str(org), safe=""),
            hub=quote(str(hub), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Hub:
    if response.status_code == 200:
        response_200 = Hub.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[ErrorModel | Hub]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    hub: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateHubInputBody,
) -> Response[ErrorModel | Hub]:
    """Change a hub

     Its name or location ("" for none). Needs screens.write.

    Args:
        org (str): The organization's id
        hub (UUID):
        body (UpdateHubInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Hub]
    """

    kwargs = _get_kwargs(
        org=org,
        hub=hub,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    hub: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateHubInputBody,
) -> ErrorModel | Hub | None:
    """Change a hub

     Its name or location ("" for none). Needs screens.write.

    Args:
        org (str): The organization's id
        hub (UUID):
        body (UpdateHubInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Hub
    """

    return sync_detailed(
        org=org,
        hub=hub,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    hub: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateHubInputBody,
) -> Response[ErrorModel | Hub]:
    """Change a hub

     Its name or location ("" for none). Needs screens.write.

    Args:
        org (str): The organization's id
        hub (UUID):
        body (UpdateHubInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Hub]
    """

    kwargs = _get_kwargs(
        org=org,
        hub=hub,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    hub: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateHubInputBody,
) -> ErrorModel | Hub | None:
    """Change a hub

     Its name or location ("" for none). Needs screens.write.

    Args:
        org (str): The organization's id
        hub (UUID):
        body (UpdateHubInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Hub
    """

    return (
        await asyncio_detailed(
            org=org,
            hub=hub,
            client=client,
            body=body,
        )
    ).parsed
