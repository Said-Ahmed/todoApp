import datetime
from dataclasses import dataclass
from typing import Self

from domain.common.entity import BaseEntity
from domain.user.vo import UserId


@dataclass
class User(BaseEntity):
    id: UserId
    name: str
    email: str
    created_at: datetime.datetime

    @classmethod
    def create(cls, name: str, email: str, created_at: datetime.datetime) -> Self:
        return cls(UserId(), name=name, email=email, created_at=created_at)