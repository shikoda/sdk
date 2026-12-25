import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.ai_usage_output_body import AIUsageOutputBody
from ...models.error_model import ErrorModel
from ...models.get_ai_usage_by import GetAiUsageBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    by: GetAiUsageBy | Unset = GetAiUsageBy.USER,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_by: str | Unset = UNSET
    if not isinstance(by, Unset):
        json_by = by.value

    params["by"] = json_by

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    params["tz"] = tz

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/ai-usage".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AIUsageOutputBody | ErrorModel:
    if response.status_code == 200:
        response_200 = AIUsageOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AIUsageOutputBody | ErrorModel]:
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
    by: GetAiUsageBy | Unset = GetAiUsageBy.USER,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
) -> Response[AIUsageOutputBody | ErrorModel]:
    """What AI the organization used

     Calls and tokens to AI models, by kind (assistant: its replies; describe: naming and tagging
    content; embed: indexing content for search; search: search queries) and `by` person, day (in `tz`)
    or in total. Describe and embed count for whoever added the content. Admins and the owner
    (audit.read).

    Args:
        org (str): The organization's id
        by (GetAiUsageBy | Unset): How to add up, beside kind Default: GetAiUsageBy.USER.
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AIUsageOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        by=by,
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
    by: GetAiUsageBy | Unset = GetAiUsageBy.USER,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
) -> AIUsageOutputBody | ErrorModel | None:
    """What AI the organization used

     Calls and tokens to AI models, by kind (assistant: its replies; describe: naming and tagging
    content; embed: indexing content for search; search: search queries) and `by` person, day (in `tz`)
    or in total. Describe and embed count for whoever added the content. Admins and the owner
    (audit.read).

    Args:
        org (str): The organization's id
        by (GetAiUsageBy | Unset): How to add up, beside kind Default: GetAiUsageBy.USER.
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AIUsageOutputBody | ErrorModel
    """

    return sync_detailed(
        org=org,
        client=client,
        by=by,
        from_=from_,
        to=to,
        tz=tz,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    by: GetAiUsageBy | Unset = GetAiUsageBy.USER,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
) -> Response[AIUsageOutputBody | ErrorModel]:
    """What AI the organization used

     Calls and tokens to AI models, by kind (assistant: its replies; describe: naming and tagging
    content; embed: indexing content for search; search: search queries) and `by` person, day (in `tz`)
    or in total. Describe and embed count for whoever added the content. Admins and the owner
    (audit.read).

    Args:
        org (str): The organization's id
        by (GetAiUsageBy | Unset): How to add up, beside kind Default: GetAiUsageBy.USER.
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AIUsageOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        by=by,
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
    by: GetAiUsageBy | Unset = GetAiUsageBy.USER,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
) -> AIUsageOutputBody | ErrorModel | None:
    """What AI the organization used

     Calls and tokens to AI models, by kind (assistant: its replies; describe: naming and tagging
    content; embed: indexing content for search; search: search queries) and `by` person, day (in `tz`)
    or in total. Describe and embed count for whoever added the content. Admins and the owner
    (audit.read).

    Args:
        org (str): The organization's id
        by (GetAiUsageBy | Unset): How to add up, beside kind Default: GetAiUsageBy.USER.
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AIUsageOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            by=by,
            from_=from_,
            to=to,
            tz=tz,
        )
    ).parsed
