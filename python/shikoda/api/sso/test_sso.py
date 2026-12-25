from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.test_sso_input_body import TestSSOInputBody
from ...models.test_sso_output_body import TestSSOOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: TestSSOInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/sso/test".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | TestSSOOutputBody:
    if response.status_code == 200:
        response_200 = TestSSOOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | TestSSOOutputBody]:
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
    body: TestSSOInputBody,
) -> Response[ErrorModel | TestSSOOutputBody]:
    """Try single sign-on

     Where to send the browser to sign in through the provider without signing in to Shikoda: it comes
    back to `return_to` with `sso_test` = `ok` or why it failed. Needs organization.manage.

    Args:
        org (str): The organization's id
        body (TestSSOInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | TestSSOOutputBody]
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
    body: TestSSOInputBody,
) -> ErrorModel | TestSSOOutputBody | None:
    """Try single sign-on

     Where to send the browser to sign in through the provider without signing in to Shikoda: it comes
    back to `return_to` with `sso_test` = `ok` or why it failed. Needs organization.manage.

    Args:
        org (str): The organization's id
        body (TestSSOInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | TestSSOOutputBody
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
    body: TestSSOInputBody,
) -> Response[ErrorModel | TestSSOOutputBody]:
    """Try single sign-on

     Where to send the browser to sign in through the provider without signing in to Shikoda: it comes
    back to `return_to` with `sso_test` = `ok` or why it failed. Needs organization.manage.

    Args:
        org (str): The organization's id
        body (TestSSOInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | TestSSOOutputBody]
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
    body: TestSSOInputBody,
) -> ErrorModel | TestSSOOutputBody | None:
    """Try single sign-on

     Where to send the browser to sign in through the provider without signing in to Shikoda: it comes
    back to `return_to` with `sso_test` = `ok` or why it failed. Needs organization.manage.

    Args:
        org (str): The organization's id
        body (TestSSOInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | TestSSOOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
