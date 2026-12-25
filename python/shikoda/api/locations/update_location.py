from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.location import Location
from ...models.update_location_input_body import UpdateLocationInputBody
from ...types import Response


def _get_kwargs(
    org: str,
    location: UUID,
    *,
    body: UpdateLocationInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/organizations/{org}/locations/{location}".format(
            org=quote(str(org), safe=""),
            location=quote(str(location), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Location:
    if response.status_code == 200:
        response_200 = Location.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | Location]:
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
    body: UpdateLocationInputBody,
) -> Response[ErrorModel | Location]:
    """Edit a location

     Owner and admins. Send just the fields to change; "" clears a text field and `clear_coordinates` the
    coordinates.

    Args:
        org (str): The organization's id
        location (UUID):
        body (UpdateLocationInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Location]
    """

    kwargs = _get_kwargs(
        org=org,
        location=location,
        body=body,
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
    body: UpdateLocationInputBody,
) -> ErrorModel | Location | None:
    """Edit a location

     Owner and admins. Send just the fields to change; "" clears a text field and `clear_coordinates` the
    coordinates.

    Args:
        org (str): The organization's id
        location (UUID):
        body (UpdateLocationInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Location
    """

    return sync_detailed(
        org=org,
        location=location,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    location: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateLocationInputBody,
) -> Response[ErrorModel | Location]:
    """Edit a location

     Owner and admins. Send just the fields to change; "" clears a text field and `clear_coordinates` the
    coordinates.

    Args:
        org (str): The organization's id
        location (UUID):
        body (UpdateLocationInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Location]
    """

    kwargs = _get_kwargs(
        org=org,
        location=location,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    location: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateLocationInputBody,
) -> ErrorModel | Location | None:
    """Edit a location

     Owner and admins. Send just the fields to change; "" clears a text field and `clear_coordinates` the
    coordinates.

    Args:
        org (str): The organization's id
        location (UUID):
        body (UpdateLocationInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Location
    """

    return (
        await asyncio_detailed(
            org=org,
            location=location,
            client=client,
            body=body,
        )
    ).parsed
