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

- Starting commit: [hash before coursework changes]
58447473d6a3959d836e6d27d4668eb3e8ea5cfc

- Reused lab files, tests and examples: [identify and acknowledge]
Will be reused: calculator.py - original calculator functions
test_calculator.py - original calculator tests
check.sh - loacl quality check script
ci.yml/.github/workflows - original CIworkflows

- Feature branch and PR: [name, URL and saved PR file in evidence/]
Feature branch: coursework
PR: --------
Screenshot path: 

- Self-review: [what you checked in the diff and the outcome]
I kept the original calculator functions and all 19 tests passed. 
Also I compared native and docker output files using diff and no difference were found. 

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R number, test file/function]
R1, R5, filename test_batch_calculator.py
test_batch_add - checks if process_calculation works properly (add two numbers and return expected tuple).
Also the original calculator functionality was tested and oeassed pytests. 

- Expected result and actual failure: [your explanation]
Numbers 5 and 4 were selected as test numbers for "add" function.
Expected: return number 9 with no errors. Testing fail because process_calculation() wasn't implement yet.
Actual: 6 tests passed and one fail. Error NotImplementedError. Expected tuple wasn't returned

- Before/fix commits: [hashes]
Before:
0da07fac3dd348b7ca77d0a879e9ed205789bbe6
Fix:
aab0ebc7f28f6de180d7dcc37fae12012853ee4d

- Failing/passing local runs: [commands, outcomes and saved log paths]
command: python3 -m pytest -v
Outcome was with exit status 1 and saved into evidence/before.txt
Log path: evidence/CI_before.txt
After fix outcome was with exit status 0 and saved into evidence/after.txt
Log path: evidence/CI_after.txt

- Failing/passing CI runs: [URLs, matching commit hashes and saved files in evidence/]
URL of failed run:
https://github.com/vpastushenkoart-design/calculator/actions/runs/49954643853/job/153974711260
Screenshot path: evidence/CI_before.png
Hash path: evidence/before_commit.txt
URL to passed run:
https://github.com/vpastushenkoart-design/calculator/actions/runs/50087317722/job/154423830981
Screenshot path: evidence/CI_after.png
Hash path: evidence/after_commit.txt

- CI diagnosis: [event, runner, job, failed step and useful log message]
Event: push to the coursework branch
Runner: Ubuntu
Job: testing
Failed steps: running the tests
The CI workflow failed because test_batch_add returned NotImplementedError. 
Because process_calculation function was not imlemented yet.
6 tests passed and 1 failed which caused the check script to return non zero value.

- Cause and implementation fix: [explain what changed and why]
Before fix the pytest shows the NotImplementedError message.
The function cannot perform the calculation or return the expected tuple because of missing implementation of process_calculation.
Now after fix the program validate the input with: removing the unnecessary whitespaces using .strip(),
operands converting into float numbers,
added error handling for invalid inputs and dividing by zero.
Also three elements of the tuple returned and all 7 tests passed.
# 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
script location: check.sh with local execution command ./check.sh
GitHub executes through ci.yml
These scripts runs all pytests and returns a non-zero exit status if test fails

- Prerequisites and hook installation: [commands or README reference]
commands:
python -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
chmod +x check.sh
chmod +x hooks/pre-commit
git config core.hooksPath hooks

- Blocked commit attempt: [short transcript, base commit and working-tree state]
Base commit- evidence/hook_commit_failed.txt contains the hash of the last successful commit before the failed attempt
hash:
ed373ea03e2e3006068171f38022b6e54e1c2846
evidence/hook_blocked.txt contains log of unsuccessful attempt. 
7 tests passed and 4 fails because batch operations wasn't implemented yet.
Due to non-zero value was returned Git blocked the commit.
Modified file: test_batch_calculator.py
Added tests:
test_batch_subtract()
test_batch_multiply()
test_batch_divide()
test_batch_zero_divide()

- Permitted commit after the fix: [short transcript and resulting hash]
Remaining operations were implemented in batch_calculator.py: subtraction, multplication, division and dividing by zero.
When the commit was attempted again the pre-commit hook executed check.sh and all 11 tests passed.
Git create a new coomit with a new hash after the script returned exit status 0.
Successful commit log - evidence/hook_allowed.txt
Successful hash:
7aff0283ba6ed36fda2bbc7fb9fcbbfb5e8929f4

