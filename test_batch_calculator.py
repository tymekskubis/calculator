from batch_calculator import process_calculation

# ADDITION TESTS
def test_batch_addition_negative():
        status, result, error_code = process_calculation("add", "-4", "6")
        assert status == "OK"
        assert result == 2
        assert error_code == ""

def test_batch_addition_decimal():
        status, result, error_code = process_calculation("add", "4.5", "6.25")
        assert status == "OK"
        assert result == 10.75
        assert error_code == ""

def test_batch_addition():
        status, result, error_code = process_calculation("add", "40", "60")
        assert status == "OK"
        assert result == 100
        assert error_code == ""

# SUBTRACTION TESTS
def test_batch_subtraction_negative():
        status, result, error_code = process_calculation("subtract", "-4", "6")
        assert status == "OK"
        assert result == -10
        assert error_code == ""

def test_batch_subtraction_decimal():
        status, result, error_code = process_calculation("subtract", "6.25", "4.5")
        assert status == "OK"
        assert result == 1.75
        assert error_code == ""

def test_batch_subtraction():
        status, result, error_code = process_calculation("subtract", "40", "60")
        assert status == "OK"
        assert result == -20
        assert error_code == ""

# DIVISION
def test_batch_division_negative():
        status, result, error_code = process_calculation("divide", "-6", "3")
        assert status == "OK"
        assert result == -2
        assert error_code == ""

def test_batch_division_decimal():
        status, result, error_code = process_calculation("divide", "13.5", "6.75")
        assert status == "OK"
        assert result == 2
        assert error_code == ""

def test_batch_division():
        status, result, error_code = process_calculation("divide", "60", "20")
        assert status == "OK"
        assert result == 3
        assert error_code == ""

# MULTIPLICATION TESTS
def test_batch_multiplication_negative():
        status, result, error_code = process_calculation("multiply", "-4", "6")
        assert status == "OK"
        assert result == -24
        assert error_code == ""

def test_batch_multiplication_decimal():
        status, result, error_code = process_calculation("multiply", "4.5", "6.5")
        assert status == "OK"
        assert result == 29.25
        assert error_code == ""

def test_batch_multiplication():
        status, result, error_code = process_calculation("multiply", "40", "60")
        assert status == "OK"
        assert result == 2400
        assert error_code == ""

###
# INVALID INPUT TESTS
###
def test_batch_division_by_zero():
        status, result, error_code = process_calculation("divide", "40", "0")
        assert status == "ERROR"
        assert result == ""
        assert error_code == "DIVISION_BY_ZERO"

def test_batch_unknown_operator():
        status, result, error_code = process_calculation("power", "40", "60")
        assert status == "ERROR"
        assert result == ""
        assert error_code == "UNKNOWN_OPERATION"

def test_batch_invalid_number_empty():
        status, result, error_code = process_calculation("add", "40", "")
        assert status == "ERROR"
        assert result == ""
        assert error_code == "INVALID_NUMBER"

def test_batch_invalid_number_word():
        status, result, error_code = process_calculation("add", "40", "twenty")
        assert status == "ERROR"
        assert result == ""
        assert error_code == "INVALID_NUMBER"
