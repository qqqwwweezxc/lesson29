from collections import defaultdict
from typing import Callable
import logging


logger = logging.getLogger("event_bus")


class EventBus:
    def __init__(self):
        self.listeners = []

    def subscribe(self, pattern: str, callback: Callable[[dict], None]):
        logger.info(f"Subscribed to: {pattern} -> {callback.__name__}")
        self.listeners.append((pattern, callback))

    def unsubscribe(self, pattern: str, callback: Callable[[dict], None]):
        self.listeners = [
            (p, c) for (p, c) in self.listeners
            if not (p == pattern and c == callback)
        ]

    def emit(self, event_name: str, payload: dict):
        logger.info(
            f"Emit event: {event_name}")
        payload = dict(payload)
        payload["type"] = event_name

        for pattern, callback in self.listeners:
            if self._match(pattern, event_name):
                try:
                    logger.info(
                        f"Handle: {pattern} -> {callback.__name__}"
                    )

                    callback(payload)

                except Exception as e:
                    logger.error(
                        f"Handle failed: {pattern} -> {callback.__name__}",
                        exc_info=True
                    )
    def _match(self, pattern: str, event_name: str) -> bool:
        if pattern == "*":
            return True

        if pattern.endswith(".*"):
            prefix = pattern[:-2]
            return event_name.startswith(prefix + ".")

        return pattern == event_name