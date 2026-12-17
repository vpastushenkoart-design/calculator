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
