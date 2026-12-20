from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_84d9a0():
    raw = [" alpha ", "bravo\n", "  ", "quartz"]
    assert process_data(raw) == ["alpha", "bravo", "quartz"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
