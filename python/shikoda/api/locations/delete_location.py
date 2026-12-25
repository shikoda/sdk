from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    location: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/organizations/{org}/locations/{location}".format(
            org=quote(str(org), safe=""),
            location=quote(str(location), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | ErrorModel:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    location: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Any | ErrorModel]:
    """Delete a location

     Owner and admins. 409 while it has screens that aren't revoked: move or revoke them first.

    Args:
        org (str): The organization's id
        location (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        location=location,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    location: UUID,
    *,
    client: AuthenticatedClient,
) -> Any | ErrorModel | None:
    """Delete a location

     Owner and admins. 409 while it has screens that aren't revoked: move or revoke them first.

    Args:
        org (str): The organization's id
        location (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorModel
    """

    return sync_detailed(
        org=org,
        location=location,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    location: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Any | ErrorModel]:
    """Delete a location

     Owner and admins. 409 while it has screens that aren't revoked: move or revoke them first.

    Args:
        org (str): The organization's id
        location (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        location=location,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    location: UUID,
    *,
    client: AuthenticatedClient,
) -> Any | ErrorModel | None:
    """Delete a location

     Owner and admins. 409 while it has screens that aren't revoked: move or revoke them first.

    Args:
        org (str): The organization's id
        location (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            location=location,
            client=client,
        )
    ).parsed