- Hook limitations and independent CI checks: [your explanation]
After cloning the repository the hook must be enabled separately 
because local git configuration is not transferred when cloning. 
Also hooks can be bypassed with git commit commands 
so it cannot guarantee that every commit passed the tests.


The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
Native normal runs commands:
python3 batch_runner.py data/normal.csv results.csv
cp results.csv evidence/normal.csv
Native mixed runs commands:
python3 batch_runner.py data/mixed.csv mixed_results.csv > evidence/summary.txt 2> evidence/errors.txt
cp mixed_results.csv evidence/batch_mixed.csv
Files:
evidence/normal.csv - 6 successful calculation
evidence/bath_mixed.csv - 8 calculations
evidence/summary.txt - number of passes and fails
evidence/errors.txt - errors 

- Container build/run commands and image tag: [README reference or commands]
commands:
sudo docker build -t calculator:1.0 .
mkdir -p docker-results
cp data/normal.csv data/mixed.csv docker-results/
sudo docker run --rm -v "$PWD/docker-results:/work" calculator:1.0 /work/normal.csv /work/normal_output.csv
sudo docker run --rm -v "$PWD/docker-results:/work" calculator:1.0 /work/mixed.csv /work/mixed_output.csv
hash;
a80584625bf9b6f5b688383a30aec452025d316c

- Input/output transfer: [how files enter and leave the container]
A bind mount connects docker-results/ directory to /work inside the container.
Then the container reads the input CSV files from /work and generate output in same directory.
The output is accessible on local machine after the container is removed
Comparison commands:
diff evidence/normal.csv docker-result/normal-output.csv
diff evidence/batch_mixed.csv docker-result/mixed-output.csv

- Mixed-run interpretation: [summary, one error and later successful records]
The mixed batch creates 4 successed and 4 failed records.
Failed:
2 DIVISION_BY_ZERO 
4 UNKNOWN_OPERATION
5 INVALID_NUMBER
8 INVALID_NUMBER
The application continued proccessing the remaining calculations.
Even with some calculation errors the exit status was 0 so the entire batch successed.
With the diff command no differences were found which shows that the application is successive in both enviroments.

- Python version and Docker environment: [what you used]
Python 3.14.4
Pytest 9.2.0
Docker 29.1.3
Python virtual enviroment(.venv)
Docker base image python:3.11-slim
CI python version 3.11
Ubuntu 
## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
hash:
a275683835e82808a2abd15bebfc79eee5216321
URL:
https://github.com/vpastushenkoart-design/calculator/actions/runs/50087317722/job/154423830981
related files:
evidence/CI_docker.txt - contains run results of: tests, smoke batch, smoke test output
evidence/build_docker_log.txtx - contains confirmation of successful build of an image
evidence/CI_docker.png

- Test gate, image build and smoke-test outcomes: [steps and results]
All 19 automated tests passed. the docker image was successfully build and tagged as calculator:ci.
Four smoke tests (include zero error) were preceed and returned the expected error.

- Smoke fixture and expected-output check: [paths and what is asserted]
Files;
smoke/input.csv - contains calculations
smoke/expected.csv - contains expected results
smoke/check_output.sh - comparinf results with diff.

- Failure handling: [why failed tests stop the build and wrong output fails CI]
If any pytest fails, check.sh returns a non zero exit status.
Github marks the step as failed and dockerfile build and smoke testing steps are skipped.
And if the dockerfile fails to execute the workflow also fails.
The smoke uses diff to compare the generated output with expected CSV file.
If the files are different or missing diff will returns a non zero exit status and CI fails.
If the files match diff returns 0 and smoke tests passes.


## 6. Reproduction notes

- Checkout tested during development: [commit]
hash: 035797c78991e5845abf193aebcb66f922f1ab5f

- Documented setup and commands tried: [README reference]
A separate copy of repo was created in calculator-dev-check
New python virtual enviroment was created and the requirements were installed foolowing README.md.
Local hook was configured again.

- Outcome and any limitations: [your results]
All 19 tests passed.
The normal and mixed batches were executed successfully.
There were no difference between native and docker output files.
The virtual enviroment, docker and local git hook configuration needed to be set up again after cloning.

The final fresh checkout must test the declared release commit. Record itsoutcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
