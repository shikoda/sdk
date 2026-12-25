from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.invitation import Invitation
from ...types import Response


def _get_kwargs(
    org: str,
    invitation_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/invitations/{invitation_id}/resend".format(
            org=quote(str(org), safe=""),
            invitation_id=quote(str(invitation_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Invitation:
    if response.status_code == 200:
        response_200 = Invitation.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | Invitation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    invitation_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | Invitation]:
    """Email an invitation again

     And keep it open for another 14 days. Needs people.manage.

    Args:
        org (str): The organization's id
        invitation_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Invitation]
    """

    kwargs = _get_kwargs(
        org=org,
        invitation_id=invitation_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    invitation_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | Invitation | None:
    """Email an invitation again

     And keep it open for another 14 days. Needs people.manage.

    Args:
        org (str): The organization's id
        invitation_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Invitation
    """

    return sync_detailed(
        org=org,
        invitation_id=invitation_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    invitation_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | Invitation]:
    """Email an invitation again

     And keep it open for another 14 days. Needs people.manage.

    Args:
        org (str): The organization's id
        invitation_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Invitation]
    """

    kwargs = _get_kwargs(
        org=org,
        invitation_id=invitation_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    invitation_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | Invitation | None:
    """Email an invitation again

     And keep it open for another 14 days. Needs people.manage.

    Args:
        org (str): The organization's id
        invitation_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Invitation
    """

    return (
        await asyncio_detailed(
            org=org,
            invitation_id=invitation_id,
            client=client,
        )
    ).parsed
