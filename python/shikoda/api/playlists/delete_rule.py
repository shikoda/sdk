from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    rule: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/organizations/{org}/rules/{rule}".format(
            org=quote(str(org), safe=""),
            rule=quote(str(rule), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | ErrorModel:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    rule: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Any | ErrorModel]:
    """Delete a rule

     Needs content.write. 409 while a flow uses it (`used_by`): take it off their edges first.

    Args:
        org (str): The organization's id
        rule (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        rule=rule,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    rule: UUID,
    *,
    client: AuthenticatedClient,
) -> Any | ErrorModel | None:
    """Delete a rule

     Needs content.write. 409 while a flow uses it (`used_by`): take it off their edges first.

    Args:
        org (str): The organization's id
        rule (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorModel
    """

    return sync_detailed(
        org=org,
        rule=rule,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    rule: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Any | ErrorModel]:
    """Delete a rule

     Needs content.write. 409 while a flow uses it (`used_by`): take it off their edges first.

    Args:
        org (str): The organization's id
        rule (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        rule=rule,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    rule: UUID,
    *,
    client: AuthenticatedClient,
) -> Any | ErrorModel | None:
    """Delete a rule

     Needs content.write. 409 while a flow uses it (`used_by`): take it off their edges first.

    Args:
        org (str): The organization's id
        rule (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            rule=rule,
            client=client,
        )
    ).parsed
