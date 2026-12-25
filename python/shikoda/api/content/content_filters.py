from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.content_filters_kind_type_0_item import ContentFiltersKindType0Item
from ...models.content_filters_output_body import ContentFiltersOutputBody
from ...models.error_model import ErrorModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    kind: list[ContentFiltersKindType0Item] | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_kind: list[str] | None | Unset
    if isinstance(kind, Unset):
        json_kind = UNSET
    elif isinstance(kind, list):
        json_kind = []
        for kind_type_0_item_data in kind:
            kind_type_0_item = kind_type_0_item_data.value
            json_kind.append(kind_type_0_item)

    else:
        json_kind = kind
    params["kind"] = json_kind

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/content-filters".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ContentFiltersOutputBody | ErrorModel:
    if response.status_code == 200:
        response_200 = ContentFiltersOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ContentFiltersOutputBody | ErrorModel]:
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
    kind: list[ContentFiltersKindType0Item] | None | Unset = UNSET,
) -> Response[ContentFiltersOutputBody | ErrorModel]:
    """What the content library can be filtered by

     Kinds, statuses, sources, the most used tags and the people who added content, each with how many
    items have it; only among the given `kind`s when there are any (the app's Content, Designs and
    Components sections). Needs content.read.

    Args:
        org (str): The organization's id
        kind (list[ContentFiltersKindType0Item] | None | Unset): Count only these kinds (repeat,
            or comma-separate)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContentFiltersOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        kind=kind,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    kind: list[ContentFiltersKindType0Item] | None | Unset = UNSET,
) -> ContentFiltersOutputBody | ErrorModel | None:
    """What the content library can be filtered by

     Kinds, statuses, sources, the most used tags and the people who added content, each with how many
    items have it; only among the given `kind`s when there are any (the app's Content, Designs and
    Components sections). Needs content.read.

    Args:
        org (str): The organization's id
        kind (list[ContentFiltersKindType0Item] | None | Unset): Count only these kinds (repeat,
            or comma-separate)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContentFiltersOutputBody | ErrorModel
    """

    return sync_detailed(
        org=org,
        client=client,
        kind=kind,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    kind: list[ContentFiltersKindType0Item] | None | Unset = UNSET,
) -> Response[ContentFiltersOutputBody | ErrorModel]:
    """What the content library can be filtered by

     Kinds, statuses, sources, the most used tags and the people who added content, each with how many
    items have it; only among the given `kind`s when there are any (the app's Content, Designs and
    Components sections). Needs content.read.

    Args:
        org (str): The organization's id
        kind (list[ContentFiltersKindType0Item] | None | Unset): Count only these kinds (repeat,
            or comma-separate)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContentFiltersOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        kind=kind,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    kind: list[ContentFiltersKindType0Item] | None | Unset = UNSET,
) -> ContentFiltersOutputBody | ErrorModel | None:
    """What the content library can be filtered by

     Kinds, statuses, sources, the most used tags and the people who added content, each with how many
    items have it; only among the given `kind`s when there are any (the app's Content, Designs and
    Components sections). Needs content.read.

    Args:
        org (str): The organization's id
        kind (list[ContentFiltersKindType0Item] | None | Unset): Count only these kinds (repeat,
            or comma-separate)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContentFiltersOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            kind=kind,
        )
    ).parsed
