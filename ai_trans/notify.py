from __future__ import annotations

from plyer import notification


def send_notification(title: str, message: str) -> None:
    notification.notify(title=title, message=message, app_name="ai-trans")
