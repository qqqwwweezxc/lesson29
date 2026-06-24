from event_bus import EventBus
from listeners import LogerService, EmailSender, AnalyticsService
from order_service import OrderService
from notification_service import NotificationService
from analytics_service import AnalyticsService
from event_queue import EventQueue


event_bus = EventBus()
"""Первая часть 3 події та 3 listener-и"""
# logger = LogerService()
# email_sender = EmailSender()
# analytics_service = AnalyticsService()
#
# event_bus.subscribe("order.*", logger.log)
# event_bus.subscribe("order.*", email_sender.send)
# event_bus.subscribe("order.*", analytics_service.track)
#
# event_bus.emit("order.created", {"id": 1})
# event_bus.emit("order.paid", {"id": 2})
# event_bus.emit("order.shipped", {"id": 3})
"""Вторая часть Міні-симуляція інтернет-магазину"""
# order_service = OrderService(event_bus)
# notification_service = NotificationService(event_bus)
# analytics_service = AnalyticsService(event_bus)
#
# order_created = {
#     "id": 1,
#     "type": "order.created",
#     "customer": "Maksym"
#          }
#
# order_paid = {
#     "id": 1,
#     "type": "order.paid",
#     "customer": "Maksym"
#          }
#
# order_service.create_order(order_created)
# order_service.pay_order(order_paid)
# notification_service.create_order(order_created)
# analytics_service.track(order_created)
# analytics_service.track(order_paid)
"""Третья часть оброблення подій через queue.Queue"""
bus = EventQueue()

order_service = OrderService(bus)
notification_service = NotificationService(bus)
analytics_service = AnalyticsService(bus)
logger = LogerService()


bus.subscribe("order.created", notification_service.create_order)
bus.subscribe("order.paid", notification_service.pay_order)

bus.subscribe("order.*", analytics_service.track)
bus.subscribe("order.*", logger.log)

bus.start_worker()

order_service.create_order({
    "id": 1,
    "customer": "Maksym",
})

order_service.pay_order({
    "id": 1,
    "customer": "Maksym",
})

bus.q.join()
"""Четвертая часть Зробити Event Replay (перезапуск подій)"""
print("\n=== REPLAY ===")
bus.replay_from_file("events.log")

bus.q.join()