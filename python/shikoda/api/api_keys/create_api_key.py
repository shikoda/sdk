from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.api_key_secret_output_body import APIKeySecretOutputBody
from ...models.create_api_key_input_body import CreateAPIKeyInputBody
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: CreateAPIKeyInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/api-keys".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> APIKeySecretOutputBody | ErrorModel:
    if response.status_code == 201:
        response_201 = APIKeySecretOutputBody.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: CreateAPIKeyInputBody,
) -> Response[APIKeySecretOutputBody | ErrorModel]:
    """Make an API key

     For programs using this API (Authorization: Bearer shk_…), in this organization only, with only the
    permissions given (ones you have everywhere), until it expires or is revoked. A personal key acts as
    you, at the locations given (none: wherever you have them): if you lose a permission, so does the
    key, and it stops when you leave. A service key (`service`) acts as its own account, at the
    locations given (none: everywhere), and keeps working whoever leaves; what it changes is shown as
    its own. The secret (`token`) is in this answer only. Needs integrations.manage. Not with an API
    key.

    Args:
        org (str): The organization's id
        body (CreateAPIKeyInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIKeySecretOutputBody | ErrorModel]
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
    body: CreateAPIKeyInputBody,
) -> APIKeySecretOutputBody | ErrorModel | None:
    """Make an API key

     For programs using this API (Authorization: Bearer shk_…), in this organization only, with only the
    permissions given (ones you have everywhere), until it expires or is revoked. A personal key acts as
    you, at the locations given (none: wherever you have them): if you lose a permission, so does the
    key, and it stops when you leave. A service key (`service`) acts as its own account, at the
    locations given (none: everywhere), and keeps working whoever leaves; what it changes is shown as
    its own. The secret (`token`) is in this answer only. Needs integrations.manage. Not with an API
    key.

    Args:
        org (str): The organization's id
        body (CreateAPIKeyInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIKeySecretOutputBody | ErrorModel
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
    body: CreateAPIKeyInputBody,
) -> Response[APIKeySecretOutputBody | ErrorModel]:
    """Make an API key

     For programs using this API (Authorization: Bearer shk_…), in this organization only, with only the
    permissions given (ones you have everywhere), until it expires or is revoked. A personal key acts as
    you, at the locations given (none: wherever you have them): if you lose a permission, so does the
    key, and it stops when you leave. A service key (`service`) acts as its own account, at the
    locations given (none: everywhere), and keeps working whoever leaves; what it changes is shown as
    its own. The secret (`token`) is in this answer only. Needs integrations.manage. Not with an API
    key.

    Args:
        org (str): The organization's id
        body (CreateAPIKeyInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIKeySecretOutputBody | ErrorModel]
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
    body: CreateAPIKeyInputBody,
) -> APIKeySecretOutputBody | ErrorModel | None:
    """Make an API key

     For programs using this API (Authorization: Bearer shk_…), in this organization only, with only the
    permissions given (ones you have everywhere), until it expires or is revoked. A personal key acts as
    you, at the locations given (none: wherever you have them): if you lose a permission, so does the
    key, and it stops when you leave. A service key (`service`) acts as its own account, at the
    locations given (none: everywhere), and keeps working whoever leaves; what it changes is shown as
    its own. The secret (`token`) is in this answer only. Needs integrations.manage. Not with an API
    key.

    Args:
        org (str): The organization's id
        body (CreateAPIKeyInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIKeySecretOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
