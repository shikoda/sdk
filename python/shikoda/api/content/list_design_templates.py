from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_templates_output_body import ListTemplatesOutputBody
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/design-templates",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | ListTemplatesOutputBody:
    if response.status_code == 200:
        response_200 = ListTemplatesOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | ListTemplatesOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | ListTemplatesOutputBody]:
    """List design templates

     Shikoda's ready-made designs, the same for every organization. Start a design from one with create-
    design and its name as template: the design is a copy, which then never changes by itself. Their
    pictures are Shikoda's: image layers with contentId shikoda/<name> (pictures gives each one's
    address), which any design may show. An organization's own templates are its designs marked as
    templates (list-content with template=true).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListTemplatesOutputBody]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ErrorModel | ListTemplatesOutputBody | None:
    """List design templates

     Shikoda's ready-made designs, the same for every organization. Start a design from one with create-
    design and its name as template: the design is a copy, which then never changes by itself. Their
    pictures are Shikoda's: image layers with contentId shikoda/<name> (pictures gives each one's
    address), which any design may show. An organization's own templates are its designs marked as
    templates (list-content with template=true).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListTemplatesOutputBody
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | ListTemplatesOutputBody]:
    """List design templates

     Shikoda's ready-made designs, the same for every organization. Start a design from one with create-
    design and its name as template: the design is a copy, which then never changes by itself. Their
    pictures are Shikoda's: image layers with contentId shikoda/<name> (pictures gives each one's
    address), which any design may show. An organization's own templates are its designs marked as
    templates (list-content with template=true).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListTemplatesOutputBody]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ErrorModel | ListTemplatesOutputBody | None:
    """List design templates

     Shikoda's ready-made designs, the same for every organization. Start a design from one with create-
    design and its name as template: the design is a copy, which then never changes by itself. Their
    pictures are Shikoda's: image layers with contentId shikoda/<name> (pictures gives each one's
    address), which any design may show. An organization's own templates are its designs marked as
    templates (list-content with template=true).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListTemplatesOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
