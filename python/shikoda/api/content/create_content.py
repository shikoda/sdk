from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.content_output_body import ContentOutputBody
from ...models.create_content_input_body import CreateContentInputBody
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: CreateContentInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/content".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ContentOutputBody | ErrorModel:
    if response.status_code == 201:
        response_201 = ContentOutputBody.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: CreateContentInputBody,
) -> Response[ContentOutputBody | ErrorModel]:
    """Add content

     Either a `file` to upload or a `url`. For a file, the answer has an `upload`: PUT the bytes there
    (with its headers, within 30 minutes), then call `complete`. Images (JPEG, PNG, GIF, WebP; up to 50
    MB), videos (any format ffmpeg reads; up to 4 GB), Rive files (.riv; up to 50 MB) and PDFs (kind
    document; up to 200 MB, the first 100 pages, which screens play one after another). A `url` is a web
    page screens show live (`kind` web, the default), or a file to import (`kind` image, video, rive or
    document): it's processed at once. Owner, admins and members.

    Args:
        org (str): The organization's id
        body (CreateContentInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContentOutputBody | ErrorModel]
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
    body: CreateContentInputBody,
) -> ContentOutputBody | ErrorModel | None:
    """Add content

     Either a `file` to upload or a `url`. For a file, the answer has an `upload`: PUT the bytes there
    (with its headers, within 30 minutes), then call `complete`. Images (JPEG, PNG, GIF, WebP; up to 50
    MB), videos (any format ffmpeg reads; up to 4 GB), Rive files (.riv; up to 50 MB) and PDFs (kind
    document; up to 200 MB, the first 100 pages, which screens play one after another). A `url` is a web
    page screens show live (`kind` web, the default), or a file to import (`kind` image, video, rive or
    document): it's processed at once. Owner, admins and members.

    Args:
        org (str): The organization's id
        body (CreateContentInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContentOutputBody | ErrorModel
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
    body: CreateContentInputBody,
) -> Response[ContentOutputBody | ErrorModel]:
    """Add content

     Either a `file` to upload or a `url`. For a file, the answer has an `upload`: PUT the bytes there
    (with its headers, within 30 minutes), then call `complete`. Images (JPEG, PNG, GIF, WebP; up to 50
    MB), videos (any format ffmpeg reads; up to 4 GB), Rive files (.riv; up to 50 MB) and PDFs (kind
    document; up to 200 MB, the first 100 pages, which screens play one after another). A `url` is a web
    page screens show live (`kind` web, the default), or a file to import (`kind` image, video, rive or
    document): it's processed at once. Owner, admins and members.

    Args:
        org (str): The organization's id
        body (CreateContentInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContentOutputBody | ErrorModel]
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
    body: CreateContentInputBody,
) -> ContentOutputBody | ErrorModel | None:
    """Add content

     Either a `file` to upload or a `url`. For a file, the answer has an `upload`: PUT the bytes there
    (with its headers, within 30 minutes), then call `complete`. Images (JPEG, PNG, GIF, WebP; up to 50
    MB), videos (any format ffmpeg reads; up to 4 GB), Rive files (.riv; up to 50 MB) and PDFs (kind
    document; up to 200 MB, the first 100 pages, which screens play one after another). A `url` is a web
    page screens show live (`kind` web, the default), or a file to import (`kind` image, video, rive or
    document): it's processed at once. Owner, admins and members.

    Args:
        org (str): The organization's id
        body (CreateContentInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContentOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
