import datetime
import uuid
from dataclasses import dataclass, field
from enum import StrEnum
from uuid import UUID

from domain.task.error import DueDateError


@dataclass(frozen=True)
class TaskId:
    id: UUID = field(default_factory=uuid.uuid4)


@dataclass(frozen=True)
class DueDate:
    date: datetime.datetime

    def __post_init__(self):
        current_date = datetime.date.today()
        if self.date < current_date:
            raise DueDateError(message='Due date can not be less than current date')


class TaskStatus(StrEnum):
    NEW = "new"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"