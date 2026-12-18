When writing the tests in 'test_batch_calculator.py', I ensured
to cover each operation with a test function for decimal, whole number and 
negative number calculation, alongside tests for DIVISION_BY_ZERO, 
UNKNOWN_OPERATION and two tests for INVALID_NUMBER, with one covering
non-numerical operands and one covering empty operands, to ensure the 
batch calculator returned the correct status, result and error code.

Running the tests resulted in an error called 'NotImplementedError', alongside
code snippets, showing that the error was raised 'process_calculations()' function
in 'batch_calculator.py' was not yet completed, resulting in 16 failed tests. 
This can be seen in 'evidence/local-before.txt'. After implementing the function,
the previously failed tests passed with no errors, which can be seen in 
'evidence/local-after.txt'.

These tests were supported by the pre-commit hook held in 'hooks/', which when 
placed inside '.git/hooks' with execution permissions, allowed for instant feedback
in terms of unfixed files and prevented pushing broken versions of code to the 
repo, assuming it was activated and not bypassed.

A smoke test, with the code supplied in 'scripts/smoke-check.sh' processed my
input file 'data/smoke.csv' and compared the results with the correctly calculated
expected results held in 'data/smoke-expected.csv', only passed CI if they were
identical. This further ensured that the calculations were functional before 
allowing merging to main, preventing a broken calculator exisiting in the 
GitHub repository. This ensured repo security as if the pre-commit hook was
bypassed due to it not being installed correctly or ignored using "--no-verify",
the CI workflow would still catch the error.

CI and my computer stayed consistent thanks to the pre-commit hook and workflow
preventing broken version becoming the standard and slowing development in case
of accidental commits and unintended changes.

A containerised test was done, reproduced in a clone, with instructions how to
recreate the results in the "Result Reproduction Steps" section of both
'README.md' and 'BATCHREADME.md', ensuring that the calculator still functioned
correctly in an isolated environment.

The calculator itself could be improved to host more functionality. To do this,
'calculator.py', 'batch_calculator.py' and 'test_batch_calculator.py' would need
to be modified to accomodate the new function and test it works correctly. The 
smoke input file and in turn the expected output file would also have to accomodate
the new function and appropriate data.