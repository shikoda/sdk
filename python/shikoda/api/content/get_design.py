from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.design_output_body import DesignOutputBody
from ...models.error_model import ErrorModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    content_id: UUID,
    *,
    version: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["version"] = version

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/content/{content_id}/design".format(
            org=quote(str(org), safe=""),
            content_id=quote(str(content_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DesignOutputBody | ErrorModel:
    if response.status_code == 200:
        response_200 = DesignOutputBody.from_dict(response.json())

        return response_200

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
    content_id: UUID,
    *,
    client: AuthenticatedClient,
    version: int | Unset = UNSET,
) -> Response[DesignOutputBody | ErrorModel]:
    """A design's document

     The document as its latest version saved it, or as version ?version=N did. Needs content.read.

    Args:
        org (str): The organization's id
        content_id (UUID):
        version (int | Unset): get-design: an older version's document

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesignOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        content_id=content_id,
        version=version,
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
    version: int | Unset = UNSET,
) -> DesignOutputBody | ErrorModel | None:
    """A design's document

     The document as its latest version saved it, or as version ?version=N did. Needs content.read.

    Args:
        org (str): The organization's id
        content_id (UUID):
        version (int | Unset): get-design: an older version's document

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesignOutputBody | ErrorModel
    """

    return sync_detailed(
        org=org,
        content_id=content_id,
        client=client,
        version=version,
    ).parsed


async def asyncio_detailed(
    org: str,
    content_id: UUID,
    *,
    client: AuthenticatedClient,
    version: int | Unset = UNSET,
) -> Response[DesignOutputBody | ErrorModel]:
    """A design's document

     The document as its latest version saved it, or as version ?version=N did. Needs content.read.

    Args:
        org (str): The organization's id
        content_id (UUID):
        version (int | Unset): get-design: an older version's document

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesignOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        content_id=content_id,
        version=version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    content_id: UUID,
    *,
    client: AuthenticatedClient,
    version: int | Unset = UNSET,
) -> DesignOutputBody | ErrorModel | None:
    """A design's document

     The document as its latest version saved it, or as version ?version=N did. Needs content.read.

    Args:
        org (str): The organization's id
        content_id (UUID):
        version (int | Unset): get-design: an older version's document

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesignOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            content_id=content_id,
            client=client,
            version=version,
        )
    ).parsed
