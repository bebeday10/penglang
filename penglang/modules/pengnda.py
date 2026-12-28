from dataclasses import dataclass
from typing import Any
from uuid import uuid4, UUID

from .pengdecorator import penguin_attribute_prohibit

@dataclass
class PenguinNondisclosureAgreement:
    __nda_content: str

    def __post_init__(self):
        self.__UUID = uuid4()

    def reveal(self, uuid_key: UUID):
        if uuid_key == self.__UUID:
            return self.__nda_content
        raise PermissionError("Unauthorized party.")

    @penguin_attribute_prohibit(["_PenguinNondisclosureAgreement__nda_content", "_PenguinNondisclosureAgreement__UUID"])
    def __getattribute__(self, name: str, /) -> Any:
        return super().__getattribute__(name)

