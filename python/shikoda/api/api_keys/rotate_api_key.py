from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.api_key_secret_output_body import APIKeySecretOutputBody
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    key_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/api-keys/{key_id}/rotate".format(
            org=quote(str(org), safe=""),
            key_id=quote(str(key_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> APIKeySecretOutputBody | ErrorModel:
    if response.status_code == 200:
        response_200 = APIKeySecretOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[APIKeySecretOutputBody | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    key_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[APIKeySecretOutputBody | ErrorModel]:
    """Give an API key a new secret

     The old secret stops working at once; the new one is in this answer only. A personal key: only
    whoever made it. A service key: anyone who has its permissions everywhere. Needs
    integrations.manage. Not with an API key.

    Args:
        org (str): The organization's id
        key_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIKeySecretOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        key_id=key_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    key_id: UUID,
    *,
    client: AuthenticatedClient,
) -> APIKeySecretOutputBody | ErrorModel | None:
    """Give an API key a new secret

     The old secret stops working at once; the new one is in this answer only. A personal key: only
    whoever made it. A service key: anyone who has its permissions everywhere. Needs
    integrations.manage. Not with an API key.

    Args:
        org (str): The organization's id
        key_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIKeySecretOutputBody | ErrorModel
    """

    return sync_detailed(
        org=org,
        key_id=key_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    key_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[APIKeySecretOutputBody | ErrorModel]:
    """Give an API key a new secret

     The old secret stops working at once; the new one is in this answer only. A personal key: only
    whoever made it. A service key: anyone who has its permissions everywhere. Needs
    integrations.manage. Not with an API key.

    Args:
        org (str): The organization's id
        key_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIKeySecretOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        key_id=key_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    key_id: UUID,
    *,
    client: AuthenticatedClient,
) -> APIKeySecretOutputBody | ErrorModel | None:
    """Give an API key a new secret

     The old secret stops working at once; the new one is in this answer only. A personal key: only
    whoever made it. A service key: anyone who has its permissions everywhere. Needs
    integrations.manage. Not with an API key.

    Args:
        org (str): The organization's id
        key_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIKeySecretOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            key_id=key_id,
            client=client,
        )
    ).parsed
