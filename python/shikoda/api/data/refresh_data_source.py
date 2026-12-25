from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.data_source import DataSource
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    source: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/data-sources/{source}/refresh".format(
            org=quote(str(org), safe=""),
            source=quote(str(source), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DataSource | ErrorModel:
    if response.status_code == 200:
        response_200 = DataSource.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DataSource | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    source: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[DataSource | ErrorModel]:
    """Fetch a data source now

     url and rss sources. A failure is kept on the source (error) and answered with it. Needs
    content.write.

    Args:
        org (str): The organization's id
        source (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataSource | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        source=source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    source: UUID,
    *,
    client: AuthenticatedClient,
) -> DataSource | ErrorModel | None:
    """Fetch a data source now

     url and rss sources. A failure is kept on the source (error) and answered with it. Needs
    content.write.

    Args:
        org (str): The organization's id
        source (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataSource | ErrorModel
    """

    return sync_detailed(
        org=org,
        source=source,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    source: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[DataSource | ErrorModel]:
    """Fetch a data source now

     url and rss sources. A failure is kept on the source (error) and answered with it. Needs
    content.write.

    Args:
        org (str): The organization's id
        source (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataSource | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        source=source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    source: UUID,
    *,
    client: AuthenticatedClient,
) -> DataSource | ErrorModel | None:
    """Fetch a data source now

     url and rss sources. A failure is kept on the source (error) and answered with it. Needs
    content.write.

    Args:
        org (str): The organization's id
        source (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataSource | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            source=source,
            client=client,
        )
    ).parsed
