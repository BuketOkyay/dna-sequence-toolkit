import pytest

from fetch_sequence import get_email


def test_get_email_reads_environment_variable(monkeypatch):
    monkeypatch.setenv("NCBI_EMAIL", "test@example.com")
    assert get_email() == "test@example.com"


def test_get_email_exits_when_missing(monkeypatch, capsys):
    monkeypatch.delenv("NCBI_EMAIL", raising=False)
    with pytest.raises(SystemExit) as exc:
        get_email()
    assert exc.value.code == 1
    assert "NCBI_EMAIL" in capsys.readouterr().out
