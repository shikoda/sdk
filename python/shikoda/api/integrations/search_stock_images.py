from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.search_stock_images_provider import SearchStockImagesProvider
from ...models.search_stock_output_body import SearchStockOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    provider: SearchStockImagesProvider,
    q: str | Unset = UNSET,
    page: int | Unset = 1,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_provider = provider.value
    params["provider"] = json_provider

    params["q"] = q

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/stock-images".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | SearchStockOutputBody:
    if response.status_code == 200:
        response_200 = SearchStockOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | SearchStockOutputBody]:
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
    provider: SearchStockImagesProvider,
    q: str | Unset = UNSET,
    page: int | Unset = 1,
) -> Response[ErrorModel | SearchStockOutputBody]:
    """Search stock images

     Searches one of the catalogs the stock images integration offers. Needs the integration on; viewers
    can't (they can't import).

    Args:
        org (str): The organization's id
        provider (SearchStockImagesProvider):
        q (str | Unset): What to look for; the Rive catalog lists everything without it
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SearchStockOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        provider=provider,
        q=q,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    provider: SearchStockImagesProvider,
    q: str | Unset = UNSET,
    page: int | Unset = 1,
) -> ErrorModel | SearchStockOutputBody | None:
    """Search stock images

     Searches one of the catalogs the stock images integration offers. Needs the integration on; viewers
    can't (they can't import).

    Args:
        org (str): The organization's id
        provider (SearchStockImagesProvider):
        q (str | Unset): What to look for; the Rive catalog lists everything without it
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SearchStockOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
        provider=provider,
        q=q,
        page=page,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    provider: SearchStockImagesProvider,
    q: str | Unset = UNSET,
    page: int | Unset = 1,
) -> Response[ErrorModel | SearchStockOutputBody]:
    """Search stock images

     Searches one of the catalogs the stock images integration offers. Needs the integration on; viewers
    can't (they can't import).

    Args:
        org (str): The organization's id
        provider (SearchStockImagesProvider):
        q (str | Unset): What to look for; the Rive catalog lists everything without it
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SearchStockOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        provider=provider,
        q=q,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    provider: SearchStockImagesProvider,
    q: str | Unset = UNSET,
    page: int | Unset = 1,
) -> ErrorModel | SearchStockOutputBody | None:
    """Search stock images

     Searches one of the catalogs the stock images integration offers. Needs the integration on; viewers
    can't (they can't import).

    Args:
        org (str): The organization's id
        provider (SearchStockImagesProvider):
        q (str | Unset): What to look for; the Rive catalog lists everything without it
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SearchStockOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            provider=provider,
            q=q,
            page=page,
        )
    ).parsed
