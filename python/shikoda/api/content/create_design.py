from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.create_design_input_body import CreateDesignInputBody
from ...models.design_output_body import DesignOutputBody
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: CreateDesignInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/designs".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DesignOutputBody | ErrorModel:
    if response.status_code == 201:
        response_201 = DesignOutputBody.from_dict(response.json())

        return response_201

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DesignOutputBody | ErrorModel]:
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
    body: CreateDesignInputBody,
) -> Response[DesignOutputBody | ErrorModel]:
    """Create a design

     A content item of kind design: a layout of text, images, videos, shapes, live streams and widgets
    (the player's design schema). It's ready at once, as version 1. Images and videos are library items
    (contentId) that must be ready; their current version is pinned. With kind component, a piece
    designs place as instances; with kind widget, a small web page (the schema's $defs/widget) designs
    place in widget layers. Needs content.write.

    Args:
        org (str): The organization's id
        body (CreateDesignInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesignOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    body: CreateDesignInputBody,
) -> DesignOutputBody | ErrorModel | None:
    """Create a design

     A content item of kind design: a layout of text, images, videos, shapes, live streams and widgets
    (the player's design schema). It's ready at once, as version 1. Images and videos are library items
    (contentId) that must be ready; their current version is pinned. With kind component, a piece
    designs place as instances; with kind widget, a small web page (the schema's $defs/widget) designs
    place in widget layers. Needs content.write.

    Args:
        org (str): The organization's id
        body (CreateDesignInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesignOutputBody | ErrorModel
    """

    return sync_detailed(
        org=org,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    body: CreateDesignInputBody,
) -> Response[DesignOutputBody | ErrorModel]:
    """Create a design

     A content item of kind design: a layout of text, images, videos, shapes, live streams and widgets
    (the player's design schema). It's ready at once, as version 1. Images and videos are library items
    (contentId) that must be ready; their current version is pinned. With kind component, a piece
    designs place as instances; with kind widget, a small web page (the schema's $defs/widget) designs
    place in widget layers. Needs content.write.

    Args:
        org (str): The organization's id
        body (CreateDesignInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesignOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    body: CreateDesignInputBody,
) -> DesignOutputBody | ErrorModel | None:
    """Create a design

     A content item of kind design: a layout of text, images, videos, shapes, live streams and widgets
    (the player's design schema). It's ready at once, as version 1. Images and videos are library items
    (contentId) that must be ready; their current version is pinned. With kind component, a piece
    designs place as instances; with kind widget, a small web page (the schema's $defs/widget) designs
    place in widget layers. Needs content.write.

    Args:
        org (str): The organization's id
        body (CreateDesignInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesignOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
