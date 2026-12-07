"""Clock: where "now" comes from, so tests can fix the time."""

import abc
import datetime


class Clock(abc.ABC):
    @abc.abstractmethod
    def now(self) -> datetime.datetime:
        ...


class SystemClock(Clock):
    def now(self) -> datetime.datetime:
        return datetime.datetime.now().astimezone()
