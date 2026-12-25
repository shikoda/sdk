from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.design_output_body import DesignOutputBody
from ...models.error_model import ErrorModel
from ...models.update_design_input_body import UpdateDesignInputBody
from ...types import Response


def _get_kwargs(
    org: str,
    content_id: UUID,
    *,
    body: UpdateDesignInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/organizations/{org}/content/{content_id}/design".format(
            org=quote(str(org), safe=""),
            content_id=quote(str(content_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DesignOutputBody | ErrorModel:
    if response.status_code == 200:
        response_200 = DesignOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DesignOutputBody | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    content_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateDesignInputBody,
) -> Response[DesignOutputBody | ErrorModel]:
    """Save a design

     Replaces the document; saved as the next version (nothing reaches screens until it's deployed or a
    playlist pins it). With base_version, 409 when someone saved a newer one since. Needs content.write.

    Args:
        org (str): The organization's id
        content_id (UUID):
        body (UpdateDesignInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesignOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        content_id=content_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    content_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateDesignInputBody,
) -> DesignOutputBody | ErrorModel | None:
    """Save a design

     Replaces the document; saved as the next version (nothing reaches screens until it's deployed or a
    playlist pins it). With base_version, 409 when someone saved a newer one since. Needs content.write.

    Args:
        org (str): The organization's id
        content_id (UUID):
        body (UpdateDesignInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesignOutputBody | ErrorModel
    """

    return sync_detailed(
        org=org,
        content_id=content_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    content_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateDesignInputBody,
) -> Response[DesignOutputBody | ErrorModel]:
    """Save a design

     Replaces the document; saved as the next version (nothing reaches screens until it's deployed or a
    playlist pins it). With base_version, 409 when someone saved a newer one since. Needs content.write.

    Args:
        org (str): The organization's id
        content_id (UUID):
        body (UpdateDesignInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesignOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        content_id=content_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    content_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateDesignInputBody,
) -> DesignOutputBody | ErrorModel | None:
    """Save a design

     Replaces the document; saved as the next version (nothing reaches screens until it's deployed or a
    playlist pins it). With base_version, 409 when someone saved a newer one since. Needs content.write.

    Args:
        org (str): The organization's id
        content_id (UUID):
        body (UpdateDesignInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesignOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            content_id=content_id,
            client=client,
            body=body,
        )
    ).parsed
