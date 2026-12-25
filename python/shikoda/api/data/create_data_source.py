from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.create_data_source_input_body import CreateDataSourceInputBody
from ...models.data_source import DataSource
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: CreateDataSourceInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/data-sources".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DataSource | ErrorModel:
    if response.status_code == 201:
        response_201 = DataSource.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: CreateDataSourceInputBody,
) -> Response[DataSource | ErrorModel]:
    """Add a data source

     url (JSON or CSV at an address) and rss (an RSS or Atom feed) are fetched now (422 when they can't
    be read) and then every refresh_minutes; a table holds the rows sent; moviik (409 unless Moviik is
    connected) holds a branch's queues, a row per service, kept up to date within seconds; sheets (the
    Google Sheets integration) reads a tab of a spreadsheet you picked in Google Picker with your linked
    Google account (409 not_linked without one), the first row naming the columns, every refresh_minutes
    (default 1); square (409 unless Square is connected) holds the Square account's items, a row per
    size, with prices and whether each is in stock at square_location, fetched again within seconds of a
    change in Square. Needs content.write.

    Args:
        org (str): The organization's id
        body (CreateDataSourceInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataSource | ErrorModel]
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
    body: CreateDataSourceInputBody,
) -> DataSource | ErrorModel | None:
    """Add a data source

     url (JSON or CSV at an address) and rss (an RSS or Atom feed) are fetched now (422 when they can't
    be read) and then every refresh_minutes; a table holds the rows sent; moviik (409 unless Moviik is
    connected) holds a branch's queues, a row per service, kept up to date within seconds; sheets (the
    Google Sheets integration) reads a tab of a spreadsheet you picked in Google Picker with your linked
    Google account (409 not_linked without one), the first row naming the columns, every refresh_minutes
    (default 1); square (409 unless Square is connected) holds the Square account's items, a row per
    size, with prices and whether each is in stock at square_location, fetched again within seconds of a
    change in Square. Needs content.write.

    Args:
        org (str): The organization's id
        body (CreateDataSourceInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataSource | ErrorModel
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
    body: CreateDataSourceInputBody,
) -> Response[DataSource | ErrorModel]:
    """Add a data source

     url (JSON or CSV at an address) and rss (an RSS or Atom feed) are fetched now (422 when they can't
    be read) and then every refresh_minutes; a table holds the rows sent; moviik (409 unless Moviik is
    connected) holds a branch's queues, a row per service, kept up to date within seconds; sheets (the
    Google Sheets integration) reads a tab of a spreadsheet you picked in Google Picker with your linked
    Google account (409 not_linked without one), the first row naming the columns, every refresh_minutes
    (default 1); square (409 unless Square is connected) holds the Square account's items, a row per
    size, with prices and whether each is in stock at square_location, fetched again within seconds of a
    change in Square. Needs content.write.

    Args:
        org (str): The organization's id
        body (CreateDataSourceInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataSource | ErrorModel]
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
    body: CreateDataSourceInputBody,
) -> DataSource | ErrorModel | None:
    """Add a data source

     url (JSON or CSV at an address) and rss (an RSS or Atom feed) are fetched now (422 when they can't
    be read) and then every refresh_minutes; a table holds the rows sent; moviik (409 unless Moviik is
    connected) holds a branch's queues, a row per service, kept up to date within seconds; sheets (the
    Google Sheets integration) reads a tab of a spreadsheet you picked in Google Picker with your linked
    Google account (409 not_linked without one), the first row naming the columns, every refresh_minutes
    (default 1); square (409 unless Square is connected) holds the Square account's items, a row per
    size, with prices and whether each is in stock at square_location, fetched again within seconds of a
    change in Square. Needs content.write.

    Args:
        org (str): The organization's id
        body (CreateDataSourceInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataSource | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
