from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.brand_kit import BrandKit
from ...models.brand_kit_body import BrandKitBody
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    kit: UUID,
    *,
    body: BrandKitBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/organizations/{org}/brand-kits/{kit}".format(
            org=quote(str(org), safe=""),
            kit=quote(str(kit), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BrandKit | ErrorModel:
    if response.status_code == 200:
        response_200 = BrandKit.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BrandKit | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    kit: UUID,
    *,
    client: AuthenticatedClient,
    body: BrandKitBody,
) -> Response[BrandKit | ErrorModel]:
    """Change a theme

     Needs brand.manage. Send only what changes; a list replaces the one there was. When enforce is on,
    people without brand.manage can only add the kit's fonts and colours to the designs linked to it (a
    kit without fonts, or without colours, doesn't hold that back).

    Args:
        org (str): The organization's id
        kit (UUID):
        body (BrandKitBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BrandKit | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        kit=kit,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    kit: UUID,
    *,
    client: AuthenticatedClient,
    body: BrandKitBody,
) -> BrandKit | ErrorModel | None:
    """Change a theme

     Needs brand.manage. Send only what changes; a list replaces the one there was. When enforce is on,
    people without brand.manage can only add the kit's fonts and colours to the designs linked to it (a
    kit without fonts, or without colours, doesn't hold that back).

    Args:
        org (str): The organization's id
        kit (UUID):
        body (BrandKitBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BrandKit | ErrorModel
    """

    return sync_detailed(
        org=org,
        kit=kit,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    kit: UUID,
    *,
    client: AuthenticatedClient,
    body: BrandKitBody,
) -> Response[BrandKit | ErrorModel]:
    """Change a theme

     Needs brand.manage. Send only what changes; a list replaces the one there was. When enforce is on,
    people without brand.manage can only add the kit's fonts and colours to the designs linked to it (a
    kit without fonts, or without colours, doesn't hold that back).

    Args:
        org (str): The organization's id
        kit (UUID):
        body (BrandKitBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BrandKit | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        kit=kit,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    kit: UUID,
    *,
    client: AuthenticatedClient,
    body: BrandKitBody,
) -> BrandKit | ErrorModel | None:
    """Change a theme

     Needs brand.manage. Send only what changes; a list replaces the one there was. When enforce is on,
    people without brand.manage can only add the kit's fonts and colours to the designs linked to it (a
    kit without fonts, or without colours, doesn't hold that back).

    Args:
        org (str): The organization's id
        kit (UUID):
        body (BrandKitBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BrandKit | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            kit=kit,
            client=client,
            body=body,
        )
    ).parsed
