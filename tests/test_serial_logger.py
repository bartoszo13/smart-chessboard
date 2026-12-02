from scripts.serial_logger import is_data_line

def test_valid_line():
    assert is_data_line("17617,1,50,0.00,0.00,0.00") is True


def test_header_line():
    assert is_data_line("t_ms,pin,n,raw_mean,mv_mean,mv_std") is False


def test_empty_line():
    assert is_data_line("") is False


def test_too_few_fields():
    assert is_data_line("17617,1,50") is False


def test_too_many_fields():
    assert is_data_line("1,2,3,4,5,6,7") is False


def test_empty_field():
    assert is_data_line("17617,1,50,,0.00,0.00") is False


def test_junk_line():
    assert is_data_line("ESP-ROM:esp32s3-20210327") is False


def test_negative_and_decimal_values():
    assert is_data_line("100,1,50,-3.5,1650.25,2.1") is True