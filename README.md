#Calculator
A Python 3 calculator used from the Terminal, step by step in SCC4910.
The calculator can be used through the terminal.

#What will do
- Add, subtract, multiply and divide two numbers; display the result.
- Read calculations from a CVS file
- Save calculation result into separate CVS file

#Acceptance criteria
- All four operations return correct results
- Invalid operations will return "UNKNOWN_OPERATION'
- Invalid numbers will return "INVALID_NUMBER"
- dividing by zero will return "DIVISION_BY_ZERO"
- Supports negative and decimal numbers 

#Software requirements & versions
- Python 3.14.4 for local enviroment
- Python 3.11 CI & docker enviroment 
- Docker 29.1.3
- Git 
- pytest 9.2.0 - local enviroment 
- Ubuntu

#How to install & run
Run following commands from the project directory
Create and activate local enviroment:
python -m venv .venv
source .venv/bin/activate

Install the required testing tool:
python3 -m pip install -r requirements-dev.txt

Run the origin calculator;
python3 calculator.py

#Testing
The project uses pytest to test the calculator functions
To activate uni Python enviroment:
source /opt/python-venv/sccm-4910/bin/activate

for independent local enviroment install the extensions from:
requirements-dev.txt

#Batch commands
Run the normal batch:
python3 batch_runner.py data/normal.csv result.csv

Run the mixed batch:
python3 batch_runner.py data/mixed.csv mixed_results.csv

Input CSV columns:
operation,a,b

Output CSV columns:
row,status,result,error_code

The normal batch contains 6 successful calculations.
The mixed batch contains 4 successful and 4 failed
calculations.
Calculation errors do not stop the remaining records
from being processed.

#Hook setup
Make the scripts executable:

chmod +x check.sh
chmod +x hooks/pre-commit

Enable the local git hook:
git config core.hooksPath hooks

The pre-commit hook executes check.sh before committing.
If a test fails, the commit is blocked.
The hook needs to be configured again after cloning
the repository.

#Docker instructions
The docker image useu python:3.11-slim.
build the image:
sudo docker build -t calculator:1.0 .

Prepare the input and output directory:
mkdir -p docker-results
cp data/normal.csv data/mixed.csv docker-results/

Run the normal batch:
sudo docker run --rm -v "$PWD/docker-results:/work" calculator:1.0 /work/normal.csv /work/normal_output.csv

Run the mixed batch:
sudo docker run --rm -v "$PWD/docker-results:/work" calculator:1.0 /work/mixed.csv /work/mixed_output.csv

A bind mount connects docker-results on the local
machine to /work inside the container.
Output files remain accessible after the container
is removed.

Compare native and docker results:
diff result.csv docker-results/normal_output.csv
diff mixed_results.csv docker-results/mixed_output.csv

No output from diff means that files match

#CI
GitHub Actions is configured through
.github/workflows/ci.yml.

The workflow:
- Checks the repository
- Installs testing extensions
- Executes check.sh
- Builds the calculator:ci docker image
- Runs the container smoke batch
- Compares generated output with expected output

If a test or output comparison fails, the CI workflow
also fails.

#Rlease notes
Version 1.0 coursework release (cw-v1.0):

- Added batch processing functionality
- Added input validation and error handling
- Added 13 additional automated tests
- Added a pre-commit hook
- Added docker support
- Added automated docker build and smoke testing in CI
- Added development evidence and documentation

#Reused materials & AI declaration
Materials reused from previous SCC4910 labs:

- calculator.py
- test_calculator.py
- check.sh
- .github/workflows/ci.yml

Coursework starter files, supplied CSV examples
and the EVIDENCE.md template were also reused.

Some AI help was used while development to explain concepts:
hash, smoke testing, pre-commit hook and bind mount with unrelated to the coursework examples.
Also AI help was used to explain cause of some script errors occured on stage 4.

#To run local quality gate
./check.sh
Echo $? exit status 0 means that all tests passed. Non zero exit status means failure
Expecting result: 19 passing tests and "passed" message
