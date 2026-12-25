from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_content_input_body_kind import CreateContentInputBodyKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.file_struct import FileStruct


T = TypeVar("T", bound="CreateContentInputBody")


@_attrs_define
class CreateContentInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        file (FileStruct | Unset):
        kind (CreateContentInputBodyKind | Unset): With url: what it is (default web; document: a PDF)
        name (str | Unset): Default: the file's name, or the page's title
        url (str | Unset):
    """

    schema: str | Unset = UNSET
    file: FileStruct | Unset = UNSET
    kind: CreateContentInputBodyKind | Unset = UNSET
    name: str | Unset = UNSET
    url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        file: dict[str, Any] | Unset = UNSET
        if not isinstance(self.file, Unset):
            file = self.file.to_dict()

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        name = self.name

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if file is not UNSET:
            field_dict["file"] = file
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_struct import FileStruct  # noqa: PLC0415

        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        _file = d.pop("file", UNSET)
        file: FileStruct | Unset
        if isinstance(_file, Unset):
            file = UNSET
        else:
            file = FileStruct.from_dict(_file)

        _kind = d.pop("kind", UNSET)
        kind: CreateContentInputBodyKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = CreateContentInputBodyKind(_kind)

        name = d.pop("name", UNSET)

        url = d.pop("url", UNSET)

        create_content_input_body = cls(
            schema=schema,
            file=file,
            kind=kind,
            name=name,
            url=url,
        )

        return create_content_input_body
