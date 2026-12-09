"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""
"""Return (status, result, error_code) for one calculation.

Inputs are strings. Trim whitespace and use the four imported lab functions.
Success: ("OK", numeric_result, "").
The error_code is empty on success because there is no error to report.
Error: ("ERROR", "", error_code).

Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
See the brief for the full contract. You may add small helper functions.
"""

from calculator import add, subtract, multiply, divide

def process_calculation(operation, a_text, b_text):
    status = ''
    result = ''
    error_code = ''
    a_text = float(a_text)
    b_text = float(b_text)
    if type(a_text) in (int, float) and type(b_text) in (int, float):
        if operation == 'add':
            status = 'OK'
            result = add(a_text,b_text)
        elif operation == 'subtract':
            status = 'OK'
            result = subtract(a_text,b_text)
        elif operation == 'multiply':
            status = 'OK'
            result = multiply(a_text,b_text)
        elif operation == 'divide':
            if b_text == 0:
                status = 'ERROR'
                error_code = 'DIVISION_BY_ZERO'
            else:
                status = 'OK'
                result = divide(a_text,b_text)
        else:
            status = 'ERROR'
            error_code = 'UNKNOWN_OPERATION'
    else:
        status = 'ERROR'
        error_code = 'INVALID_NUMBER'



    return(status, result, error_code)