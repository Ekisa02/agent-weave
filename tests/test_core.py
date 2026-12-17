from agent_weave.core import health_check


def test_health_check_is_healthy():
    report = health_check()
    assert report.status == "ok"
    assert report.service == "agent-weave"
