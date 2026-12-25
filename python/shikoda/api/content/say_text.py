from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.say_text_input_body import SayTextInputBody
from ...models.say_text_output_body import SayTextOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: SayTextInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/speech".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | SayTextOutputBody:
    if response.status_code == 200:
        response_200 = SayTextOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | SayTextOutputBody]:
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
    body: SayTextInputBody,
) -> Response[ErrorModel | SayTextOutputBody]:
    """Say a text

     A voice saying a text, as a speak step does on screens: the address of an MP3 to listen to. The same
    text in the same voice is the same file. Everyone in the organization; 30 a minute.

    Args:
        org (str): The organization's id
        body (SayTextInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SayTextOutputBody]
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
    body: SayTextInputBody,
) -> ErrorModel | SayTextOutputBody | None:
    """Say a text

     A voice saying a text, as a speak step does on screens: the address of an MP3 to listen to. The same
    text in the same voice is the same file. Everyone in the organization; 30 a minute.

    Args:
        org (str): The organization's id
        body (SayTextInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SayTextOutputBody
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
    body: SayTextInputBody,
) -> Response[ErrorModel | SayTextOutputBody]:
    """Say a text

     A voice saying a text, as a speak step does on screens: the address of an MP3 to listen to. The same
    text in the same voice is the same file. Everyone in the organization; 30 a minute.

    Args:
        org (str): The organization's id
        body (SayTextInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SayTextOutputBody]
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
    body: SayTextInputBody,
) -> ErrorModel | SayTextOutputBody | None:
    """Say a text

     A voice saying a text, as a speak step does on screens: the address of an MP3 to listen to. The same
    text in the same voice is the same file. Everyone in the organization; 30 a minute.

    Args:
        org (str): The organization's id
        body (SayTextInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SayTextOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
