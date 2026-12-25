from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.enable_integration_input_body import EnableIntegrationInputBody
from ...models.error_model import ErrorModel
from ...models.integration import Integration
from ...types import Response


def _get_kwargs(
    org: str,
    key: str,
    *,
    body: EnableIntegrationInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/organizations/{org}/integrations/{key}".format(
            org=quote(str(org), safe=""),
            key=quote(str(key), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Integration:
    if response.status_code == 200:
        response_200 = Integration.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | Integration]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    key: str,
    *,
    client: AuthenticatedClient,
    body: EnableIntegrationInputBody,
) -> Response[ErrorModel | Integration]:
    """Turn an integration on, or change its settings

     Owners and admins. Settings are the integration's own; omitted ones keep their value (or the
    default).

    Args:
        org (str): The organization's id
        key (str):
        body (EnableIntegrationInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Integration]
    """

    kwargs = _get_kwargs(
        org=org,
        key=key,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    key: str,
    *,
    client: AuthenticatedClient,
    body: EnableIntegrationInputBody,
) -> ErrorModel | Integration | None:
    """Turn an integration on, or change its settings

     Owners and admins. Settings are the integration's own; omitted ones keep their value (or the
    default).

    Args:
        org (str): The organization's id
        key (str):
        body (EnableIntegrationInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Integration
    """

    return sync_detailed(
        org=org,
        key=key,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    key: str,
    *,
    client: AuthenticatedClient,
    body: EnableIntegrationInputBody,
) -> Response[ErrorModel | Integration]:
    """Turn an integration on, or change its settings

     Owners and admins. Settings are the integration's own; omitted ones keep their value (or the
    default).

    Args:
        org (str): The organization's id
        key (str):
        body (EnableIntegrationInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Integration]
    """

    kwargs = _get_kwargs(
        org=org,
        key=key,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    key: str,
    *,
    client: AuthenticatedClient,
    body: EnableIntegrationInputBody,
) -> ErrorModel | Integration | None:
    """Turn an integration on, or change its settings

     Owners and admins. Settings are the integration's own; omitted ones keep their value (or the
    default).

    Args:
        org (str): The organization's id
        key (str):
        body (EnableIntegrationInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Integration
    """

    return (
        await asyncio_detailed(
            org=org,
            key=key,
            client=client,
            body=body,
        )
    ).parsed
