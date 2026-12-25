from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.link_canva_input_body import LinkCanvaInputBody
from ...models.link_canva_output_body import LinkCanvaOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: LinkCanvaInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/square/connect".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | LinkCanvaOutputBody:
    if response.status_code == 200:
        response_200 = LinkCanvaOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | LinkCanvaOutputBody]:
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
    body: LinkCanvaInputBody,
) -> Response[ErrorModel | LinkCanvaOutputBody]:
    """Connect Square

     Owners and admins. Returns the URL to send the browser to: Square's consent page. It comes back
    through /v1/square/callback to return_to, with square_connected=1 or
    square_error=<denied|failed|wrong_account>. Connecting again replaces the account.

    Args:
        org (str): The organization's id
        body (LinkCanvaInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | LinkCanvaOutputBody]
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
    body: LinkCanvaInputBody,
) -> ErrorModel | LinkCanvaOutputBody | None:
    """Connect Square

     Owners and admins. Returns the URL to send the browser to: Square's consent page. It comes back
    through /v1/square/callback to return_to, with square_connected=1 or
    square_error=<denied|failed|wrong_account>. Connecting again replaces the account.

    Args:
        org (str): The organization's id
        body (LinkCanvaInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | LinkCanvaOutputBody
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
    body: LinkCanvaInputBody,
) -> Response[ErrorModel | LinkCanvaOutputBody]:
    """Connect Square

     Owners and admins. Returns the URL to send the browser to: Square's consent page. It comes back
    through /v1/square/callback to return_to, with square_connected=1 or
    square_error=<denied|failed|wrong_account>. Connecting again replaces the account.

    Args:
        org (str): The organization's id
        body (LinkCanvaInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | LinkCanvaOutputBody]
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
    body: LinkCanvaInputBody,
) -> ErrorModel | LinkCanvaOutputBody | None:
    """Connect Square

     Owners and admins. Returns the URL to send the browser to: Square's consent page. It comes back
    through /v1/square/callback to return_to, with square_connected=1 or
    square_error=<denied|failed|wrong_account>. Connecting again replaces the account.

    Args:
        org (str): The organization's id
        body (LinkCanvaInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | LinkCanvaOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
