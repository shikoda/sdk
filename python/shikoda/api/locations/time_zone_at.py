from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.time_zone_output_body import TimeZoneOutputBody
from ...types import UNSET, Response


def _get_kwargs(
    *,
    latitude: float,
    longitude: float,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["latitude"] = latitude

    params["longitude"] = longitude

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/time-zone",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | TimeZoneOutputBody:
    if response.status_code == 200:
        response_200 = TimeZoneOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | TimeZoneOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    latitude: float,
    longitude: float,
) -> Response[ErrorModel | TimeZoneOutputBody]:
    """The time zone at a point

     The IANA time zone at these coordinates, from time zone boundaries kept in the API. 404 at sea,
    where there's none we can use.

    Args:
        latitude (float):
        longitude (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | TimeZoneOutputBody]
    """

    kwargs = _get_kwargs(
        latitude=latitude,
        longitude=longitude,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    latitude: float,
    longitude: float,
) -> ErrorModel | TimeZoneOutputBody | None:
    """The time zone at a point

     The IANA time zone at these coordinates, from time zone boundaries kept in the API. 404 at sea,
    where there's none we can use.

    Args:
        latitude (float):
        longitude (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | TimeZoneOutputBody
    """

    return sync_detailed(
        client=client,
        latitude=latitude,
        longitude=longitude,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    latitude: float,
    longitude: float,
) -> Response[ErrorModel | TimeZoneOutputBody]:
    """The time zone at a point

     The IANA time zone at these coordinates, from time zone boundaries kept in the API. 404 at sea,
    where there's none we can use.

    Args:
        latitude (float):
        longitude (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | TimeZoneOutputBody]
    """

    kwargs = _get_kwargs(
        latitude=latitude,
        longitude=longitude,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    latitude: float,
    longitude: float,
) -> ErrorModel | TimeZoneOutputBody | None:
    """The time zone at a point

     The IANA time zone at these coordinates, from time zone boundaries kept in the API. 404 at sea,
    where there's none we can use.

    Args:
        latitude (float):
        longitude (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | TimeZoneOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            latitude=latitude,
            longitude=longitude,
        )
    ).parsed
