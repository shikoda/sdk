from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_venue_types_output_body import ListVenueTypesOutputBody
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/venue-types",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | ListVenueTypesOutputBody:
    if response.status_code == 200:
        response_200 = ListVenueTypesOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | ListVenueTypesOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | ListVenueTypesOutputBody]:
    """List venue types

     The OpenOOH Venue Taxonomy (1.2), what ad exchanges call kinds of places: 11 categories, their types
    and some of those's parts, by id, with English names. A location's venue_type is one of the ids, as
    specific as known: a café is 805 (Casual Dining), a counter-service restaurant 806 (QSR), a gym 401.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListVenueTypesOutputBody]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ErrorModel | ListVenueTypesOutputBody | None:
    """List venue types

     The OpenOOH Venue Taxonomy (1.2), what ad exchanges call kinds of places: 11 categories, their types
    and some of those's parts, by id, with English names. A location's venue_type is one of the ids, as
    specific as known: a café is 805 (Casual Dining), a counter-service restaurant 806 (QSR), a gym 401.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListVenueTypesOutputBody
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | ListVenueTypesOutputBody]:
    """List venue types

     The OpenOOH Venue Taxonomy (1.2), what ad exchanges call kinds of places: 11 categories, their types
    and some of those's parts, by id, with English names. A location's venue_type is one of the ids, as
    specific as known: a café is 805 (Casual Dining), a counter-service restaurant 806 (QSR), a gym 401.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListVenueTypesOutputBody]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ErrorModel | ListVenueTypesOutputBody | None:
    """List venue types

     The OpenOOH Venue Taxonomy (1.2), what ad exchanges call kinds of places: 11 categories, their types
    and some of those's parts, by id, with English names. A location's venue_type is one of the ids, as
    specific as known: a café is 805 (Casual Dining), a counter-service restaurant 806 (QSR), a gym 401.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListVenueTypesOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
