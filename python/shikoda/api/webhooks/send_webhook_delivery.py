from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.delivery_detail_output_body import DeliveryDetailOutputBody
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    webhook_id: UUID,
    delivery_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/webhooks/{webhook_id}/deliveries/{delivery_id}/send".format(
            org=quote(str(org), safe=""),
            webhook_id=quote(str(webhook_id), safe=""),
            delivery_id=quote(str(delivery_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeliveryDetailOutputBody | ErrorModel:
    if response.status_code == 200:
        response_200 = DeliveryDetailOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeliveryDetailOutputBody | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    webhook_id: UUID,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[DeliveryDetailOutputBody | ErrorModel]:
    """Send a webhook delivery again

     Posts it again now, with the same body and Shikoda-Webhook-Id (signed with the current secret), and
    answers with the delivery and its tries. It doesn't move the retry schedule or count towards turning
    the webhook off. A 2xx answer marks it succeeded and sets the webhook's failures in a row back to 0;
    another answer marks a finished delivery failed, and a pending one keeps its next try. Needs
    integrations.manage.

    Args:
        org (str): The organization's id
        webhook_id (UUID):
        delivery_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeliveryDetailOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        webhook_id=webhook_id,
        delivery_id=delivery_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    webhook_id: UUID,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient,
) -> DeliveryDetailOutputBody | ErrorModel | None:
    """Send a webhook delivery again

     Posts it again now, with the same body and Shikoda-Webhook-Id (signed with the current secret), and
    answers with the delivery and its tries. It doesn't move the retry schedule or count towards turning
    the webhook off. A 2xx answer marks it succeeded and sets the webhook's failures in a row back to 0;
    another answer marks a finished delivery failed, and a pending one keeps its next try. Needs
    integrations.manage.

    Args:
        org (str): The organization's id
        webhook_id (UUID):
        delivery_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeliveryDetailOutputBody | ErrorModel
    """

    return sync_detailed(
        org=org,
        webhook_id=webhook_id,
        delivery_id=delivery_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    webhook_id: UUID,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[DeliveryDetailOutputBody | ErrorModel]:
    """Send a webhook delivery again

     Posts it again now, with the same body and Shikoda-Webhook-Id (signed with the current secret), and
    answers with the delivery and its tries. It doesn't move the retry schedule or count towards turning
    the webhook off. A 2xx answer marks it succeeded and sets the webhook's failures in a row back to 0;
    another answer marks a finished delivery failed, and a pending one keeps its next try. Needs
    integrations.manage.

    Args:
        org (str): The organization's id
        webhook_id (UUID):
        delivery_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeliveryDetailOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        webhook_id=webhook_id,
        delivery_id=delivery_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    webhook_id: UUID,
    delivery_id: UUID,
    *,
    client: AuthenticatedClient,
) -> DeliveryDetailOutputBody | ErrorModel | None:
    """Send a webhook delivery again

     Posts it again now, with the same body and Shikoda-Webhook-Id (signed with the current secret), and
    answers with the delivery and its tries. It doesn't move the retry schedule or count towards turning
    the webhook off. A 2xx answer marks it succeeded and sets the webhook's failures in a row back to 0;
    another answer marks a finished delivery failed, and a pending one keeps its next try. Needs
    integrations.manage.

    Args:
        org (str): The organization's id
        webhook_id (UUID):
        delivery_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeliveryDetailOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            webhook_id=webhook_id,
            delivery_id=delivery_id,
            client=client,
        )
    ).parsed
