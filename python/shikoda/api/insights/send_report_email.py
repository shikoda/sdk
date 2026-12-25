from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.send_report_input_body import SendReportInputBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: SendReportInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/report-email".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | ErrorModel:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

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
    *,
    client: AuthenticatedClient,
    body: SendReportInputBody,
) -> Response[Any | ErrorModel]:
    """Email me the last report

     Emails you the organization's insights for the last whole week or month now, as its report emails do
    (for the screens you can see), whatever your email settings. 202: it's on its way. Everyone who can
    see screens.

    Args:
        org (str): The organization's id
        body (SendReportInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorModel]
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
    body: SendReportInputBody,
) -> Any | ErrorModel | None:
    """Email me the last report

     Emails you the organization's insights for the last whole week or month now, as its report emails do
    (for the screens you can see), whatever your email settings. 202: it's on its way. Everyone who can
    see screens.

    Args:
        org (str): The organization's id
        body (SendReportInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorModel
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
    body: SendReportInputBody,
) -> Response[Any | ErrorModel]:
    """Email me the last report

     Emails you the organization's insights for the last whole week or month now, as its report emails do
    (for the screens you can see), whatever your email settings. 202: it's on its way. Everyone who can
    see screens.

    Args:
        org (str): The organization's id
        body (SendReportInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorModel]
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
    body: SendReportInputBody,
) -> Any | ErrorModel | None:
    """Email me the last report

     Emails you the organization's insights for the last whole week or month now, as its report emails do
    (for the screens you can see), whatever your email settings. 202: it's on its way. Everyone who can
    see screens.

    Args:
        org (str): The organization's id
        body (SendReportInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
