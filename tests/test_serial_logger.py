from scripts.serial_logger import is_data_line


def test_valid_data_line():
    assert is_data_line("17617,1,50,0.00,0.00,0.00") is True

def test_invalid_data_line():
    assert is_data_line("t_ms,pin,n,raw_mean,mv_mean,mv_std") is False