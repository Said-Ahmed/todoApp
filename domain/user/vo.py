import uuid
from dataclasses import dataclass, field
from uuid import UUID


@dataclass(frozen=True)
class UserId:
    id: UUID = field(default_factory=uuid.uuid4)