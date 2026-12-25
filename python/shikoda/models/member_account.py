from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.member_account_sign_in_type_0_item import MemberAccountSignInType0Item
from ..models.member_account_two_factor_type_0_item import MemberAccountTwoFactorType0Item
from ..types import UNSET, Unset

T = TypeVar("T", bound="MemberAccount")


@_attrs_define
class MemberAccount:
    """
    Attributes:
        sign_in (list[MemberAccountSignInType0Item] | None): Ways they sign in: Google, Microsoft, single sign-on (an
            organization's own provider), email and password
        two_factor (list[MemberAccountTwoFactorType0Item] | None): Their second steps; empty when two-step verification
            is off
        last_seen_at (datetime.datetime | Unset): When they last used Shikoda (to within a few minutes)
    """

    sign_in: list[MemberAccountSignInType0Item] | None
    two_factor: list[MemberAccountTwoFactorType0Item] | None
    last_seen_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        sign_in: list[str] | None
        if isinstance(self.sign_in, list):
            sign_in = []
            for sign_in_type_0_item_data in self.sign_in:
                sign_in_type_0_item = sign_in_type_0_item_data.value
                sign_in.append(sign_in_type_0_item)

        else:
            sign_in = self.sign_in

        two_factor: list[str] | None
        if isinstance(self.two_factor, list):
            two_factor = []
            for two_factor_type_0_item_data in self.two_factor:
                two_factor_type_0_item = two_factor_type_0_item_data.value
                two_factor.append(two_factor_type_0_item)

        else:
            two_factor = self.two_factor

        last_seen_at: str | Unset = UNSET
        if not isinstance(self.last_seen_at, Unset):
            last_seen_at = self.last_seen_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sign_in": sign_in,
                "two_factor": two_factor,
            }
        )
        if last_seen_at is not UNSET:
            field_dict["last_seen_at"] = last_seen_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_sign_in(data: object) -> list[MemberAccountSignInType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sign_in_type_0 = []
                _sign_in_type_0 = data
                for sign_in_type_0_item_data in _sign_in_type_0:
                    sign_in_type_0_item = MemberAccountSignInType0Item(sign_in_type_0_item_data)

                    sign_in_type_0.append(sign_in_type_0_item)

                return sign_in_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MemberAccountSignInType0Item] | None, data)

        sign_in = _parse_sign_in(d.pop("sign_in"))

        def _parse_two_factor(data: object) -> list[MemberAccountTwoFactorType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                two_factor_type_0 = []
                _two_factor_type_0 = data
                for two_factor_type_0_item_data in _two_factor_type_0:
                    two_factor_type_0_item = MemberAccountTwoFactorType0Item(two_factor_type_0_item_data)

                    two_factor_type_0.append(two_factor_type_0_item)

                return two_factor_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MemberAccountTwoFactorType0Item] | None, data)

        two_factor = _parse_two_factor(d.pop("two_factor"))

        _last_seen_at = d.pop("last_seen_at", UNSET)
        last_seen_at: datetime.datetime | Unset
        if isinstance(_last_seen_at, Unset):
            last_seen_at = UNSET
        else:
            last_seen_at = datetime.datetime.fromisoformat(_last_seen_at)

        member_account = cls(
            sign_in=sign_in,
            two_factor=two_factor,
            last_seen_at=last_seen_at,
        )

        return member_account
