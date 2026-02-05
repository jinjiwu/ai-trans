from ai_trans.config import default_config


def test_default_config_has_sections():
    cfg = default_config()
    assert "engine" in cfg
    assert "openai" in cfg
    assert "google" in cfg
    assert "tencent" in cfg
    assert "output" in cfg
