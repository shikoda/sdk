from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_content_order import ListContentOrder
from ...models.list_content_output_body import ListContentOutputBody
from ...models.list_content_sort import ListContentSort
from ...models.list_content_used import ListContentUsed
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    q: str | Unset = UNSET,
    kind: list[str] | None | Unset = UNSET,
    status: list[str] | None | Unset = UNSET,
    source: list[str] | None | Unset = UNSET,
    tag: list[str] | None | Unset = UNSET,
    added_by: list[str] | None | Unset = UNSET,
    used: ListContentUsed | Unset = UNSET,
    template: bool | Unset = UNSET,
    sort: ListContentSort | Unset = UNSET,
    order: ListContentOrder | Unset = UNSET,
    limit: int | Unset = 60,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["q"] = q

    json_kind: list[str] | None | Unset
    if isinstance(kind, Unset):
        json_kind = UNSET
    elif isinstance(kind, list):
        json_kind = kind

    else:
        json_kind = kind
    params["kind"] = json_kind

    json_status: list[str] | None | Unset
    if isinstance(status, Unset):
        json_status = UNSET
    elif isinstance(status, list):
        json_status = status

    else:
        json_status = status
    params["status"] = json_status

    json_source: list[str] | None | Unset
    if isinstance(source, Unset):
        json_source = UNSET
    elif isinstance(source, list):
        json_source = source

    else:
        json_source = source
    params["source"] = json_source

    json_tag: list[str] | None | Unset
    if isinstance(tag, Unset):
        json_tag = UNSET
    elif isinstance(tag, list):
        json_tag = tag

    else:
        json_tag = tag
    params["tag"] = json_tag

    json_added_by: list[str] | None | Unset
    if isinstance(added_by, Unset):
        json_added_by = UNSET
    elif isinstance(added_by, list):
        json_added_by = added_by

    else:
        json_added_by = added_by
    params["added_by"] = json_added_by

    json_used: str | Unset = UNSET
    if not isinstance(used, Unset):
        json_used = used.value

    params["used"] = json_used

    params["template"] = template

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort.value

    params["sort"] = json_sort

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order.value

    params["order"] = json_order

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/content".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | ListContentOutputBody:
    if response.status_code == 200:
        response_200 = ListContentOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | ListContentOutputBody]:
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
    q: str | Unset = UNSET,
    kind: list[str] | None | Unset = UNSET,
    status: list[str] | None | Unset = UNSET,
    source: list[str] | None | Unset = UNSET,
    tag: list[str] | None | Unset = UNSET,
    added_by: list[str] | None | Unset = UNSET,
    used: ListContentUsed | Unset = UNSET,
    template: bool | Unset = UNSET,
    sort: ListContentSort | Unset = UNSET,
    order: ListContentOrder | Unset = UNSET,
    limit: int | Unset = 60,
    offset: int | Unset = 0,
) -> Response[ErrorModel | ListContentOutputBody]:
    """The organization's content library

     Newest first. With `q`, a search: by name, tags, description and the text content shows, and by
    meaning (images and text alike) once it's been processed. Everyone in the organization.

    Args:
        org (str): The organization's id
        q (str | Unset): Search
        kind (list[str] | None | Unset): Only these kinds: image, video, audio, rive, web, design,
            component, widget (repeat)
        status (list[str] | None | Unset): Only these: uploading, processing, ready, failed
            (repeat)
        source (list[str] | None | Unset): Only from: upload, url (imported from an address), web
            (pages), design (made in the editor), a stock catalog (pexels, pixabay, openverse) or
            canva (repeat)
        tag (list[str] | None | Unset): Only with any of these tags (repeat)
        added_by (list[str] | None | Unset): Only added by these people (user ids, repeat)
        used (ListContentUsed | Unset): Only what something uses (yes) or nothing does (no)
        template (bool | Unset): Only designs marked as templates
        sort (ListContentSort | Unset): Order by when it was added (default; with q, best match
            first unless sort is given), last changed, name, kind, file size or length
        order (ListContentOrder | Unset): Default: newest, biggest and longest first; names and
            kinds A to Z
        limit (int | Unset):  Default: 60.
        offset (int | Unset): Not with q Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListContentOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        q=q,
        kind=kind,
        status=status,
        source=source,
        tag=tag,
        added_by=added_by,
        used=used,
        template=template,
        sort=sort,
        order=order,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    kind: list[str] | None | Unset = UNSET,
    status: list[str] | None | Unset = UNSET,
    source: list[str] | None | Unset = UNSET,
    tag: list[str] | None | Unset = UNSET,
    added_by: list[str] | None | Unset = UNSET,
    used: ListContentUsed | Unset = UNSET,
    template: bool | Unset = UNSET,
    sort: ListContentSort | Unset = UNSET,
    order: ListContentOrder | Unset = UNSET,
    limit: int | Unset = 60,
    offset: int | Unset = 0,
) -> ErrorModel | ListContentOutputBody | None:
    """The organization's content library

     Newest first. With `q`, a search: by name, tags, description and the text content shows, and by
    meaning (images and text alike) once it's been processed. Everyone in the organization.

    Args:
        org (str): The organization's id
        q (str | Unset): Search
        kind (list[str] | None | Unset): Only these kinds: image, video, audio, rive, web, design,
            component, widget (repeat)
        status (list[str] | None | Unset): Only these: uploading, processing, ready, failed
            (repeat)
        source (list[str] | None | Unset): Only from: upload, url (imported from an address), web
            (pages), design (made in the editor), a stock catalog (pexels, pixabay, openverse) or
            canva (repeat)
        tag (list[str] | None | Unset): Only with any of these tags (repeat)
        added_by (list[str] | None | Unset): Only added by these people (user ids, repeat)
        used (ListContentUsed | Unset): Only what something uses (yes) or nothing does (no)
        template (bool | Unset): Only designs marked as templates
        sort (ListContentSort | Unset): Order by when it was added (default; with q, best match
            first unless sort is given), last changed, name, kind, file size or length
        order (ListContentOrder | Unset): Default: newest, biggest and longest first; names and
            kinds A to Z
        limit (int | Unset):  Default: 60.
        offset (int | Unset): Not with q Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListContentOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
        q=q,
        kind=kind,
        status=status,
        source=source,
        tag=tag,
        added_by=added_by,
        used=used,
        template=template,
        sort=sort,
        order=order,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    kind: list[str] | None | Unset = UNSET,
    status: list[str] | None | Unset = UNSET,
    source: list[str] | None | Unset = UNSET,
    tag: list[str] | None | Unset = UNSET,
    added_by: list[str] | None | Unset = UNSET,
    used: ListContentUsed | Unset = UNSET,
    template: bool | Unset = UNSET,
    sort: ListContentSort | Unset = UNSET,
    order: ListContentOrder | Unset = UNSET,
    limit: int | Unset = 60,
    offset: int | Unset = 0,
) -> Response[ErrorModel | ListContentOutputBody]:
    """The organization's content library

     Newest first. With `q`, a search: by name, tags, description and the text content shows, and by
    meaning (images and text alike) once it's been processed. Everyone in the organization.

    Args:
        org (str): The organization's id
        q (str | Unset): Search
        kind (list[str] | None | Unset): Only these kinds: image, video, audio, rive, web, design,
            component, widget (repeat)
        status (list[str] | None | Unset): Only these: uploading, processing, ready, failed
            (repeat)
        source (list[str] | None | Unset): Only from: upload, url (imported from an address), web
            (pages), design (made in the editor), a stock catalog (pexels, pixabay, openverse) or
            canva (repeat)
        tag (list[str] | None | Unset): Only with any of these tags (repeat)
        added_by (list[str] | None | Unset): Only added by these people (user ids, repeat)
        used (ListContentUsed | Unset): Only what something uses (yes) or nothing does (no)
        template (bool | Unset): Only designs marked as templates
        sort (ListContentSort | Unset): Order by when it was added (default; with q, best match
            first unless sort is given), last changed, name, kind, file size or length
        order (ListContentOrder | Unset): Default: newest, biggest and longest first; names and
            kinds A to Z
        limit (int | Unset):  Default: 60.
        offset (int | Unset): Not with q Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListContentOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        q=q,
        kind=kind,
        status=status,
        source=source,
        tag=tag,
        added_by=added_by,
        used=used,
        template=template,
        sort=sort,
        order=order,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    kind: list[str] | None | Unset = UNSET,
    status: list[str] | None | Unset = UNSET,
    source: list[str] | None | Unset = UNSET,
    tag: list[str] | None | Unset = UNSET,
    added_by: list[str] | None | Unset = UNSET,
    used: ListContentUsed | Unset = UNSET,
    template: bool | Unset = UNSET,
    sort: ListContentSort | Unset = UNSET,
    order: ListContentOrder | Unset = UNSET,
    limit: int | Unset = 60,
    offset: int | Unset = 0,
) -> ErrorModel | ListContentOutputBody | None:
    """The organization's content library

     Newest first. With `q`, a search: by name, tags, description and the text content shows, and by
    meaning (images and text alike) once it's been processed. Everyone in the organization.

    Args:
        org (str): The organization's id
        q (str | Unset): Search
        kind (list[str] | None | Unset): Only these kinds: image, video, audio, rive, web, design,
            component, widget (repeat)
        status (list[str] | None | Unset): Only these: uploading, processing, ready, failed
            (repeat)
        source (list[str] | None | Unset): Only from: upload, url (imported from an address), web
            (pages), design (made in the editor), a stock catalog (pexels, pixabay, openverse) or
            canva (repeat)
        tag (list[str] | None | Unset): Only with any of these tags (repeat)
        added_by (list[str] | None | Unset): Only added by these people (user ids, repeat)
        used (ListContentUsed | Unset): Only what something uses (yes) or nothing does (no)
        template (bool | Unset): Only designs marked as templates
        sort (ListContentSort | Unset): Order by when it was added (default; with q, best match
            first unless sort is given), last changed, name, kind, file size or length
        order (ListContentOrder | Unset): Default: newest, biggest and longest first; names and
            kinds A to Z
        limit (int | Unset):  Default: 60.
        offset (int | Unset): Not with q Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListContentOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            q=q,
            kind=kind,
            status=status,
            source=source,
            tag=tag,
            added_by=added_by,
            used=used,
            template=template,
            sort=sort,
            order=order,
            limit=limit,
            offset=offset,
        )
    ).parsed
