from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.screen import Screen
from ...models.update_screen_input_body import UpdateScreenInputBody
from ...types import Response


def _get_kwargs(
    org: str,
    screen_id: str,
    *,
    body: UpdateScreenInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/organizations/{org}/screens/{screen_id}".format(
            org=quote(str(org), safe=""),
            screen_id=quote(str(screen_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Screen:
    if response.status_code == 200:
        response_200 = Screen.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | Screen]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    screen_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateScreenInputBody,
) -> Response[ErrorModel | Screen]:
    """Rename or move a screen

     A new name, or another of the organization's locations. Owner, admins and members.

    Args:
        org (str): The organization's id
        screen_id (str):
        body (UpdateScreenInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Screen]
    """

    kwargs = _get_kwargs(
        org=org,
        screen_id=screen_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    screen_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateScreenInputBody,
) -> ErrorModel | Screen | None:
    """Rename or move a screen

     A new name, or another of the organization's locations. Owner, admins and members.

    Args:
        org (str): The organization's id
        screen_id (str):
        body (UpdateScreenInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Screen
    """

    return sync_detailed(
        org=org,
        screen_id=screen_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    screen_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateScreenInputBody,
) -> Response[ErrorModel | Screen]:
    """Rename or move a screen

     A new name, or another of the organization's locations. Owner, admins and members.

    Args:
        org (str): The organization's id
        screen_id (str):
        body (UpdateScreenInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Screen]
    """

    kwargs = _get_kwargs(
        org=org,
        screen_id=screen_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    screen_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateScreenInputBody,
) -> ErrorModel | Screen | None:
    """Rename or move a screen

     A new name, or another of the organization's locations. Owner, admins and members.

    Args:
        org (str): The organization's id
        screen_id (str):
        body (UpdateScreenInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Screen
    """

    return (
        await asyncio_detailed(
            org=org,
            screen_id=screen_id,
            client=client,
            body=body,
        )
    ).parsed
