from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.create_hub_input_body import CreateHubInputBody
from ...models.error_model import ErrorModel
from ...models.hub_key_output_body import HubKeyOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: CreateHubInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/hubs".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | HubKeyOutputBody:
    if response.status_code == 201:
        response_201 = HubKeyOutputBody.from_dict(response.json())

        return response_201

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | HubKeyOutputBody]:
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
    body: CreateHubInputBody,
) -> Response[ErrorModel | HubKeyOutputBody]:
    """Add a hub

     Returns its pairing key, shown only now: put it in the hub's HUB_PAIRING_KEY (or its status page).
    Needs screens.write.

    Args:
        org (str): The organization's id
        body (CreateHubInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | HubKeyOutputBody]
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
    body: CreateHubInputBody,
) -> ErrorModel | HubKeyOutputBody | None:
    """Add a hub

     Returns its pairing key, shown only now: put it in the hub's HUB_PAIRING_KEY (or its status page).
    Needs screens.write.

    Args:
        org (str): The organization's id
        body (CreateHubInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | HubKeyOutputBody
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
    body: CreateHubInputBody,
) -> Response[ErrorModel | HubKeyOutputBody]:
    """Add a hub

     Returns its pairing key, shown only now: put it in the hub's HUB_PAIRING_KEY (or its status page).
    Needs screens.write.

    Args:
        org (str): The organization's id
        body (CreateHubInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | HubKeyOutputBody]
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
    body: CreateHubInputBody,
) -> ErrorModel | HubKeyOutputBody | None:
    """Add a hub

     Returns its pairing key, shown only now: put it in the hub's HUB_PAIRING_KEY (or its status page).
    Needs screens.write.

    Args:
        org (str): The organization's id
        body (CreateHubInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | HubKeyOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
