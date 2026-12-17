# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: d280210f52df6e32799213b1775bae63ef590b21

- Reused lab files, tests and examples: [identify and acknowledge]
  calculator.py, check.sh, Dockerfile, exam.uraz, keep-demo.log, math_exam.py, 
  README.md, REQUIREMENTS.md, requirements-dev.txt, run.sh, test_calculator.py
  
- Feature branch and PR: [name, URL and saved PR file in evidence/]
  coursework/s1-setup
  https://github.com/tymekskubis/calculator/pull/7
  evidence/s1-setup.pdf

- Self-review: [what you checked in the diff and the outcome]
  After running 'git diff main', I ensured that I have staged and commited the
  correct files by checking the names of the files and cross referencing with
  specification in the coursework guide
  
- STEP 4 PR AND MERGE
- PR URL: https://github.com/tymekskubis/calculator/pull/9
- PR PDF: evidence/s4-native-branches.pdf


## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- *Requirement and retained test: [R number, test file/function]*
  test file: test_batch_calculator.py
  
  R1: Successful Calculations
  functions held under the following headers in the test file helped test this 
  requirement
  # ADDITION TESTS
  # SUBTRACTION TESTS
  # DIVISION
  # MULTIPLICATION TESTS
  
  R2: Expected Errors
  functions held under the following header in the test file helped test this 
  requirement
  # INVALID INPUT TESTS
  
