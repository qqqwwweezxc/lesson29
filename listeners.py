import json


class LogerService:
    def log(self, event):
        if event.get("_replay"):
            return

        with open("events.log", "a", encoding="utf-8") as file:
            json.dump(event, file)
            file.write("\n")


class EmailSender:
    def send(self, order):
        print(f"[EMAIL] Notification about order #{order['id']}")


class AnalyticsService:
    def track(self, order):
        print(f"[ANALYTICS] Order #{order['id']} counted")

