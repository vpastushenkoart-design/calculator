from batch_calculator import process_calculation

def test_batch_add():
	result = process_calculation("add", "5", "4")
	assert result == ("OK", 9, "") 