- *Expected result and actual failure: [your explanation]*
  The failure was due to 'NotImplementedError'. caused by the fact I created the
  tests before completing the supplied stub in 'batch_calculator.py'. Assuming
  that the stub was completed, and the calculator processed the inputs correctly,
  valid inputs would result in "OK" status, the calculated number, and no error
  message. For example, ("OK", "5.0", "") if 2 and 3 were added together.
  On the other hand, any invalid inputs would result in "ERROR" status, no result,
  and an error code. For example, ("ERROR", "", "DIVISION_BY_ZERO"") if 9 was
  divided by 0.
  
- *Before/fix commits: [hashes]*
  Before commit: cd6f4d5d23a6d4f5571af86073245d444b1f0878
  (evidence/before-commit.txt)
  
  Fix commit: abeaedaac74759395b42688c451e7693de313a57
  (evidence/after-commit.txt)

- *Failing/passing local runs: [commands, outcomes and saved log paths]*
  Failing Local Run
  command: python3 -m pytest -v > evidence/local-before.txt 2>&1
  outcome: all 16 batch tests failed, previous 6 calculator test cases passed
  log: evidence/local-before.txt
  
  Passing Local Run
  command: python3 -m pytest -v > evidence/local-after.txt 2>&1
  outcome: all 16 batch tests passed alongside the 6 original calculator tests
  log: evidence/local-after.txt
  
- *Failing/passing CI runs: [URLs, matching commit hashes and saved files in evidence/]*
  Failing CI runs
  URL: https://github.com/tymekskubis/calculator/actions/runs/49356612468
  Commit Hash: cd6f4d5d23a6d4f5571af86073245d444b1f0878
  Log Excerpt: evidence/ci-before.txt
  PDF: evidence/ci-before.pdf
  
  Passing CI runs
  URL: https://github.com/tymekskubis/calculator/actions/runs/49611691245
  Commit Hash: abeaedaac74759395b42688c451e7693de313a57
  Log Excerpt: evidence/ci-after.txt
  PDF: evidence/ci-after.pdf
  
- *CI diagnosis: [event, runner, job, failed step and useful log message]*
  event: push triggered the tests to run
  runner: platform linux -- Python 3.13.18, pytest-9.2.0, pluggy-1.7.0 -- /opt/hostedtoolcache/Python/3.13.18/x64/bin/python
  job: test cases for calculator and batch_calculator
  failed step: all tests in batch_calculator; there was no functionality inside
               batch_calculator.py, so the expected result could not be recieved
  useful log snippets: all failed tests have 'NotImplementedError'
  

- *Cause and implementation fix: [explain what changed and why]*
  As mentioned in the CI diagnosis, the reason for the test failures was the
  fact that process_calculation() in batch_calculator.py was not yet implemented,
  which resulted in the supplied stub returning 'NotImplementedError'. Therefore,
  the fix for this was implementing the function according to the requirements,
  which resulted in all 16 batch calculator tests to pass.




## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
  path: scripts/check.sh
  invocation: ./scripts/check.sh
  
- Prerequisites and hook installation: [commands or README reference]
  can be found under headers "Prerequisites" and "Set-up Instructions" in
  BATCHREADME.md

- Blocked commit attempt: [short transcript, base commit and working-tree state]
  pre-commit hash: e8a6eeae2d36dd09f87854f769e2bc1841d24ecd
  
  transcripts: evidence/pre-commit-hook-fail.txt , 
               evidence/pre-commit-hook-fail-short.txt
  
  working tree state (before and after failed commit)
  Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   test_batch_calculator.py


- Permitted commit after the fix: [short transcript and resulting hash]
  resulting hash: fd532c0e636561cb430be53692df610cb20ff091
  short transcript: evidence/pre-commit-hook-permitted-short.txt

- Hook limitations and independent CI checks: [your explanation]
  Hooks enable fast feedback to the programmer while the context of the changes
  are still fresh in the mind, preventing situations where the programmer loses
  track of what they were doing. However, the hook can be bypassed by deleting/
  editing it, or using '--no-very' when commiting a change.
  
  Independent CI checks run even if the hook installation is "forgotten" or they
  are tampered with and '--no-verify' has no effect on them. CI also runs
  checks in a clean, runner environment meaning that all dependencies are
  present and results depend purely on the code.


The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- *Native normal/mixed runs: [commands and saved output/diagnostic paths]*
  Normal Batch
  command: python3 batch_runner.py data/normal.csv results.csv
  terminal output: evidence/native-normal-output.txt
  results file: evidence/results.csv
  comparison: evidence/normal-result-vs-expected.png
  
  Mixed Batch
  command: python3 batch_runner.py data/mixed.csv mixed-results.csv
  terminal output: evidence/native-mixed-output.txt
  results file: evidence/mixed-results.csv
  comparison: evidence/mixed-result-vs-expected.png
  
- *Container build/run commands and image tag: [README reference or commands]*
  podman build -t coursework:s6
  podman run --rm -v "$(pwd)/out:/out" coursework:s6 python3 batch_runner.py normal.csv /out/podman-normal-results.csv
  podman run --rm -v "$(pwd)/out:/out" coursework:s6 python3 batch_runner.py mixed.csv /out/podman-mixed-results.csv > out/podman-mixed-summary.txt 2>&1


- *Input/output transfer: [how files enter and leave the container]*
  when built, input files are copied from the data/ folder into the image
  (COPY data/ . (Dockerfile))
  when ran, output result and summary (stderr, stdout) files are sent to a folder outside the container
  (-v "$(pwd)/out:/out")

- *Mixed-run interpretation: [summary, one error and later successful records]*
  I ran the provided commands from the brief to run the native batch runs and 
  recorded the terminal output. normal batch returned no standard error, only the 
  standard output, which told me that all files were processed successfully. 
  mixed batch returned a standard output telling me 8 records were processed, 
  with 4 succeeding and 4 failing. standard error returned the failed records 
  row number and error codes. It is worth noting that despite the errors, all
  calculations were processed.
  
  I inspected the created files (results.csv and mixed-results.csv) and 
  compared them to their respective expected results files (normal-expected.csv,
  mixed-expected.csv) and in both cases the two files were exactly the same,
  which showed that my process_calculation function in batch_calculator.py was
  working correctly. Easy comparison can be seen in the provided screenshots
  (normal-result-vs-expected.png and mixed-result-vs-expected.png).
  
  Specific Error case in Mixed Batch: "Record 4: UNKNOWN_OPERATION"
  Checking 'data/mixed.csv' and navigating to row 5 (as row 1 is used as a header),
  it is easy to see why the error was brought up. The test data provides the 
  operation to be 'power', which does not match the four original functions
  provided by calculator.py and therefore resulting in the UNKNOWN_OPERATION error.
  
  Running the tests in a docker build also results in the same results. These
  results can be found in out/podman-normal-results.csv , 
  out/podman-mixed-results.csv , and the standard output and errors can be 
  viewed in out/podman-mixed-summary.txt
  
- *Python version and Docker environment: [what you used]*
  podman version 4.9.3
  Python 3.12.3

## 5. Container checks in CI during development

- *Checked-out source commit and CI run: [hash, URL and saved file in evidence/]*
  hash: https://github.com/tymekskubis/calculator/actions/runs/50151630262/job/154650560058
  URL: https://github.com/tymekskubis/calculator/actions/runs/50151630262/job/154650560058
  PDF: s7-ci.pdf
  log: evidence/s7-ci-log.txt
  summary: evidence/s7-output.txt
  results file: out/smoke-results.csv
  
- *Test gate, image build and smoke-test outcomes: [steps and results]*
  './scripts/check.sh' runs first, running all test cases to ensure calculator
  is working correctly. if all tests pass, the ci moves onto next step, otherwise,
  CI fails.
  
  'podman build -t calculator:ci' builds an image on the checked out commit. This
  happens after the test case check. If it builds successfully, ci moves onto next
  step, otherwise ci fails.
  
  './scripts/smoke-check.sh calculator:ci' runs smoke test in a container. The
  test checks to see if the input file is processed correctly, which is done by
  checking the actual results with the expected results. if they are identical,
  CI passes as there are no more jobs after this.

- *Smoke fixture and expected-output check: [paths and what is asserted]*
  smoke script: scripts/smoke-check.sh
  smoke input: data/smoke.csv
  expected smoke result for comparison: data/smoke-expected.csv
  container output: out/smoke-results.csv
  explanation: the smoke input file is processed into a results file (smoke.csv), 
  which is checked against the expected output file (smoke-expected.csv). If files
  are identical, the check passes and exits with code 0.

- Failure handling: [why failed tests stop the build and wrong output fails CI]
  Failed tests stop the build because workflow steps are sequential, with the build
  task being right at the end. If any tasks (tests) fail, CI fails and the remaining
  steps are not ran.
  Wrong output fails CI as the smoke check explicitly checks to see that both
  the calculated results and expected results are the same, which ends the task
  with status 0, otherwise status 1 is returned and therefore CI fails as a task
  has failed.



## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
