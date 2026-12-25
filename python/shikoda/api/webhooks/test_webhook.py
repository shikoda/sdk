from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.webhook_delivery import WebhookDelivery
from ...types import Response


def _get_kwargs(
    org: str,
    webhook_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/webhooks/{webhook_id}/test".format(
            org=quote(str(org), safe=""),
            webhook_id=quote(str(webhook_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | WebhookDelivery:
    if response.status_code == 200:
        response_200 = WebhookDelivery.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | WebhookDelivery]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | WebhookDelivery]:
    """Send a test event

     Sends an event of type test now, signed like the others, and answers with how it went. It's in the
    delivery log but never retried, and doesn't count towards turning the webhook off. Needs
    integrations.manage.

    Args:
        org (str): The organization's id
        webhook_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | WebhookDelivery]
    """

    kwargs = _get_kwargs(
        org=org,
        webhook_id=webhook_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | WebhookDelivery | None:
    """Send a test event

     Sends an event of type test now, signed like the others, and answers with how it went. It's in the
    delivery log but never retried, and doesn't count towards turning the webhook off. Needs
    integrations.manage.

    Args:
        org (str): The organization's id
        webhook_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | WebhookDelivery
    """

    return sync_detailed(
        org=org,
        webhook_id=webhook_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | WebhookDelivery]:
    """Send a test event

     Sends an event of type test now, signed like the others, and answers with how it went. It's in the
    delivery log but never retried, and doesn't count towards turning the webhook off. Needs
    integrations.manage.

    Args:
        org (str): The organization's id
        webhook_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | WebhookDelivery]
    """

    kwargs = _get_kwargs(
        org=org,
        webhook_id=webhook_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    webhook_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | WebhookDelivery | None:
    """Send a test event

     Sends an event of type test now, signed like the others, and answers with how it went. It's in the
    delivery log but never retried, and doesn't count towards turning the webhook off. Needs
    integrations.manage.

    Args:
        org (str): The organization's id
        webhook_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | WebhookDelivery
    """

    return (
        await asyncio_detailed(
            org=org,
            webhook_id=webhook_id,
            client=client,
        )
    ).parsed
