from ai_trans import notify


def test_send_notification_calls_backend(monkeypatch):
    called = {}

    def fake_notify(**kwargs):
        called.update(kwargs)

    monkeypatch.setattr(notify.notification, "notify", fake_notify)
    notify.send_notification("title", "message")

    assert called["title"] == "title"
    assert called["message"] == "message"
