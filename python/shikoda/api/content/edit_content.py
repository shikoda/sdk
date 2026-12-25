from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.content_edits import ContentEdits
from ...models.content_output_body import ContentOutputBody
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    content_id: UUID,
    *,
    body: ContentEdits,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/organizations/{org}/content/{content_id}/edits".format(
            org=quote(str(org), safe=""),
            content_id=quote(str(content_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ContentOutputBody | ErrorModel:
    if response.status_code == 200:
        response_200 = ContentOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ContentOutputBody | ErrorModel]:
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
    body: ContentEdits,
) -> Response[ContentOutputBody | ErrorModel]:
    """Edit how content shows

     An `image`: crop it, and change its brightness and saturation. A `video`: trim it to the part
    between two moments. Send all of its edits, as they should be from the original, which is kept:
    without any it goes back to the original. Its files are made again (status processing, then ready)
    and every screen showing it, whatever version its playlist, design or deployment has, gets them. Not
    for Canva imports (edit those in Canva). Owner, admins and members.

    Args:
        org (str): The organization's id
        content_id (UUID):
        body (ContentEdits):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContentOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        content_id=content_id,
        body=body,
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
    body: ContentEdits,
) -> ContentOutputBody | ErrorModel | None:
    """Edit how content shows

     An `image`: crop it, and change its brightness and saturation. A `video`: trim it to the part
    between two moments. Send all of its edits, as they should be from the original, which is kept:
    without any it goes back to the original. Its files are made again (status processing, then ready)
    and every screen showing it, whatever version its playlist, design or deployment has, gets them. Not
    for Canva imports (edit those in Canva). Owner, admins and members.

    Args:
        org (str): The organization's id
        content_id (UUID):
        body (ContentEdits):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContentOutputBody | ErrorModel
    """

    return sync_detailed(
        org=org,
        content_id=content_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    content_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ContentEdits,
) -> Response[ContentOutputBody | ErrorModel]:
    """Edit how content shows

     An `image`: crop it, and change its brightness and saturation. A `video`: trim it to the part
    between two moments. Send all of its edits, as they should be from the original, which is kept:
    without any it goes back to the original. Its files are made again (status processing, then ready)
    and every screen showing it, whatever version its playlist, design or deployment has, gets them. Not
    for Canva imports (edit those in Canva). Owner, admins and members.

    Args:
        org (str): The organization's id
        content_id (UUID):
        body (ContentEdits):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContentOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        content_id=content_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    content_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ContentEdits,
) -> ContentOutputBody | ErrorModel | None:
    """Edit how content shows

     An `image`: crop it, and change its brightness and saturation. A `video`: trim it to the part
    between two moments. Send all of its edits, as they should be from the original, which is kept:
    without any it goes back to the original. Its files are made again (status processing, then ready)
    and every screen showing it, whatever version its playlist, design or deployment has, gets them. Not
    for Canva imports (edit those in Canva). Owner, admins and members.

    Args:
        org (str): The organization's id
        content_id (UUID):
        body (ContentEdits):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContentOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            content_id=content_id,
            client=client,
            body=body,
        )
    ).parsed
