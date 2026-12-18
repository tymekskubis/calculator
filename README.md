# Calculator
A Python 3 calculator used from the Terminal, built step by step in SCCM4910.
## What it will do
Add, subtract, multiply and divide two numbers; display the result.
## How to run it
From Week 3: python3 calculator.py
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer
The program will loop after the calculation is performed to aid in debugging.

Python 3 is required.
run the script 'run.sh' using the command './run.sh'.
if you lack permission, run 'chmod +x run.sh' and run the command above again

Test Case
input 1: 6
input 2: *
input 3: 7
expected output: 42.0

To stop running the program, press Ctrl+C.
---

# the test dependency
for the quality gate to be passed, all 5 tests must pass; otherwise, fail.

# the SCCM4910 environment activation command
source /opt/python-venv/sccm-4910/bin/activate

# ./check.sh
this command runs the 5 tests. if it doesnt work use the command below and retry
chmod +x check.sh


# the expected five-test result
add 5 and 2 should return 7
divide 6 and 2 should return 3
subtract 6 and 2 should return 4
multiply 6 and 2 should return 12
negative add -6 and -2 should return -8

# how exit status is used.
0 means all tests passed
1 means some tests failed
5 means no tests were collected
other numerical codes point to a setup or tool error 

#-------------------------------------------------------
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
  
# Release Notes
*General Summary*
batch_calculator.py was completed, and tested using test_batch_calculator.py , 
a new test file which ensured that the calculations returned a result alongside
an "OK" status code with no error code if valid, and no result alongside an 
"ERROR" status with one of the three specified error codes. Furthermore, the
tests covered decimals, negative and non-decimal number calculations for the
valid calculations and at least one test for each specified error code.

The tests were made repeatable using 'scripts/check.sh', and was implemented into
CI to ensure only working versions could be pushed and merged successfully. A
pre-commit hook, supplied in 'hooks/' alongside set-up instructions in the "Quick 
Command References" and "Result Reproduction Steps", was created and tested with
both a passing and failing commit.

A new Dockfiler alongside .dockerignore was created for containerisation to allow
isolated testing, ensuring the batch calculator behaves as expected.

Supplied data was ran through the batch calculator, with the results compared
to the supplied expected results, which matched.

  
# Quick Command References
*Native Batch Processing*
python3 batch_runner.py data/normal.csv results.csv
python3 batch_runner.py data/mixed.csv mixed-results.csv

*Test Case Check*
./scripts/check.sh

*Image Build*
podman build -t calculator:ci .

*Smoke Check* (After Building Image)
./scripts/smoke-check.sh calculator:ci

*Hook Set-Up*
cp hooks/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit


# Prerequisites
Software required:
- git
- bash
- python3 (3.12.3)
- pytest
- podman (version 4.9.3)

# Result Reproduction Steps
These are the steps I took to test the batch calculator in a clone

- create a fresh folder
mkdir cloneTest

- clone repo into fresh folder
git clone https://github.com/tymekskubis/calculator ~/h-drive/cloneTest

- activate python environment
source /opt/python-venv/sccm-4910/bin/activate

-check commit being tested; in my case, bbad4196bc28e64318b80fa4daafe09c0e665a6e
git rev-parse HEAD

- manually activate hook by copying it into hooks folder
cp hooks/pre-commit .git/hooks/pre-commit

- ensure hook has exectuable perms
chmod +x .git/hooks/pre-commit

- test to see if hook is functional; "WORKS" means it is functional, no echo means it doesn't work
test -x .git/hooks/pre-commit && echo "WORKS"

- run batch tests natively
./scripts/check.sh

- run batch calculator naively with supplied data, both should return exit status 0
python3 batch_runner.py data/normal.csv results.csv
echo $?
python3 batch_runner.py data/mixed.csv mixed-results.csv
echo $?

- build container
podman build -t calculator:ci .

- make a new output directory
mkdir cloneOut

- run image
podman run --rm -v "$(pwd)/cloneOut:/cloneOut" calculator:ci python3 batch_runner.py normal.csv /cloneOut/podman-normal-results.csv

podman run --rm -v "$(pwd)/cloneOut:/cloneOut" calculator:ci python3 batch_runner.py mixed.csv /cloneOut/podman-mixed-results.csv > cloneOut/podman-mixed-summary.txt 2>&1

- run smoke test
./scripts/smoke-check.sh calculator:ci

- capture smoke test result (for comparison)
podman run --rm -v "$(pwd)/cloneOut:/cloneOut" calculator:ci python3 batch_runner.py smoke.csv /cloneOut/smoke-results.csv

- inspecting results
  the contents of out/ and cloneOut/ will be identical

- checking CI
  match the commit hash saved right before the test and compare it with the CI.
  Go to actions tab on calculator project and find CI run with matching hash; 
  it will be a successful run 
  (e.g. https://github.com/tymekskubis/calculator/actions/runs/50163829017)
  


