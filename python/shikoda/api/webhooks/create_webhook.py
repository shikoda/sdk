from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.create_webhook_input_body import CreateWebhookInputBody
from ...models.error_model import ErrorModel
from ...models.webhook_secret_output_body import WebhookSecretOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: CreateWebhookInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/webhooks".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | WebhookSecretOutputBody:
    if response.status_code == 201:
        response_201 = WebhookSecretOutputBody.from_dict(response.json())

        return response_201

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | WebhookSecretOutputBody]:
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
    body: CreateWebhookInputBody,
) -> Response[ErrorModel | WebhookSecretOutputBody]:
    """Add a webhook

     Sends the organization's events (screens and hubs going offline and back, content that couldn't be
    processed, Canva and data sources that stop and start updating, invitations answered) to an https
    address on the internet. The signing secret is in this answer only. Each request is a POST of JSON
    {id, type, created_at, organization_id, data}, signed: Shikoda-Webhook-Signature is v1=<hex HMAC-
    SHA256 of "<Shikoda-Webhook-Timestamp>.<body>"> keyed with the secret. Shikoda-Webhook-Id is the
    same on every try, to drop repeats. A 2xx answer within 10 s counts; others are tried again after 1
    min, 5 min, 30 min, 2 h and 6 h, and a webhook whose deliveries fail every try 5 times in a row is
    turned off. Needs integrations.manage.

    Args:
        org (str): The organization's id
        body (CreateWebhookInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | WebhookSecretOutputBody]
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
    body: CreateWebhookInputBody,
) -> ErrorModel | WebhookSecretOutputBody | None:
    """Add a webhook

     Sends the organization's events (screens and hubs going offline and back, content that couldn't be
    processed, Canva and data sources that stop and start updating, invitations answered) to an https
    address on the internet. The signing secret is in this answer only. Each request is a POST of JSON
    {id, type, created_at, organization_id, data}, signed: Shikoda-Webhook-Signature is v1=<hex HMAC-
    SHA256 of "<Shikoda-Webhook-Timestamp>.<body>"> keyed with the secret. Shikoda-Webhook-Id is the
    same on every try, to drop repeats. A 2xx answer within 10 s counts; others are tried again after 1
    min, 5 min, 30 min, 2 h and 6 h, and a webhook whose deliveries fail every try 5 times in a row is
    turned off. Needs integrations.manage.

    Args:
        org (str): The organization's id
        body (CreateWebhookInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | WebhookSecretOutputBody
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
    body: CreateWebhookInputBody,
) -> Response[ErrorModel | WebhookSecretOutputBody]:
    """Add a webhook

     Sends the organization's events (screens and hubs going offline and back, content that couldn't be
    processed, Canva and data sources that stop and start updating, invitations answered) to an https
    address on the internet. The signing secret is in this answer only. Each request is a POST of JSON
    {id, type, created_at, organization_id, data}, signed: Shikoda-Webhook-Signature is v1=<hex HMAC-
    SHA256 of "<Shikoda-Webhook-Timestamp>.<body>"> keyed with the secret. Shikoda-Webhook-Id is the
    same on every try, to drop repeats. A 2xx answer within 10 s counts; others are tried again after 1
    min, 5 min, 30 min, 2 h and 6 h, and a webhook whose deliveries fail every try 5 times in a row is
    turned off. Needs integrations.manage.

    Args:
        org (str): The organization's id
        body (CreateWebhookInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | WebhookSecretOutputBody]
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
    body: CreateWebhookInputBody,
) -> ErrorModel | WebhookSecretOutputBody | None:
    """Add a webhook

     Sends the organization's events (screens and hubs going offline and back, content that couldn't be
    processed, Canva and data sources that stop and start updating, invitations answered) to an https
    address on the internet. The signing secret is in this answer only. Each request is a POST of JSON
    {id, type, created_at, organization_id, data}, signed: Shikoda-Webhook-Signature is v1=<hex HMAC-
    SHA256 of "<Shikoda-Webhook-Timestamp>.<body>"> keyed with the secret. Shikoda-Webhook-Id is the
    same on every try, to drop repeats. A 2xx answer within 10 s counts; others are tried again after 1
    min, 5 min, 30 min, 2 h and 6 h, and a webhook whose deliveries fail every try 5 times in a row is
    turned off. Needs integrations.manage.

    Args:
        org (str): The organization's id
        body (CreateWebhookInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | WebhookSecretOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
