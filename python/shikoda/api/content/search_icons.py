from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.search_icons_output_body import SearchIconsOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    q: str | Unset = UNSET,
    limit: int | Unset = 120,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["q"] = q

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/icons",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | SearchIconsOutputBody:
    if response.status_code == 200:
        response_200 = SearchIconsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | SearchIconsOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    limit: int | Unset = 120,
) -> Response[ErrorModel | SearchIconsOutputBody]:
    """Search icons

     The icons designs place as icon layers (Lucide, ISC licence), the same for every organization: by
    name and tags, best first. A design's icon layer keeps the name (icon) and the paths, drawn as
    strokes in a 24×24 box; saving one with only the name fills in its paths.

    Args:
        q (str | Unset): Words in its name or tags, e.g. wifi, arrow right, coffee; none lists
            them by name
        limit (int | Unset):  Default: 120.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SearchIconsOutputBody]
    """

    kwargs = _get_kwargs(
        q=q,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    limit: int | Unset = 120,
) -> ErrorModel | SearchIconsOutputBody | None:
    """Search icons

     The icons designs place as icon layers (Lucide, ISC licence), the same for every organization: by
    name and tags, best first. A design's icon layer keeps the name (icon) and the paths, drawn as
    strokes in a 24×24 box; saving one with only the name fills in its paths.

    Args:
        q (str | Unset): Words in its name or tags, e.g. wifi, arrow right, coffee; none lists
            them by name
        limit (int | Unset):  Default: 120.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SearchIconsOutputBody
    """

    return sync_detailed(
        client=client,
        q=q,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    limit: int | Unset = 120,
) -> Response[ErrorModel | SearchIconsOutputBody]:
    """Search icons

     The icons designs place as icon layers (Lucide, ISC licence), the same for every organization: by
    name and tags, best first. A design's icon layer keeps the name (icon) and the paths, drawn as
    strokes in a 24×24 box; saving one with only the name fills in its paths.

    Args:
        q (str | Unset): Words in its name or tags, e.g. wifi, arrow right, coffee; none lists
            them by name
        limit (int | Unset):  Default: 120.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SearchIconsOutputBody]
    """

    kwargs = _get_kwargs(
        q=q,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    limit: int | Unset = 120,
) -> ErrorModel | SearchIconsOutputBody | None:
    """Search icons

     The icons designs place as icon layers (Lucide, ISC licence), the same for every organization: by
    name and tags, best first. A design's icon layer keeps the name (icon) and the paths, drawn as
    strokes in a 24×24 box; saving one with only the name fills in its paths.

    Args:
        q (str | Unset): Words in its name or tags, e.g. wifi, arrow right, coffee; none lists
            them by name
        limit (int | Unset):  Default: 120.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SearchIconsOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            q=q,
            limit=limit,
        )
    ).parsed
