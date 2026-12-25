from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.sso_domain_out import SSODomainOut
from ...types import Response


def _get_kwargs(
    org: str,
    domain: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/sso/domains/{domain}/verify".format(
            org=quote(str(org), safe=""),
            domain=quote(str(domain), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | SSODomainOut:
    if response.status_code == 200:
        response_200 = SSODomainOut.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | SSODomainOut]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    domain: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | SSODomainOut]:
    """Verify an email domain

     Looks up its TXT record. 422 `record_missing` until it's there; 409 when another organization
    verified the domain. Needs organization.manage.

    Args:
        org (str): The organization's id
        domain (str): The domain's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SSODomainOut]
    """

    kwargs = _get_kwargs(
        org=org,
        domain=domain,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    domain: str,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | SSODomainOut | None:
    """Verify an email domain

     Looks up its TXT record. 422 `record_missing` until it's there; 409 when another organization
    verified the domain. Needs organization.manage.

    Args:
        org (str): The organization's id
        domain (str): The domain's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SSODomainOut
    """

    return sync_detailed(
        org=org,
        domain=domain,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    domain: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | SSODomainOut]:
    """Verify an email domain

     Looks up its TXT record. 422 `record_missing` until it's there; 409 when another organization
    verified the domain. Needs organization.manage.

    Args:
        org (str): The organization's id
        domain (str): The domain's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SSODomainOut]
    """

    kwargs = _get_kwargs(
        org=org,
        domain=domain,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    domain: str,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | SSODomainOut | None:
    """Verify an email domain

     Looks up its TXT record. 422 `record_missing` until it's there; 409 when another organization
    verified the domain. Needs organization.manage.

    Args:
        org (str): The organization's id
        domain (str): The domain's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SSODomainOut
    """

    return (
        await asyncio_detailed(
            org=org,
            domain=domain,
            client=client,
        )
    ).parsed
