import signal
import threading
import time
from collections.abc import Callable
from dataclasses import dataclass, field

from phantom_core.logging_setup import configure_logging


def parse_interval(value: str) -> int:
    value = value.strip().lower()
    multipliers = {"s": 1, "m": 60, "h": 3600}
    if not value:
        raise ValueError("interval must not be empty")
    unit = value[-1]
    if unit not in multipliers:
        raise ValueError(f"unsupported interval unit: {unit!r}")
    number = int(value[:-1])
    if number <= 0:
        raise ValueError("interval must be positive")
    return number * multipliers[unit]


@dataclass
class ScheduledTask:
    fn: Callable[[], None]
    interval: int
    last_run: float = field(default=0.0)


class Scheduler:
    def __init__(self, log_level: str = "INFO"):
        self._tasks: list[ScheduledTask] = []
        self._stop_event = threading.Event()
        self._log = configure_logging(log_level)

    def task(self, interval: int):
        def decorator(fn):
            self.register(fn, interval)
            return fn

        return decorator

    def register(self, fn: Callable[[], None], interval: int) -> None:
        if interval <= 0:
            raise ValueError("interval must be positive")
        self._tasks.append(ScheduledTask(fn=fn, interval=interval))
        self._log.info("registered task", extra={"task": fn.__name__, "interval": interval})

    def stop(self) -> None:
        self._stop_event.set()

    def run(self) -> None:
        signal.signal(signal.SIGTERM, lambda *_: self.stop())
        signal.signal(signal.SIGINT, lambda *_: self.stop())
        self._log.info("scheduler started", extra={"tasks": len(self._tasks)})
        try:
            while not self._stop_event.is_set():
                now = time.monotonic()
                for t in self._tasks:
                    if now - t.last_run >= t.interval:
                        t.last_run = now
                        try:
                            t.fn()
                        except Exception:  # noqa: BLE001 - task isolation by design
                            self._log.exception("task failed", extra={"task": t.fn.__name__})
                self._stop_event.wait(timeout=0.5)
        finally:
            self._log.info("scheduler stopped")
