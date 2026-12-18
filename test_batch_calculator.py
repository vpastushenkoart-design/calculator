from batch_calculator import process_calculation

def test_batch_add():
	result = process_calculation("add", "5", "4")
	assert result == ("OK", 9, "") 
def test_batch_subtract():
	result = process_calculation("subtract", "10", "5")
	assert result == ("OK", 5, "")
def test_batch_divide():
	result = process_calculation("divide", "10", "5")
	assert result == ("OK", 2, "")
def test_batch_multiply():
	result = process_calculation("multiply", "3", "4")
	assert result == ("OK", 12, "")
def test_batch_zero_divide():
	result = process_calculation("divide", "6", "0")
	assert result == ("ERROR", "", "DIVISION_BY_ZERO")
def test_negative_numbers():
	result = process_calculation("add", "-3", "0")
	assert result == ("OK", -3, "")
def test_decimal_numbers():
	result = process_calculation("subtract", "3.5", "5.63")
	assert result == ("OK", -2.13, "")
def test_whitespace():
	result = process_calculation("add", " 3", "  6 ")
	assert result == ("OK", 9, "")
def test_unknown_operation():
	result = process_calculation("ff", "3", "3")
	assert result == ("ERROR", "", "UNKNOWN_OPERATION")
def test_invalid_number():
	result = process_calculation("add", "4", "-")
	assert result == ("ERROR", "", "INVALID_NUMBER")
def test_empty_number():
	result = process_calculation("add", " ", "4")
	assert result == ("ERROR", "", "INVALID_NUMBER")
def test_operation_priority():
	result = process_calculation("ff", "f", "4")
	assert result == ("ERROR", "", "UNKNOWN_OPERATION")
def test_priority_number():
	result = process_calculation("divide", "f", "0")
	assert result == ("ERROR", "", "INVALID_NUMBER")
