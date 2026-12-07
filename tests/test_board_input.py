from core.board_input import parse_scan_line


def test_valid_line_gives_64_values():
    line = "0," + ",".join(["1650"] * 64)
    result = parse_scan_line(line)
    assert len(result) == 64


def test_empty_line_returns_none():
    assert parse_scan_line("") is None


def test_too_few_fields_returns_none():
    assert parse_scan_line("0,1650,1650") is None


def test_not_a_number_returns_none():
    line = "0," + ",".join(["1650"] * 64)
    bad = line.replace("1650", "abc", 1)
    assert parse_scan_line(bad) is None