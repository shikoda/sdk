import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.transfer_output_body import TransferOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    params["tz"] = tz

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/transfer".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | TransferOutputBody:
    if response.status_code == 200:
        response_200 = TransferOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | TransferOutputBody]:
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
) -> Response[ErrorModel | TransferOutputBody]:
    """What the organization uploaded and downloaded

     Per day (in `tz`), every day from `from` to `to`: uploads (files added to the library and their
    size, deleted items too) and downloads (what the media CDN sent of the library's files: to screens,
    hubs and the app's previews; screens behind a hub count once, through the hub). Plus the most
    downloaded items. Downloads are counted from `counted_since` on and arrive within about an hour.
    Everyone who can see content.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | TransferOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        to=to,
        tz=tz,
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
) -> ErrorModel | TransferOutputBody | None:
    """What the organization uploaded and downloaded

     Per day (in `tz`), every day from `from` to `to`: uploads (files added to the library and their
    size, deleted items too) and downloads (what the media CDN sent of the library's files: to screens,
    hubs and the app's previews; screens behind a hub count once, through the hub). Plus the most
    downloaded items. Downloads are counted from `counted_since` on and arrive within about an hour.
    Everyone who can see content.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | TransferOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
        from_=from_,
        to=to,
        tz=tz,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
) -> Response[ErrorModel | TransferOutputBody]:
    """What the organization uploaded and downloaded

     Per day (in `tz`), every day from `from` to `to`: uploads (files added to the library and their
    size, deleted items too) and downloads (what the media CDN sent of the library's files: to screens,
    hubs and the app's previews; screens behind a hub count once, through the hub). Plus the most
    downloaded items. Downloads are counted from `counted_since` on and arrive within about an hour.
    Everyone who can see content.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | TransferOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        to=to,
        tz=tz,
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
) -> ErrorModel | TransferOutputBody | None:
    """What the organization uploaded and downloaded

     Per day (in `tz`), every day from `from` to `to`: uploads (files added to the library and their
    size, deleted items too) and downloads (what the media CDN sent of the library's files: to screens,
    hubs and the app's previews; screens behind a hub count once, through the hub). Plus the most
    downloaded items. Downloads are counted from `counted_since` on and arrive within about an hour.
    Everyone who can see content.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | TransferOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            from_=from_,
            to=to,
            tz=tz,
        )
    ).parsed
