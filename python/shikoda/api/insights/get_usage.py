from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.usage_output_body import UsageOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/usage".format(
            org=quote(str(org), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | UsageOutputBody:
    if response.status_code == 200:
        response_200 = UsageOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | UsageOutputBody]:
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
) -> Response[ErrorModel | UsageOutputBody]:
    """How much the organization holds, and its limits

     Its screens, storage, people and locations, counted across the whole organization, beside the limit
    of each (null: none). At a limit, adding more answers 403 `limit_reached`; nothing already there is
    removed. Any member.

    Args:
        org (str): The organization's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | UsageOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | UsageOutputBody | None:
    """How much the organization holds, and its limits

     Its screens, storage, people and locations, counted across the whole organization, beside the limit
    of each (null: none). At a limit, adding more answers 403 `limit_reached`; nothing already there is
    removed. Any member.

    Args:
        org (str): The organization's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | UsageOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | UsageOutputBody]:
    """How much the organization holds, and its limits

     Its screens, storage, people and locations, counted across the whole organization, beside the limit
    of each (null: none). At a limit, adding more answers 403 `limit_reached`; nothing already there is
    removed. Any member.

    Args:
        org (str): The organization's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | UsageOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | UsageOutputBody | None:
    """How much the organization holds, and its limits

     Its screens, storage, people and locations, counted across the whole organization, beside the limit
    of each (null: none). At a limit, adding more answers 403 `limit_reached`; nothing already there is
    removed. Any member.

    Args:
        org (str): The organization's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | UsageOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
        )
    ).parsed
