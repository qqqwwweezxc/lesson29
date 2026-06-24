import queue
import threading
import json


class EventQueue:
    def __init__(self):
        self.q = queue.Queue()
        self.handlers = {}

    def emit(self, event_name: str, payload: dict):
        payload = {
            **payload,
            "type": event_name
        }

        self.q.put((event_name, payload))

    def subscribe(self, event_name: str, handler):
        if event_name not in self.handlers:
            self.handlers[event_name] = []

        self.handlers[event_name].append(handler)

    def unsubscribe(self, event_name, handler):
        if event_name in self.handlers:
            self.handlers[event_name] = [
                h for h in self.handlers[event_name]
                if h != handler
            ]

    def _match(self, pattern: str, event_name: str):
        if pattern == "*":
            return True

        if pattern.endswith(".*"):
            prefix = pattern[:-2]
            return event_name.startswith(prefix + ".")

        return pattern == event_name

    def start_worker(self):
        def worker():
            while True:
                event_name, payload = self.q.get()

                try:
                    for pattern, handlers in self.handlers.items():

                        if self._match(pattern, event_name):

                            for handler in handlers:
                                try:
                                    handler(payload)

                                except Exception as e:
                                    print(
                                        f"[HANDLER ERROR] {handler.__name__}: {e}"
                                    )

                except Exception as e:
                    print(
                        f"[WORKER ERROR] {e}"
                    )

                finally:
                    self.q.task_done()

        thread = threading.Thread(
            target=worker,
            daemon=True
        )

        thread.start()

    def replay_from_file(self, filename):
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                event = json.loads(line)

                event["_replay"] = True

                self.emit(
                    event["type"],
                    event
                )