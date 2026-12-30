from contextvars import ContextVar
from threading import Lock


class TicketCreationPermission:

    def __init__(self, authorized: bool = False):

        self._authorized = authorized
        self._lock = Lock()

    def consume(self) -> bool:

        with self._lock:

            if not self._authorized:
                return False

            self._authorized = False

            return True


ticket_creation_authorized: ContextVar[
    TicketCreationPermission | None
] = ContextVar(
    "ticket_creation_authorized",
    default=None
)


def consume_ticket_creation_authorization() -> bool:

    permission = ticket_creation_authorized.get()

    if permission is None:
        return False

    return permission.consume()
