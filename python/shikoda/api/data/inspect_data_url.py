from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.inspect_data_url_input_body import InspectDataURLInputBody
from ...models.inspect_data_url_output_body import InspectDataURLOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: InspectDataURLInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/data-sources/inspect".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | InspectDataURLOutputBody:
    if response.status_code == 200:
        response_200 = InspectDataURLOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | InspectDataURLOutputBody]:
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
    body: InspectDataURLInputBody,
) -> Response[ErrorModel | InspectDataURLOutputBody]:
    """Read an address as a data source would

     Fetches it once without keeping anything: the format found, where rows are in a JSON document
    (rows_paths, biggest first), the columns and the first rows. 422 when it can't be read. Needs
    content.write.

    Args:
        org (str): The organization's id
        body (InspectDataURLInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | InspectDataURLOutputBody]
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
    body: InspectDataURLInputBody,
) -> ErrorModel | InspectDataURLOutputBody | None:
    """Read an address as a data source would

     Fetches it once without keeping anything: the format found, where rows are in a JSON document
    (rows_paths, biggest first), the columns and the first rows. 422 when it can't be read. Needs
    content.write.

    Args:
        org (str): The organization's id
        body (InspectDataURLInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | InspectDataURLOutputBody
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
    body: InspectDataURLInputBody,
) -> Response[ErrorModel | InspectDataURLOutputBody]:
    """Read an address as a data source would

     Fetches it once without keeping anything: the format found, where rows are in a JSON document
    (rows_paths, biggest first), the columns and the first rows. 422 when it can't be read. Needs
    content.write.

    Args:
        org (str): The organization's id
        body (InspectDataURLInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | InspectDataURLOutputBody]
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
    body: InspectDataURLInputBody,
) -> ErrorModel | InspectDataURLOutputBody | None:
    """Read an address as a data source would

     Fetches it once without keeping anything: the format found, where rows are in a JSON document
    (rows_paths, biggest first), the columns and the first rows. 422 when it can't be read. Needs
    content.write.

    Args:
        org (str): The organization's id
        body (InspectDataURLInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | InspectDataURLOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
