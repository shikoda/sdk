from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.member import Member
from ...models.update_member_input_body import UpdateMemberInputBody
from ...types import Response


def _get_kwargs(
    org: str,
    user_id: UUID,
    *,
    body: UpdateMemberInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/organizations/{org}/members/{user_id}".format(
            org=quote(str(org), safe=""),
            user_id=quote(str(user_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Member:
    if response.status_code == 200:
        response_200 = Member.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | Member]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    user_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateMemberInputBody,
) -> Response[ErrorModel | Member]:
    """Change someone's role

     Needs people.manage. You can only give roles whose permissions you have everywhere; only the owner
    makes or unmakes admins.

    Args:
        org (str): The organization's id
        user_id (UUID):
        body (UpdateMemberInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Member]
    """

    kwargs = _get_kwargs(
        org=org,
        user_id=user_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    user_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateMemberInputBody,
) -> ErrorModel | Member | None:
    """Change someone's role

     Needs people.manage. You can only give roles whose permissions you have everywhere; only the owner
    makes or unmakes admins.

    Args:
        org (str): The organization's id
        user_id (UUID):
        body (UpdateMemberInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Member
    """

    return sync_detailed(
        org=org,
        user_id=user_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    user_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateMemberInputBody,
) -> Response[ErrorModel | Member]:
    """Change someone's role

     Needs people.manage. You can only give roles whose permissions you have everywhere; only the owner
    makes or unmakes admins.

    Args:
        org (str): The organization's id
        user_id (UUID):
        body (UpdateMemberInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Member]
    """

    kwargs = _get_kwargs(
        org=org,
        user_id=user_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    user_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateMemberInputBody,
) -> ErrorModel | Member | None:
    """Change someone's role

     Needs people.manage. You can only give roles whose permissions you have everywhere; only the owner
    makes or unmakes admins.

    Args:
        org (str): The organization's id
        user_id (UUID):
        body (UpdateMemberInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Member
    """

    return (
        await asyncio_detailed(
            org=org,
            user_id=user_id,
            client=client,
            body=body,
        )
    ).parsed
