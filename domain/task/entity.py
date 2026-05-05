import datetime
from dataclasses import dataclass
from typing import Self

from domain.common.entity import BaseEntity
from domain.task.error import InvalidStatusTransitionError
from domain.task.vo import TaskId, DueDate, TaskStatus
from domain.user.vo import UserId


@dataclass
class Task(BaseEntity):
    id: TaskId
    user_id: UserId
    title: str
    description: str
    status: TaskStatus
    due_date: DueDate

    @classmethod
    def create(
            cls, title: str, description: str, status: TaskStatus, due_date: datetime.datetime
    ) -> Self:
        return cls(
            id=TaskId(),
            user_id=UserId(),
            title=title, description=description,
            status=status,
            due_date=DueDate(due_date)
        )

    def change_status(self, status: TaskStatus) -> None:
        if self.status == TaskStatus.NEW and status == TaskStatus.COMPLETED:
            raise InvalidStatusTransitionError(old_status=self.status, new_status=status)
        self.status = status

    def change_due_date(self, due_date: datetime.datetime) -> None:
        self.due_date = DueDate(due_date)

    def update(
            self):