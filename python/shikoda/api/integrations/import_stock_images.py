from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.import_stock_input_body import ImportStockInputBody
from ...models.import_stock_output_body import ImportStockOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: ImportStockInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/stock-images/import".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | ImportStockOutputBody:
    if response.status_code == 200:
        response_200 = ImportStockOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | ImportStockOutputBody]:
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
    body: ImportStockInputBody,
) -> Response[ErrorModel | ImportStockOutputBody]:
    """Import stock images

     Adds the chosen photos, videos, GIFs (as videos) or Rive animations to the content library, each
    with its origin (catalog, page, author, license, credit). They're processed like any import. A photo
    imported before isn't added again: its existing item is returned.

    Args:
        org (str): The organization's id
        body (ImportStockInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ImportStockOutputBody]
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
    body: ImportStockInputBody,
) -> ErrorModel | ImportStockOutputBody | None:
    """Import stock images

     Adds the chosen photos, videos, GIFs (as videos) or Rive animations to the content library, each
    with its origin (catalog, page, author, license, credit). They're processed like any import. A photo
    imported before isn't added again: its existing item is returned.

    Args:
        org (str): The organization's id
        body (ImportStockInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ImportStockOutputBody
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
    body: ImportStockInputBody,
) -> Response[ErrorModel | ImportStockOutputBody]:
    """Import stock images

     Adds the chosen photos, videos, GIFs (as videos) or Rive animations to the content library, each
    with its origin (catalog, page, author, license, credit). They're processed like any import. A photo
    imported before isn't added again: its existing item is returned.

    Args:
        org (str): The organization's id
        body (ImportStockInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ImportStockOutputBody]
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
    body: ImportStockInputBody,
) -> ErrorModel | ImportStockOutputBody | None:
    """Import stock images

     Adds the chosen photos, videos, GIFs (as videos) or Rive animations to the content library, each
    with its origin (catalog, page, author, license, credit). They're processed like any import. A photo
    imported before isn't added again: its existing item is returned.

    Args:
        org (str): The organization's id
        body (ImportStockInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ImportStockOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
