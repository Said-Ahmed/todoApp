from domain.common.error import DomainError


class DueDateError(DomainError):
    pass


class InvalidStatusTransitionError(DomainError):
    def __init__(self, old_status: str, new_status: str) -> None:
        self.message = f"Can't change status {old_status} to {new_status}"


class CanNotModifyDeletedTask(DomainError):
    def __init__(self):
        self.message = "Cannot modify deleted task"