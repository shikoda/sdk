from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.content_versions_output_body import ContentVersionsOutputBody
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    content_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/content/{content_id}/versions".format(
            org=quote(str(org), safe=""),
            content_id=quote(str(content_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ContentVersionsOutputBody | ErrorModel:
    if response.status_code == 200:
        response_200 = ContentVersionsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ContentVersionsOutputBody | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    content_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ContentVersionsOutputBody | ErrorModel]:
    """A content item's versions

     Newest first. A version is written when processing ends (first time, again after reprocessing or an
    edit, or failing) and when it's renamed; playlist versions pin one. Needs content.read.

    Args:
        org (str): The organization's id
        content_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContentVersionsOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        content_id=content_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    content_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ContentVersionsOutputBody | ErrorModel | None:
    """A content item's versions

     Newest first. A version is written when processing ends (first time, again after reprocessing or an
    edit, or failing) and when it's renamed; playlist versions pin one. Needs content.read.

    Args:
        org (str): The organization's id
        content_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContentVersionsOutputBody | ErrorModel
    """

    return sync_detailed(
        org=org,
        content_id=content_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    content_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ContentVersionsOutputBody | ErrorModel]:
    """A content item's versions

     Newest first. A version is written when processing ends (first time, again after reprocessing or an
    edit, or failing) and when it's renamed; playlist versions pin one. Needs content.read.

    Args:
        org (str): The organization's id
        content_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContentVersionsOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        content_id=content_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    content_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ContentVersionsOutputBody | ErrorModel | None:
    """A content item's versions

     Newest first. A version is written when processing ends (first time, again after reprocessing or an
    edit, or failing) and when it's renamed; playlist versions pin one. Needs content.read.

    Args:
        org (str): The organization's id
        content_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContentVersionsOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            content_id=content_id,
            client=client,
        )
    ).parsed
