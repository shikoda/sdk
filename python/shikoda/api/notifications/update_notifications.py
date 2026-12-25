from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.update_notifications_input_body import UpdateNotificationsInputBody
from ...models.update_notifications_output_body import UpdateNotificationsOutputBody
from ...types import Response


def _get_kwargs(
    *,
    body: UpdateNotificationsInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/notifications/batch",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | UpdateNotificationsOutputBody:
    if response.status_code == 200:
        response_200 = UpdateNotificationsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | UpdateNotificationsOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: UpdateNotificationsInputBody,
) -> Response[ErrorModel | UpdateNotificationsOutputBody]:
    """Mark read, mark unread or delete notifications

     Applies `action` to the notifications in `ids`, or to all of yours with `all`. Ids that aren't yours
    are ignored.

    Args:
        body (UpdateNotificationsInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | UpdateNotificationsOutputBody]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: UpdateNotificationsInputBody,
) -> ErrorModel | UpdateNotificationsOutputBody | None:
    """Mark read, mark unread or delete notifications

     Applies `action` to the notifications in `ids`, or to all of yours with `all`. Ids that aren't yours
    are ignored.

    Args:
        body (UpdateNotificationsInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | UpdateNotificationsOutputBody
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: UpdateNotificationsInputBody,
) -> Response[ErrorModel | UpdateNotificationsOutputBody]:
    """Mark read, mark unread or delete notifications

     Applies `action` to the notifications in `ids`, or to all of yours with `all`. Ids that aren't yours
    are ignored.

    Args:
        body (UpdateNotificationsInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | UpdateNotificationsOutputBody]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: UpdateNotificationsInputBody,
) -> ErrorModel | UpdateNotificationsOutputBody | None:
    """Mark read, mark unread or delete notifications

     Applies `action` to the notifications in `ids`, or to all of yours with `all`. Ids that aren't yours
    are ignored.

    Args:
        body (UpdateNotificationsInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | UpdateNotificationsOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
