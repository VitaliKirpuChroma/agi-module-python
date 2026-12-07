from typing import Any, Dict

from ..clock import Clock
from ..tool import Tool


class GetTime(Tool):
    name = "get_time"
    description = "The date and time on this PC, and the time zone."
    input_schema = {"type": "object", "properties": {}}
    read_only = True

    def __init__(self, clock: Clock):
        self._clock = clock

    def call(self, args: Dict[str, Any]) -> str:
        now = self._clock.now()
        return f"{now:%A %d %B %Y, %H:%M} ({now.tzname()})"
