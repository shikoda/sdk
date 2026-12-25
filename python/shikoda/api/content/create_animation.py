from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.animation import Animation
from ...models.animation_body import AnimationBody
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: AnimationBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/animations".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Animation | ErrorModel:
    if response.status_code == 201:
        response_201 = Animation.from_dict(response.json())

        return response_201

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Animation | ErrorModel]:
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
    body: AnimationBody,
) -> Response[Animation | ErrorModel]:
    """Make an animation

     Needs content.write. Steps on a graph from start: a step plays once every step with an edge to it
    has ended, so branches play at once.

    Args:
        org (str): The organization's id
        body (AnimationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Animation | ErrorModel]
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
    body: AnimationBody,
) -> Animation | ErrorModel | None:
    """Make an animation

     Needs content.write. Steps on a graph from start: a step plays once every step with an edge to it
    has ended, so branches play at once.

    Args:
        org (str): The organization's id
        body (AnimationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Animation | ErrorModel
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
    body: AnimationBody,
) -> Response[Animation | ErrorModel]:
    """Make an animation

     Needs content.write. Steps on a graph from start: a step plays once every step with an edge to it
    has ended, so branches play at once.

    Args:
        org (str): The organization's id
        body (AnimationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Animation | ErrorModel]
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
    body: AnimationBody,
) -> Animation | ErrorModel | None:
    """Make an animation

     Needs content.write. Steps on a graph from start: a step plays once every step with an edge to it
    has ended, so branches play at once.

    Args:
        org (str): The organization's id
        body (AnimationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Animation | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
