from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.sensor import Sensor
from ...models.update_sensor_input_body import UpdateSensorInputBody
from ...types import Response


def _get_kwargs(
    org: str,
    sensor: UUID,
    *,
    body: UpdateSensorInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/organizations/{org}/sensors/{sensor}".format(
            org=quote(str(org), safe=""),
            sensor=quote(str(sensor), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Sensor:
    if response.status_code == 200:
        response_200 = Sensor.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | Sensor]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    sensor: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateSensorInputBody,
) -> Response[ErrorModel | Sensor]:
    """Change a people-counting sensor

     Its name, location or screens. What it counted before stays with the location it was at. Needs
    screens.write at the location.

    Args:
        org (str): The organization's id
        sensor (UUID):
        body (UpdateSensorInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Sensor]
    """

    kwargs = _get_kwargs(
        org=org,
        sensor=sensor,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    sensor: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateSensorInputBody,
) -> ErrorModel | Sensor | None:
    """Change a people-counting sensor

     Its name, location or screens. What it counted before stays with the location it was at. Needs
    screens.write at the location.

    Args:
        org (str): The organization's id
        sensor (UUID):
        body (UpdateSensorInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Sensor
    """

    return sync_detailed(
        org=org,
        sensor=sensor,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    sensor: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateSensorInputBody,
) -> Response[ErrorModel | Sensor]:
    """Change a people-counting sensor

     Its name, location or screens. What it counted before stays with the location it was at. Needs
    screens.write at the location.

    Args:
        org (str): The organization's id
        sensor (UUID):
        body (UpdateSensorInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Sensor]
    """

    kwargs = _get_kwargs(
        org=org,
        sensor=sensor,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    sensor: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateSensorInputBody,
) -> ErrorModel | Sensor | None:
    """Change a people-counting sensor

     Its name, location or screens. What it counted before stays with the location it was at. Needs
    screens.write at the location.

    Args:
        org (str): The organization's id
        sensor (UUID):
        body (UpdateSensorInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Sensor
    """

    return (
        await asyncio_detailed(
            org=org,
            sensor=sensor,
            client=client,
            body=body,
        )
    ).parsed
