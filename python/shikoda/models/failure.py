from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.failure_step import FailureStep
from ..types import UNSET, Unset

T = TypeVar("T", bound="Failure")


@_attrs_define
class Failure:
    """
    Attributes:
        at (datetime.datetime):
        step (FailureStep): connection: no linked Canva account; token: renewing its access; get: reading the design;
            export: exporting it; download: fetching the export
        account (str | Unset): The Canva account Shikoda asked as (its display name)
        code (str | Unset): Canva's error code
        message (str | Unset): Canva's message, or what went wrong
        retry_at (datetime.datetime | Unset):
        status (int | Unset): Canva's HTTP status
    """

    at: datetime.datetime
    step: FailureStep
    account: str | Unset = UNSET
    code: str | Unset = UNSET
    message: str | Unset = UNSET
    retry_at: datetime.datetime | Unset = UNSET
    status: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        step = self.step.value

        account = self.account

        code = self.code

        message = self.message

        retry_at: str | Unset = UNSET
        if not isinstance(self.retry_at, Unset):
            retry_at = self.retry_at.isoformat()

        status = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "at": at,
                "step": step,
            }
        )
        if account is not UNSET:
            field_dict["account"] = account
        if code is not UNSET:
            field_dict["code"] = code
        if message is not UNSET:
            field_dict["message"] = message
        if retry_at is not UNSET:
            field_dict["retry_at"] = retry_at
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))

        step = FailureStep(d.pop("step"))

        account = d.pop("account", UNSET)

        code = d.pop("code", UNSET)

        message = d.pop("message", UNSET)

        _retry_at = d.pop("retry_at", UNSET)
        retry_at: datetime.datetime | Unset
        if isinstance(_retry_at, Unset):
            retry_at = UNSET
        else:
            retry_at = datetime.datetime.fromisoformat(_retry_at)

        status = d.pop("status", UNSET)

        failure = cls(
            at=at,
            step=step,
            account=account,
            code=code,
            message=message,
            retry_at=retry_at,
            status=status,
        )

        return failure
