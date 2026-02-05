from ai_trans.engine import list_engines


def test_list_engines():
    engines = list_engines()
    assert "openai" in engines
    assert "google" in engines
    assert "google_web" in engines
    assert "tencent" in engines
