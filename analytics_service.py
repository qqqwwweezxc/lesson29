class AnalyticsService:
    def __init__(self, event_bus):
        self.orders_created = 0
        self.orders_paid = 0

    def track(self, event: dict):
        event_type = event["type"]

        if event_type == "order.created":
            self.orders_created += 1

        elif event_type == "order.paid":
            self.orders_paid += 1

        self._report()

    def _report(self):
        print("Analytics Report...")
        print(f"Orders created: {self.orders_created}, Orders paid: {self.orders_paid}")