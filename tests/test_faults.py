import pytest
from fastapi.testclient import TestClient

from app import faults
from app.main import app

client = TestClient(app)


@pytest.mark.parametrize(
    ("fault", "path", "statuses"),
    [
        ("", "/hello/a", [200] * 5),
        ("errors", "/hello/a", [200] * 4 + [500]),
        ("business", "/hello/a", [404] * 5),
        ("unready", "/readyz", [503] * 5),
        ("unready", "/livez", [200] * 5),
    ],
)
def test_faults(monkeypatch, fault, path, statuses):
    monkeypatch.setattr(faults, "FAULT", fault)
    assert sorted(client.get(path).status_code for _ in range(5)) == statuses


@pytest.mark.parametrize(
    ("fault", "path"), [("late-errors", "/hello/Ada"), ("late-down", "/readyz")]
)
def test_a_late_fault_waits_until_the_release_is_done(monkeypatch, fault, path):
    monkeypatch.setattr(faults, "FAULT", fault)
    assert client.get(path).status_code == 200
    monkeypatch.setattr(faults, "_started", faults._started - faults.LATE - 1)
    assert client.get(path).status_code >= 500
