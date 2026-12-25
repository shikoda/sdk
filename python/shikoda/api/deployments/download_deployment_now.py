from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.deployment import Deployment
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    deployment_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/deployments/{deployment_id}/download-now".format(
            org=quote(str(org), safe=""),
            deployment_id=quote(str(deployment_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Deployment | ErrorModel:
    if response.status_code == 200:
        response_200 = Deployment.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Deployment | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    deployment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Deployment | ErrorModel]:
    """Download a deployment now

     Its screens download its files at once, outside the organization's download hours, and show it once
    they have them (within a minute or so). 409 when it has ended or was stopped. Needs screens.write
    wherever it goes.

    Args:
        org (str): The organization's id
        deployment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Deployment | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        deployment_id=deployment_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    deployment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Deployment | ErrorModel | None:
    """Download a deployment now

     Its screens download its files at once, outside the organization's download hours, and show it once
    they have them (within a minute or so). 409 when it has ended or was stopped. Needs screens.write
    wherever it goes.

    Args:
        org (str): The organization's id
        deployment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Deployment | ErrorModel
    """

    return sync_detailed(
        org=org,
        deployment_id=deployment_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    deployment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Deployment | ErrorModel]:
    """Download a deployment now

     Its screens download its files at once, outside the organization's download hours, and show it once
    they have them (within a minute or so). 409 when it has ended or was stopped. Needs screens.write
    wherever it goes.

    Args:
        org (str): The organization's id
        deployment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Deployment | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        deployment_id=deployment_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    deployment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Deployment | ErrorModel | None:
    """Download a deployment now

     Its screens download its files at once, outside the organization's download hours, and show it once
    they have them (within a minute or so). 409 when it has ended or was stopped. Needs screens.write
    wherever it goes.

    Args:
        org (str): The organization's id
        deployment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Deployment | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            deployment_id=deployment_id,
            client=client,
        )
    ).parsed
