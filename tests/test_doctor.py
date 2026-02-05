from ai_trans.doctor import run_doctor


def test_doctor_output_contains_paths():
    out = run_doctor()
    assert "Config:" in out
    assert "Log:" in out
