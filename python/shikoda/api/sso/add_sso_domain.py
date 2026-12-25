from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.add_sso_domain_input_body import AddSSODomainInputBody
from ...models.error_model import ErrorModel
from ...models.sso_domain_out import SSODomainOut
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: AddSSODomainInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/sso/domains".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | SSODomainOut:
    if response.status_code == 201:
        response_201 = SSODomainOut.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: AddSSODomainInputBody,
) -> Response[ErrorModel | SSODomainOut]:
    """Add an email domain

     With the TXT record that proves it's the organization's: add it at the domain's DNS, then verify.
    Needs organization.manage.

    Args:
        org (str): The organization's id
        body (AddSSODomainInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SSODomainOut]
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
    body: AddSSODomainInputBody,
) -> ErrorModel | SSODomainOut | None:
    """Add an email domain

     With the TXT record that proves it's the organization's: add it at the domain's DNS, then verify.
    Needs organization.manage.

    Args:
        org (str): The organization's id
        body (AddSSODomainInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SSODomainOut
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
    body: AddSSODomainInputBody,
) -> Response[ErrorModel | SSODomainOut]:
    """Add an email domain

     With the TXT record that proves it's the organization's: add it at the domain's DNS, then verify.
    Needs organization.manage.

    Args:
        org (str): The organization's id
        body (AddSSODomainInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SSODomainOut]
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
    body: AddSSODomainInputBody,
) -> ErrorModel | SSODomainOut | None:
    """Add an email domain

     With the TXT record that proves it's the organization's: add it at the domain's DNS, then verify.
    Needs organization.manage.

    Args:
        org (str): The organization's id
        body (AddSSODomainInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SSODomainOut
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
