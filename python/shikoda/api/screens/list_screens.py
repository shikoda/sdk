from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_screens_output_body import ListScreensOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    location_id: UUID | Unset = UNSET,
    tag: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_location_id: str | Unset = UNSET
    if not isinstance(location_id, Unset):
        json_location_id = str(location_id)
    params["location_id"] = json_location_id

    params["tag"] = tag

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/screens".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | ListScreensOutputBody:
    if response.status_code == 200:
        response_200 = ListScreensOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | ListScreensOutputBody]:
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
    location_id: UUID | Unset = UNSET,
    tag: str | Unset = UNSET,
) -> Response[ErrorModel | ListScreensOutputBody]:
    """The organization's screens

     Across all its locations, or one with `location_id`, or those with a `tag`; by name, revoked ones
    included. Everyone in the organization.

    Args:
        org (str): The organization's id
        location_id (UUID | Unset): Only this location's screens
        tag (str | Unset): Only screens with this tag

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListScreensOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        location_id=location_id,
        tag=tag,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    location_id: UUID | Unset = UNSET,
    tag: str | Unset = UNSET,
) -> ErrorModel | ListScreensOutputBody | None:
    """The organization's screens

     Across all its locations, or one with `location_id`, or those with a `tag`; by name, revoked ones
    included. Everyone in the organization.

    Args:
        org (str): The organization's id
        location_id (UUID | Unset): Only this location's screens
        tag (str | Unset): Only screens with this tag

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListScreensOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
        location_id=location_id,
        tag=tag,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    location_id: UUID | Unset = UNSET,
    tag: str | Unset = UNSET,
) -> Response[ErrorModel | ListScreensOutputBody]:
    """The organization's screens

     Across all its locations, or one with `location_id`, or those with a `tag`; by name, revoked ones
    included. Everyone in the organization.

    Args:
        org (str): The organization's id
        location_id (UUID | Unset): Only this location's screens
        tag (str | Unset): Only screens with this tag

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListScreensOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        location_id=location_id,
        tag=tag,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    location_id: UUID | Unset = UNSET,
    tag: str | Unset = UNSET,
) -> ErrorModel | ListScreensOutputBody | None:
    """The organization's screens

     Across all its locations, or one with `location_id`, or those with a `tag`; by name, revoked ones
    included. Everyone in the organization.

    Args:
        org (str): The organization's id
        location_id (UUID | Unset): Only this location's screens
        tag (str | Unset): Only screens with this tag

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListScreensOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            location_id=location_id,
            tag=tag,
        )
    ).parsed
