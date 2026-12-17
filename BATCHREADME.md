# Batch Processing for Existing Calculator Project
An extension of the Calculator Project developed in the scheduled labs 
during the Michaelmas Term.

# Expected Behaviours
The user will be able to process files using the extension and the existing
calculator. An CSV input file will be read, the required calculator functions
will be called and, if the inputs are valid, a result will be produced.

# Acknowledgement of Existing Files
calculator.py, check.sh, Dockerfile, exam.uraz, keep-demo.log, math_exam.py, 
README.md, REQUIREMENTS.md, requirements-dev.txt, run.sh, test_calculator.py

# Acknowledgement of Supplied Files
batch_calculator.py, batch_runner.py, EVIDENCE.md, data/

# Specification for process_calculation()

The function must:

- Trim whitespace from the operator and operands
- convert operands into floats for operation to take place
- go through "error checks" in this specific order: UNKNOWN_OPERATION,
  INVALID_NUMBER, DIVISION_BY_ZERO
- return first applicable error if an error is encountered during the error
  check
  
# Prerequisites
- git
- bash
- python3
- pytest

# Set-up Instructions
- Activate virtual environment
source /opt/python-venv/sccm-4910/bin/activate

- Install dependencies (if not already present)
python3 -m pip install -r requirements-dev.txt

- Ensure check script is executable
chmod +x scripts/check.sh

- Enable pre-commit hook by transferring it to .git folder; allow execution 
cp hooks/pre-commit .git/hooks/pre-commit
chmod +x hooks/pre-commit .git/hooks/pre-commit