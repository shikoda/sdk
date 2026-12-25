from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.create_sensor_input_body import CreateSensorInputBody
from ...models.error_model import ErrorModel
from ...models.sensor import Sensor
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: CreateSensorInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/sensors".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Sensor:
    if response.status_code == 201:
        response_201 = Sensor.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: CreateSensorInputBody,
) -> Response[ErrorModel | Sensor]:
    """Add a people-counting sensor

     Returns the address its device posts counts to, shown only now. It takes Axis' data push (AXIS
    People Counter), or JSON: `{"from": "2026-12-23T10:00:00Z", "to": "2026-12-23T10:01:00Z", "in": 4,
    "out": 2}`, or many as `{"counts": [...]}`. Counts are of that stretch only, not running totals. One
    sent again (same `from`) replaces the one before. Needs screens.write at the location.

    Args:
        org (str): The organization's id
        body (CreateSensorInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Sensor]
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
    body: CreateSensorInputBody,
) -> ErrorModel | Sensor | None:
    """Add a people-counting sensor

     Returns the address its device posts counts to, shown only now. It takes Axis' data push (AXIS
    People Counter), or JSON: `{"from": "2026-12-23T10:00:00Z", "to": "2026-12-23T10:01:00Z", "in": 4,
    "out": 2}`, or many as `{"counts": [...]}`. Counts are of that stretch only, not running totals. One
    sent again (same `from`) replaces the one before. Needs screens.write at the location.

    Args:
        org (str): The organization's id
        body (CreateSensorInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Sensor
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
    body: CreateSensorInputBody,
) -> Response[ErrorModel | Sensor]:
    """Add a people-counting sensor

     Returns the address its device posts counts to, shown only now. It takes Axis' data push (AXIS
    People Counter), or JSON: `{"from": "2026-12-23T10:00:00Z", "to": "2026-12-23T10:01:00Z", "in": 4,
    "out": 2}`, or many as `{"counts": [...]}`. Counts are of that stretch only, not running totals. One
    sent again (same `from`) replaces the one before. Needs screens.write at the location.

    Args:
        org (str): The organization's id
        body (CreateSensorInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Sensor]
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
    body: CreateSensorInputBody,
) -> ErrorModel | Sensor | None:
    """Add a people-counting sensor

     Returns the address its device posts counts to, shown only now. It takes Axis' data push (AXIS
    People Counter), or JSON: `{"from": "2026-12-23T10:00:00Z", "to": "2026-12-23T10:01:00Z", "in": 4,
    "out": 2}`, or many as `{"counts": [...]}`. Counts are of that stretch only, not running totals. One
    sent again (same `from`) replaces the one before. Needs screens.write at the location.

    Args:
        org (str): The organization's id
        body (CreateSensorInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Sensor
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
