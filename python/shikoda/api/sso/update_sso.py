from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.sso_settings import SSOSettings
from ...models.update_sso_input_body import UpdateSSOInputBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: UpdateSSOInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/organizations/{org}/sso".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | SSOSettings:
    if response.status_code == 200:
        response_200 = SSOSettings.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | SSOSettings]:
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
    body: UpdateSSOInputBody,
) -> Response[ErrorModel | SSOSettings]:
    """Set up or change single sign-on

     Its provider (issuer, client ID and secret), the role people get when they join by signing in, and
    whether its domains' people must sign in with it. Requiring it needs a verified domain and a sign-in
    (or test) that worked since the provider last changed; it signs those people out of their other
    sessions. Its owner can always sign in other ways. Needs organization.manage.

    Args:
        org (str): The organization's id
        body (UpdateSSOInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SSOSettings]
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
    body: UpdateSSOInputBody,
) -> ErrorModel | SSOSettings | None:
    """Set up or change single sign-on

     Its provider (issuer, client ID and secret), the role people get when they join by signing in, and
    whether its domains' people must sign in with it. Requiring it needs a verified domain and a sign-in
    (or test) that worked since the provider last changed; it signs those people out of their other
    sessions. Its owner can always sign in other ways. Needs organization.manage.

    Args:
        org (str): The organization's id
        body (UpdateSSOInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SSOSettings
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
    body: UpdateSSOInputBody,
) -> Response[ErrorModel | SSOSettings]:
    """Set up or change single sign-on

     Its provider (issuer, client ID and secret), the role people get when they join by signing in, and
    whether its domains' people must sign in with it. Requiring it needs a verified domain and a sign-in
    (or test) that worked since the provider last changed; it signs those people out of their other
    sessions. Its owner can always sign in other ways. Needs organization.manage.

    Args:
        org (str): The organization's id
        body (UpdateSSOInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SSOSettings]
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
    body: UpdateSSOInputBody,
) -> ErrorModel | SSOSettings | None:
    """Set up or change single sign-on

     Its provider (issuer, client ID and secret), the role people get when they join by signing in, and
    whether its domains' people must sign in with it. Requiring it needs a verified domain and a sign-in
    (or test) that worked since the provider last changed; it signs those people out of their other
    sessions. Its owner can always sign in other ways. Needs organization.manage.

    Args:
        org (str): The organization's id
        body (UpdateSSOInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SSOSettings
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
