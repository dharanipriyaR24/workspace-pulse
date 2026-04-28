from pulse.checks import run_checks


def test_run_checks_succeeds_on_supported_python():
    r = run_checks()
    assert r.python_version
    assert r.platform_system
    assert r.ok is True
    assert "passed" in r.detail.lower()
