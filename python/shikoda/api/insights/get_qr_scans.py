import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.get_qr_scans_by import GetQrScansBy
from ...models.qr_scans_output_body import QRScansOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
    by: GetQrScansBy | Unset = GetQrScansBy.CODE,
    code: str | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    location_id: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    params["tz"] = tz

    json_by: str | Unset = UNSET
    if not isinstance(by, Unset):
        json_by = by.value

    params["by"] = json_by

    params["code"] = code

    params["screen_id"] = screen_id

    json_location_id: str | Unset = UNSET
    if not isinstance(location_id, Unset):
        json_location_id = str(location_id)
    params["location_id"] = json_location_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/qr-scans".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | QRScansOutputBody:
    if response.status_code == 200:
        response_200 = QRScansOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | QRScansOutputBody]:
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
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
    by: GetQrScansBy | Unset = GetQrScansBy.CODE,
    code: str | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    location_id: UUID | Unset = UNSET,
) -> Response[ErrorModel | QRScansOutputBody]:
    """QR code scans

     Scans of the QR codes in the organization's designs (QR code widget layers that count their scans),
    added up `by` code, screen, day or not at all (total), from the screens you can see and from codes
    scanned off a screen (screen ""), or only a location's or a screen's. `codes` lists every code, with
    no scans too. Days are in `tz`. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.
        by (GetQrScansBy | Unset): How to add up Default: GetQrScansBy.CODE.
        code (str | Unset): Only this code's scans
        screen_id (str | Unset): Only this screen's
        location_id (UUID | Unset): Only scans from the screens at this location now

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | QRScansOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        to=to,
        tz=tz,
        by=by,
        code=code,
        screen_id=screen_id,
        location_id=location_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
    by: GetQrScansBy | Unset = GetQrScansBy.CODE,
    code: str | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    location_id: UUID | Unset = UNSET,
) -> ErrorModel | QRScansOutputBody | None:
    """QR code scans

     Scans of the QR codes in the organization's designs (QR code widget layers that count their scans),
    added up `by` code, screen, day or not at all (total), from the screens you can see and from codes
    scanned off a screen (screen ""), or only a location's or a screen's. `codes` lists every code, with
    no scans too. Days are in `tz`. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.
        by (GetQrScansBy | Unset): How to add up Default: GetQrScansBy.CODE.
        code (str | Unset): Only this code's scans
        screen_id (str | Unset): Only this screen's
        location_id (UUID | Unset): Only scans from the screens at this location now

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | QRScansOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
        from_=from_,
        to=to,
        tz=tz,
        by=by,
        code=code,
        screen_id=screen_id,
        location_id=location_id,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
    by: GetQrScansBy | Unset = GetQrScansBy.CODE,
    code: str | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    location_id: UUID | Unset = UNSET,
) -> Response[ErrorModel | QRScansOutputBody]:
    """QR code scans

     Scans of the QR codes in the organization's designs (QR code widget layers that count their scans),
    added up `by` code, screen, day or not at all (total), from the screens you can see and from codes
    scanned off a screen (screen ""), or only a location's or a screen's. `codes` lists every code, with
    no scans too. Days are in `tz`. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.
        by (GetQrScansBy | Unset): How to add up Default: GetQrScansBy.CODE.
        code (str | Unset): Only this code's scans
        screen_id (str | Unset): Only this screen's
        location_id (UUID | Unset): Only scans from the screens at this location now

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | QRScansOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        to=to,
        tz=tz,
        by=by,
        code=code,
        screen_id=screen_id,
        location_id=location_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
    by: GetQrScansBy | Unset = GetQrScansBy.CODE,
    code: str | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    location_id: UUID | Unset = UNSET,
) -> ErrorModel | QRScansOutputBody | None:
    """QR code scans

     Scans of the QR codes in the organization's designs (QR code widget layers that count their scans),
    added up `by` code, screen, day or not at all (total), from the screens you can see and from codes
    scanned off a screen (screen ""), or only a location's or a screen's. `codes` lists every code, with
    no scans too. Days are in `tz`. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.
        by (GetQrScansBy | Unset): How to add up Default: GetQrScansBy.CODE.
        code (str | Unset): Only this code's scans
        screen_id (str | Unset): Only this screen's
        location_id (UUID | Unset): Only scans from the screens at this location now

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | QRScansOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            from_=from_,
            to=to,
            tz=tz,
            by=by,
            code=code,
            screen_id=screen_id,
            location_id=location_id,
        )
    ).parsed
