from event_agent import __version__
from event_agent.main import main


def test_version_is_set():
    assert __version__


def test_main_runs(capsys):
    assert main() == 0
    assert "event-agent" in capsys.readouterr().out
