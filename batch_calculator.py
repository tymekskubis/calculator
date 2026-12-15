from calculator import add, subtract, multiply, divide

# dictionary holding the 4 possible calculator functions
OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,}

# helper function: cleans inputs and checks for
def _parse_number(text):
    # strip the input from whitespace
    cleaned = text.strip()
    # checks if string is empty ("")
    if not cleaned:
        return None
    # checks if input can be converted into float
    try:
        value = float(cleaned)
    except ValueError:
        return None
    # if no errors detected, return the cleaned input as float
    return value
  # None refers to error detected


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    # strip operator input from whitespace
    op = operation.strip()
    # check dictionary; if the input does not match existing functions
    # throw UNKNOWN_OPERATION error
    if op not in OPERATIONS:
        return ("ERROR", "", "UNKNOWN_OPERATION")
    
    # clean up the operands using helper function
    a_val = _parse_number(a_text)
    b_val = _parse_number(b_text)
    
    # check if operands are non-numerical or missing
    # throw INVALID_NUMBER error if they are
    if a_val is None or b_val is None:
        return ("ERROR", "", "INVALID_NUMBER")

    # check if any operands are zero when the operator is divide
    # throw DIVISION_BY_ZERO error is this is the case
    if op == "divide" and a_val == 0 or b_val == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")
    
    # check operator with the possible functions held in dictionary
    func = OPERATIONS[op]
    
    # use the correct function with the two operands
    result = func(a_val, b_val)
    
    # return the calculated result (no errors)
    return ("OK", result, "")
