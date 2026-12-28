from ghostcompanion.importer_runner import run_importers


def _failing_importer() -> None:
    raise RuntimeError("broker is down")


def should_run_the_importers_after_a_failed_one():
    ran = []

    run_importers({"Tastytrade": _failing_importer, "IBKR": lambda: ran.append("IBKR")})

    assert ran == ["IBKR"]


def should_name_and_log_only_the_failed_importers(caplog):
    failed = run_importers({"Tastytrade": _failing_importer, "IBKR": lambda: None})

    assert failed == ["Tastytrade"]
    assert "Tastytrade import failed" in caplog.text
    assert "broker is down" in caplog.text
